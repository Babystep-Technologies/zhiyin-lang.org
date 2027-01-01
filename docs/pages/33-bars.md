# Bars and time
A `|` ends a bar. With nothing else said, a bar holds four beats and the music goes at 120 beats a minute.
```play
melody: C4/4 C G G | A A G/2
```

## Change the time
`time` goes on a line of its own, above the notes.
```play
time 3/4
melody: C4/4 E G | C5/2. | B4/4 G E | C/2.
```
```play
time 6/8
melody: C4/4 D/8 E/4 F/8 | G/4. C5
```

## Change the speed
`tempo` counts quarter notes in a minute.
```play
tempo 72
melody: C4/4 C G G | A A G/2
```
To print the marking on the score, say which note is counted, and add a word if you like:
```play
tempo 4=112 "Allegretto"
melody: C4/4 C G G | A A G/2
```

## Start before bar 1
```concept Upbeat | Time and order
A short bar before bar 1, also called a pickup. It has a block of its own, and no number.
```

Many tunes begin this way:
```play
time 3/4

block upbeat {
  melody: G4/4
}
block 1..4 {
  melody: C5/2 E/8 C | E/2 D/4 | C/2 A4/4 | G/2
}
```
The last bar may be short by as much as the upbeat, as it is here.

## Short bars at a repeat
When a [repeated section](repeats.html) starts with an upbeat, the repeat sign can stand inside a bar. The two parts are one bar with one number.
```play
time 3/4

block upbeat {
  melody: G4/4
}
block 1..4 {
  melody: C5/2 E/4 | D/2 :|: G/4 | E/2 D/4 | C/2 :|
}
```
zhiyin checks what you hear: wherever one bar leads into another, together they must fill the time.
```wrong
time 3/4

block upbeat {
  melody: G4/4
}
block 1..2 {
  melody: C5/2. | E/2. :|
}
```

## A title
```zy
title "Twinkle Twinkle Little Star"
melody: C4/4 C G G | A A G/2
```

## What you don’t write
zhiyin draws the beams that join short notes, and the double line at the end.
@lesson 3 Bars and time
