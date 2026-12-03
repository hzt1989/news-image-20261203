# 3 December 2026 — World News in One Image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/hzt1989/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/hzt1989/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper-style infographic summing up Thursday 3 December 2026 in six stories. `main.ts` (Node 22, standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## The six stories

1. **Russian strikes kill 24 across Ukraine** — Drones and missiles hit Kyiv and Kharkiv, damaging the German embassy and the National Opera; six died at a Kharkiv bus station. (AFP, BBC, Reuters)
2. **World passes 2°C warming for first time** — November 2026 was the first month ever more than 2°C above pre-industrial levels (2.05°C), a record. (Copernicus Climate Change Service data analysed by AFP)
3. **Kim makes first state visit to China** — Kim Jong Un met Xi Jinping in Beijing; the two leaders pledged closer cooperation between China and North Korea. (Reuters, AP)
4. **Allies split on shooting down Russian missiles** — Poland urged NATO to intercept missiles threatening allied land; the US warned the war could spill into NATO territory. (Reuters)
5. **Eisenkot seals deals to replace Netanyahu** — Gadi Eisenkot struck coalition deals with Bennett and allies and moved closer to forming a new Israeli government. (Reuters, Haaretz, The Jerusalem Post)
6. **Nvidia chief faces Senate over China chips** — Jensen Huang testifies on how AI chips reached China; lawmakers say his top lawyer's account contradicted his own. (Al Jazeera, Reuters)

## Files

- `entry.png` — the 1024×1024 image (under 1 MiB)
- `make_image.py` — the generator that drew `entry.png` (Python 3 + Pillow, deterministic)
- `main.ts` — copies `entry.png` to the output directory
- `LICENSE` — MIT

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=z2bnx8gk&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
