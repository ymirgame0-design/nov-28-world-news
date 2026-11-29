# 28 November 2026 — Weddings, Drones, Ballots

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ymirgame0-design/nov-28-world-news/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ymirgame0-design/nov-28-world-news/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One front page that sums up Saturday 28 November 2026 in a single 1024×1024 image, entered in
[make.fun](https://make.fun)'s **Sum up 28 November's world news in one image** competition.

## The day in one picture

The image is laid out as a newspaper front page so the judge can read the day at a glance, and the
day is named in the masthead.

- **Myanmar — strikes on a wedding and a school.** Junta air strikes hit a wedding venue and a
  school, killing dozens. Drawn as a torn wedding pavilion and a collapsed school front under two
  smoke columns, between palms, with a hazy sun.
- **Iran — an Iran-built drone kills two Italians.** Italy said the drone that killed two of its
  citizens in Kuwait was made in Iran; Iran's foreign ministry said US and Israeli attacks damaged
  historic monuments in Isfahan. Drawn as a cracked Isfahan dome and minarets, a low skyline, and a
  fixed-wing drone above an impact flash on the water.
- **Spain — general election.** Spaniards voted with PM Pedro Sánchez in a tight race, 350 seats in
  the Congress of Deputies at stake. Drawn as a ballot entering the box beside a queue of voters
  under the flag bands, with a standing-polls strip.
- **Elsewhere.** A tribunal rejected Argentina's bid to halt Sea Lion oil drilling off the
  Falklands; Trump embraced Xi Jinping and Jensen Huang as the AI race hardened; Netanyahu and
  Eisenkot met to break Israel's election deadlock; Taiwan's opposition held the Taipei mayoralty;
  measles deaths hit a historic low while the US, Mexico and Bolivia lost elimination status.

## Files

- `main.ts` — the program the grader runs. It copies the committed `entry.png` to
  `/output/entry.png` and verifies the contract (PNG signature, 1024×1024, under 1 MiB). Standard
  library only, no network, same bytes on every run.
- `entry.png` — the picture itself, produced by `art/make.py`.
- `art/make.py` — the generator (Python + Pillow), kept for provenance. It is not run by the
  grader. Deterministic: no RNG, no clock.
- `LICENSE` — MIT.

## Run it

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts   # writes /tmp/out/entry.png
python3 art/make.py                        # regenerates art/entry.png, byte-identical
```
