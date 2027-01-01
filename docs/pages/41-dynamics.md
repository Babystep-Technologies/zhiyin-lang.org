# Dynamics
Dynamics are how loud the music is. Put the word before the note where it starts.
```play
melody: p C4/4 C G G | f A A G/2
```

| Write | Say | It means |
| --- | --- | --- |
| `pp` | pianissimo | very soft |
| `p` | piano | soft |
| `mp` | mezzo piano | fairly soft |
| `mf` | mezzo forte | fairly loud |
| `f` | forte | loud |
| `ff` | fortissimo | very loud |

`ppp` and `fff` go one step further. Until you write one, the music is `mf`.

## Grow and fade
`cresc { }` gets louder through the notes in the braces, and `dim { }` gets softer. Each aims for the next dynamic you write.

```concept Braces hold a passage | Reading the text
A word with braces works on everything inside them: `cresc { }`, `rit { }`, `triplet { }`.
--- example
melody: p cresc { C4/4 C G G } | f A/1
--- note
Most of zhiyin’s longer marks are written this way.
```

```play
melody: p cresc { C4/4 C G G } | f A A G/2 | dim { F/4 F E E } | p D D C/2
```
:::roll melody: p cresc { C4/4 C G G } | f A A G/2 | dim { F/4 F E E } | p D D C/2

## Suddenly soft
Name the loudness the growing reaches, then start the next bar with another:
```play
melody: p cresc { C4/4 C G G } ff | p A A G/2
```

## One loud note
`!accent` stresses a single note, and `!sfz` stresses it more. They touch the note.
```play
melody: p C4/4 C G!accent G | A A G/2!sfz
```

## A word for the player
Words such as *dolce*, “sweetly”, go in quotes before a note. They print in italics and don’t change the sound.
```play
melody: p "dolce" C4/4 C G G | A A G/2
```

> **How it works.** In the Core IR a dynamic is an event with its own time. The score prints it as a sign. The sound turns it into loudness.
@lesson 12 Loud and soft
