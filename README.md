# Kronologi — 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/gshop0164-commits/sweep5decmorn-news-c/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/gshop0164-commits/sweep5decmorn-news-c/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026, drawn as
a timeline: seven stories from overnight to evening, each with its time of
day, place, headline and one-line summary.

- Overnight, Kyiv: Russian drone and missile strikes hit central Kyiv; at
  least 2 killed, 12 hurt, and the German embassy building is damaged.
- Morning, Sarov: a fire and explosion at Russia's main nuclear weapons
  research centre kills five; officials say there is no radiation risk.
- Midday, Strait of Hormuz: a US F-16 goes down; the pilot ejects and is
  rescued by an unmanned drone boat. The cause is still unclear.
- Afternoon, Abu Dhabi: US-Russia-Ukraine talks wrap up without a major
  breakthrough; US envoys head on to Moscow and Dublin.
- Afternoon, southern Syria: Israeli forces kill six armed suspects in the
  buffer zone after a drone is shot down.
- Evening, Mumbai: India's central bank raises its repo rate by 50 basis
  points to 6% to tame inflation and lifts its growth forecast to 7.5%.
- Evening, Geneva: defending champion Gukesh draws Game 8 against Sindarov
  in the World Chess Championship; the challenger still leads.

## How it is made

`draw.py` (Python 3 + Pillow, standard drawing only) renders `entry.png`
(1024×1024, under 1 MiB). `main.ts` copies `entry.png` to `/output/entry.png`;
it runs with no network. See `research.md` for the sources behind each story.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
