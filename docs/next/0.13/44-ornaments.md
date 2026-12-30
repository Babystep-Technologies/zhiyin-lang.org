# Trills and ornaments
Ornaments are small notes that decorate a bigger one. You write a sign, and zhiyin plays the notes.
```play
melody: C5/2!tr C | B4!mordent B!prall | C5/1!turn
```

| Write | Called | It plays |
| --- | --- | --- |
| `!tr` | trill | the note and the one above, quickly in turn |
| `!mordent` | mordent | the note, the one below, the note |
| `!prall` | prall, or upper mordent | the note, the one above, the note |
| `!turn` | turn | above, the note, below, the note |

They use the notes of the key. To name others, put them in brackets: `!tr[Eb]`.

## Grace notes
A short, crushed note before the main one:
```play
melody: C4/4 C acciaccatura { A4 } G G | A A acciaccatura { F4 A4 } G/2
```
A long, leaning one, which takes half of the note after it:
```play
melody: C4/4 C G G | A A appoggiatura { A4 } G/2
```

## The end of a trill
`trill-end { }` adds the notes that lead out of it.
```play
melody: C5/2 D!tr trill-end { C5 D } | C5/1
```

## A long trill
Tie a trilled note to the next, and the score draws a wavy line to the end of the tie. You don’t write the line.
```soon F114
melody: C5/1!tr~ | C/2 G4
```

## Two traditions
In Bach’s time a trill started on the upper note. Later it started on the main one. zhiyin plays the older way unless you write `ornaments modern` at the top.
