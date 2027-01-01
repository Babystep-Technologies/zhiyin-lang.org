# Two voices
```concept Voice | Organizing a piece
One of two tunes on the same staff. `.1` is the upper voice and `.2` the lower.
--- example
melody.1: C5/2 D
melody.2: E4/1
```

```play
melody.1: C5/4 C G G | A A G/2
melody.2: E4/2 E5    | F E
```
Stems go up for the upper voice and down for the lower, so a reader can follow each.

## In a piano part
The same works for one hand:
```play
part pno piano

block 1..2 {
  pno.rh.1: C5/4 C G G   | A A G/2 |
  pno.rh.2: E4/2 E5/4 D  | F/2 E   |
  pno.lh:   C3/2 C       | F C     |
}
```

## Silence nobody sees
```concept Hidden rest | Time and order
With `_`, time passes and nothing is printed.
--- example
melody.1: G5/1
melody.2: _/2 C5
--- note
It keeps a score clean when one voice comes in late.
```

```play
melody.1: G5/2 F | E/1
melody.2: _/4 C5 D B4 | C5/1
```

## Each line stands alone
A voice has its own running octave and length, and a sharp written in one doesn’t reach the other. Dynamics go on line 1 and count for both.
