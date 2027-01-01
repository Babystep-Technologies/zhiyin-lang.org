# rit., accel. and fermata
Music breathes. These words bend the time.

## Slow down
`rit { }` slows down through the notes in the braces, and the music stays at the slower speed. It starts gently and slows most at the end, so give it a few notes to work on. Here a scale falls twice: steady, then slowing.
```play
melody: C5/8 B4 A G F E D C | rit { C5 B4 A G F E D C } | C/1
```

## A little, or a lot
Put the words to print in quotes. With *poco* the music slows half as much, and with *molto* half as much again.
```play
melody: C5/8 B4 A G F E D C | rit "poco rit." { C5 B4 A G F E D C } | C/1
```
```play
melody: C5/8 B4 A G F E D C | rit "molto rit." { C5 B4 A G F E D C } | C/1
```
The same words work with `accel`.

## Speed up
`accel { }` gets faster.
```play
melody: accel { C4/8 D E F G A B C5 } | D/4 E C/2
```

## Back to the first speed
`a-tempo` returns to it.
```play
melody: rit "molto rit." { C5/8 B4 A G F E D C } | a-tempo C5 B4 A G F E D C | C/1
```

## A new speed
A `tempo` inside the music starts a new speed at that note.
```play
melody: C4/4 C G G | tempo 80 A A G/2
```

Or use the words musicians write. *Più mosso* is a fifth faster than before, *Meno mosso* a fifth slower, and *Tempo I* is the first speed again.
```play
tempo 100
melody: C4/4 C G G | tempo "Più mosso" A A G/2 | tempo "Tempo I" F/4 F E E | D D C/2
```
If a fifth isn’t what you want, give the number: `tempo 4=112 "Più mosso"`.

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
