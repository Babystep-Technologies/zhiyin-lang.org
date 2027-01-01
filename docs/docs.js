// The docs: Play, the steps from text to music, copy, search and the color theme.
const $ = (s, root = document) => root.querySelector(s), all = (s, root = document) => [...root.querySelectorAll(s)];

// ---- Sound. The same samples as the homepage's; each instrument loads on its first Play.
const SEMI = {C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11};
const KEYS = {
  piano: 'A0 C1 Ds1 Fs1 A1 C2 Ds2 Fs2 A2 C3 Ds3 Fs3 A3 C4 Ds4 Fs4 A4 C5 Ds5 Fs5 A5 C6 Ds6 Fs6 A6 C7 Ds7 Fs7 A7 C8',
  violin: 'G3 As3 Cs4 E4 G4 As4 Cs5 E5 G5 As5 Cs6 E6',
  cello: 'C2 Ds2 Fs2 A2 C3 Ds3 Fs3 A3 C4 Ds4 Fs4 A4',
  guitar: 'E2 G2 As2 Cs3 E3 G3 As3 Cs4 E4 G4 As4 Cs5 E5 G5',
};
const FADE = {piano: .22, violin: .07, cello: .07, guitar: .25};
const midi = k => 12 * (+k.slice(-1) + 1) + SEMI[k[0]] + (k[1] === 's' ? 1 : 0);
let ctx, stopNow = null;
const banks = {};
function bank(name) {
  return banks[name] ||= Promise.all(KEYS[name].split(' ').map(async k => {
    const r = await fetch(`/${name}/${k}.mp3`);
    if (!r.ok) throw new Error(k);
    return [midi(k), await ctx.decodeAudioData(await r.arrayBuffer())];
  })).catch(e => { delete banks[name]; throw e; });
}
async function play(button) {
  const again = button.textContent === 'Stop';
  stopNow?.();
  if (again) return;
  let timer, master;
  const label = button.textContent, mine = stopNow = () => {
    clearTimeout(timer);
    master?.gain.setTargetAtTime(0, ctx.currentTime, .03);
    button.textContent = label; stopNow = null;
  };
  const parts = JSON.parse(button.dataset.notes);
  button.textContent = 'Loading…';
  let loaded;
  try {
    ctx ||= new AudioContext();
    ctx.resume();
    loaded = await Promise.all(Object.keys(parts).map(async n => [n, await bank(n)]));
  } catch {
    if (stopNow === mine) { mine(); button.textContent = 'No sound. Try again'; setTimeout(() => { if (button.textContent.startsWith('No sound')) button.textContent = label; }, 2500); }
    return;
  }
  if (stopNow !== mine) return;
  button.textContent = 'Stop';
  master = ctx.createGain(); master.gain.value = .8; master.connect(ctx.destination);
  const t0 = ctx.currentTime + .08;
  let end = 0;
  for (const [name, samples] of loaded) for (const [at, long, key, loud] of parts[name]) {
    const near = samples.reduce((a, b) => Math.abs(b[0] - key) < Math.abs(a[0] - key) ? b : a);
    const s = ctx.createBufferSource(), g = ctx.createGain(), when = t0 + at;
    s.buffer = near[1]; s.playbackRate.value = 2 ** ((key - near[0]) / 12); s.connect(g); g.connect(master);
    g.gain.setValueAtTime((loud / 100) ** 1.7, when); g.gain.setTargetAtTime(0, when + long, FADE[name]);
    s.start(when); s.stop(when + long + 1.6);
    end = Math.max(end, at + long);
  }
  timer = setTimeout(mine, (end + .7) * 1000);
}
for (const b of all('[data-notes]')) b.addEventListener('click', () => play(b));

// ---- From text to music, step by step
for (const w of all('.walk')) {
  const tabs = all('[role=tab]', w);
  const show = t => { stopNow?.(); for (const x of tabs) { const on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; document.getElementById(x.getAttribute('aria-controls')).hidden = !on; } };
  for (const t of tabs) t.addEventListener('click', () => show(t));
  w.addEventListener('keydown', e => {
    const i = tabs.indexOf(e.target), to = {ArrowRight: i + 1, ArrowLeft: i - 1, ArrowDown: i + 1, ArrowUp: i - 1}[e.key];
    if (i < 0 || to === undefined) return;
    e.preventDefault();
    const t = tabs[(to + tabs.length) % tabs.length];
    show(t); t.focus();
  });
}

// ---- Concepts: show one group, or all
const areas = $('.areas');
if (areas) {
  const buttons = all('button', areas), parts = all('.area');
  const show = b => { for (const x of buttons) x.setAttribute('aria-pressed', x === b); for (const p of parts) p.hidden = b !== buttons[0] && $('h2', p).textContent !== b.textContent; };
  for (const b of buttons) b.addEventListener('click', () => show(b));
  // a link to a group on this page must find it
  document.addEventListener('click', e => { if (e.target.closest('a[href^="#"]')) show(buttons[0]); });
  areas.hidden = false;
}

// ---- Copy
for (const b of all('.copy')) b.addEventListener('click', async () => {
  const code = $('code', b.parentElement);
  try { await navigator.clipboard.writeText(code.textContent); b.textContent = 'Copied'; }
  catch { getSelection().selectAllChildren(code); b.textContent = 'Selected'; }
  setTimeout(() => { b.textContent = 'Copy'; }, 1600);
});

// ---- Search: every word must be in the section; a word in a heading counts for more
const find = $('#find'), found = $('#found'), menu = $('#menu');
if (find) {
  let index;
  const look = async () => {
    const q = find.value.trim().toLowerCase(), words = q.split(/\s+/);
    found.hidden = !q; menu.hidden = !!q;
    if (!q) return;
    try { index ||= await (await fetch('/docs/search.json')).json(); } catch { found.innerHTML = '<p>Search didn’t load. Try again.</p>'; return; }
    if (find.value.trim().toLowerCase() !== q) return;
    const hits = [];
    for (const [url, page, head, text] of index) {
      const p = page.toLowerCase(), h = head.toLowerCase(), t = text.toLowerCase();
      let score = head ? 0 : 1;
      for (const w of words) {
        const s = (p.startsWith(w) ? 6 : p.includes(w) ? 4 : 0) * (head ? .5 : 1) + (h.startsWith(w) ? 5 : h.includes(w) ? 4 : 0) + (t.includes(w) ? 1 : 0);
        if (!s) { score = -1; break; }
        score += s;
      }
      if (score > 0) hits.push([score, url, page, head]);
    }
    hits.sort((a, b) => b[0] - a[0]);
    found.replaceChildren(...hits.slice(0, 12).map(([, url, page, head]) => {
      const a = document.createElement('a'); a.href = url; a.textContent = head || page;
      if (head) { const s = document.createElement('small'); s.textContent = page; a.append(s); }
      return a;
    }));
    if (!hits.length) { const p = document.createElement('p'); p.textContent = 'Nothing found. Try one word, such as “slur”.'; found.append(p); }
  };
  find.addEventListener('input', look);
  found.addEventListener('click', e => { if (e.target.closest('a')) { find.value = ''; look(); } });
  const wide = matchMedia('(min-width:900px)'), fit = () => { menu.open = wide.matches; };
  wide.addEventListener('change', fit); fit();
  // Scroll only the sidebar, never the page.
  const here = $('[aria-current=page]', menu), side = here?.closest('aside');
  if (here) side.scrollTop = Math.max(0, here.getBoundingClientRect().bottom - Math.min(innerHeight, side.getBoundingClientRect().bottom) + 24);
}

// ---- Day, night or the system's setting, as on the homepage
const root = document.documentElement, choices = all('[data-theme-choice]');
const showTheme = () => choices.forEach(b => b.setAttribute('aria-pressed', b.dataset.themeChoice === (root.dataset.theme || 'system')));
for (const b of choices) b.addEventListener('click', () => {
  const c = b.dataset.themeChoice;
  if (c === 'system') delete root.dataset.theme; else root.dataset.theme = c;
  try { if (c === 'system') localStorage.removeItem('zhiyin-theme'); else localStorage.setItem('zhiyin-theme', c); } catch {}
  showTheme();
});
showTheme();
