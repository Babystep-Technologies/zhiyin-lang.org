#!/usr/bin/env python3
"""Builds the docs (site/docs/) and the thesis (site/thesis.html) from docs/pages/*.md and docs/thesis.md.

  python3 docs/build.py [--zy path/to/zy] [--spec path/to/zhiyin/spec]

Every example is compiled by the real `zy`, drawn by `verovio` and played from the compiler's own
performance, and every mistake shows the compiler's own message, so the docs cannot disagree with
the language. The same goes for the concept boxes: what you write and what zhiyin is said to read
must give the same score and sound. The build stops when an example no longer compiles. Commit what it writes.
"""
import argparse, base64, concurrent.futures as cf, difflib, html, json, pathlib, re, shutil, struct, subprocess, sys, tempfile, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE, OUT = ROOT / "site", ROOT / "site" / "docs"
ap = argparse.ArgumentParser()
ap.add_argument("--zy", default="zy")
ap.add_argument("--spec", default=str(ROOT.parent / "zhiyin" / "spec"))
ap.add_argument("--next", metavar="X.Y", help="preview the drafts of docs/next/X.Y over the published pages; needs --out")
ap.add_argument("--out", type=pathlib.Path, help="with --next: an empty or new folder for the preview, never site/")
ARGS = ap.parse_args()
if bool(ARGS.next) != bool(ARGS.out):
    ap.error("--next and --out go together")
if ARGS.next:
    if ARGS.out.exists() and any(ARGS.out.iterdir()):
        ap.error(f"{ARGS.out} is not empty")
    shutil.copytree(SITE, ARGS.out, dirs_exist_ok=True)
    SITE, OUT = ARGS.out, ARGS.out / "docs"
esc = lambda s: html.escape(s, quote=False)

GROUPS = [("1", "Get started", ""), ("2", "How zhiyin works", ""), ("3", "Essentials", "easy"),
          ("4", "Expression", "medium"), ("5", "Advanced", ""), ("6", "Reference", "")]
VERSION = subprocess.run([ARGS.zy, "--version"], capture_output=True, text=True, check=True).stdout.split()[1]
if ARGS.next:
    VERSION = ARGS.next
PLAYGROUND = "https://playground.zhiyin-lang.org/v" + ".".join(VERSION.split(".")[:2]) + "/"

# ---- Colours: the rules of the playground's highlight.mjs
RULES = [(k, re.compile(r)) for k, r in [
    ("comment", r"//[^\n]*"), ("string", r'"[^"\n]*"?'), ("label", r"[a-z][A-Za-z0-9_-]*(?:\.[a-z]+)?(?:\.\d+)?(?=:)"),
    ("mark", r"!(?:tr|mordent|prall|turn)\[[^\]\n|{}]*\]"), ("mark", r"![a-z]+"), ("mark", r"\^\d"),
    ("note", r"[A-G](?:##|bb|#|b|=)?\d?(?![A-Za-z0-9_-])"), ("length", r"/\d+\.{0,2}"), ("rest", r"[rRq_](?![A-Za-z0-9_-])"),
    ("key", r"(?:free|small|trill-end)(?=\s*\{)"), ("key", r"8v[ab](?=\s*\{)"), ("key", r"clef[ \t]+(?:treble|bass)(?![A-Za-z0-9_-])"),
    ("word", r"[a-z][A-Za-z0-9_-]*"), ("number", r"\d+(?:/\d+|\.\.\d+)?"), ("key", r"\*"), ("bar", r":\|:|\|:|:\||\|"),
    ("brace", r"[\[\](){}]"), ("tie", r"[~'-]")]]
KEYWORDS = set("""title key time tempo part let block chord-symbols ornaments final-rit style major minor on off baroque modern
piano violin cello flute guitar acciaccatura appoggiatura a-tempo ped triplet tuplet run cresc dim rit accel
upbeat ending segno coda fine to-coda dc ds dc-al-fine dc-al-coda ds-al-fine ds-al-coda""".split())
DYNAMICS = set("ppp pp p mp mf f ff fff".split())


def coloured(line):
    out, i = [], 0
    while i < len(line):
        for kind, rule in RULES:
            m = rule.match(line, i)
            if m:
                t = m[0]
                if kind == "word":
                    kind = "key" if t in KEYWORDS else "mark" if t in DYNAMICS else None
                out.append(f'<span class="hl-{kind}">{esc(t)}</span>' if kind else esc(t))
                i = m.end()
                break
        else:
            out.append(esc(line[i]))
            i += 1
    return "".join(out)


def code(source):
    rows = "".join(f"<div>{coloured(l)}</div>" for l in source.split("\n"))
    return f'<pre class="zy code" tabindex="0" style="--digits:{len(str(source.count(chr(10)) + 1))}">{rows}</pre>'


# ---- The compiler
def midi_notes(data):
    """[(start, length, key, loudness, instrument)] in seconds; the pedal holds notes."""
    i, division, events = 14, struct.unpack(">H", data[12:14])[0], []
    for track in range(struct.unpack(">H", data[10:12])[0]):
        size = struct.unpack(">I", data[i + 4:i + 8])[0]
        b, i, j, t, status = data[i + 8:i + 8 + size], i + 8 + size, 0, 0, 0

        def var():
            nonlocal j
            x = 0
            while True:
                c = b[j]
                j += 1
                x = x << 7 | c & 127
                if c < 128:
                    return x
        while j < len(b):
            t += var()
            if b[j] & 128:
                status = b[j]
                j += 1
            kind = status >> 4
            if status == 255:
                meta = b[j]
                j += 1
                n = var()
                if meta == 0x51:
                    events.append((t, 0, track, "tempo", int.from_bytes(b[j:j + n], "big"), 0))
                j += n
            elif status in (240, 247):
                n = var()
                j += n
            elif kind in (12, 13):
                if kind == 12:
                    events.append((t, 0, track, "program", b[j], 0))
                j += 1
            else:
                if kind in (8, 9):
                    on = kind == 9 and b[j + 1] > 0
                    events.append((t, 3 if on else 1, track, "on" if on else "off", b[j], b[j + 1]))
                elif kind == 11 and b[j] == 64:
                    events.append((t, 2, track, "pedal", b[j + 1], 0))
                j += 2
    seconds, last, us, program, down, held, ringing, notes = 0, 0, 500000, {}, {}, {}, {}, []
    end = lambda n: notes.append((n[0], max(seconds - n[0], .03), n[1], n[2], n[3]))
    for t, _, track, what, a, v in sorted(events, key=lambda e: e[:2]):
        seconds, last = seconds + (t - last) * us / division / 1e6, t
        if what == "tempo":
            us = a
        elif what == "program":
            program[track] = a
        elif what == "pedal":
            down[track] = a >= 64
            if a < 64:
                for n in ringing.pop(track, []):
                    end(n)
        elif what == "on":
            held.setdefault((track, a), []).append((seconds, a, v, program.get(track, 0)))
        elif held.get((track, a)):
            n = held[(track, a)].pop(0)
            ringing.setdefault(track, []).append(n) if down.get(track) else end(n)
    for rest in ringing.values():
        for n in rest:
            end(n)
    return sorted(notes)


BANK = {0: "piano", 40: "violin", 42: "cello", 24: "guitar"}


def run(source, wrong=False):
    """Compiles one text: (diagnostics, notes played, notes written, svg, ir)."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "piece.zy").write_text(source + "\n")
        r = subprocess.run([ARGS.zy, "build", tmp / "piece.zy", "--out", tmp / "out"], capture_output=True, text=True)
        if wrong:
            if r.returncode != 1:
                return ValueError(f"this was meant to be a mistake, and it compiles:\n{source}")
            return r.stderr.strip()
        if r.returncode:
            return ValueError(f"this example does not compile:\n{source}\n\n{r.stderr}")
        played, written = (midi_notes((tmp / "out" / f).read_bytes()) for f in ("performance.mid", "score.mid"))
        svg = tmp / "s.svg"
        subprocess.run(["verovio", tmp / "out" / "score.musicxml", "--adjust-page-height", "--adjust-page-width", "--header", "none",
                        "--footer", "none", "--page-margin-top", "30", "--page-margin-left", "30", "--page-margin-right", "30",
                        "--page-margin-bottom", "30", "--svg-view-box", "--xml-id-checksum", "-o", svg], check=True, capture_output=True)
        s = svg.read_text()
        s = re.sub(r"<\?xml.*?\?>|<desc>.*?</desc>", "", s, flags=re.S)
        s = re.sub(r">\s+<", "><", s).strip().replace(' color="black"', "").replace(' overflow="visible"', "", 1)
        # glyphs and styles are looked up by id: make them this source's own
        old = re.search(r'<svg[^>]* id="([^"]+)"', s)[1]
        s = s.replace(old, f"s{zlib.crc32(source.encode()):x}")
        width = int(re.search(r'viewBox="0 0 (\d+)', s)[1])
        s = s.replace("<svg ", f'<svg class="sc" role="img" aria-label="The score of this example" style="--w:{width}" ', 1)
        return r.stderr, played, written, s, json.loads((tmp / "out" / "ir.json").read_text()), (tmp / "out" / "score.musicxml").read_bytes()


def said_by_zy(source):
    with tempfile.TemporaryDirectory() as tmp:
        f = pathlib.Path(tmp) / "piece.zy"
        f.write_text(source.replace("␇", "\a") + "\n")  # the spec shows U+0007 as ␇
        r = subprocess.run([ARGS.zy, "check", f], capture_output=True, text=True)
        return r.stdout + r.stderr


CACHE = {}
TITLES = {}  # page: its title
SOON = {}  # text: the feature of the zhiyin loop it waits for; only in drafts


def passes(feature):
    """Whether the loop says the feature is done. Compiling is no proof: `tempo "Più mosso"` compiled before it meant faster."""
    loop = json.loads((pathlib.Path(ARGS.spec).parent / "loops" / ARGS.next / "features.json").read_text())
    return {f["id"]: f["passes"] for f in loop["features"]}[feature]


def result(source, wrong=False):
    return CACHE[(source, wrong)]


def sound(notes):
    by = {}
    for t, d, k, v, p in notes:
        if p not in BANK:
            sys.exit(f"the site has no samples for MIDI program {p}")
        by.setdefault(BANK[p], []).append([round(t, 3), round(d, 3), k, v])
    return html.escape(json.dumps(by, separators=(",", ":")), quote=True)


def play_button(notes, label="Play"):
    return f'<button class="btn play" type="button" data-notes="{sound(notes)}">{label}</button>'


def link(source):
    c = zlib.compressobj(9, zlib.DEFLATED, -15)
    packed = c.compress(source.encode()) + c.flush()
    return PLAYGROUND + "#" + base64.urlsafe_b64encode(packed).decode().rstrip("=")


def card(source):
    _, played, _, svg, *_ = result(source)
    return (f'<div class="card">{code(source)}<div class="sheet" tabindex="0">{svg}</div><p class="acts">{play_button(played)}'
            f'<a href="{link(source)}">Open in the playground</a></p></div>')


def terminal(text):
    rows = "".join(f'<div><i>$</i> {esc(l[2:])}</div>' if l.startswith("$ ") else f'<div class="o">{esc(l)}</div>' for l in text.split("\n"))
    return f'<div class="term" tabindex="0">{rows}</div>'


def roll(notes, colour, span=None):
    span = span or max(n[0] + n[1] for n in notes)
    bars = "".join(f'<rect x="{t * 700 / span + 1:.1f}" y="{78 - (v - 24) * .82:.1f}" width="{max(d * 700 / span - 2, 2):.1f}" height="{(v - 24) * .82:.1f}" rx="2"/>'
                   for t, d, _, v, _ in notes)
    return f'<svg class="roll {colour}" viewBox="0 0 700 80" role="img" aria-label="Each note as a bar: taller is louder, wider is longer">{bars}<path d="M0 79H700"/></svg>'


# ---- Concepts: a box on the page that teaches each one, and all of them on the Concepts page
AREAS = ["Writing less", "Reading the text", "Organizing a piece", "Time and order", "Score and sound"]
CONCEPTS = []  # (area, name, page, {"say", "write", "reads", "hear", "example", "note"}), in the order of the pages


def concept(head, body):
    """```concept Name | Area: what it is, then parts that start with `--- write` and so on."""
    name, area = head.split(" | ")
    if area not in AREAS:
        sys.exit(f"{name}: no area {area!r}")
    parts = dict(zip(["say", *re.findall(r"^--- (\w+)$", body, re.M)], [t.strip("\n") for t in re.split(r"^--- \w+$", body, flags=re.M)]))
    if set(parts) - {"say", "write", "reads", "hear", "example", "note"} or ("write" in parts) != ("reads" in parts or "hear" in parts):
        sys.exit(f"{name}: parts are {', '.join(parts)}")
    return area, name, parts


def same_music(name, parts):
    """What zhiyin is said to read must give the same score and sound as what you write; `hear` only the same sound."""
    if "write" in parts:
        a, b = result(parts["write"]), result(parts.get("reads") or parts["hear"])
        if isinstance(a, ValueError) or isinstance(b, ValueError):
            return  # reported with the other examples
        if a[1] != b[1] or "reads" in parts and a[5] != b[5]:
            sys.exit(f"{name}: these two are not the same music:\n{parts['write']}\n\n{parts.get('reads') or parts['hear']}")


def filled_in(a, b):
    """b, with the words, numbers and signs that are not in a marked."""
    a, b = (re.findall(r"\s+|[A-Za-z-]+|\d+|.", t) for t in (a, b))
    out = ""
    for what, _, _, i, j in difflib.SequenceMatcher(None, a, b, False).get_opcodes():
        t = esc("".join(b[i:j]))
        out += t if what == "equal" or not t.strip() else f"<b>{t}</b>"
    return out


def pair(parts):
    one = lambda label, t: f'<div><span>{label}</span><pre tabindex="0">{t}</pre></div>'
    if "example" in parts:
        return f'<div class="pair">{one("For example", esc(parts["example"]))}</div>'
    if "write" not in parts:
        return ""
    other = parts.get("reads") or parts["hear"]
    return f'<div class="pair">{one("You write", esc(parts["write"]))}{one("zhiyin reads" if "reads" in parts else "You hear", filled_in(parts["write"], other))}</div>'


def concept_box(name, parts):
    note = f'<p>{inline(parts["note"])}</p>' if "note" in parts else ""
    return (f'<section class="concept" id="concept-{slug(name)}"><p class="kind"><a href="concepts.html">Concept</a></p><h3>{esc(name)}</h3>'
            f'<p>{inline(parts["say"])}</p>{pair(parts)}{note}</section>')


def concept_list(titles):
    out = '<div class="areas" role="group" aria-label="Show" hidden>' + "".join(f'<button type="button" aria-pressed="{"false" if i else "true"}">{a}</button>' for i, a in enumerate(["All", *AREAS])) + "</div>"
    for area in AREAS:
        cards = "".join(f'<li><h3>{esc(n)}</h3><p>{inline(x["say"])}</p>{pair(x)}<p class="in-page"><a href="{page}.html#concept-{slug(n)}" aria-label="{esc(n)}, in {esc(titles[page])}">{inline(titles[page])}</a></p></li>'
                        for a, n, page, x in CONCEPTS if a == area)
        out += f'<section class="area"><h2 id="{slug(area)}">{area}</h2><ul class="ideas">{cards}</ul></section>'
    return out


# ---- Blocks with a name
TUNE = "melody: C4/4 C G G | A A G/2 | F/4 F E E | D D C/2"
PLAIN = "tempo 100\n" + TUNE
MARKED = "tempo 100\nmelody: p cresc { (C4/4 C G G | A A G/2) } | mf F/4 F E E | rit { D D C/2!fermata }"
BAR = "melody: C4/4 C G G"
NIX, WIN = "curl -fsSL https://zhiyin-lang.org/install.sh | sh", 'powershell -ExecutionPolicy Bypass -c "irm https://zhiyin-lang.org/install.ps1 | iex"'


def install():
    one = lambda os, name, cmd: f'<div class="inst" data-os="{os}"><span>{name}</span><code>{esc(cmd)}</code><button type="button" class="copy">Copy</button></div>'
    return one("nix", "macOS and Linux", NIX) + one("win", "Windows", WIN)


def walk():
    ir = result(BAR)[4]
    events = [e for e in ir["parts"][0]["staves"][0]["voices"][0]["events"]]
    rows = "".join(f'<tr><td>{e["id"]}</td><td>{e["at"]["time"]}</td><td>{e["kind"]["pitch"]["letter"]}{e["kind"]["pitch"]["octave"]}</td><td>1/{e["kind"]["written"]["base"]}</td></tr>' for e in events)
    steps = [
        ("Text", "You write one line", code(BAR), "This is the source: plain text, from any editor."),
        ("Tokens", "The lexer cuts it into tokens", '<div class="toks">' + "".join(f"<span>{t}</span>" for t in ["melody", ":", "C4/4", "C", "G", "G"]) + "</div>", "Each one is something a musician would point at: a name, a note, a barline."),
        ("Tree", "The parser builds a tree", '<pre class="plain">piece\n└─ line: melody\n   └─ bar 1\n      ├─ note C4/4\n      ├─ note C\n      ├─ note G\n      └─ note G</pre>', "Now zhiyin knows that these four notes share a bar."),
        ("Core IR", "The resolver fills in the rest", f'<div class="wide"><table><tr><th>Note</th><th>Starts at</th><th>Pitch</th><th>Length</th></tr>{rows}</table></div>', "You wrote only <code>G</code>. Now it is G4, a quarter note, starting halfway through the bar."),
        ("1. Score", "Output 1: a score to read", f'<div class="sheet">{result(BAR)[3]}</div>', "Written as MusicXML, which other music programs can open."),
        ("2. Sound", "Output 2: a sound to hear", f'<p class="acts">{play_button(result(BAR)[1])}</p>', "Written as MIDI, then played with recorded instruments."),
    ]
    tab = lambda i: f'<button type="button" role="tab" id="step{i}" aria-controls="stage{i}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=-1"}>{steps[i][0]}</button>'
    arrow = '<i aria-hidden="true">→</i>'
    tabs = arrow.join(tab(i) for i in range(4)) + arrow + f'<span class="two">{tab(4)}{tab(5)}</span>'
    stages = "".join(f'<div class="stage" role="tabpanel" id="stage{i}" aria-labelledby="step{i}"{"" if i == 0 else " hidden"}><h3>{h}</h3>{x}<p>{p}</p></div>' for i, (_, h, x, p) in enumerate(steps))
    return f'<div class="walk"><div class="steps" role="tablist" aria-label="From text to music">{tabs}</div>{stages}</div>'


def ir_sample():
    e = result(BAR)[4]["parts"][0]["staves"][0]["voices"][0]["events"][2]
    k = e["kind"]
    one = lambda x: json.dumps(x)
    return f'<pre class="plain" tabindex="0">{{ "id": {e["id"]},\n  "at": {{ "time": {one(e["at"]["time"])} }},\n  "kind": {{ "type": {one(k["type"])},\n    "pitch": {one(k["pitch"])},\n    "written": {one(k["written"])} }},\n  "src": {one(e["src"])} }}</pre>'


def compare():
    plain, marked = result(PLAIN)[2], result(MARKED)[1]
    span = max(n[0] + n[1] for n in marked)
    row = lambda n, c, t, d: f'<div class="take"><p class="acts">{play_button(n)}<span><b>{t}</b> {d}</span></p>{roll(n, c, span)}</div>'
    return ('<div class="cmp">' + row(plain, "grey", "Only the notes.", "Each one as loud and as steady as the last.")
            + row(marked, "red", "With expression.", "It grows, breathes, and slows into the end.") + "<small>Taller is louder, wider is longer.</small></div>")


def named(name, rest):
    if name == "roll":
        return f'<div class="cmp">{roll(result(rest)[1], "red")}<small>What you hear in the example above. Taller is louder.</small></div>'
    return {"install": install, "walk": walk, "ir": ir_sample, "compare": compare,
            "ladder": lambda: '<p class="ladder">' + '<i aria-hidden="true">→</i>'.join(f"<span>{x}</span>" for x in ["One note", "Twinkle Twinkle", "Two hands", "Your own variations"]) + "</p>",
            "doors": lambda: '<p class="acts"><a class="btn" href="/#learn">Start learning</a><a class="btn line" href="/docs/">Read the docs</a></p>'}[name]()


# ---- Markdown, the little of it the pages use
def inline(t):
    kept = []

    def keep(m):
        kept.append(f"<code>{esc(m[2].strip() if len(m[1]) > 1 else m[2])}</code>")
        return f"\0{len(kept) - 1}\0"
    t = esc(re.sub(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", keep, t))
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", t)
    return re.sub("\0(\\d+)\0", lambda m: kept[int(m[1])], t)


slug = lambda t: re.sub(r"[^a-z0-9]+", "-", re.sub(r"[`*]", "", t).lower()).strip("-")


def cells(row):
    kept = []
    row = re.sub(r"`[^`]+`", lambda m: kept.append(m[0]) or f"\1{len(kept) - 1}\1", row.strip().strip("|"))
    return [inline(re.sub("\1(\\d+)\1", lambda m: kept[int(m[1])], c.strip())) for c in row.split("|")]


def examples(text):
    """Every text a page compiles, so that they can be compiled side by side."""
    for kind, body in re.findall(r"^```(play|zy|wrong)\n(.*?)\n```$", text, re.M | re.S):
        yield body, kind == "wrong"
    for head, body in re.findall(r"^```concept ([^\n]*)\n(.*?)\n```$", text, re.M | re.S):
        for part, source in concept(head, body)[2].items():
            if part not in ("say", "note"):
                yield source, False
    for feature, body in re.findall(r"^```soon (F\d+)\n(.*?)\n```$", text, re.M | re.S):
        SOON[body] = feature
        yield body, False
    for body in re.findall(r"^:::roll (.*)$", text, re.M):
        yield body, False


def lead(text):
    """The first sentences of a page, for its description."""
    first = re.sub(r"^```concept [^\n]*\n(.*?)\n(?:---.*?\n)?```$", r"\1", text.split("\n", 1)[1], flags=re.M | re.S)
    first = next(l for l in re.sub(r"^```.*?^```$|^:::.*?$", "", first, flags=re.M | re.S).split("\n") if l.strip())
    return re.sub(r"[`*]|\]\([^)]*\)|\[", "", first)


def render(text):
    """Markdown to (title, lead, html, [(id, heading)], [(id, heading, words)])."""
    lines, out, heads, words, lesson, i = text.strip().split("\n"), [], [], [["", "", ""]], None, 1
    boxes = []
    title = lines[0][2:]
    say = lambda t: words[-1].__setitem__(2, words[-1][2] + " " + re.sub(r"[`*]|\]\([^)]*\)|\[", "", t))
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
        elif l.startswith("```"):
            j = lines.index("```", i + 1)
            kind, body = l[3:], "\n".join(lines[i + 1:j])
            if kind == "play":
                out.append(card(body))
            elif kind.startswith("soon "):
                waits = not passes(kind[5:])
                out.append(f'<div class="card">{code(body)}<p class="acts">Waits for {kind[5:]}.</p></div>' if waits else card(body))
            elif kind == "zy":
                result(body)
                out.append(code(body))
            elif kind == "wrong":
                out.append(f'<div class="oops">{code(body)}<pre class="plain said" tabindex="0">{esc(result(body, True))}</pre></div>')
            elif kind == "sh":
                out.append(terminal(body))
            elif kind == "text":
                out.append(f'<pre class="plain" tabindex="0">{esc(body)}</pre>')
            elif kind.startswith("concept "):
                _, name, parts = concept(kind[8:], body)
                out.append(concept_box(name, parts))
                boxes.append([f"concept-{slug(name)}", name, re.sub("[`*]", "", " ".join(parts.values()))])
                body = ""
            else:
                sys.exit(f"unknown block {kind!r}")
            say(body)
            i = j + 1
        elif l.startswith(":::"):
            name, _, rest = l[3:].partition(" ")
            if name == "concepts":
                out.append(concept_list(TITLES))
                for a in AREAS:
                    heads.append((slug(a), a))
                    words.append([slug(a), a, " ".join(c[1] for c in CONCEPTS if c[0] == a)])
            else:
                out.append(named(name, rest))
            i += 1
        elif l.startswith("## ") or l.startswith("### "):
            level, t = l.split(" ", 1)
            if level == "##":
                heads.append((slug(t), t))
            out.append(f'<h{len(level)} id="{slug(t)}">{inline(t)}</h{len(level)}>')
            words.append([slug(t), re.sub(r"[`*]", "", t), ""])
            i += 1
        elif l.startswith("@lesson "):
            _, n, t = l.split(" ", 2)
            lesson = (n, t)
            i += 1
        else:
            j = i
            while j < len(lines) and lines[j].strip() and not re.match(r"```|:::|#|@", lines[j]):
                j += 1
            block = lines[i:j]
            say(" ".join(block))
            if l.startswith("|"):
                body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in cells(r)) + "</tr>" for r in block[2:])
                out.append(f'<div class="wide"><table><tr>{"".join(f"<th>{c}</th>" for c in cells(block[0]))}</tr>{body}</table></div>')
            elif re.match(r"- |1\. ", l):
                tag = "ul" if l[0] == "-" else "ol"
                out.append(f"<{tag}>" + "".join(f"<li>{inline(re.sub(r'^(- |[0-9]+[.] )', '', r))}</li>" for r in block) + f"</{tag}>")
            elif l.startswith("> "):
                out.append(f'<p class="tip">{inline(" ".join(r[2:] for r in block))}</p>')
            else:
                out.append(f"<p>{inline(' '.join(block))}</p>")
            i = j
    return title, "\n".join(out), heads, words + boxes, lesson


# ---- The page around it, taken from the homepage so that there is one header, one footer and one set of colours
home = (SITE / "index.html").read_text()
base = re.search(r"<style>\n(@font-face.*?)</style>", home, re.S)[1].replace("url(fonts/", "url(/fonts/")
header_css = re.search(r"<style>\n(header \.in\{.*?)</style>", home, re.S)[1]
footer_css = "\n".join(l for l in home.split("\n") if l.startswith("footer"))
colours = next(l for l in home.split("\n") if l.startswith(".hl-key{"))
rooted = lambda s: s.replace('href="#top"', 'href="/"').replace('href="#', 'href="/#').replace('href="licenses.html"', 'href="/licenses.html"')
top = rooted(re.search(r'<div class="alpha".*?</header>', home, re.S)[0])
bottom = rooted(re.search(r"<footer>.*?</footer>", home, re.S)[0])
theme = re.search(r'<script>try\{const t=localStorage.*?</script>', home)[0]


def page(path, title, description, body, current):
    head = top.replace(f'href="{current}"', f'href="{current}" aria-current="page"')
    path.write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{esc(title)}</title>
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{html.escape(description)}">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/Figtree.woff2" as="font" type="font/woff2" crossorigin>
{theme}
<link rel="stylesheet" href="/docs/docs.css">
<script src="/docs/docs.js" defer></script>
</head>
<body>
{head}
{body}
{bottom}
</body>
</html>
''')


def main():
    sources = {f: f.read_text() for f in sorted((ROOT / "docs" / "pages").glob("*.md"))}
    if ARGS.next:
        drafts = {f.name: f for f in (ROOT / "docs" / "next" / ARGS.next).glob("*.md")}
        if not drafts:
            sys.exit(f"no drafts in docs/next/{ARGS.next}")
        sources = {f: t for f, t in sources.items() if f.name not in drafts} | {f: f.read_text() for f in drafts.values()}
    thesis = (ROOT / "docs" / "thesis.md").read_text()
    errors = (pathlib.Path(ARGS.spec) / "errors.md").read_text()
    # The spec must be that of the same version: `zy` has to report each code for its own example.
    pairs = re.findall(r"^### ([EWH]\d{4})\n(?:(?!^### ).)*?^```zy\n(.*?)\n```$", errors, re.M | re.S)
    with cf.ThreadPoolExecutor(6) as pool:
        strange = [c for (c, _), said in zip(pairs, pool.map(lambda x: said_by_zy(x[1]), pairs)) if c not in said]
    if strange or not pairs:
        sys.exit(f"spec/errors.md is not that of this zy ({VERSION}), which does not report: {', '.join(strange)}")
    # the list of errors is the compiler's own; only its first lines are ours
    errors = "# Errors\n" + (ROOT / "docs" / "errors-intro.md").read_text() + errors[errors.index("\n## "):].replace("```zy\n", "```text\n")
    sources[pathlib.Path("62-errors.md")] = errors
    jobs = {(BAR, False), (PLAIN, False), (MARKED, False)}
    for t in [*sources.values(), thesis]:
        jobs |= set(examples(t))
    with cf.ThreadPoolExecutor(6) as pool:
        for job, r in zip(jobs, pool.map(lambda j: run(*j), jobs)):
            CACHE[job] = r
    if SOON and not ARGS.next:
        sys.exit("`soon` is for drafts; these pages are published: " + ", ".join(sorted(set(SOON.values()))))
    bad = [str(r) for (text, _), r in CACHE.items() if isinstance(r, ValueError) and not (text in SOON and not passes(SOON[text]))]
    if bad:
        sys.exit("\n\n".join(bad))

    for f, t in sorted(sources.items(), key=lambda x: x[0].name):
        page_name = f.stem.split("-", 1)[1]
        TITLES[page_name] = t.split("\n", 1)[0][2:]
        for head, body in re.findall(r"^```concept ([^\n]*)\n(.*?)\n```$", t, re.M | re.S):
            area, name, parts = concept(head, body)
            if name in [c[1] for c in CONCEPTS]:
                sys.exit(f"two concepts are called {name}")
            same_music(name, parts)
            CONCEPTS.append((area, name, page_name, parts))

    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.html"):
        old.unlink()
    pages, texts = [], {}
    for f, text in sorted(sources.items(), key=lambda x: x[0].name):
        number, name = f.stem.split("-", 1)
        pages.append((number[0], name, *render(text)))
        texts[name] = text
    names = {p[1] for p in pages}

    def side(now):
        s = ""
        for n, g, level in GROUPS:
            s += f"<h2>{g}{f' <small>{level}</small>' if level else ''}</h2><ul>"
            for k, name, title, *_ in pages:
                if k == n:
                    s += f'<li><a href="{"/docs/" if name == "index" else name + ".html"}"{" aria-current=page" if name == now else ""}>{inline(title)}</a></li>'
            s += "</ul>"
        return s

    index = []
    for i, (k, name, title, body, heads, words, lesson) in enumerate(pages):
        url = lambda p: "/docs/" if p[1] == "index" else p[1] + ".html"
        for target in re.findall(r'href="([a-z-]+)\.html', body):
            if target not in names:
                sys.exit(f"{name}: no page {target}")
        group = next(g for g in GROUPS if g[0] == k)
        learn = ""
        if lesson:
            learn = f'<p class="tip"><b>Practice it.</b> <a href="/#lesson-{lesson[0]}">Lesson {lesson[0]}, “{lesson[1]}”</a></p>' if int(lesson[0]) in READY else ""
        before = f'<a rel="prev" href="{url(pages[i - 1])}"><small>Previous</small>{inline(pages[i - 1][2])}</a>' if i else "<span></span>"
        after = f'<a rel="next" href="{url(pages[i + 1])}"><small>Next</small>{inline(pages[i + 1][2])}</a>' if i + 1 < len(pages) else "<span></span>"
        toc = "".join(f'<li><a href="#{a}">{inline(t)}</a></li>' for a, t in heads)
        crumb = group[1] + (f" · {group[2]}" if group[2] else "")
        page(OUT / f"{name}.html", f"{re.sub('[`*]', '', title)} – zhiyin docs", lead(texts[name])[:155],
             f'''<div class="in docs">
<aside><label class="find"><span>Search the docs</span><input type="search" id="find" placeholder="Search the docs" autocomplete="off" spellcheck="false"></label><div id="found" role="status" hidden></div>
<details id="menu"><summary>All pages</summary><nav aria-label="Docs">{side(name)}</nav></details></aside>
<main><article class="doc"><p class="crumb">{crumb}</p><h1>{inline(title)}</h1>
{body}
{learn}</article><nav class="onward" aria-label="Pages">{before}{after}</nav><p class="ver">Written for zhiyin {VERSION}. Every example here was compiled by it.</p></main>
<nav class="toc" aria-label="On this page">{f"<h2>On this page</h2><ul>{toc}</ul>" if heads else ""}</nav>
</div>''', "/docs/")
        index += [[url(pages[i]) + (f"#{a}" if a else ""), re.sub("[`*]", "", title), h, re.sub(r"\s+", " ", w).strip()[:1500]] for a, h, w in words]
    (OUT / "search.json").write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":")))

    title, body, *_ = render(thesis)
    page(SITE / "thesis.html", "Thesis – zhiyin", "zhiyin bridges two forms of expression, music and computing. Three principles: what you see is what you hear, capture the details, and make composition approachable.",
         f'<main class="thesis"><div class="lead"><div class="in"><h1>{inline(title.replace(". ", ".|", 1)).replace("|", "<br>")}</h1></div></div><article class="in doc">{body}</article></main>', "/thesis.html")
    (OUT / "docs.css").write_text(base + header_css + footer_css + "\n" + colours + "\n" + (ROOT / "docs" / "docs.css").read_text())
    (OUT / "docs.js").write_text((ROOT / "docs" / "docs.js").read_text())
    for text, feature in sorted(SOON.items(), key=lambda x: x[1]):
        print(f"{feature} {'is done: change `soon` to `play`' if passes(feature) else 'waits'}: {text.splitlines()[-1][:70]}")
    print(f"{len(pages)} pages, {len(jobs)} examples, {len(CONCEPTS)} concepts, zhiyin {VERSION}")


# The lessons that can be opened today, from the homepage's own list
READY = {n for n, l in enumerate(re.findall(r"^  \{title: .*?(?=^  \{title: |^\];)", home, re.M | re.S), 1) if "example:" in l or "preview:" in l}
if __name__ == "__main__":
    main()
