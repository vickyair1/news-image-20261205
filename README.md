# The World in One Day — Saturday 5 December 2026 (push v2)

[![make.fun competition](https://make.fun/badge/competition/news-image-20261205)](https://make.fun/c/news-image-20261205)
[![make.fun rank](https://make.fun/badge/rank/news-image-20261205)](https://make.fun/c/news-image-20261205)
[![make.fun reward](https://make.fun/badge/reward/news-image-20261205)](https://make.fun/c/news-image-20261205)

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
