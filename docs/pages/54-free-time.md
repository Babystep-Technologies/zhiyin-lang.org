# Free time
Some music leaves the beat behind, such as a cadenza, where one player takes all the time they want.

## Free bars
```concept Free bar | Time and order
A bar as long as the notes in it. Write `free` after the block’s number, and zhiyin stops counting beats there.
--- example
block 1 free {
  melody: A4/8 B C5 D E F G |
}
```

```play
block 1 {
  melody: C4/4 C G G |
}
block 2 free {
  melody: A4/8 B C5 D E F G A G F E D C B4 A/4 |
}
block 3 {
  melody: G4/1!fermata |
}
```

## Small notes
Cadenzas are often printed small. `small { }` does that, and the notes keep their full length.
```play
melody: C5/2 small { D/8 E F G } | C5/1
```

## A freer performance
```concept Style | Score and sound
A style changes how a piece is played. The score stays the same.
--- example
style romantic
melody: p C4/4 C G G | f C5/1
```

With `style romantic` at the top, zhiyin plays a cadenza as one gesture: it hurries, then slows, and it grows into the loud places.
```zy
style romantic
melody: p C4/4 C G G | A A G/2 | f C5/1
```

> The complete Chopin Nocturne in the [playground](https://playground.zhiyin-lang.org/) uses all of this.
