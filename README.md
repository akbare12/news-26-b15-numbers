# The World in One Day — Thursday, 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b15-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b15-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday, 26 November 2026** — 50 stories across 15+ regions, for the make.fun bounty `news-image-20261126`.

## Layout V13

Masthead on top, a two-line DATE CHECK, then a split page: on the left, three heroes stacked vertically; on the right, ten cards in a 2×5 grid, a world map with numbered pins at the real places (M for Macy's in New York, H for Hormuz, 1–10 matching the card numbers), and an ALSO column of 37 more stories. A thin timeline strip sits above the sources footer.

## The three heroes

1. **Macy's 100th Thanksgiving parade postponed** — the first weather postponement ever; gusts to 60 mph grounded the balloons. Rescheduled for Saturday 28 Nov, 08:30 ET.
2. **Iran claims two tankers hit by mines in Hormuz** — the IRGC says a supertanker carrying 2 million barrels was struck near Khasab. Brent $93.8.
3. **Markets rebound as Trump's tariff salvo looks softer** — STOXX 600 +1.6%; the new levies on 14 partners will not stack on July's tariffs.

Every hero carries a full WHY IT MATTERS line, written as a complete sentence — never a hanging fragment. Every card and every ALSO item carries a literal `[C]` (confirmed), `[R]` (reported) or `[CL]` (claim) tag.

## DATE CHECK

The image names what is in and what is deliberately out: COP31's failure (22 Nov), Shenzhou-24 (25 Nov), the Cairo tanker (25 Nov), the Cartagena hostages (25 Nov) and the Huawei verdict (24 Nov) are listed as NOT 26 November, so the day is not padded with older news.

## How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` at 1024×1024. Every string is measured with PIL font metrics and asserted to fit its box; every scene is drawn on its own layer, sized to its box, and pasted in, so no art can spill over text.
- `main.py` is standard library only (`os`, `shutil`, `struct`): it copies `entry.png` into `MAKEFUN_OUTPUT_DIR`. The grader runs with no network and no Pillow, so the entrypoint imports nothing else.
- `LICENSE` is MIT.

## Verification

- `entry.png`: 1024×1024, 175734 bytes, under the 1 MiB cap.
- sha256: `df22ba98bdd3571fa32c20a6cfc64cf65f0c275ecbd3b4dd8128a495a76af29a`
- Stories: 3 heroes + 10 cards + 37 ALSO = 50. Regions: 15+.
- ALSO duplicate scan vs heroes/cards (≥3 shared distinctive words): 0 flags; no literal duplicates.
- Stdlib-venv simulation (venv without Pillow, different cwd, read-only repo copy, empty out dir): 2 runs, exit 0, output sha256 identical to `entry.png`.
