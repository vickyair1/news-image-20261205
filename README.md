# The World in One Day — Saturday 5 December 2026 (push v2)

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/vickyair1/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/vickyair1/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun bounty **Sum up 5 December's world news in one image**:
https://make.fun/c/news-image-20261205

A 1024×1024 front page: three Saturday heroes (Gambia votes, Riyadh missile
downed, Fort Hood firing squad set), ten drawn cards, a UTC timeline, a pin
map, and 22 sourced briefs — 35 stories in all, every claim tied to a named
outlet, with an explicit date-check strip for anything that is not 5 December.

## Run

```sh
python3 draw.py   # renders entry.png (deterministic: identical bytes each run)
python3 main.py   # copies entry.png to /output/entry.png
```

Files: `data.py` (stories, numbers, timeline, Saturday-outcome update points),
`draw.py` (PIL renderer), `main.py` (entry point), `entry.png` (the page).
Scenes are original vector illustrations, not photographs.
