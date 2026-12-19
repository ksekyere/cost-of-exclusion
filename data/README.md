# Data

## gbd_2023_world_totals.csv

World totals for 2023 of DALYs (disability-adjusted life years: healthy years lost to illness or early death), deaths and YLLs (years of life lost to early death), for depressive disorders, anxiety disorders, self-harm, drug use disorders and all causes.

- **Source:** Global Burden of Disease Collaborative Network. *Global Burden of Disease Study 2023 (GBD 2023) Results.* Seattle, United States: Institute for Health Metrics and Evaluation (IHME), 2024. Available from <https://vizhub.healthdata.org/gbd-results/>.
- **Download selection:** GBD Results tool; measures DALYs, deaths and YLLs; metrics Number and Rate; the five causes above; all 204 countries and territories; all ages and age-standardized; both sexes; 2023. Downloaded by the maintainer, 15 December 2026.
- **How the totals are made:** the download has no world row, so each total is the sum of the 204 countries. The world rate divides that sum by the population behind the country rates (Number ÷ Rate × 100,000), 8.06 billion. Uncertainty intervals can't be added across countries, so only central values are given. Deaths and YLLs are not estimated for depressive or anxiety disorders, which cause illness rather than death in GBD.
- **Checks:** 204 locations, 2023 only, both sexes, no gaps or duplicate rows. The all-cause total of 2.80 billion DALYs matches the total published for 2023 in *The Lancet* (GBD 2023 Collaborators, 2025).
- **Rebuild:** save the download as `data/raw/IHME-GBD_2023_DATA-*.csv`, then run `python3 scripts/gbd_world_totals.py` from the repository root.
- **License:** IHME data is free for non-commercial use with attribution. The raw download is not committed, because the user agreement accepted when downloading limits passing it on; only the totals computed from it are published here.
- **What it does not show:** these are totals for everyone. GBD does not report burden by sexual orientation or gender identity, so the share of this burden that falls on LGBT people, and the share caused by exclusion, must come from other sources and stated assumptions.

## Income and exclusion, 1960–2019

Three files made by `scripts/income_by_exclusion.py`, for the real-data version of the falling line.

- **`income_by_exclusion_1960_2019.csv`:** for each year, the median income per person in each quarter of countries, with each country's 1960 income set to 1. A fifth column, `other_110_countries`, is the median of all countries outside the most-excluding quarter: the second line of the animation.
- **`exclusion_growth_by_country.csv`:** one row per country: average exclusion, its quarter, income per person in 1960 and 2019, the multiple and average yearly growth.
- **`exclusion_growth_summary.csv`:** correlations and regressions for the main measure and four other kinds of exclusion.

**Sources.** V-Dem Country-Year dataset, version 16 (Coppedge et al., V-Dem Institute), from the `vdemdata` package on GitHub, CC BY-SA 4.0. Exclusion is `v2xpe_exlsocgr`, V-Dem's index of exclusion by social group (0 = none, 1 = full), averaged over 1960–2019. Income is `e_gdppc`, GDP per capita estimated by Fariss et al. and included in V-Dem; it ends in 2019. The raw download (`data/raw/vdem.RData`) is not committed; the script downloads it.

**Countries.** The 147 countries with both measures in every year from 1960 to 2019, split into four quarters of 36 or 37 by average exclusion. Countries without a full record (many formed after 1960) are left out.

**Findings.**
- Median income per person in the most-excluding quarter grew 1.9 times from 1960 to 2019; in the other quarters, 2.8 to 3.9 times. Taken together, the other 110 countries grew 3.4 times. The two lines move together until the late 1970s, part in the 1980s, when the most-excluding group's income fell back, and stay apart through 2019. Median yearly growth: 1.1% against 1.7% to 2.3%.
- The correlation between average exclusion and yearly growth across countries is −0.30: moderate, not strong. It is similar for exclusion by gender (−0.30), political group (−0.26), economic class (−0.38) and place (−0.37).
- It holds after accounting for each country's income in 1960 (poorer countries tend to grow faster): moving from no exclusion to full exclusion goes with about 2.2 percentage points less growth a year (standard error 0.44).
- Exclusion measured in 1960 alone, before the growth it is compared with, shows a weaker but similar link (correlation −0.21).
- The least-excluding quarter did not grow fastest: the second quarter overtook it after 2000. The clear gap is between the most-excluding quarter and the rest.
- Over 2000–2019 alone there is almost no correlation: the link appears over decades, not years.

**Limits.**
- An association, not proof of cause. Exclusion goes with other things that hold growth back (conflict, weak institutions), and richer countries tend to extend rights, so cause can run both ways.
- The measure covers exclusion of social groups in general. V-Dem has no measure specific to sexual orientation or gender identity; for LGBT people, see Badgett, Waaldijk and van der Meulen Rodgers (2019) in `SOURCES.md`.
- GDP per capita is an estimate, especially for early years and poorer countries.

## wittgens_2022_odds_ratios.csv

How much more often lesbian/gay and bisexual people have each condition than heterosexual people, as pooled odds ratios with 95% confidence intervals and the number of effect sizes (k).

- **Source:** Wittgens C, Fischer MM, Buspavanich P, Theobald S, Schweizer K, Trautmann S. "Mental health in people with minority sexual orientations: A meta-analysis of population-based studies." *Acta Psychiatrica Scandinavica* 2022;145:357–372. doi:10.1111/acps.13405. CC BY.
- **Values:** from the results text (sections 3.2 and 3.3), which reports trim-and-fill corrected estimates where the authors found signs of publication bias (marked in the file). For bisexual people's depression, the text gives 95% CI 2.32–3.14 and the abstract 2.21–3.18; the file uses the text.
- **Coverage:** 26 population-based studies published 2000–2020, all in Western industrialized countries (15 in the US); 519,414 heterosexual, 10,178 lesbian/gay and 14,410 bisexual people.
- **Limits:** fewer studies for anxiety (9) and suicidality (8) than for depression (21); less than half used structured interviews; no analysis by gender, age or ethnicity. The authors note that results may not carry over outside the West.

## health_cost_scenarios.csv

An estimate of the yearly health cost of exclusion, made by `scripts/health_cost.py` with the five steps in Badgett (2014), section 6.3.

**Method.** For depressive disorders, anxiety disorders and self-harm, the share of the world's healthy years lost (DALYs) that falls on lesbian, gay and bisexual people is compared with the share they would bear at the heterosexual rate, the benchmark for inclusion. The difference, times world DALYs, is the excess. Each excess healthy year is valued at one to three times world income per person (US$13,314 in 2023, World Bank).

| Scenario | Population share | Ratios | Excess healthy years lost | Value | Share of world GDP |
|---|---|---|---|---|---|
| Central | 3% lesbian/gay, 4% bisexual (Ipsos 2023 average) | point estimates | 15.5 million | $206–617 billion | 0.19%–0.57% |
| Cautious | half those shares | low ends of the 95% intervals | 5.6 million | $74–223 billion | 0.07%–0.21% |

**Assumptions, each stated because each changes the result.**
- **All of the gap is counted as a cost of exclusion.** This is Badgett's benchmark. Some of the gap may have other causes; the authors of the ratios mention genetic factors.
- **Ratios from Western studies are applied to the world.** In places with harsher laws the gap may be larger; there is little data outside the West to say.
- **Odds ratios are used as if they were "times as common".** For conditions affecting a few percent of people a year, the two are close; for more common ones, odds ratios overstate.
- **Self-harm is paired with suicidality** (thoughts or attempts), the closest measure Wittgens reports.
- **The population share is self-reported** in an online survey of 30 countries; it varies from 4% to 15% by country and is likely undercounted where saying so is unsafe.
- **Health only.** Lost wages, schooling and emigration are not counted, and neither are drug use disorders (the ratios cover alcohol, not drugs) or HIV, which the project does not track.
- **World totals.** Badgett applies the method country by country; using world totals and world income per person is a simplification.

**How it compares.** Badgett's own back-of-the-envelope figure for all costs in one large economy, which she says is not in her report, is 0.1% to 1.4% of GDP. This health-only estimate falls within that range.

## animation/ticks.json

Pixel positions used to build *Exclusion and Income, 1960–2019* in After Effects, made by `scripts/make_svg.py` from `income_by_exclusion_1960_2019.csv` (columns `other_110_countries` and `most_exclusion`).

- **Frame:** 1920×1080; plot area from x = 240 to 1680 and y = 180 to 900.
- **Scale:** 1960 to 2019 across, 1× to 3.5× up, shared by both lines; straight segments, no smoothing.
- **Contents:** the x position of each decade and of 2019, the y position of each half step from 1× to 3.5×, and each line's 2019 end point (3.428 and 1.927), so labels made in After Effects line up with the lines.
- **Rebuild:** `python3 -I scripts/make_svg.py data/income_by_exclusion_1960_2019.csv data/animation` writes `ticks.json` and `lines.svg`. `lines.svg` is not committed; the script recreates it. The script stops if any value falls outside the axis range.
