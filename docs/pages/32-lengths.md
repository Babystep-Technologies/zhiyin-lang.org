# Lengths and rests
The number after `/` says how long a note lasts, as on paper: `/4` is a quarter note.
```play
melody: C4/4 C G/2 | A/8 A A A G/2 | F/4. F/8 E/4 r | D D C/2
```

| Write | It is | Beats in 4/4 |
| --- | --- | --- |
| `C4/1` | whole note | 4 |
| `C4/2` | half note | 2 |
| `C4/4` | quarter note | 1 |
| `C4/8` | eighth note | ½ |
| `C4/16` | sixteenth note | ¼ |

It goes on to `/32` and `/64`.

## Write it once
```concept Carried length | Writing less
A note without a length uses the last one you wrote on that line.
--- write
melody: C4/4 C G/2
--- reads
melody: C4/4 C/4 G/2
```

## Dots
A dot adds half as much again: `/4.` is a beat and a half.
```play
melody: C4/4. D/8 E/2
```

## Rests
`r` is silence, with a length like any note. `R` is a whole bar of silence, whatever the time.
```play
melody: C4/4 r G r | R | C/1
```

## If a bar doesn’t add up
```concept Checked bars | Time and order
zhiyin counts the beats in every bar. If a bar doesn’t add up, you get an error in musical terms instead of a wrong score.
--- example
melody: C4/4 C G G | A A G/2
```

Here the first bar is a beat short:
```wrong
melody: C4/4 C G | A A G/2
```
@lesson 2 Long and short
