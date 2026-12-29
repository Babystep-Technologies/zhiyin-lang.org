# Your first file
A tune in quotes is good for trying things. To keep one, put it in a file.

## Write it
Make a file called `twinkle.zy` in any text editor:
```play
title "Twinkle Twinkle Little Star"
tempo 100
melody: C4/4 C G G | A A G/2 | F/4 F E E | D D C/2
```
In a file, the line of notes starts with a name and a colon. `melody` is the name zhiyin gives a piece with one part.

## Play it
```sh
$ zy play twinkle.zy
```

## Make a score and a sound file
```sh
$ zy twinkle.zy
wrote twinkle.musicxml
wrote twinkle.mid
```
- `twinkle.musicxml` is the score. Open it in MuseScore, Sibelius, Finale or Dorico.
- `twinkle.mid` is the performance. Open it in GarageBand, Logic or any program that reads MIDI.

## Check it
`zy check` reads the piece and writes nothing. It is the quickest way to find a mistake.
```sh
$ zy check twinkle.zy
twinkle.zy: no errors
```

## Leave yourself a note
Anything after `//` is a comment. zhiyin skips it.
```zy
// the first phrase goes up, the second comes back down
melody: C4/4 C G G | A A G/2
```
