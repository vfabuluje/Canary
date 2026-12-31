# 0026 — Quarterly refresh

**Date:** 2026-12-31
**Status:** Accepted (owner's choice: "Canary should be updating every quarter")

## Decision
A launchd job on the owner's Mac runs `infra/quarterly_refresh.sh` every Monday. When the FDIC has a newer quarter with at least 97% as many banks as the quarter before, it downloads the data, rebuilds the warehouse, re-scores every bank with the **same frozen model**, exports the dashboard, and pushes to `main`, which updates the live site. This includes a standing yes for its `dbt build` and its push.

It publishes only if all of these hold: every dbt test passes or only warns, `python -m canary.refresh verify` finds no problem (newer quarter, no lost banks, about 2% flagged, ranks similar to last quarter, the 2016-2024 results unchanged, the same set of reports), and the whole test suite passes. Otherwise the live site stays as it was and a Mac notification names the step.

It never retrains or re-evaluates the model and never calls the Claude API, so it costs only a few cents of Athena.

## Written reports stay as published
The FDIC keeps revising past filings. After the Q3 2026 pull, 67 of the 100 written reports no longer matched the revised data (Q2 2026 went from 4,313 to 4,314 banks, which moved most ranks by one). Rewriting them costs Claude API money every quarter. So when a report no longer checks, the export keeps the already published, already checked version, and updates only the outcome, failure date and headline if the bank has failed since. The page shows the bank's newer rank above the report. A report with no published version still has to pass the check.

## Alternatives
- **GitHub Actions:** runs with the Mac off, but needs AWS keys stored in a public repo's secrets and the 220 MB of local raw data rebuilt each time. Worth revisiting if the Mac stops being reliable.
- **Rewrite the reports each quarter:** needs the owner's yes on cost each time; not automatic.

## Limits
- The Mac must be on and awake at some point after the quarter's data is out.
- Row counts in the docs are updated by hand.
