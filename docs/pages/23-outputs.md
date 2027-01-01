# The two outputs
One text, two results. Here is one phrase, with its marks:
```play
tempo 100
melody: p cresc { (C4/4 C G G | A A G/2) } | mf F/4 F E E | rit { D D C/2!fermata }
```

## Output 1: the score
The Core IR says *what* the notes are. The score step decides how to print them:

- which sharps, flats and naturals a reader needs to see
- which short notes are joined by a beam
- where dynamics, slurs and pedal marks go

You write none of that. The result is **MusicXML**, the format most music programs share. The playground draws it with [Verovio](https://www.verovio.org).

## Output 2: the sound
A score is not a performance. If every note were as loud and as even as the last, it would sound like a machine. So the sound step reads your marks and plays them:

| You write | You hear |
| --- | --- |
| `p` and `mf` | how loud each note is |
| `cresc { }` | each note a little louder than the one before |
| `( )` | the notes joined in one breath |
| `rit { }` | the last bar slowing down |
| `!fermata` | the last note held |

It also does a few things players do without being told, such as a tiny gap between notes. [How a performance is shaped](performance.html) explains them.

The result is a **MIDI** file. `zy play` and the playground turn it into audio with recorded instruments.

## They agree
Both come from the same events, so a note in the score is always a note in the sound, at the same time and pitch. zhiyin’s own tests check this on every example they have.

## Printed once, played twice
Here the two differ on purpose. A [repeated section](repeats.html) is printed once, between its signs, and the sound plays it as often as they say.
```play
melody: C4/4 C G G | A A G/2 |: F/4 F E E | D D C/2 :|
```
One step in zhiyin works out the order of the bars, and everything that makes sound uses it. The result is the same as if you had written every bar out.

## The written sound
Sometimes you want no interpretation, for example to edit the notes in another program:
```sh
$ zy twinkle.zy --written
```
This writes the MIDI file exactly as the text says.
