---
name: data-fetch
description: Fetches a confirmed data series (indicator + country/group + date range already resolved, typically by data-catalog) and saves it as CSV. Use once parameters are exact — this skill does not disambiguate, it fetches.
---

# Data Fetch

Pulls a confirmed series and saves it locally as CSV. Assumes the indicator
code, country/group code, and date range are already exact (see
`data-catalog` if they aren't yet).

## Before fetching

State exactly what you're about to fetch and where it will be saved, e.g.:

> Fetching `NY.GDP.MKTP.CD` for `GR`, 2015–2024, from the World Bank API →
> saving to `./data/gr_gdp_2015_2024.csv`. Proceed?

Only run the fetch after the user confirms, unless they already specified
every detail (indicator, country, range, output path) unambiguously.

## How to fetch

Use `scripts/fetch_worldbank.py` — it hits the public World Bank API (no
key required):

```
python scripts/fetch_worldbank.py --indicator NY.GDP.MKTP.CD --country GR \
    --start 2015 --end 2024 --out ./data/gr_gdp_2015_2024.csv
```

This only covers World Bank indicators out of the box. If the user needs a
different source (FRED, Eurostat, an internal API at their workplace),
write an equivalent script following the same pattern — accept explicit
CLI args, print what it's about to call, fail loudly instead of silently
returning partial data, and always write a CSV with clear column headers.

## After fetching

- Report how many rows came back and the actual date range covered — the
  API may not have data for every year requested; say so if rows are
  missing rather than treating gaps as zero.
- If the fetch fails (network, bad code, no data), report the exact error
  and offer to log it via `error-report` rather than retrying silently in
  a loop.
