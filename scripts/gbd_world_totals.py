"""Check the GBD 2023 download and write world totals by cause.

Input:  data/raw/IHME-GBD_2023_DATA-*.csv  (GBD Results tool download; not committed)
Output: data/gbd_2023_world_totals.csv     (committed)

The download has no "Global" row, so the world total is the sum of the 204
countries and territories. Population is recovered per country from
Number / Rate x 100,000, which gives a world rate per 100,000 people.
Uncertainty intervals cannot be summed across countries, so only central
values are reported.

Run from the repository root:  python3 scripts/gbd_world_totals.py
"""
import glob
import sys

import pandas as pd

files = sorted(glob.glob("data/raw/IHME-GBD_2023_DATA-*.csv"))
if not files:
    sys.exit("Save the GBD Results download in data/raw/ first (see data/README.md).")
d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)

# Checks: what the selection should contain.
assert set(d["year"]) == {2023}, "expected 2023 only"
assert set(d["sex"]) == {"Both"}, "expected both sexes"
assert d["location"].nunique() == 204, f"expected 204 locations, got {d['location'].nunique()}"
assert not d.duplicated(["measure", "location", "age", "cause", "metric"]).any(), "duplicate rows"
assert d["val"].notna().all(), "missing values"

causes = ["Depressive disorders", "Anxiety disorders", "Self-harm", "Drug use disorders", "All causes"]
short = {
    "DALYs (Disability-Adjusted Life Years)": "dalys",
    "Deaths": "deaths",
    "YLLs (Years of Life Lost)": "ylls",
}

a = d[d["age"] == "All ages"]
num = a[a["metric"] == "Number"].set_index(["measure", "cause", "location"])["val"]
rate = a[a["metric"] == "Rate"].set_index(["measure", "cause", "location"])["val"]
pop = (num / rate * 100_000).groupby("location").median()  # same population behind every row

rows = []
for (measure, cause), n in num.groupby(level=["measure", "cause"]):
    total = n.sum()
    rows.append({
        "measure": short[measure],
        "cause": cause,
        "world_number": round(total),
        "world_rate_per_100k": round(total / pop.sum() * 100_000, 1),
        "countries": n.size,
    })
out = pd.DataFrame(rows)
out["cause"] = pd.Categorical(out["cause"], causes, ordered=True)
out = out.sort_values(["measure", "cause"])

dalys = out[out["measure"] == "dalys"].set_index("cause")["world_number"]
out["share_of_all_cause_dalys_pct"] = out.apply(
    lambda r: round(r["world_number"] / dalys["All causes"] * 100, 2) if r["measure"] == "dalys" else None,
    axis=1,
)
out.to_csv("data/gbd_2023_world_totals.csv", index=False)
print(out.to_string(index=False))
print(f"\nWorld population behind the rates: {pop.sum() / 1e9:.2f} billion")
