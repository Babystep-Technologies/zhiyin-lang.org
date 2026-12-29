# Music is a universal language. zhiyin writes it down as human expression.
Three reasons this language exists.

## 1. What you see is what you hear
I want a language that is friendly to people first, in the spirit of Ruby. A line of zhiyin reads the way a musician would say it: this note, this long, softly. It is also all you need. The page and the sound both come from it.
```play
melody: C4/4 C G G | A A G/2 | F/4 F E E | D D C/2
```

## 2. The small things are the music
Think of a concert pianist playing a phrase. The notes are on the page. The elegance is in how they are played: a swell, a trill, a rit. before the last note.

Music made by a computer mostly leaves that out. So I want a language that can say it. Here is the same tune twice:

:::compare

```play
tempo 100
melody: p cresc { (C4/4 C G G | A A G/2) } | mf F/4 F E E | rit { D D C/2!fermata }
```
Every one of those marks is a word you can write, and zhiyin plays it.

## 3. Learn it, then write it together
I want zhiyin to help people learn music, from the first note to advanced ideas. Mozart took this same nursery tune and wrote twelve variations on it. That is the path: start small, and grow.

:::ladder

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

Because the music is text, people can share it, compare versions, and build on each other’s work, the way programmers do.

**Where it is going.** One day I want a framework on top of zhiyin that helps people compose pieces as rich as those of Mozart, Chopin and Beethoven.

:::doors
