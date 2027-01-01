# Keys and accidentals
```concept Key-aware notes | Writing less
Say the key once, and plain letters follow it, as on a printed score. In G major, `F` means F-sharp.
--- write
key G major
melody: G4/4 F G/2
--- reads
key G major
melody: G4/4 F# G/2
```
```play
key G major
melody: G4/4 G D5 D | E E D/2 | C/4 C B4 B | A F G/2
```

## Going against the key
`=` makes a note natural, `#` sharp and `b` flat.
```concept Accidentals last one bar | Writing less
A sharp, flat or natural holds until the barline, for that letter in that octave.
--- write
key G major
melody: F=4/4 F G/2 | F/1
--- reads
key G major
melody: F=4/4 F= G/2 | F#/1
```

```play
key G major
melody: F=4/4 G F G | F G/2.
```
Both F’s in the first bar are natural. The one in the second bar is sharp again.

## Reminders are automatic
After a changed note, a printed score often reminds the player that it is back to normal. zhiyin adds those signs for you.

## Major and minor
```play
key A minor
melody: A4/4 B C5 D | E D C B4 | A/1
```

## A key for part of a piece
```concept Key scope | Organizing a piece
A key with braces holds only for the blocks inside.
--- write
key D major {
  block 1 {
    melody: F4/1 |
  }
}
block 2 {
  melody: F4/1 |
}
--- hear
block 1 {
  melody: F#4/1 |
}
block 2 {
  melody: F4/1 |
}
--- note
[Blocks](parts.html) are on the next pages.
```

```play
part vn violin

block 1 {
  vn: C5/4 B4 A G |
}
key D major {
  block 2 {
    vn: F4/4 G A D5 |
  }
}
```
@lesson 4 Sharps and flats
