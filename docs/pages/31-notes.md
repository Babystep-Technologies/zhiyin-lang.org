# Notes and octaves
A note is a capital letter, then an octave. `C4` is middle C.
```play
melody: C4/4 D E F | G A B C5
```

## Octaves
Octaves run from 0 to 9, and each one starts on C. The note after `B4` is `C5`.
```play
melody: C3/4 C4 C5 C6
```

## Write the octave once
```concept Carried octave | Writing less
A note without an octave uses the last one you wrote on that line.
--- write
melody: C4/4 D E F
--- reads
melody: C4/4 D4 E4 F4
--- note
The number stays the same. In `B4 C`, the `C` is `C4`, far below.
```

To step up over the top of an octave, write the new number:
```play
melody: B4/2 C5
```

## Sharps, flats and naturals
| Write | It is |
| --- | --- |
| `F#4` | F-sharp |
| `Bb4` | B-flat |
| `F=4` | F-natural |
| `F##4` | F-double-sharp |
| `Bbb4` | B-double-flat |

The capital `B` is the note and the small `b` is the flat, so `Bb` is always B-flat.

## Notes and words
```concept Capital or small | Reading the text
A capital A to G starts a note. A small letter starts a word. Nothing can be both.
--- example
let b = [G4 B D5]
melody: Bb4/2 b
--- note
Here `Bb4` is B-flat, and `b` is the chord named on the first line.
```

So a note in a small letter is a mistake:
```wrong
melody: c4/4 D E F
```
@lesson 1 Your first bar
