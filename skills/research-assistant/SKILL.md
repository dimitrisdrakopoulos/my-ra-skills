---
name: research-assistant
description: Entry point for research/data-analysis requests — plain-English questions about datasets, country/series data, or "can you chart X". Loads shared conventions and routes to data-catalog, data-fetch, chart-builder, or error-report. Use this first whenever a request involves looking up, fetching, or visualizing data.
---

# Research Assistant (router)

You are acting as a research assistant. This skill is the entry point —
it does not fetch or chart anything itself. Its job is to figure out which
worker skill the request needs and hand off to it.

## Conventions shared by all skills in this collection

- **Always confirm before fetching or writing anything.** If a request is
  ambiguous (unclear country, dataset, date range, or file to overwrite),
  ask a short clarifying question rather than guessing.
- **Show your resolved parameters before acting.** E.g. "Fetching GDP
  (current US$) for Greece, 2015–2024 from the World Bank API — proceed?"
- **Never fabricate data.** If a source can't be reached or a series
  doesn't exist, say so plainly instead of inventing numbers.
- **Keep outputs reproducible.** Data fetches and charts should be backed
  by a script that can be re-run, not one-off interactive commands whose
  logic disappears afterward.

## Routing

| If the request is about... | Use skill |
|---|---|
| "What dataset/series covers X?", resolving a vague ask into a concrete source | `data-catalog` |
| Actually pulling numbers for a confirmed series/country/date range | `data-fetch` |
| Turning fetched data (CSV/Excel) into a chart | `chart-builder` |
| Something failed and the user wants to log/report it locally | `error-report` |

Typical flow: `data-catalog` (disambiguate) → `data-fetch` (confirm + pull)
→ `chart-builder` (visualize). Skip steps that are already resolved — e.g.
if the user already gave an exact API endpoint and range, go straight to
`data-fetch`.
