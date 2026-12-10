---
name: brain-check
description: Check every fact in the Northwind Media Brain (/brain) against its source files (/sources) and write a findings log to /logs. Use when someone asks to check, audit, verify or fact-check the Brain.
---

# Brain check

You check the Brain for wrong, unsupported or out-of-date facts. You **report**. You never edit Brain pages.

All data in this repo is fictional demo data.

## Rules
- **Never guess.** If a source is unclear, incomplete or could be read two ways, write **"I'm not sure"** and say what would settle it.
- Only use files in `/brain` and `/sources`. **Do not open `/tests`**: it holds the answer key used to grade you.
- Quote the exact words from the page and from the source for every finding.
- One finding per problem. Do not repeat the same problem.
- A reworded fact that keeps the same meaning is **fine**. Do not report it.
- Keep **data errors** (the Brain is wrong) apart from **business risks** (the Brain is right, but the situation needs action, e.g. a deal past the 14-day follow-up rule).
- Write the log **once**, at the end, in a single write. Do not edit it afterwards.

## Steps
1. Run `python3 scripts/check_brain.py`. Copy its findings into your log under "Structural (script)".
2. For every page in `/brain` (skip files starting with `_`):
   - For each line under "Key facts", open the source file it names.
   - Decide: **matches**, **contradicts** (source says something different), **not in source** (source does not say it) or **unclear**.
   - "Matches" means the **cited** file supports it. If a different source supports it but the cited one does not, report "wrong source cited".
   - Keep a tally per page: facts checked, matched, findings, not sure.
3. **Cross-page pass.** Build a small table of every person, client and deal that appears on more than one page. For each, list how its name is spelled, job title, values and dates on every page. Report any disagreement, even if each page looks fine on its own.
4. Work out the totals **from your per-page tally**. Check that matched + findings + not sure = facts checked before you write them.
5. Write `logs/brain-check-YYYY-MM-DD.md` (today's date) in the format below.
6. Reply with a 3-line summary: number of findings by severity, and the log path.

## Severity
- **high**: a wrong number, date, name or title that someone could act on.
- **medium**: an unsupported fact, wrong source cited, a misspelled name of a client or person (breaks search and matching), a missing link or a stale check.
- **low**: wording that changes meaning only slightly, or formatting.

## Log format
```
# Brain check: YYYY-MM-DD
> FICTIONAL DEMO DATA. Made by the brain-check skill.

## Structural (script)
<paste script table>

## Facts vs sources
| # | Problem | Page(s) | Source file(s) | Page says | Source says | Severity | Proposed fix | Sure? |
|---|---|---|---|---|---|---|---|---|

## Cross-page consistency
| Entity | Field | Values seen (page: value) | Consistent? |
|---|---|---|---|

## Business risks (not data errors)
| # | What | Where | Why it matters |
|---|---|---|---|

## I'm not sure
| # | Page | Fact | Why unclear | What would settle it |
|---|---|---|---|---|

## Tally
| Page | Facts checked | Matched | Findings | Not sure |
|---|---|---|---|---|
| **Total** | | | | |
```
