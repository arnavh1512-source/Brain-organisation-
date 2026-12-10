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

## Steps
1. Run `python3 scripts/check_brain.py`. Copy its findings into your log under "Structural (script)".
2. For every page in `/brain` (skip files starting with `_`):
   - For each line under "Key facts", open the source file it names.
   - Decide: **matches**, **contradicts** (source says something different), **not in source** (source does not say it) or **unclear**.
3. Write `logs/brain-check-YYYY-MM-DD.md` (today's date) in the format below.
4. Reply with a 3-line summary: number of findings by severity, and the log path.

## Severity
- **high**: a wrong number, date, name or title that someone could act on.
- **medium**: an unsupported fact, missing link or stale check.
- **low**: wording or formatting.

## Log format
```
# Brain check: YYYY-MM-DD
> FICTIONAL DEMO DATA. Made by the brain-check skill.

## Structural (script)
<paste script table>

## Facts vs sources
| # | Problem | Page(s) | Source file(s) | Page says | Source says | Severity | Proposed fix | Sure? |
|---|---|---|---|---|---|---|---|---|

## I'm not sure
| # | Page | Fact | Why unclear | What would settle it |
|---|---|---|---|---|

## Checked and fine
<count of facts that matched>
```
