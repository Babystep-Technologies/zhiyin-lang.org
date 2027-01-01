# Grammar
The whole language on one page. The full rules are in [the specification](https://github.com/Babystep-Technologies/zhiyin/blob/main/spec/grammar-and-core-ir.md).

## The shape of a file
```zy
title "Twinkle"
time 4/4
tempo 100
part pno piano

key C major {
  block 1..2 {
    pno.rh: C5/4 C G G | A A G/2 |
    pno.lh: C3/2 E     | F C     |
  }
}
```
First the lines that set things up, then the music, in blocks or in plain lines. `block upbeat { }` holds the notes [before bar 1](bars.html).

## A note, in order
| Piece | Example | Must you write it? |
| --- | --- | --- |
| letter | `F` | always |
| sharp or flat | `#` | only when it isn’t in the key |
| octave | `4` | on the first note of a line, then when it changes |
| length | `/8.` | on the first note of a line, then when it changes |
| marks | `!accent` | no |
| finger | `^3` | no |
| tie | `~` | no |

All of it together, with no spaces: `F#4/8.!accent^3~`

## At the top of a file
| Line | Example | If you leave it out |
| --- | --- | --- |
| `title` | `title "Minuet"` | no title |
| `time` | `time 3/4` | 4/4 |
| `tempo` | `tempo 90`, `tempo 4=112 "Allegretto"` | 120 |
| `key` | `key G major` | no sharps or flats |
| `part` | `part vn violin` | one part, `melody` |
| `let` | `let home = [C4 E G]` | |
| `chord-symbols` | `chord-symbols on` | off |
| `ornaments` | `ornaments modern` | `baroque` |
| `final-rit` | `final-rit on` | off |
| `style` | `style romantic` | none |

## Inside a bar
| Write | It is | More |
| --- | --- | --- |
| `r` `R` `_` | rest, whole-bar rest, hidden rest | [Rests](lengths.html), [voices](voices.html) |
| `[C4 E G]/2` | chord | [Chords](chords.html) |
| `q` | the last chord again | [Chords](chords.html) |
| `p` `mf` `f` | dynamic | [Dynamics](dynamics.html) |
| `cresc { }` `dim { }` | grow, fade | [Dynamics](dynamics.html) |
| `( )` | slur | [Slurs](slurs.html) |
| `'` `-` `-'` | staccato, tenuto, portato | [Slurs and touch](slurs.html) |
| `rit { }` `accel { }` `a-tempo` | slower, faster, back | [Tempo](tempo.html) |
| `!fermata` | hold | [Tempo](tempo.html) |
| `!tr` `!mordent` `!prall` `!turn` | ornaments | [Ornaments](ornaments.html) |
| `acciaccatura { }` `appoggiatura { }` | grace notes | [Ornaments](ornaments.html) |
| `triplet { }` `tuplet 5:4 { }` `run 1/2 { }` | groups | [Triplets](triplets.html) |
| `ped` `*` | pedal down, up | [Pedal](pedal.html) |
| `small { }` `8va { }` `8vb { }` | how it is printed | [Free time](free-time.html), [triplets](triplets.html) |
| `clef bass` | a new clef | |
| `!marcato` `!staccatissimo` | stronger, shorter | [Slurs and touch](slurs.html) |
| `"dolce"` | a word for the player | [Dynamics](dynamics.html) |
| `|` | barline | [Bars](bars.html) |
| `|:` `:|` `:|:` | repeat signs | [Repeats](repeats.html) |
| `ending 1 { }` | a first, second or later ending | [Repeats](repeats.html) |
| `segno` `coda` `fine` `to-coda` | places to jump to, stop at or leave from | [Jumps](jumps.html) |
| `dc` `ds` `dc-al-fine` `ds-al-coda` | jumps | [Jumps](jumps.html) |

## Two rules worth knowing
1. **Capital A to G starts a note. A small letter starts a word.** Nothing can be both.
2. **What you leave out is what you wrote last.** This holds for octaves and lengths, and starts again on every line.
