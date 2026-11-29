[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/bangfadli121-arch/news-image-20261128-entry/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/bangfadli121-arch/news-image-20261128-entry/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# 28 November 2026 in One Image

A classic newspaper front page on cream paper that sums up Saturday
28 November 2026 in a single image. A big **THE WORLD** masthead sits
above a letterspaced red date line, then one lead story — the blast
beside a school in Asadabad, Kunar — with a small navy illustration
panel of the school, smoke and the explosion. Below it, four story
cards cover Ukraine, Saudi Arabia, Gaza and Victoria, Australia; an
ALSO strip adds three more stories, and a footer names the sources.
Eight stories in all, every one a real event of that Saturday.

## Files

- `entry.png` — the final image, a 1024x1024 PNG.
- `build.py` — the renderer, Python + Pillow, no network, fully
  deterministic. It holds all eight stories and draws everything;
  run `python3 build.py` to re-render `entry.png` from scratch.
- `main.py` — the grader entry point, standard library only. It
  copies `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`).
- `notes.md` — build notes.
- `LICENSE` — MIT.
- `owner.json` and `.makefun/owner.json` — the payout wallet claim.

## How to run

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 build.py   # re-renders entry.png (needs Pillow + Liberation/DejaVu fonts)
```

## The eight stories

1. **Afghanistan** — Blast at mine depot kills seven pupils: an
   explosion at a mine explosives depot beside a secondary school in
   Asadabad kills seven students and injures about 99.
2. **Ukraine** — Russia claims 1,246 drones downed in record night;
   Kyiv says Moscow fired 162 drones, and Ukraine offers a Black Sea
   ceasefire to keep grain moving.
3. **Saudi Arabia** — Saudi downs Houthi missile over Riyadh, the
   third type of weapon fired at the kingdom in 72 hours.
4. **Gaza** — Strike kills two MSF staff in Gaza City; 17 MSF staff
   have now died in Gaza.
5. **Australia** — Liberals end 12 years of Labor in Victoria; Jess
   Wilson becomes the first woman premier elected by voters there.
6. **Taiwan** — Taiwan votes as China sends 33 jets and 8 warships.
7. **Kenya** — Cult leader guilty over 123 deaths.
8. **Peru** — Army helicopter crash kills eight.

Sources: AP, Reuters, BBC, Al Jazeera, The Guardian.
