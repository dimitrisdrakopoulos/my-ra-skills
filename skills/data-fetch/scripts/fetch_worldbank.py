#!/usr/bin/env python3
"""Fetch a single indicator/country series from the public World Bank API."""
import argparse
import csv
import sys
import urllib.request
import json

API_URL = "https://api.worldbank.org/v2/country/{country}/indicator/{indicator}"


def fetch(indicator: str, country: str, start: int, end: int) -> list[dict]:
    url = f"{API_URL.format(country=country, indicator=indicator)}?format=json&date={start}:{end}&per_page=1000"
    with urllib.request.urlopen(url, timeout=30) as resp:
        payload = json.load(resp)

    if not isinstance(payload, list) or len(payload) < 2 or payload[1] is None:
        raise RuntimeError(f"No data returned for {indicator}/{country} ({start}-{end}). Raw response: {payload}")

    return [
        {"country": row["country"]["value"], "countryiso3code": row["countryiso3code"],
         "indicator": row["indicator"]["value"], "date": row["date"], "value": row["value"]}
        for row in payload[1]
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--indicator", required=True, help="World Bank indicator code, e.g. NY.GDP.MKTP.CD")
    parser.add_argument("--country", required=True, help="ISO2/ISO3 country code, e.g. GR")
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--out", required=True, help="Output CSV path")
    args = parser.parse_args()

    print(f"Fetching {args.indicator} for {args.country}, {args.start}-{args.end} from the World Bank API...")
    try:
        rows = fetch(args.indicator, args.country, args.start, args.end)
    except Exception as exc:
        print(f"Fetch failed: {exc}", file=sys.stderr)
        sys.exit(1)

    rows.sort(key=lambda r: r["date"])
    with open(args.out, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["country", "countryiso3code", "indicator", "date", "value"])
        writer.writeheader()
        writer.writerows(rows)

    have_values = sum(1 for r in rows if r["value"] is not None)
    print(f"Wrote {len(rows)} rows ({have_values} with a non-null value) to {args.out}")


if __name__ == "__main__":
    main()
