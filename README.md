# my-ra-skills

A small, portable collection of agent skills for research / data-analysis
workflows — dataset discovery, data fetching, chart building, and error
reporting. Structured after [johnsonice/RA-Skills](https://github.com/johnsonice/RA-Skills),
but built on public data sources so it works without any internal SDK.

## What's inside

| Skill | Purpose |
|---|---|
| `research-assistant` | Entry point / router — shared conventions, dispatches to the skills below |
| `data-catalog` | Turns a plain-English request into a concrete dataset + source, asks for confirmation when ambiguous |
| `data-fetch` | Fetches a data series from a public source (World Bank API by default) after the catalog step confirms it |
| `chart-builder` | Turns a fetched CSV into a static PNG chart via a reproducible Python script |
| `error-report` | Local, consent-based error logging — never sends anything over the network |

## Installing in Claude Code

This repo doubles as a Claude Code plugin marketplace. From an interactive
Claude Code session on your own machine:

```
/plugin marketplace add <your-github-username>/my-ra-skills
/plugin install my-ra-skills
```

## Using with GitHub Copilot (VS Code)

Copilot doesn't natively auto-load `SKILL.md` files the way Claude Code does.
`.github/copilot-instructions.md` in this repo is Copilot's supported
mechanism for repo-wide custom instructions — it points Copilot Chat at the
`skills/*/SKILL.md` files and tells it when to read each one. Just clone this
repo (or copy the `skills/` and `.github/` folders) into a project open in
VS Code with Copilot enabled, and Copilot Chat will pick up the instructions
automatically.

## Structure

```
my-ra-skills/
├── .claude-plugin/
│   ├── plugin.json        # Claude Code plugin manifest
│   └── marketplace.json   # Marketplace manifest (this repo = one plugin)
├── .github/
│   └── copilot-instructions.md
└── skills/
    ├── research-assistant/SKILL.md
    ├── data-catalog/SKILL.md
    ├── data-fetch/{SKILL.md, scripts/fetch_worldbank.py}
    ├── chart-builder/{SKILL.md, scripts/make_chart.py}
    └── error-report/SKILL.md
```

## Adapting it

- Swap the source in `data-fetch/scripts/fetch_worldbank.py` for whatever
  API/internal source you actually have access to at work.
- Edit `data-catalog/SKILL.md`'s alias table to match datasets you use often.
- Everything here is plain markdown + a couple of scripts — no Claude-Code-
  specific runtime is required to read or adapt it.
