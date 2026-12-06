# Daily News Quest — December 6, 2026

[![make.fun competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/)
[![make.fun rank](https://make.fun/badge/news-image-20261206/satoshi114514/news-image-20261206/rank.svg)](https://make.fun/)
[![make.fun reward](https://make.fun/badge/news-image-20261206/satoshi114514/news-image-20261206/reward.svg)](https://make.fun/)

A Famicom/NES RPG-style news image for the make.fun
`news-image-20261206` competition, drawn entirely with Python and
Pillow (`draw.py`). No external artwork is used; every pixel,
icon and letter is placed by the script. Story selection follows
the day's top headlines, with the A.I. race as the boss battle.

## The front page

- **No.1 (centre screen + message window):** the U.S.–China A.I.
  race leaves the rest of the world nervous — two level-99 A.I.
  robots face off over a chip while a worried globe sweats
  between them.
- **Top left:** Fort Hood shooter Nidal Hasan executed by firing
  squad after a long legal fight.
- **Top right:** Nvidia chief Jensen Huang says "I do not recall"
  138 times in closed-door testimony to Congress.
- **Bottom left:** Trump picks Michael Waltz as White House
  press secretary.
- **Bottom right:** a GOP leadership fight exposes the party's
  Trump conundrum.

## Files

- `entry.png` — the finished 1024×1024 image.
- `draw.py` — regenerates `entry.png` (`python3 draw.py`,
  requires Pillow).
- `main.ts` — copies `entry.png` next to itself into
  `$MAKEFUN_OUTPUT_DIR` (or `/output` when unset), from any
  working directory: `node main.ts`.

## License

MIT — see `LICENSE`.
