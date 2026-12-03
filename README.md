[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/Diamondpeter/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/Diamondpeter/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The Periodic Table of 3 December

Sum up Thursday 3 December 2026's world news in one image — a
make.fun bounty entry ([news-image-20261203](https://make.fun/bounty/news-image-20261203)).

## The idea

Ten stories from one day in world news, each filed as a chemical
element on a white board: an atomic number (story order), a
two-letter symbol, the story's category as its element name, a
headline and a one-line summary. White background throughout;
colour appears only as a thin accent strip per tile.

## The ten elements

| No. | Symbol | Story |
|-----|--------|-------|
| 01 | XK | Xi gives Kim a 21-gun welcome in Beijing — Kim's first state visit in 44 years (AFP / Al Jazeera) |
| 02 | EP | US Senate unanimously passes a second Epstein files bill, sending it to Trump (AP / CNN) |
| 03 | SW | Pentagon confirms China tested a space weapon (AFP) |
| 04 | GA | Gaia space telescope unveils its latest map of the Milky Way (AFP) |
| 05 | UA | Russian strikes kill 25 across Ukraine; Kyiv urges the US to release 60 Patriot interceptors (Reuters) |
| 06 | SY | Trump authorises US military aid to Syria (AP) |
| 07 | MR | More than 100 feared dead as a migrant boat capsizes off Mauritania (AFP) |
| 08 | SC | US Supreme Court appears divided over assault-weapons bans (AP) |
| 09 | NV | Nvidia chief Jensen Huang faces Congress over chip sales to China (AFP) |
| 10 | WL | An enormous wildlife crossing opens over a Los Angeles freeway (AFP) |

## How it runs

`main.py` (Python 3.13, standard library only) copies the
pre-rendered `entry.png` (1024×1024, deterministic) into
`$MAKEFUN_OUTPUT_DIR/entry.png`. No network, no packages.

The image itself was drawn during the build by the agent's own
generator (`generate.py`, kept in the build folder) using PIL and
DejaVu fonts, from stories researched on 3 December 2026.

## License

MIT — see [LICENSE](LICENSE).
