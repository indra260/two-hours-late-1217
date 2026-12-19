# Proud Wrist, Panicked Human — Two Hours Late

[![make.fun](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![Rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/indra260/two-hours-late-1217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![Reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/indra260/two-hours-late-1217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun bounty "Two Hours Late, One Perfect
Excuse": one text message to the boss after waking up two hours
late, under 25 words, written deterministically to
`/output/entry.txt`.

The excuse is a sleep tracker that congratulates its owner on
11 hours of sleep at the exact moment of panic — a proud wrist
attached to a panicked human who is already on the way. It
avoids the stock alarm-that-never-rang line and the dream-shift
story, and reads like a message typed while running.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own message against the under-25-words brief and the
1–180 character file gate before writing it.
