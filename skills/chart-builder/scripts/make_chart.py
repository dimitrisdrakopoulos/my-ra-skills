#!/usr/bin/env python3
"""Turn a CSV column pair into a static line chart PNG."""
import argparse
import sys

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", required=True, help="Input CSV path")
    parser.add_argument("--x", required=True, help="Column to use for the x-axis")
    parser.add_argument("--y", required=True, help="Column to use for the y-axis")
    parser.add_argument("--title", default="")
    parser.add_argument("--out", required=True, help="Output PNG path")
    args = parser.parse_args()

    df = pd.read_csv(args.csv)
    for col in (args.x, args.y):
        if col not in df.columns:
            print(f"Column '{col}' not found. Available columns: {list(df.columns)}", file=sys.stderr)
            sys.exit(1)

    missing = df[args.y].isna().sum()
    if missing:
        print(f"Warning: {missing} row(s) have a missing '{args.y}' value; they will show as gaps.", file=sys.stderr)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(df[args.x], df[args.y], marker="o")
    ax.set_xlabel(args.x)
    ax.set_ylabel(args.y)
    if args.title:
        ax.set_title(args.title)
    fig.tight_layout()
    fig.savefig(args.out, dpi=150)

    print(f"Wrote chart to {args.out} ({len(df)} rows plotted, {missing} missing)")


if __name__ == "__main__":
    main()
