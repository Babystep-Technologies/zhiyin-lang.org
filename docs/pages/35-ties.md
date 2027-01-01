# Ties
A tie joins two notes of the same pitch into one long sound. Put `~` right after the first note.
```play
melody: C4/2 G~ | G A/4 G
```

## Why not write a longer note?
Because a note can’t cross a barline on paper. A tie is how a sound carries on into the next bar.

## Chains
A tie can go on for as many notes as you like.
```play
melody: C4/1~ | C~ | C/2 r
```

## If you forget
```concept Automatic tie | Time and order
When the last note of a bar runs over, zhiyin splits it at the barline and ties it for you.
--- write
time 3/4
melody: C4/4 G/2. | E/2
--- reads
time 3/4
melody: C4/4 G/2~ | G/4 E/2
--- note
It also tells you how to write the tie yourself.
```

```play
time 3/4
melody: C4/4 G/2. | E/2
```

## A common mistake
A tie can’t join two different pitches:
```wrong
melody: C4/2~ D
```
To play different notes smoothly, use a [slur](slurs.html).
