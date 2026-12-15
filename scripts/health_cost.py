"""Estimate the health cost of exclusion, following Badgett (2014), section 6.3.

Inputs (all committed):
  data/gbd_2023_world_totals.csv       healthy years lost (DALYs), world, 2023
  data/wittgens_2022_odds_ratios.csv   how much more often LGB people have each condition
  World income per person and world GDP, 2023 (World Bank, constants below)

Output: data/health_cost_scenarios.csv

Badgett's five steps, for each condition:
  1. Share of DALYs that LGB people would bear at the heterosexual rate
     (the benchmark for inclusion) = their share of the population.
  2. Share at the current, higher rate:
     sum(share_g * ratio_g) / (sum(share_g * ratio_g) + heterosexual share).
  3. Excess share = step 2 - step 1.
  4. Excess DALYs = excess share x world DALYs for the condition.
  5. Value = excess DALYs x one to three times world income per person.

Conditions: depressive disorders and anxiety disorders match Wittgens' depression
and anxiety; self-harm DALYs are paired with Wittgens' suicidality (thoughts or
attempts), a proxy. Drug use disorders are left out: Wittgens covers alcohol,
not drugs.

Two scenarios:
  central:  population shares from Ipsos 2023 (3% lesbian/gay, 4% bisexual);
            odds ratios at their point estimates.
  cautious: half those shares; odds ratios at the low end of their 95% intervals.

Run from the repository root:  python3 scripts/health_cost.py
"""
import pandas as pd

# World Bank, World Development Indicators (last updated 11 November 2026):
# NY.GDP.PCAP.CD and NY.GDP.MKTP.CD for the world (WLD), 2023, current US$.
WORLD_GDP_PER_PERSON_2023 = 13313.86
WORLD_GDP_2023 = 107_348_614_073_350

PAIRS = {  # GBD cause -> Wittgens condition
    "Depressive disorders": "depression",
    "Anxiety disorders": "anxiety",
    "Self-harm": "suicidality",
}
SCENARIOS = {
    "central": {"shares": {"lesbian_gay": 0.03, "bisexual": 0.04}, "ratio": "odds_ratio"},
    "cautious": {"shares": {"lesbian_gay": 0.015, "bisexual": 0.02}, "ratio": "ci_low"},
}

gbd = pd.read_csv("data/gbd_2023_world_totals.csv")
dalys = gbd[gbd["measure"] == "dalys"].set_index("cause")["world_number"]
odds = pd.read_csv("data/wittgens_2022_odds_ratios.csv").set_index(["condition", "group"])

rows = []
for scen, spec in SCENARIOS.items():
    shares = spec["shares"]
    het = 1 - sum(shares.values())
    for cause, cond in PAIRS.items():
        weighted = {g: s * odds.loc[(cond, g), spec["ratio"]] for g, s in shares.items()}
        step1 = sum(shares.values())
        step2 = sum(weighted.values()) / (sum(weighted.values()) + het)
        excess_share = step2 - step1
        excess = excess_share * dalys[cause]
        rows.append({
            "scenario": scen,
            "cause": cause,
            "lgb_share_of_population_pct": round(step1 * 100, 1),
            "lgb_share_of_dalys_pct": round(step2 * 100, 2),
            "excess_share_pct": round(excess_share * 100, 2),
            "world_dalys": int(dalys[cause]),
            "excess_dalys": round(excess),
            "value_1x_usd_bn": round(excess * WORLD_GDP_PER_PERSON_2023 / 1e9, 1),
            "value_3x_usd_bn": round(3 * excess * WORLD_GDP_PER_PERSON_2023 / 1e9, 1),
        })

out = pd.DataFrame(rows)
tot = out.groupby("scenario", sort=False)[["excess_dalys", "value_1x_usd_bn", "value_3x_usd_bn"]].sum().reset_index()
tot["cause"] = "Total"
tot["pct_world_gdp_1x"] = (tot["value_1x_usd_bn"] * 1e9 / WORLD_GDP_2023 * 100).round(2)
tot["pct_world_gdp_3x"] = (tot["value_3x_usd_bn"] * 1e9 / WORLD_GDP_2023 * 100).round(2)
out = pd.concat([out, tot], ignore_index=True)
out.to_csv("data/health_cost_scenarios.csv", index=False)
print(out.to_string(index=False))
