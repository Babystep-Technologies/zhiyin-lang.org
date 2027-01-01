# Triplets and runs
```concept Tuplet | Time and order
A group of notes in the time of a different number. A triplet is the best known: three in the time of two.
--- example
melody: triplet { C4/8 D E } F/4 G/2
```

```play
melody: C4/4 C triplet { G/8 A G } G/4 | A A G/2
```

## Other groups
`tuplet 5:4` is five notes in the time of four. The numbers can be anything from 2 to 64.
```play
melody: C4/4 C tuplet 5:4 { G/16 A B A G } G/4 | A A G/2
```

## Runs
```concept Run | Time and order
Spreads any number of notes evenly over a length. You don’t count; zhiyin does.
--- write
melody: run 1/2 { C5 D E F G } A/2
--- reads
melody: tuplet 5:4 { C5/8 D E F G } A/2
```

Here seven notes fill a half note:
```play
melody: run 1/2 { C5 D E F G A B } C6/2
```
Chopin’s nocturnes are full of these.

## 8va
High notes are hard to read above the staff. `8va { }` prints them an octave lower with a dashed line. Write the note you hear.
```play
melody: C6/4 8va { D7 E F } | C6/1
```
