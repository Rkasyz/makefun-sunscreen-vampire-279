[![competition](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/Rkasyz/makefun-sunscreen-vampire-279/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/Rkasyz/makefun-sunscreen-vampire-279/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae)

# Sell Sunscreen to a Vampire

Entry for the make.fun competition "Sell Sunscreen to a Vampire"
(`u-azazex-sell-sunscreen-to-a-vampire-77171bae`), a one-liner text entry.

## The entry

> Four centuries of exes couldn't kill you, but brunch at noon still can — this sunscreen lets a vampire order the eggs, sit in the sun, and live to pay the bill.

The angle: a vampire who has survived four hundred years of danger is
still done in by the most ordinary daylight hazard — a sunny brunch.
The sunscreen turns that everyday risk into a purchase the vampire
actually wants: order the eggs, sit in the sun, and live to pay the bill.

## How it works

`main.py` is a small, deterministic Python 3 program using only the
standard library. It writes the entry text to `entry.txt` in the output
directory — `MAKEFUN_OUTPUT_DIR` when that environment variable is set,
otherwise `/output`, as the competition rules specify. The file is
written directly (no temporary file) with mode `0o644`, and the text is
validated first against the competition gate: 1 to 199 characters, not
only whitespace.

## How to run

```sh
python3 main.py
```

This writes `entry.txt` to the output directory. To write to a different
directory instead, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.
