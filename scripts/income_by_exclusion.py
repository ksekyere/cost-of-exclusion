"""Income paths from 1960 to 2019, by how much countries excluded social groups.

Input:  V-Dem Country-Year dataset (v16), downloaded to data/raw/vdem.RData
        from the vdemdata package on GitHub (not committed).
Output: data/income_by_exclusion_1960_2019.csv   one row per year: median income
                                                 per person (1960 = 1) in each
                                                 quarter of countries
        data/exclusion_growth_by_country.csv     one row per country
        data/exclusion_growth_summary.csv        correlations and regressions

Measures
- Exclusion: v2xpe_exlsocgr, V-Dem's index of exclusion by social group
  (0 = no exclusion, 1 = full exclusion), averaged over 1960-2019.
- Income: e_gdppc, GDP per capita from Fariss et al., as included in V-Dem.
  It ends in 2019.
- Countries: those with both measures in every year from 1960 to 2019.

Run from the repository root:  python3 scripts/income_by_exclusion.py
"""
import os
import sys
import urllib.request

import numpy as np
import pandas as pd
import pyreadr

RAW = "data/raw/vdem.RData"
URL = "https://raw.githubusercontent.com/vdeminstitute/vdemdata/master/data/vdem.RData"
Y0, Y1 = 1960, 2019
EXCL = "v2xpe_exlsocgr"
OTHER = ["v2xpe_exlgender", "v2xpe_exlecon", "v2xpe_exlpol", "v2xpe_exlgeo"]

if not os.path.exists(RAW):
    os.makedirs("data/raw", exist_ok=True)
    print("Downloading V-Dem (about 34 MB)...")
    urllib.request.urlretrieve(URL, RAW)

d = list(pyreadr.read_r(RAW).values())[0]
d = d[["country_name", "country_text_id", "year", EXCL, *OTHER, "e_gdppc"]]
d = d[(d["year"] >= Y0) & (d["year"] <= Y1)].copy()
d["year"] = d["year"].astype(int)

# Balanced panel: both measures in every year.
years = Y1 - Y0 + 1
full = d.groupby("country_text_id").apply(
    lambda g: g["e_gdppc"].notna().sum() == years and g[EXCL].notna().sum() == years
)
d = d[d["country_text_id"].isin(full[full].index)]
n = d["country_text_id"].nunique()
if n < 100:
    sys.exit(f"Only {n} countries have complete data; check the download.")

# One row per country.
c = d.groupby(["country_text_id", "country_name"]).agg(
    exclusion_avg=(EXCL, "mean"), **{f"{v}_avg": (v, "mean") for v in OTHER}
).reset_index()
first = d[d["year"] == Y0].set_index("country_text_id")
last = d[d["year"] == Y1].set_index("country_text_id")
c["exclusion_1960"] = c["country_text_id"].map(first[EXCL])
c["gdppc_1960"] = c["country_text_id"].map(first["e_gdppc"])
c["gdppc_2019"] = c["country_text_id"].map(last["e_gdppc"])
c["income_multiple"] = c["gdppc_2019"] / c["gdppc_1960"]
c["growth_pct_per_year"] = np.log(c["income_multiple"]) / (Y1 - Y0) * 100
labels = ["Least exclusion", "Second quarter", "Third quarter", "Most exclusion"]
c["quarter"] = pd.qcut(c["exclusion_avg"], 4, labels=labels)

# Paths: each country's income relative to 1960, median within each quarter.
d["income_index"] = d["e_gdppc"] / d["country_text_id"].map(first["e_gdppc"])
d["quarter"] = d["country_text_id"].map(c.set_index("country_text_id")["quarter"])
paths = d.groupby(["year", "quarter"], observed=True)["income_index"].median().unstack()
paths = paths[labels].round(3)
paths.columns = [f"{q.lower().replace(' ', '_')}" for q in labels]
# The animation's second line: every country outside the most-excluding quarter.
rest = d[d["quarter"] != "Most exclusion"]
paths[f"other_{rest['country_text_id'].nunique()}_countries"] = (
    rest.groupby("year")["income_index"].median().round(3)
)
paths.to_csv("data/income_by_exclusion_1960_2019.csv")


def ols(y, cols):
    X = np.column_stack([np.ones(len(y)), *cols])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    r = y - X @ b
    se = np.sqrt(np.diag(r @ r / (len(y) - X.shape[1]) * np.linalg.inv(X.T @ X)))
    return b[1], se[1]


rows = []
for var in [EXCL, *OTHER]:
    col = "exclusion_avg" if var == EXCL else f"{var}_avg"
    r = c[[col, "growth_pct_per_year"]].corr().iloc[0, 1]
    b, se = ols(c["growth_pct_per_year"].to_numpy(), [c[col].to_numpy(), np.log(c["gdppc_1960"]).to_numpy()])
    rows.append({
        "exclusion_measure": var,
        "countries": len(c),
        "correlation_with_growth": round(r, 2),
        "growth_difference_full_scale_pct_points": round(b, 2),
        "standard_error": round(se, 2),
        "note": "growth = average yearly growth of GDP per capita 1960-2019; regression also includes log GDP per capita in 1960",
    })
pd.DataFrame(rows).to_csv("data/exclusion_growth_summary.csv", index=False)

out = c.drop(columns=[f"{v}_avg" for v in OTHER]).round(
    {"exclusion_avg": 3, "exclusion_1960": 3, "gdppc_1960": 3, "gdppc_2019": 3, "income_multiple": 2, "growth_pct_per_year": 2}
)
out.sort_values("exclusion_avg").to_csv("data/exclusion_growth_by_country.csv", index=False)

print(f"{n} countries\n")
print(paths.loc[[1960, 1970, 1980, 1990, 2000, 2010, 2019]].to_string())
print()
print(c.groupby("quarter", observed=True).agg(
    countries=("country_text_id", "size"),
    median_multiple=("income_multiple", "median"),
    median_growth=("growth_pct_per_year", "median"),
).round(2).to_string())
print()
print(pd.DataFrame(rows).drop(columns="note").to_string(index=False))
