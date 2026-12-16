# The Funniest 2030 Prediction in One Line

[![make.fun](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/Hasanrdp/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/rank.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/Hasanrdp/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/reward.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)

Entry for the make.fun bounty "The Funniest 2030 Prediction in One Line":
one funny, realistic, wholesome one-line prediction about the world in
2030, capped at 160 characters.

## The line

> By 2030, dentists will text your toothbrush before they text you, and
> your toothbrush will snitch about the flossing.

117 characters. The sponsor's own examples (robot baristas, self-driving
buses, drone deliveries, office life) were deliberately avoided; the joke
instead picks a small domestic betrayal that already feels half-true —
connected bathroom gadgets quietly reporting back to the dentist, with
flossing as the guilty secret everyone recognises.

## How it works

`main.py` (standard library only, deterministic) checks the line against
a pinned byte count (117) and sha256, then writes it to
`/output/entry.txt`. No network, no randomness, no dependencies.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
