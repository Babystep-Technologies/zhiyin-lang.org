# zhiyin bridges two forms of expression: music and computing.
A score tells a person what to play. A program tells a computer what to do. zhiyin is both. It is designed around three principles.

## 1. What you see is what you hear
The semantics of zhiyin follow the way musicians compose. Pitches, dynamics, ornaments and parts are all part of the language itself. One source gives both the score and the sound, so what is on the page is what you hear. The language is rooted in music theory, and will stay rooted there as it grows.
```play
melody: C4/4 C G G | A A G/2 | F/4 F E E | D D C/2
```

## 2. Capture the elegance of musical expression
Two concert pianists can play the same notes and give you two different pieces of music. The difference is in the nuances: how soft a *piano* is, how a phrase swells, how long a *rit.* holds back the ending. zhiyin is designed to capture those nuances, and not just to produce sounds.

Here is the same tune twice:

:::compare

```play
tempo 100
melody: p cresc { (C4/4 C G G | A A G/2) } | mf F/4 F E E | rit { D D C/2!fermata }
```

## 3. Make composition approachable
zhiyin is designed for musicians of every level. A complete beginner can write one line and hear it right away. A master composer should be able to craft a symphony in the same language. The path between them is learned a little at a time.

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

知音 is the friend who truly hears your music. zhiyin is a language made to listen that closely.

:::doors
