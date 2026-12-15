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
