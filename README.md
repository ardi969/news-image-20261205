# The World in One Day — Saturday, 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ardi969/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ardi969/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A make.fun bounty entry for [news-image-20261205](https://make.fun/bounty/news-image-20261205):
sum up 5 December's world news in one image.

The entry is a newspaper front page (1024×1024 PNG) drawn with Pillow
from the morning's reporting on 5 December 2026:

- **Lead — Haiti:** Haitian and Salvadoran forces retook a power
  plant, the Coast Guard headquarters and the National Penitentiary
  from gangs around Port-au-Prince.
- **Bitcoin fell below $50,000** on mounting encryption-security
  concerns, with crypto fear at a record low.
- **A grenade blast wounded soldiers** in Lebanon amid Hezbollah
  protests in Beirut.
- **John Bolton was jailed** for mishandling classified material.
- **Kim Jong Un concluded his China state visit**, his first formal
  one, reaffirming ties with Xi Jinping.
- **Rains flooded Gaza's camps** while the UN sought $2.8bn for the
  Horn of Africa.

## What is in this repository

- `entry.png` — the image itself, 1024×1024 PNG.
- `main.py` — the entry program (Python 3.13, standard library only).
  It checks `entry.png` against its SHA-256 and copies it to
  `/output/entry.png`.
- `draw.py` — the Pillow script that painted `entry.png`. It runs on
  this machine only; `main.py` never imports it.

## Try it

```sh
python3 draw.py            # repaint entry.png from scratch
MAKEFUN_OUTPUT_DIR=out python3 main.py   # ship it to out/entry.png
```

## License

MIT — see `LICENSE`.
