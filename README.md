# The World in One Day — 3 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Mahgal/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Mahgal/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

An entry for the make.fun competition
[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203).

`main.py` (Python 3.13, standard library only) copies `assets/entry.png` —
one 1024×1024 image summing up Thursday 3 December 2026 — to
`$MAKEFUN_OUTPUT_DIR/entry.png`.

The image leads with the Xi–Kim summit's deepening strategic ties, and also
covers the Houthi missile debris over Riyadh, South Korea's Supreme Court
upholding former first lady Kim Keon Hee's prison term, Asian markets'
sixth-day rally, Reuters' Myanmar hospitals report, and Game 8 of the World
Chess Championship in Geneva. `draw.py` is the build-time generator that
produced the image; see `BUILD.md` for sources and verification notes.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
