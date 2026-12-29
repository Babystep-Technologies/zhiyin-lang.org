# Pedal
The right pedal of a piano lets every note ring on. `ped` presses it, and `*` lifts it, like the signs in a printed score.
```play
part pno piano

block 1..2 {
  pno.rh: E5/2 G | E/1 |
  pno.lh: ped C3/8 G C4 E ped G2 D3 G B | ped C3/1 * |
}
```

## Changing the pedal
A new `ped` while the pedal is down lifts it and presses it again at once. Players do this at each new chord, so the old one doesn’t blur into it.

## It is for both hands
Write it in either hand. It holds the notes of both.

## Only for the piano
```wrong
part vn violin
vn: ped C4/1 *
```
