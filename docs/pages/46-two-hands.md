# Two hands
```concept Staff | Organizing a piece
The five lines one hand or one player reads from. A piano part has two: `rh` for the right hand and `lh` for the left.
--- example
part pno piano
pno.rh: C5/1
pno.lh: C3/1
```

```play
part pno piano

block 1..2 {
  pno.rh: C5/4 C G G         | A A G/2             |
  pno.lh: C3/8 G E G C G E G | F A C4 A3 E G C4 G3 |
}

block 3..4 {
  pno.rh: F5/4 F E E          | D D C/2       |
  pno.lh: D3/8 A F A C3 G E G | G2 G3 F G C/2 |
}
```
The two hands stand under each other, bar by bar, so you can read down as well as across. Extra spaces are fine.

## Each hand has its own loudness
A dynamic belongs to the hand you write it in.
```play
part pno piano

block 1..2 {
  pno.rh: f C5/4 C G G         | A A G/2   |
  pno.lh: p C3/8 G E G C G E G | F A C4 A3 G/2 |
}
```
If you say nothing, zhiyin plays the left hand a little softer, so the tune comes through.

## Fingering
`^1` to `^5` after a note prints a finger number, above the right hand and below the left. The sound doesn’t change.
```play
part pno piano

block 1 {
  pno.rh: C5/8^1 D^2 E^3 F^1 G^2 A^3 B^4 C6^5 |
  pno.lh: [C3^5 G^1]/1 |
}
```
Changing fingers on a held note is `^4-5`.
