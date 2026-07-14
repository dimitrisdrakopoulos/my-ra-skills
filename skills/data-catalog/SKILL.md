---
name: data-catalog
description: Resolves a plain-English data request ("Greece GDP", "unemployment in the euro area") into a concrete dataset/indicator code, country/group code, and source. Use before data-fetch whenever the series, country, or source isn't already an exact, unambiguous identifier.
---

# Data Catalog

Turns a vague request into an exact, fetchable identifier. Does not fetch
any data itself — hands off to `data-fetch` once resolved.

## Process

1. **Identify the indicator.** Match the user's phrase against the alias
   table below. If nothing matches closely, ask what specifically they
   want (don't guess a random related indicator).
2. **Identify the country/group.** Resolve names, adjectives, and regional
   groups to ISO codes (e.g. "Greece" → `GR`, "euro area" → `EMU`,
   "the Nordics" → ask which countries count, since there's no single
   standard code for that grouping).
3. **Identify the date range.** Default to the last 10 years if the user
   doesn't give one — state this default explicitly rather than silently
   assuming it.
4. **Confirm before handing off.** Show the resolved indicator code,
   country/group code(s), source, and date range in one line, and only
   proceed to `data-fetch` after the user confirms (or immediately if they
   already gave you all four unambiguously in the same message).

## Alias table (extend this as you use it)

| User says | Indicator code | Source |
|---|---|---|
| GDP, GDP (current) | `NY.GDP.MKTP.CD` | World Bank |
| GDP per capita | `NY.GDP.PCAP.CD` | World Bank |
| inflation, CPI | `FP.CPI.TOTL.ZG` | World Bank |
| unemployment rate | `SL.UEM.TOTL.ZS` | World Bank |
| population | `SP.POP.TOTL` | World Bank |

This starter table only covers World Bank indicators reachable via the
public API in `data-fetch`. Add rows here (and a matching fetch path in
`data-fetch`) as you bring in other sources — FRED, Eurostat, IMF's public
API, or an internal source you have access to at work.

## Ambiguity examples worth asking about

- "Growth" — GDP growth (%) vs. GDP level vs. population growth are all
  plausible; ask which.
- A country name that maps to multiple codes in different sources (rare,
  but check when a source-specific code table has near-duplicates).
- A relative date like "last year" — resolve it to an explicit year before
  handing off, don't pass "last year" through as a literal parameter.
