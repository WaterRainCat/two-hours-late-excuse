# Two Hours Late, One Perfect Excuse

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/WaterRainCat/two-hours-late-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/WaterRainCat/two-hours-late-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

> Sorry boss, my alarm rang inside a dream where I was already at work, so I stayed to finish that shift. Heading in now.

## Why it works

Everyone has dreamed about work — and everyone has snoozed through an alarm.
This excuse welds the two together: the alarm *did* ring, it just rang in the
wrong reality, and the employee was too dutiful to abandon the dream shift.
It's ridiculous, but it's also weirdly believable, because dream-logic is the
one place where "I was already at work" is a perfectly good reason to stay
asleep. It ends with the only part a boss actually wants to hear: heading in now.

24 words, 119 characters, one line — inside the 25-word / 180-character gate.

## Run

```bash
python3 main.py
```

Writes the excuse to `/output/entry.txt`. Override the destination with
`OUTPUT_PATH`:

```bash
OUTPUT_PATH=./entry.txt python3 main.py
```

`main.py` validates the entry (single line, 1–180 characters, ≤25 words)
before writing anything.
