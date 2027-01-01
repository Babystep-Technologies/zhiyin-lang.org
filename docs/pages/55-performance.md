# How a performance is shaped
A printed page leaves a lot out. Good players fill it in from habit.
```concept Performance habits | Score and sound
Small touches zhiyin adds to the sound, so that even a plain line doesn’t sound like a machine. They never change the score.
--- note
Your own marks come first.
```

```play
part pno piano

block 1..2 {
  pno.rh: C5/4 C G G         | A A G/2   |
  pno.lh: C3/8 G E G C G E G | F A C4 A3 G/2 |
}
```

## What it does
| Habit | What you hear |
| --- | --- |
| **A small gap** | A plain note stops a moment before the next, so repeated notes are heard as two. |
| **High is louder** | One step louder for every two semitones above middle C. A tune that rises, grows. |
| **The left hand steps back** | On a piano, the left hand plays softer while the right has the tune. |
| **Long and short** | Long notes get a little longer and short ones a little shorter. Each bar keeps its length. |

Researchers in Stockholm found rules like these by asking musicians to judge computer performances. zhiyin’s version of the last one uses their numbers.

## Your marks come first
Every habit gives way to what you write. Slurred notes have no gap. If you give the two hands their own dynamics, zhiyin leaves your balance alone. A bar with your own `rit` keeps its own time.

## Two you ask for
- `final-rit on` slows into the last bar.
- `style romantic` grows into loud places and plays cadenzas freely.

## None of it
`zy twinkle.zy --written` writes the MIDI file with none of these habits.

## What comes later
You can’t set these habits yourself yet. Settings for a whole piece, and tempo captured from a player’s own tapping, are planned before 1.0.
