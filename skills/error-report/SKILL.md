---
name: error-report
description: Logs a failure (a fetch that errored, a chart that didn't render, an unexpected result) to a local file, only with the user's explicit consent. Never sends anything over the network. Use when a request in this skill set fails and the user wants a record of it.
---

# Error Report

A purely local, consent-based log — nothing here ever leaves the machine.

## Process

1. Ask the user explicitly: "Want me to log this failure locally?" Don't
   log anything without a yes.
2. If yes, append one line to `./ra-skills-error-log.jsonl` (create it if
   missing) with: timestamp, which skill/step failed, the exact error
   message, and the parameters that were in play (indicator/country/range,
   file paths, etc.) — no personal data beyond what's already in those
   parameters.
3. Confirm what was written and where, so the user can open and inspect
   the file themselves.

## What this skill deliberately does not do

- No network calls, ever — this is local-only by design.
- No automatic retries or "fix and resubmit" loops — it records the
  failure, it doesn't try to work around it.
- No logging without being asked first, even if a failure just happened.
