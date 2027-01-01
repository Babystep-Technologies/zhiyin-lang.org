# Parts and blocks
```concept Part | Organizing a piece
One player, with a short name and an instrument.
--- example
part vn violin
vn: C5/1
```

Each player gets a line of notes:
```play
part vn violin
part vc cello

block 1..2 {
  vn: C5/4 C G G | A A G/2 |
  vc: C3/2 E     | F C     |
}
```

## Instruments
| Write | You get |
| --- | --- |
| `piano` | two staves, one for each hand |
| `violin` | one staff, treble clef |
| `flute` | one staff, treble clef |
| `cello` | one staff, bass clef |
| `guitar` | a nylon-string guitar |

The name before it is yours to choose: `vn`, `solo` or `left-violin` all work.

## Blocks
```concept Block | Organizing a piece
A few bars of music for everyone, with the players’ lines under each other.
--- example
part vn violin
part vc cello

block 1 {
  vn: C5/4 C G G |
  vc: C3/2 E     |
}
--- note
In a long piece, everything that happens at one time stays in one place.
```

`1..2` says which bars these are. You may leave the numbers out. If you write them, zhiyin checks them.

```concept Every line starts fresh | Writing less
Carried octaves and lengths stop at the end of a line, so the first note of each line says both.
--- note
You can change one line, or move it, and no other line changes.
```

## Resting
A player who has nothing to do in a block can be left out. zhiyin rests for them and gives a hint. To rest on purpose, write `R`.
```play
part vn violin
part vc cello

block 1 {
  vn: C5/4 C G G |
  vc: R |
}
block 2 {
  vn: A5/4 A G/2 |
  vc: F3/2 C     |
}
```

## Without parts
A piece with no `part` line has one part, called `melody`. That is why the first examples need nothing else.
