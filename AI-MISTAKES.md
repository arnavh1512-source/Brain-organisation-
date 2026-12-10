# AI mistakes log

Real mistakes only, made by me (the human), Claude, or any other tool while building this project. Never padded.

| Date | Tool | What went wrong | How it was caught | How it was fixed |
|---|---|---|---|---|
| 2026-12-10 | Claude (building Part 1) | Wrote on `brain/people/daniel-brooks.md` that Daniel *added* the "last update" column. The source only says he *will* add it. This was an unplanned ninth problem that would have skewed the checker test. | Claude re-read the page against `sources/2026-03-04-notes-pipeline-review.md` right after committing. | Reworded the fact to "Given the action to add... due 2026-03-11". |
