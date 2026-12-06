[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/hakeno337/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/hakeno337/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

# THE DAILY GLOBE — Sunday 6 December 2026

One image summing up the world's news of Sunday 6 December 2026, drawn entirely
in code with Python and Pillow. No external images, no network at runtime.

## The image

An illustrated broadsheet, 1024x1024:

- Masthead **THE DAILY GLOBE** over a black date band: SUNDAY 6 DECEMBER 2026.
- A big-number stat strip under the masthead: 600,000+ Russian troops killed in
  Ukraine (per the MI6 chief), 26 killed in the China tunnel fire, 8 hostages
  killed in the Pakistan mine attack, 80,000+ without power in Luhansk,
  17 drones downed heading for Moscow.
- Three illustrated lead panels: the Fort Hood firing-squad execution, the
  Reko Diq mine attack in Pakistan, and the Fujian expressway tunnel fire.
- A world map with numbered pins (1–20) matching the story list.
- A DATE CHECK box: wires read up to 00:30 UTC, 6 Dec 2026; every story first
  reported on 6 December 2026; notable other-day stories named as excluded.
- 43 stories in total, each naming its source outlet.

## Run

```sh
python3 main.py
```

Writes `entry.png` to `/output` (or `$MAKEFUN_OUTPUT_DIR`). Deterministic:
two runs write byte-identical files.

## Files

- `main.py` — entrypoint; renders and saves the image.
- `draw.py` — all drawing: masthead, stat strip, lead illustrations, world map,
  story grid, micro-list, date-check box.
- `entry.png` — the rendered image (1024x1024, PNG).
- `RESEARCH.md` — the numbered story list with sources, and the stories
  deliberately excluded as other days' news.

## Sources

BBC News, BBC Sport, Associated Press, Reuters, The Wall Street Journal, PBS,
South China Morning Post, Xinhua, IAEA, Ming Pao, Liberty Times, Daily Baku,
The Daily Jagran. See `RESEARCH.md` for the story-by-story list.
