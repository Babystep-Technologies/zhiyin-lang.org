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
A length stays until you change it. In `C4/4 C G/2`, the second C is a quarter note too.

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
zhiyin counts the beats and tells you in musical terms:
```wrong
melody: C4/4 C G | A A G/2
```
@lesson 2 Long and short
