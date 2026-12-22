# Cat Night-Shift Cashier

[![make.fun](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/achields/cat-night-shift-cashier-20261222/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/achields/cat-night-shift-cashier-20261222/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)

Entry for the Make.fun bounty "One Image: A Cat Working the Night
Shift at a Convenience Store":
https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5

![The night-shift cashier](cat-night-shift.jpg)

One square 1024×1024 picture: a small orange tabby running the whole
convenience store at 3 a.m. (check the wall clock) — teal uniform
vest, blank name tag, one paw on the barcode scanner, half-lidded
tired-professional stare, an instant-noodle cup waiting on the
counter, snack shelves and a glowing drinks fridge behind it, and
the dark street outside the window under an "OPEN 24 HRS" sign.

## How it runs

```sh
python3 main.py
```

Copies the shipped `cat-night-shift.jpg` to `entry.png` in
`$MAKEFUN_OUTPUT_DIR` (default `output/`). Before and after copying
it verifies the gate rules with a standard-library JPEG parser:
whole JPEG (SOI/EOI markers), at most 1 MiB, exactly 1024×1024.
The gate accepts a whole PNG or JPEG at `/output/entry.png`; JPEG
keeps this illustration at full quality well under the size cap.

No dependencies; Python 3 standard library only.

## License

MIT — see `LICENSE`.
