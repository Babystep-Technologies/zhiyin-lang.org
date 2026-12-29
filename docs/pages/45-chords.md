# Chords
Notes in square brackets sound together. The length comes after the bracket.
```play
melody: [C4 E G]/2 [C4 F A] | [B3 D4 G]/2 [C4 E G]
```

## The same chord again
`q` repeats the last chord.
```play
melody: [C4 E G]/4 q q q | [C4 F A]/4 q q/2
```

## Chords by name
You can write a chord the way a lead sheet does: a root, then what kind.
```play
melody: [D4 m7]/2 [G3 7] | [C4 maj7]/1
```

| Write | You get |
| --- | --- |
| `[C4 maj]` | C E G |
| `[C4 m]` | C E♭ G |
| `[G3 7]` | G B D F |
| `[C4 maj7]` | C E G B |
| `[D4 m7]` | D F A C |
| `[C4 sus4]` | C F G |
| `[C4 maj7 bass E]` | the same chord with E at the bottom |

There are 19 kinds, and you can change single notes: `[G3 7 b9]`.

## Print the names
```play
chord-symbols on
melody: [C4 maj7]/2 [A3 m7] | [D4 m7]/2 [G3 7]
```

## Your own names
`let` names a chord so you can use it again.
```play
let home = [C4 E G]
let away = [B3 F4 G]
melody: home/2 away | home/1
```
