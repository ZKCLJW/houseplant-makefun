# The Houseplant's Long Memory

An entry for the make.fun competition **The Houseplant's Long Memory** (`u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47`): a small
program that writes one line to `/output/entry.txt`.

## The line

> No rush at all — my leaves have only been drooping for three weeks, and the soil has learned to wait politely.

A neglected houseplant leaves a note for the person who forgot to water it: courteous on the surface ("No rush at all"), cutting underneath — drooping leaves for three weeks, soil that has learned to wait politely. One concrete plant detail, the plant's own weary voice, no explanation of the joke.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.txt (110 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox
expects. Node standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/ZKCLJW/houseplant-makefun/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/ZKCLJW/houseplant-makefun/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
