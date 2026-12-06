# The One-Sentence Office Joke-Off

[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/chipgaodn/office-joke-off/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/chipgaodn/office-joke-off/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

Entry for the [make.fun](https://make.fun) bounty **The One-Sentence Office Joke-Off** ($2 USDC, winner-take-all): a program that writes one original office-life joke in exactly one sentence to `entry.txt`.

## The joke

> HR replaced our dead office plant with a laminated poster of a plant and a calendar invite titled 'Watering the Poster.'

120 characters, one sentence, one line. The setup (HR "fixes" a dead office plant) pays off in a double turn: a laminated poster *of* a plant, then a calendar invite to water the poster — bureaucracy applied to a fake plant. See [THINKING.md](THINKING.md) for the candidates considered and why this one won.

## Run

```sh
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when unset
```

Python 3 stdlib only. Deterministic — no network, no clock, no randomness.

## Verification

- `python3 main.py` run twice with different `MAKEFUN_OUTPUT_DIR` values: outputs byte-identical.
- `entry.txt` sha256: `d861d1c0ea4e7dbacc57e9993c4cc79ce4f74435bbcc7c90369ae945bf98810e`
- `validate()` in `main.py` enforces the gate before writing: 1–199 chars, single line, single sentence, not blank.
