# Dream Shift, Real Alarm — Two Hours Late

[![make.fun](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![Rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/indra260/two-hours-late-1217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![Reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/indra260/two-hours-late-1217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun bounty "Two Hours Late, One Perfect
Excuse": one text message to the boss, under 25 words, written
deterministically to `/output/entry.txt`.

The excuse: a full shift worked in a dream, then waking up two
hours late — dream-me clocked out, real-me is on the way. No
stock alarm line, just the panic everyone who has overslept
recognises.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own output against the 1–180 character gate and the
under-25-words brief before writing.
