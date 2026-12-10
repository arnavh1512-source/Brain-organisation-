# Checker test results

> FICTIONAL DEMO DATA. Graded against `tests/answer-key.md`.

## How the test was run
- **Script:** `python3 scripts/check_brain.py --today 2026-12-10`.
- **Skill:** `claude -p "/brain-check"` (Claude Code 2.1.341) in a **fresh session**, inside a copy of the repo that holds only `brain/`, `sources/`, `scripts/` and `.claude/`. It had **no `tests/` folder and no git history**, so it could not see the answer key. Tools allowed: Read, Grep, Glob, Write, and the checker script.
- Each version was run **once**. AI output varies from run to run, so another run could score differently.
- Raw logs: `logs/brain-check-v1-2026-12-10.md` and `logs/brain-check-v2-2026-12-10.md`. The skill's chat replies are in the matching `*-reply.txt` files.

## Score on the 8 planted problems

| # | Planted problem | Script | Skill v1 | Skill v2 |
|---|---|---|---|---|
| 1 | Halden start date differs across pages | n/a | Found | Found |
| 2 | Kestrel deal value differs from contract | n/a | Found | Found |
| 3 | Priya Nair has two job titles | n/a | Found | Found |
| 4 | Fact with no source line | Found | Found (via script) | Found (via script) |
| 5 | Orphan page (Lena Fischer) | Found | Found (via script) | Found (via script) |
| 6 | Decision with no date (DEC-05) | Found | Found (via script). Added "no date exists in the source, don't invent one" | Same |
| 7 | Stale "Last checked" | Found | Found (via script) | Found (via script) |
| 8 | "Kestral" vs "Kestrel" | n/a | Found (rated low) | Found (rated medium) |
| | **Total** | **4 of 4 in its scope** | **8 / 8** | **8 / 8** |

## Things it reported that were NOT planted

| Finding | v1 | v2 | Verdict |
|---|---|---|---|
| Creator Partnerships page cites the CSV for its client list, but the CSV has no unit column | Yes | Yes | **Real error** (my mistake in Part 1) |
| Sports Content Studio page cites the CSV for "Client: Halden FC"; same issue | Yes | Yes | **Real error** (my mistake) |
| Sports page says "under discussion"; source says "agreed in principle" | Yes | Yes | **Real error**, minor (my mistake) |
| DEC-05 "Reason:" rewords the time window and presents a separate note as the reason | Yes | Yes | **Real but debatable.** Treated as low. |
| Email of 2026-06-09 calls the Kestrel contract "new", but it was signed 2026-06-20 | Not sure | Not sure | **Real inconsistency** in my source files. "Not sure" was the right call. |
| Halden start date "first home match in August" vs 2026-08-01 | Not sure | Listed in the cross-page table, not raised | A planted trap. Neither run called it a conflict, so **no false alarm** either way. |
| D-004 has had no update since May (14-day rule) | Mentioned as a note | Listed under "Business risks" | A planted trap. Correctly **not** treated as a data error. |

**False alarms: 0 clear, 1 debatable** (the DEC-05 wording) in each run. The other extra findings were real mistakes I made while writing the data, which shows the checker working.

## What changed from v1 to v2 (one improvement round)

| Weakness seen in v1 | Change in v2 | Result in v2 |
|---|---|---|
| The totals in its own log did not add up (its breakdown listed 11 items for "the other 10" facts), and it then tried to edit the log after writing it | Keep a per-page tally, check that matched + findings + not sure = checked, and write the log once | Totals add up (65 + 8 + 0 = 73). No edit afterwards. |
| Misspelled client name rated **low** | Severity rule: a misspelled client or person name is **medium** because it breaks search | Rated medium |
| Business risks mixed into the notes | Separate "Business risks (not data errors)" section | 5 risks listed apart from the data errors |
| Cross-page checks happened by chance | An explicit cross-page table per person, client and deal | 17 rows of evidence that a reviewer can audit |
| (no v1 problem) | n/a | **Regression to watch:** v2 dropped the Halden start-date "not sure" that v1 raised |

## Honest limits
- **Recall did not change (8/8 both times).** The improvement shows in how reliable and readable the log is, not in detection. The test is likely too easy because **I wrote both the planted problems and the skill.** A fairer test would use problems planted by someone else.
- Only one run per version. Run it 3 to 5 times before trusting the numbers.
- 20 pages is tiny. Token cost and speed at real Brain size are not measured: [PLACEHOLDER].
- The "not reading tests/" protection came from removing the folder from the copy. In the real repo, `.claude/settings.json` denies reading `tests/`, but a determined tool call through Bash could still read it.

## After the test
The 4 real unplanned errors and the source inconsistency were fixed in the next commit and logged in `AI-MISTAKES.md`. The 8 planted problems were left in place on purpose.
