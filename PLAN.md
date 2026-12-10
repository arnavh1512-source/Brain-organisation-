# PLAN — Mini Brain demo (Northwind Media)

> **All data in this project is FICTIONAL.** "Northwind Media" and every client, person, deal, number and email are invented for this demo. Nothing comes from a real company.

Status: **draft, waiting for your OK.** Nothing else is built yet.

## Goal

A small, working proof for an AI Specialist role: a shared "Brain" of company facts, a checker that catches bad facts, reusable prompts and skills, one safe Google Workspace automation, and the docs needed to hand it over. Target: about one week of work, quality over quantity.

## Ground rules (from your brief)

- Fictional data only, with a FICTIONAL banner on every file.
- No invented results, time saved or usage. Anything you haven't measured stays `[PLACEHOLDER]`.
- No secrets in the repo. `.env` is git-ignored, and `.env.example` lists the key names only.
- `AI-MISTAKES.md` logs only real mistakes, as they happen. It starts empty.
- Small commits. One branch and one pull request per part.

## Repo layout

```
PLAN.md  README.md  AI-MISTAKES.md  .env.example  .gitignore
brain/
  clients/      3 pages
  people/       5 pages
  deals/        4 pages
  decisions/    6 pages
  units/        2 pages (business units)
  _template.md  the shared page structure
sources/        10 fake documents (.md emails and notes, .csv export)
tests/
  answer-key.md           the 8 planted problems (the checker must not read this)
  prompts/                sample inputs and expected outputs for Part 3
scripts/
  check_brain.py          structural checker, Python standard library only
.claude/skills/
  brain-check/SKILL.md
  new-deal-page/SKILL.md
prompts/
  meeting-notes-to-brain.md
  weekly-report.md
apps-script/
  deals-tracker.gs   appsscript.json   sample-deals.csv
guides/          one page per tool (3)
docs/
  gemini-vs-claude.md  confidentiality.md  handover.md  weekly-update-template.md
logs/            checker output
```

## Page structure (every Brain page)

```
# <Name>                      (FICTIONAL)
Type: client | person | deal | decision | unit
## Summary
## Key facts                  one fact per line, each with (Source: sources/<file>)
## Links                      [[other pages]]
## Source                     list of source files
Last checked: YYYY-MM-DD
Confidence: high | medium | low, plus a one-line reason
```

## The 8 planted problems

Planted on purpose, listed only in `tests/answer-key.md`:

| # | Problem | Who should catch it |
|---|---|---|
| 1 | A deal start date differs between the deal page and the client page | AI skill |
| 2 | A deal value on its page differs from the contract in /sources | AI skill |
| 3 | A person has two different job titles on two pages | AI skill |
| 4 | A key fact has no Source line | Script and skill |
| 5 | An orphan page that no other page links to | Script |
| 6 | A decision page with no date | Script and skill |
| 7 | A stale "Last checked" date (more than 90 days old) | Script |
| 8 | A client name spelled two ways | AI skill |

## Parts (one branch and one PR each)

1. **`part-1-brain`**: page template, 20 Brain pages, 10 sources, answer key.
2. **`part-2-checker`**
   - `python scripts/check_brain.py` runs one command, needs no AI and no installs. It checks for missing sources, broken links, orphan pages, stale dates and missing decision dates, then writes `logs/structural-YYYY-MM-DD.md`.
   - The `brain-check` skill compares every fact with its source. It writes `logs/brain-check-YYYY-MM-DD.md` with: problem, pages and files, severity, proposed fix. When a source is unclear it must say "I'm not sure", never guess.
   - **Fair test:** the skill runs in a fresh session that cannot read `tests/`. I then score it against the answer key (found, false alarms, missed), improve the skill once, re-run it, and record both runs in `tests/results.md`.
3. **`part-3-tools`**: the meeting-notes prompt, the weekly-report prompt (the time-saved field is left for the user to fill in) and the `new-deal-page` skill. Each tool gets a guide and test cases.
4. **`part-4-apps-script`**: the deals-tracker script. It flags deals with no update in 14 days and creates **Gmail drafts only, never sends**. Includes click-by-click setup, fake test data, and the permission scopes explained and kept to a minimum.
5. **`part-5-gemini-vs-claude`**: 3 real tasks with exact prompts and a scoring table, every result left as `[PLACEHOLDER]`.
6. **`part-6-safety-handover`**: the confidentiality policy, the handover guide with a 30-minute training outline, and the weekly update template. Its example uses `[PLACEHOLDER]` until you give me real numbers.
7. **Finish** (inside part 6, or a final `part-7-readme` PR): README, your manual to-do list, and 10 interview questions.

## Honest limits (to be stated in the README)

- I wrote both the planted problems and the checker, so the test is biased toward a pass. The fresh-session rule reduces the bias but cannot remove it. A stronger test would be problems planted by someone else.
- The skill runs inside Claude Code. It is not a hosted service.
- I cannot run the Apps Script or the Gemini tests for you. Both need your accounts.

## Questions for you

1. **GitHub:** which repo should I push to? This folder is not a git repo yet, and I need a remote for the branches and pull requests. Should I create one (public or private), or use an existing one?
2. **Language:** is Python (standard library only) fine for the checker script?
3. **API keys:** the skills run inside Claude Code, so no key is needed. Should I also add an optional script that calls the Claude and Gemini APIs (keys in `.env`)? My suggestion: **no**, to keep it small.
4. **Stale threshold:** is 90 days right for "Last checked"?
5. **"Who to ask"** in the guides: your name, or `[PLACEHOLDER: owner]`?
6. **Answer key:** is it fine to keep it in the repo, with the checker barred from reading `tests/`? The alternative is to keep it out of git.
