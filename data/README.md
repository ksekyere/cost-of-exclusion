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

- **`income_by_exclusion_1960_2019.csv`:** for each year, the median income per person in each quarter of countries, with each country's 1960 income set to 1.
- **`exclusion_growth_by_country.csv`:** one row per country: average exclusion, its quarter, income per person in 1960 and 2019, the multiple and average yearly growth.
- **`exclusion_growth_summary.csv`:** correlations and regressions for the main measure and four other kinds of exclusion.

**Sources.** V-Dem Country-Year dataset, version 16 (Coppedge et al., V-Dem Institute), from the `vdemdata` package on GitHub, CC BY-SA 4.0. Exclusion is `v2xpe_exlsocgr`, V-Dem's index of exclusion by social group (0 = none, 1 = full), averaged over 1960–2019. Income is `e_gdppc`, GDP per capita estimated by Fariss et al. and included in V-Dem; it ends in 2019. The raw download (`data/raw/vdem.RData`) is not committed; the script downloads it.

**Countries.** The 147 countries with both measures in every year from 1960 to 2019, split into four quarters of 36 or 37 by average exclusion. Countries without a full record (many formed after 1960) are left out.

**Findings.**
- Median income per person in the most-excluding quarter grew 1.9 times from 1960 to 2019; in the other quarters, 2.8 to 3.9 times. Median yearly growth: 1.1% against 1.7% to 2.3%.
- The correlation between average exclusion and yearly growth across countries is −0.30: moderate, not strong. It is similar for exclusion by gender (−0.30), political group (−0.26), economic class (−0.38) and place (−0.37).
- It holds after accounting for each country's income in 1960 (poorer countries tend to grow faster): moving from no exclusion to full exclusion goes with about 2.2 percentage points less growth a year (standard error 0.44).
- Exclusion measured in 1960 alone, before the growth it is compared with, shows a weaker but similar link (correlation −0.21).
- The least-excluding quarter did not grow fastest: the second quarter overtook it after 2000. The clear gap is between the most-excluding quarter and the rest.
- Over 2000–2019 alone there is almost no correlation: the link appears over decades, not years.

**Limits.**
- An association, not proof of cause. Exclusion goes with other things that hold growth back (conflict, weak institutions), and richer countries tend to extend rights, so cause can run both ways.
- The measure covers exclusion of social groups in general. V-Dem has no measure specific to sexual orientation or gender identity; for LGBT people, see Badgett, Waaldijk and van der Meulen Rodgers (2019) in `SOURCES.md`.
- GDP per capita is an estimate, especially for early years and poorer countries.
