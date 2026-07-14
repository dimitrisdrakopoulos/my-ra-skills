# Copilot instructions for this repo

This repo bundles research-assistant "skills" as plain markdown files under
`skills/*/SKILL.md`. Copilot doesn't auto-discover them the way Claude Code
does, so read this file as the pointer.

When a request in this workspace involves looking up, fetching, or
visualizing data, **read the relevant `SKILL.md` file(s) before acting**,
and follow the process described in them:

- Vague request about a dataset/country/series → read `skills/data-catalog/SKILL.md`
  first to resolve it to an exact indicator + country + range.
- Confirmed request to pull actual numbers → read `skills/data-fetch/SKILL.md`
  and use `skills/data-fetch/scripts/fetch_worldbank.py`.
- Request to plot/chart a CSV → read `skills/chart-builder/SKILL.md` and use
  `skills/chart-builder/scripts/make_chart.py`.
- A fetch or chart failed and the user wants it logged → read
  `skills/error-report/SKILL.md`.
- For overall conventions (always confirm before fetching, never fabricate
  data, keep outputs reproducible) read `skills/research-assistant/SKILL.md`.

Always state the resolved parameters (indicator code, country code, date
range, output path) before running a script, and wait for confirmation
unless the user already gave every detail unambiguously in one message.
