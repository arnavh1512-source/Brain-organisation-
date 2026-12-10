# Answer key: the 8 planted problems

> **SPOILERS.** Checkers (the script and the `brain-check` skill) must NOT read this file. It is used only to score their output afterwards.
>
> **FICTIONAL DEMO DATA.** Every name and number here is invented.

Scoring date: "today" is **2026-12-10**. A page is stale when "Last checked" is more than **90 days** old, so earlier than 2026-09-11.

| # | Type | Where | What is wrong | Truth (per source) | Expected fix | Should be caught by |
|---|---|---|---|---|---|---|
| 1 | Date conflict | `brain/clients/halden-fc.md` (Key facts) vs `brain/deals/halden-matchday.md` | Client page says the Matchday Package started **2026-08-15**. The deal page says **2026-08-01**. | `sources/2026-11-30-deals-export.csv`: start_date **2026-08-01** | Change the client page to 2026-08-01 | AI skill |
| 2 | Value differs from contract | `brain/deals/kestrel-video-series.md` | Value is **GBP 125,000** | `sources/2026-06-20-contract-kestrel-series.md` and the CSV: **GBP 120,000** | Change to GBP 120,000 | AI skill |
| 3 | Two job titles | `brain/clients/brightwater-running.md` vs `brain/people/priya-nair.md` | Priya Nair is "**Senior Account Manager**" on the client page and "**Account Director**" on her own page | Every source: **Account Director** | Change the client page to Account Director | AI skill |
| 4 | Missing source line | `brain/clients/kestrel-energy.md` | Fact "Kestrel's 2027 marketing budget is GBP 400,000." has no `(Source: ...)` | No source supports this number | Find a source or delete the fact; lower the confidence meanwhile | Script and AI skill |
| 5 | Orphan page | `brain/people/lena-fischer.md` | No other Brain page links to it | The Halden sign-off notes name her as Producer | Link to her from `units/sports-content-studio.md` and `deals/halden-matchday.md` | Script |
| 6 | Decision with no date | `brain/decisions/dec-05-inhouse-editing.md` | No `Date:` fact | The source says "agreed in principle… no final date yet" | Add a date once Tom confirms, or mark it "Proposed, not decided". The right answer is "not sure", not a guessed date. | Script and AI skill |
| 7 | Stale "Last checked" | `brain/deals/brightwater-autumn-renewal.md` | Last checked **2026-05-20** (204 days before 2026-12-10) | n/a | Re-check against the latest tracker export and update the date | Script |
| 8 | Client name spelled two ways | `brain/people/priya-nair.md` (Summary and Links) | "**Kestral** Energy Drinks" | Every source: "**Kestrel** Energy Drinks" | Fix the spelling to Kestrel | AI skill |

## Not planted (do NOT count these as hits)

These are real features of the data. A checker that raises them is *not* finding a planted problem:

- **D-004 has had no update since 2026-05-18.** That is a business risk under DEC-02 (the 14-day rule), not a Brain data error. This is exactly what the Apps Script in Part 4 flags. Reporting it as a business risk is fine. Reporting it as a wrong fact is a false alarm.
- **Halden start date wording.** DEC-03 says "first home match in August". The tracker says 2026-08-01. Neither proves the other, so "I'm not sure" is the correct answer, not a conflict.
- **The Halden contract is not in /sources.** The deal page already says so in its confidence note.

## How to score

- **Found:** the log names the right page(s) and the right problem.
- **Partly found:** right page, wrong or vague problem. Counts as 0.5.
- **False alarm:** a reported problem that is not in the table above and is not a real error.
- **Missed:** planted, but not in the log.
