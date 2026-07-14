---
name: chart-builder
description: Turns a CSV (typically produced by data-fetch) into a static PNG chart via a reproducible Python script. Use whenever the user asks to plot, chart, or visualize data that's already in a CSV/Excel file.
---

# Chart Builder

Produces a static PNG chart from tabular data, via a script the user can
re-run rather than a one-off interactive plot.

## Before charting

Confirm: input file, which column is the x-axis vs. value, chart type
(line is the default for a time series), and the output path. If the CSV
has an obvious single time column (e.g. `date`) and a single value column,
you can infer these without asking; state the inference instead of asking
when it's this clear.

## How to chart

Use `scripts/make_chart.py`:

```
python scripts/make_chart.py --csv ./data/gr_gdp_2015_2024.csv \
    --x date --y value --title "Greece GDP, 2015-2024" \
    --out ./charts/gr_gdp_2015_2024.png
```

Requires `matplotlib` and `pandas` (`pip install matplotlib pandas`).

## After charting

Report the output path and a one-line description of what the chart shows
(axis units, range, any missing points). If the CSV has gaps, don't
silently interpolate — either say the gap exists or ask whether to
interpolate first.
