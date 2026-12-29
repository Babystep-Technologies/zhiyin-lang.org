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

## A title
```zy
title "Twinkle Twinkle Little Star"
melody: C4/4 C G G | A A G/2
```

## What you don’t write
zhiyin draws the beams that join short notes, and the double line at the end.
@lesson 3 Bars and time
