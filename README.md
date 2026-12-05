# The World in One Day — Saturday, 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ardi969/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ardi969/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A make.fun bounty entry: [news-image-20261205](https://make.fun/bounty/news-image-20261205)
— "Sum up 5 December's world news in one image".

A front-page newspaper image (1024×1024) drawn with Pillow, covering the
day's news as reported by the morning of 5 December 2026:

- **Lead — Haiti:** Haitian and Salvadoran forces retook a power plant,
  the Coast Guard headquarters and the National Penitentiary from gangs
  around Port-au-Prince.
- **Bitcoin falls below $50,000** on mounting encryption-security
  concerns, as crypto fear hit a record low.
- **Grenade blast wounds soldiers** in Lebanon amid Hezbollah protests
  in Beirut.
- **John Bolton jailed** for mishandling classified material.
- **Kim concludes China state visit** — his first formal state visit,
  reaffirming ties with Xi Jinping.
- **Rains flood Gaza camps** as the UN seeks $2.8bn for the Horn of
  Africa.

## Files

- `entry.png` — the submitted image (1024×1024 PNG).
- `main.py` — the entry program (Python 3.13, standard library only):
  copies `entry.png` to `/output/entry.png` after a SHA-256 check.
- `draw.py` — the Pillow script that drew `entry.png` (run locally;
  not imported by `main.py`).

## Run

```sh
python3 draw.py            # regenerate entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
