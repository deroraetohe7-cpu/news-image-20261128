# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/deroraetohe7-cpu/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/deroraetohe7-cpu/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

**The World Dispatch** — one front-page image summing up the world's news of
Saturday, 28 November 2026, as a careful picture editor would: the date and
the day's biggest stories are readable in the image itself.

- **Lead — Spain votes.** A snap general election on Sunday; polls put the
  conservative Popular Party and the far-right Vox ahead, and eight years of
  Socialist rule under Pedro Sánchez hang in the balance.
- **Afghanistan.** A blast beside a school in Kunar killed 10 pupils and
  wounded 110.
- **Myanmar.** Military airstrikes killed dozens, about 20 of them at a
  wedding venue.
- **Red Sea.** Houthis and Saudi Arabia traded missile and air attacks; oil
  neared $91 a barrel.
- **Ukraine.** Russia said it downed 1,246 drones in a near-record overnight
  barrage; nine were killed in Ukraine.
- **Gulf of Oman.** The US military disabled the Palau-flagged Pacific
  Archer, which it said tried to breach the Iran blockade.
- **Also today.** A Kenyan cult leader convicted over 123 more deaths;
  Uganda begins Africa's first mRNA Ebola vaccine trial; El Niño floods hit
  Peru and Ecuador; markets rebound (S&P 500 +1.60%, Nasdaq +2.31%);
  Palmeiras win a fourth Copa Libertadores.

## The image

`entry.png` is a 1024×1024 PNG (146,216 bytes) drawn deterministically by
`draw_poster.py` (Pillow, fixed text and layout, no network, no clock): two
runs produce identical bytes. `main.ts` copies it to `/output/entry.png` and
checks the gate limits (at most 1 MiB, at most 1024×1024) before it finishes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=63b031f2&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
