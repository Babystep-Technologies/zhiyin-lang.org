# Install and first sound
Two commands, and you hear music.

## 1. Install zhiyin
:::install

It puts one program, `zy`, on your computer. If your terminal can’t find `zy` afterwards, open a new window.

## 2. Play a tune
```sh
$ zy play 'C4/4 C G G | A A G/2 | F/4 F E E | D D C/2'
```
```play
melody: C4/4 C G G | A A G/2 | F/4 F E E | D D C/2
```
That is “Twinkle Twinkle Little Star”. The first time, zhiyin downloads its instrument sounds (32 MB) and keeps them.

> **Use single quotes.** Your terminal gives `|` and `!` meanings of its own. Single quotes keep them as music.

## 3. Change it
Press the up arrow, change a note, and play it again. Or add a word: `rit` slows the last two bars down.
```sh
$ zy play 'C4/4 C G G | A A G/2 | rit { F/4 F E E | D D C/2 }'
```
```play
melody: C4/4 C G G | A A G/2 | rit { F/4 F E E | D D C/2 }
```

## If something goes wrong
- **`command not found: zy`**: open a new terminal window, or follow the line the installer printed about your `PATH`.
- **No sound on Linux**: zhiyin plays through `paplay` or `aplay`. Install one of them, or write a sound file with `--out tune.wav`.
- **You’d rather not install**: the [playground](https://playground.zhiyin-lang.org/) does everything in the browser.

> **This is an alpha.** The language can still change between 0.x versions. To update, run the install command again.
