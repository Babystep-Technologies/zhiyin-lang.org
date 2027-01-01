# Repeats and endings
```concept Repeated section | Time and order
Music often says a thing twice. You write it once, between repeat signs, as on paper.
--- write
melody: |: C4/4 C G G :|
--- hear
melody: C4/4 C G G | C C G G
```

```play
melody: C4/4 C G G | A A G/2 |: F/4 F E E | D D C/2 :|
```
`|:` starts the repeated section and `:|` ends it. They stand where a barline would. The score prints the signs, and the sound plays the section twice.

## From the beginning
A `:|` with no `|:` before it goes back to the first bar.
```play
melody: C4/4 C G G | A A G/2 :| F/4 F E E | D D C/2
```

## One section after another
`:|:` ends one section and starts the next.
```play
melody: |: C4/4 C G G | A A G/2 :|: F/4 F E E | D D C/2 :|
```

## A different ending
```concept Endings | Time and order
A repeated section can end differently each time. Put the bars of each ending in braces, with its number.
--- write
melody: |: C4/1 | ending 1 { G/1 :| } ending 2 { C/1 }
--- hear
melody: C4/1 | G/1 | C | C/1
```

```play
melody: |: C4/4 C G G | A A G/2 | ending 1 { F/4 F E E :| } ending 2 { D/4 D C/2 }
```
You hear bars 1, 2 and 3, then 1, 2 and 4. Every ending but the last closes with `:|`. With three endings, the section is played three times.

A tie before the endings goes into each of them, so each one starts with the same pitch:
```play
melody: |: C5/1~ | ending 1 { C/1 :| } ending 2 { C/2 G4 }
```

## With several players
The signs are for everyone. Write them on one line, and a plain `|` on the others.
```play
part pno piano

block 1..2 {
  pno.rh: |: C5/4 C G G      | A A G/2             :|
  pno.lh: C3/8 G E G C G E G | F A C4 A3 E G C4 G3 |
}
```

## How loud the second time
A repeated bar is as loud and as fast as it was the first time, because that is what the page says at that place.
```play
melody: |: p C4/4 C G G | f A A G/2 :|
```

## What can’t cross a sign
A slur, a `cresc { }` or a `rit { }` stays on one side of a repeat sign, and inside its ending:
```wrong
melody: |: C5/1 | rit { D/1 :| E }
```
If you forget to close a section, zhiyin tells you:
```wrong
melody: |: C5/1 | D
```

To go back to the start of the piece and stop in the middle, see [D.C., D.S. and coda](jumps.html). A section that begins with a short bar is under [Bars and time](bars.html).
