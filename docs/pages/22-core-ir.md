# The Core IR
IR is short for *intermediate representation*: the form the music takes between your text and the two outputs. In zhiyin it is a list of events, each at an exact time.

```concept Core IR | Score and sound
The whole piece with every shorthand filled in. The score and the sound are both made from it, so they always agree.
```


## One note, in full
You write this:
```zy
melody: C4/4 C G G
```
The first `G` becomes this:
:::ir

| Field | What it says |
| --- | --- |
| `time` | It starts halfway through the bar. Times are fractions of a whole note. |
| `pitch` | G, no sharp or flat, octave 4. You wrote only `G`. |
| `written` | A quarter note with no dots. |
| `src` | Where it is in your text. An error can point at it, and Spotlight can mark it. |

## Times are exact
```concept Exact time | Score and sound
Times are kept as fractions of a whole note and never rounded, so nothing drifts in a long piece.
```

## Why have a middle form?
A score and a sound need different things. A MIDI file can’t tell F-sharp from G-flat, because they are one key on a piano. A score can’t say how short a staccato sounds. If one were made from the other, something would be lost.

So neither is. Both are made from the Core IR, which holds everything either one needs.

## Spelling is kept
```concept Kept spelling | Score and sound
F-sharp and G-flat sound the same and are written differently. zhiyin keeps the one you wrote.
```

```play
melody: F#4/2 Gb
```

## Nothing is implied
Shorthand stops here. Octaves and lengths you left out are filled in, a plain `F` in G major is stored as F-sharp, and blocks are gone. A tool that reads the Core IR needs none of zhiyin’s rules.

## See it for your own piece
```sh
$ zy build twinkle.zy --out twinkle
```
The file `twinkle/ir.json` has every event. The same folder gets the score and the sound.
