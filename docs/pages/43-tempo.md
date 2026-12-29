# rit., accel. and fermata
Music breathes. These words bend the time.

## Slow down
`rit { }` slows down through the notes in the braces, and the music stays at the slower speed.
```play
melody: C4/4 C G G | A A G/2 | F/4 F E E | rit { D D C/2 }
```

## Speed up
`accel { }` gets faster.
```play
melody: accel { C4/8 D E F G A B C5 } | D/4 E C/2
```

## Back to the first speed
`a-tempo` returns to it.
```play
melody: C4/4 C G G | rit { A A G/2 } | a-tempo F/4 F E E | D D C/2
```

## A new speed
A `tempo` inside the music starts a new speed at that note.
```play
melody: C4/4 C G G | tempo 80 A A G/2
```

## Hold a note
`!fermata` holds a note for about twice as long, and every player waits.
```play
melody: C4/4 C G G | A A G/2!fermata | F/4 F E E | D D C/2!fermata
```

## An ending that slows by itself
Write `final-rit on` at the top, and the sound slows a little into the last bar, as many players do. Nothing is printed.
```zy
final-rit on
melody: C4/4 C G G | A A G/2 | F/4 F E E | D D C/2
```
@lesson 13 Shape a phrase
