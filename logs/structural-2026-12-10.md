# Structural check: 2026-12-10

> FICTIONAL DEMO DATA. Made by `scripts/check_brain.py` (no AI).

Pages checked: 20. Stale limit: 90 days. Problems found: 4.

| # | Severity | Check | Page | Problem | Proposed fix |
|---|---|---|---|---|---|
| 1 | high | missing source | `brain/clients/kestrel-energy.md` | Fact has no source: `Kestrel's 2027 marketing budget is GBP 400,000.` | Add (Source: sources/<file>) or remove the fact |
| 2 | medium | stale | `brain/deals/brightwater-autumn-renewal.md` | Last checked 2026-05-20 (204 days ago, limit 90) | Re-check the page against its sources and update the date |
| 3 | high | decision has no date | `brain/decisions/dec-05-inhouse-editing.md` | No '- Date: YYYY-MM-DD' fact | Add the date from the source, or mark the decision as not final |
| 4 | medium | orphan page | `brain/people/lena-fischer.md` | No other Brain page links here | Link to it from a related page |
