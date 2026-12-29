# Keys and accidentals
In G major every F is sharp. Say the key once, and a plain `F` means F-sharp, just as on a printed score.
```play
key G major
melody: G4/4 G D5 D | E E D/2 | C/4 C B4 B | A F G/2
```

## Going against the key
`=` makes a note natural, `#` sharp and `b` flat. It lasts until the barline, for that letter in that octave.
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
Put braces after the key, and it holds only for the blocks inside. [Blocks](parts.html) are on the next pages.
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
