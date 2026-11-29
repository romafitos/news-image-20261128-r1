# news-image-20261128-r1

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/romafitos/news-image-20261128-r1/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/romafitos/news-image-20261128-r1/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Saturday 28 November 2026 on a single white broadsheet page: 41 stories
from 10 regions across 28 fields, each one dated that Saturday in UTC.

## What is on the page

- A count line and region chips whose numbers add up to the 41 stories.
- Three lead panels with a big number each: the blast beside a school in
  Kunar (10 killed), Moscow's claim of 1,246 drones downed, and $13.1bn of
  US Black Friday online sales.
- A band of five more numbers, ten drawn story cards with one bold
  headline each, and 28 further one-line stories grouped by region.
- A world map with numbered pins, a UTC timeline, CONFIRMED / REPORTED /
  CLAIM tags, and a small date check naming stories left out as older news.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The script checks that the bundled `entry.png` is a PNG no larger than
1024×1024 and 1 MiB, then copies it to the output folder. Standard library
only: no network, no randomness, the same bytes on every run.

## How the page was made

The picture was drawn with Pillow from a checked story list. Every story
needed two sources and a Saturday 28 November date in UTC; stories that
broke on Friday or earlier were moved to the date check instead. The page
was then reviewed at 300 px wide so the date, the lead numbers and every
headline stay readable when the image is shown small.
