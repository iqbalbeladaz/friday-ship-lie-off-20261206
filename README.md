[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=friday-ship-lie-off)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/iqbalbeladaz/friday-ship-lie-off-20261206/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=friday-ship-lie-off)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/iqbalbeladaz/friday-ship-lie-off-20261206/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=friday-ship-lie-off)

# The Friday Ship Lie-Off

Entry for the make.fun bounty `u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be`
("The Friday Ship Lie-Off", $2): one line, at most 140 characters — the
most convincing lie a developer tells themselves right before shipping
on a Friday — 129 of 140 characters.

> Friday deploy? Relax — I only changed one line, the tests passed on the second run, and if it breaks, Monday-me can deal with it.

## Why it should win

Three self-deceptions stacked in a single breath, each one a lie every
developer has actually told themselves: "only one line", "the tests
passed on the second run" (the first run failed and nobody mentions
it), and the time-travel dodge of handing the fallout to Monday-me — a
completely different person who definitely signed up for this. It is
told in the exact words of a tired shipper talking themselves into
pressing deploy, and the punch lands in the last words. Fresh angle,
no off-by-one and no works-on-my-machine.

## Running it

`main.py` (Python 3.12, standard library only, no network) validates the
line against the 140-character gate, writes it byte for byte to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and verifies
the round trip at byte level before exiting. Two runs write identical
bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
