# The big picture
zhiyin is a compiler for music. It reads your text in small steps and ends with two things: a **score** to read and a **sound** to hear.

Follow one bar of “Twinkle Twinkle” through it. **Click each step.** For the ideas behind the language, see [Concepts](concepts.html).

:::walk

## 1. The lexer: text to tokens
A computer sees your text as a row of characters. The lexer cuts that row into **tokens**, the smallest pieces that mean something: a name, a note, a barline. Some languages call this step the *tokenizer*. In zhiyin the lexer does that job.

One rule keeps it simple: **a capital A to G starts a note, and a small letter starts a word.** That is why `Bb4` is B-flat and `bass` is a name, with no confusion.

## 2. The parser: tokens to a tree
A list of tokens has no shape. The parser works out what belongs together: notes in a bar, bars in a line, lines in a block. The result is a **tree**.

It always knows what to do from the next token alone. `key` opens a key, `block` opens a block, a name opens a line of music.

## 3. The resolver: filling in the rest
You leave things out, as musicians do. In `C4/4 C G G` only the first note says its octave and length. The resolver fills in the others, applies the key, and counts every bar.

This is where a wrong bar is caught:
```wrong
melody: C4/4 C G | A A G/2
```

## 4. The Core IR: the music itself
What comes out is the **Core IR**, the piece with nothing left out. Every note has an exact time, pitch and length. No typing, no drawing. [More about the Core IR](core-ir.html).

## 5. Two outputs
- **The score** decides how it looks: clefs, beams, stems, which sharps to print.
- **The sound** decides how it is played: how loud, how long, how fast.

Both are made from the Core IR and never from each other, so they always agree on the notes. [More about the outputs](outputs.html).

## Who does what
| Step | takes | gives | catches |
| --- | --- | --- | --- |
| Lexer | text | tokens | `H4`, which is not a note |
| Parser | tokens | a tree | a missing `}` |
| Resolver | a tree | the Core IR | a bar that is too short |
| Score | the Core IR | MusicXML | |
| Sound | the Core IR | MIDI, then audio | |

## Where it is in the code
zhiyin is written in Rust, and [the source is open](https://github.com/Babystep-Technologies/zhiyin).

| Step | Place |
| --- | --- |
| Lexer and parser | `crates/zhiyin/src/syntax.rs` |
| Resolver | `crates/zhiyin/src/resolve.rs` |
| Core IR | `crates/zy-ir` |
| Score | `crates/zy-musicxml` |
| Sound | `crates/zy-midi`, then `crates/zy-synth` |
