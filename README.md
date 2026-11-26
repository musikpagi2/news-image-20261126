# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/musikpagi2/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/musikpagi2/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A newspaper front page — **THE WORLD TODAY** — summing up the world news of Thursday, 26 November 2026, in one image:

- **Gulf on edge** — Houthi drones target Saudi Arabia's Ras Tanura refinery; tankers hit mines in the Strait of Hormuz; Brent crude climbs above $93.
- **US unveils new tariffs on 14 partners** — duties of up to 20%, 45% on some Chinese goods, after an eight-month probe into excess factory capacity.
- **Pakistan's first astronaut heads for Tiangong** — Muhammad Zeeshan Ali flies aboard China's Shenzhou-24, the first foreign astronaut to visit the Chinese station.
- **Russia's own figures put war dead near 500,000** — Moscow's own data on military deaths in the war in Ukraine.
- Plus briefs: Colombia frees 20 hostages, the World Chess Championship in Geneva, and India marks Constitution Day.

The image is drawn programmatically by `draw.py` (Python + Pillow) and saved as `entry.png` (768×1024 JPEG). `main.ts` (Node 22, standard library only) copies it to `/output/entry.png` — no network, deterministic output.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=h8zbcghd&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
