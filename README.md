# Cost of Exclusion

Animations, and the data behind them, on what a country loses when its laws and institutions shut people out.

## Pieces

### 1. Tourism Dollars = Classroom Dollars (2026)

`media/tourism-dollars-classroom-dollars.mp4` · 20 seconds · 1920×1080 · poster: `media/tourism-dollars-poster.jpg`

**Illustrative: no data used. For dramatic effect only.** The falling line shows no real figures, which is why its axes carry no numbers. It stands for an argument: when fear keeps visitors away and drives people out, the revenue that pays for public services such as schools shrinks.

Made with After Effects and GarageBand. The audio comes from a 2026 parliamentary session. The piece, its full text and its sources are presented on the portfolio site: <https://ksekyere.github.io/#work/tourism-dollars>.

### 2. Exclusion and Income, 1960–2019 (2026)

`media/exclusion-and-income-1960-2019.mp4` · 20 seconds · 1920×1080 · poster: `media/exclusion-and-income-poster.jpg`

**Real data.** Two lines of median income per person, with each country's 1960 income set to 1. The 37 countries that excluded social groups the most (V-Dem's index, averaged over 1960–2019) grew 1.9 times by 2019; the other 110 countries grew 3.4 times. Association, not proof of cause.

- Data: `data/income_by_exclusion_1960_2019.csv`, made by `scripts/income_by_exclusion.py`; method and limits in `data/README.md`.
- Lines: `scripts/make_svg.py` draws the two lines as an SVG for animating, and writes `data/animation/ticks.json`, the pixel positions for the axis labels.
- What is on screen, second by second: `storyboards/02-exclusion-and-income.md`.
- Sources: V-Dem v16 (exclusion by social group) and Fariss et al. (GDP per capita), in `SOURCES.md`.

Animated in After Effects. Music: a loop by [Ralph Farquhar](https://www.whosampled.com/Ralph-Farquhar/) (no samples).

## Two kinds of piece

Real-data pieces show published figures, each sourced and rated for reliability. Illustrative pieces show no values, for dramatic effect only, and say so. Both rest on the sources in `SOURCES.md`, which starts with the sources the project began with.

---

Maintained by Kofi Forkuo-Sekyere · Made with Claude
