[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/kochak05/kochak05-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/kochak05/kochak05-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World Today: 3 December 2026

A one-image newspaper front page summing up the world's news of
Thursday 3 December 2026. Everything is drawn in code — no photographs.

## What it shows

- **Lead story — Beijing:** Kim Jong Un wraps up his first state visit
  to China since 1982: armoured train, 21-gun salute, talks and tea with
  Xi Jinping, then Tianjin before heading home.
- **Spain turns right:** the People's Party (132 seats) and Vox (52) win
  a majority; Pedro Sánchez concedes after eight years in power.
- **Kyiv shopping centre hit:** a Russian strike kills at least four;
  Germany summons Russia's ambassador over embassy damage.
- **Nepal's lost 4,000 declared dead:** the missing from August's floods
  are formally declared dead.
- **Tanker hit by mine, ablaze:** an oil tanker strikes a sea mine
  leaving the Strait of Hormuz.
- Ticker: Europa Clipper's Earth flyby, Nvidia's chief before the US
  Senate, Eisenkot edging closer to unseating Netanyahu.

## How to run it

```sh
python3 draw.py        # regenerates entry.png (needs Pillow + DejaVu fonts)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies it to out/
```

`main.ts` needs only Node's standard library. Sources: Reuters, AP,
Just Security, 3 December 2026.
