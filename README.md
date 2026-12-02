[![competition](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/Rkasyz/makefun-sunscreen-vampire-279/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/Rkasyz/makefun-sunscreen-vampire-279/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)

# Sell Sunscreen to a Vampire

Entry for the make.fun bounty
[`u-azazex-sell-sunscreen-to-a-vampire-77171bae`](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae).

## What it does

`main.py` (Python 3.13, standard library only) writes a single original
one-line sales pitch to `entry.txt` in the output directory given by
`MAKEFUN_OUTPUT_DIR` (default `/output`).

The pitch (160 characters):

> Four centuries of exes couldn't kill you, but brunch at noon still
> can — this sunscreen lets a vampire order the eggs, sit in the sun,
> and live to pay the bill.

The angle is deliberately not the standard coffin, mirror or garlic
joke: the vampire's problem is the most ordinary daytime ritual —
brunch at noon — and the sunscreen is sold as the thing that lets him
sit in the sun and live to pay the bill.

The file is written directly with `open()` and made world-readable
(`0o644`). After writing, `main.py` re-reads the file and verifies the
competition gate: UTF-8 text, 1–199 characters, not only whitespace,
a single line.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see LICENSE.
