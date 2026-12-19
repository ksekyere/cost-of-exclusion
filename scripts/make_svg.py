"""Turn two CSV columns into a 1920x1080 SVG with two stroked polylines.

Usage:  python3 -I make_svg.py <input.csv> <output_dir>

Only the data lines are exported (no axes, grid, text) so they can be animated
in After Effects. Both lines share one scale. Straight segments, no smoothing.
Also writes ticks.json: pixel positions for axis labels, so labels built in
After Effects line up exactly with the lines.
"""
import csv
import json
import sys
from pathlib import Path

# --- Frame and plot area (matches the guides: x=240 left, y=900 bottom) ---
W, H = 1920, 1080
X0, X1 = 240, 1680      # left / right edge of plot area
Y_TOP, Y_BOT = 180, 900  # top / bottom edge of plot area

# --- Axis ranges (shared by both lines) ---
Y_MIN, Y_MAX = 1.0, 3.5  # index, 1960 = 1.0
Y_TICKS = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]

SERIES = {
    # column name: (stroke colour, stroke width)
    "other_110_countries": ("#E8E4DA", 6),
    "most_exclusion": ("#F28E2B", 6),
}


def load(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    years = [int(r["year"]) for r in rows]
    data = {}
    for col in SERIES:
        vals = []
        for r in rows:
            v = r[col].strip()
            vals.append(float(v) if v else None)  # None = missing year
        data[col] = vals
    return years, data


def main(csv_path, out_dir):
    years, data = load(csv_path)
    y_lo, y_hi = min(years), max(years)

    # Safety check: every plotted value must fit inside the axis range.
    for col, vals in data.items():
        for yr, v in zip(years, vals):
            if v is not None and not (Y_MIN <= v <= Y_MAX):
                raise SystemExit(f"{col} {yr}={v} is outside the axis range")

    def px(year):
        return X0 + (year - y_lo) / (y_hi - y_lo) * (X1 - X0)

    def py(value):
        return Y_BOT - (value - Y_MIN) / (Y_MAX - Y_MIN) * (Y_BOT - Y_TOP)

    paths = []
    for col, (colour, width) in SERIES.items():
        # Start a new sub-path (M) after any missing year so gaps stay gaps.
        d, pen_down = [], False
        for yr, v in zip(years, data[col]):
            if v is None:
                pen_down = False
                continue
            cmd = "L" if pen_down else "M"
            d.append(f"{cmd}{px(yr):.2f},{py(v):.2f}")
            pen_down = True
        paths.append(
            f'  <path id="{col}" d="{" ".join(d)}" fill="none" stroke="{colour}" '
            f'stroke-width="{width}" stroke-linecap="butt" stroke-linejoin="round"/>'
        )

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}">\n' + "\n".join(paths) + "\n</svg>\n"
    )

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "lines.svg").write_text(svg)

    ticks = {
        "plot_area": {"left": X0, "right": X1, "top": Y_TOP, "bottom": Y_BOT},
        "x_ticks": [
            {"year": yr, "x": round(px(yr), 2)}
            for yr in range(y_lo, y_hi + 1)
            if yr % 10 == 0 or yr == y_hi
        ],
        "y_ticks": [{"value": v, "y": round(py(v), 2)} for v in Y_TICKS],
        "end_points": {
            col: {
                "year": years[-1],
                "value": data[col][-1],
                "x": round(px(years[-1]), 2),
                "y": round(py(data[col][-1]), 2),
            }
            for col in SERIES
        },
    }
    (out / "ticks.json").write_text(json.dumps(ticks, indent=2))
    print(f"wrote {out/'lines.svg'} and {out/'ticks.json'}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
