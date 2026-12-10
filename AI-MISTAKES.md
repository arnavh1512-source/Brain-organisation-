# AI mistakes log

Real mistakes only, made by me (the human), Claude, or any other tool while building this project. Never padded.

| Date | Tool | What went wrong | How it was caught | How it was fixed |
|---|---|---|---|---|
| 2026-12-10 | Claude (building Part 1) | Wrote on `brain/people/daniel-brooks.md` that Daniel *added* the "last update" column. The source only says he *will* add it. This was an unplanned ninth problem that would have skewed the checker test. | Claude re-read the page against `sources/2026-03-04-notes-pipeline-review.md` right after committing. | Reworded the fact to "Given the action to add... due 2026-03-11". |
| 2026-12-10 | Claude (building Part 1) | Both unit pages cited the deals CSV for their client lists, but the CSV has no "unit" column, so the cited file did not support the fact. | `brain-check` skill v1 and v2 (fresh session) flagged "wrong source cited". | Cited the contracts and sign-off notes instead. Lowered the Sports page confidence to medium. |
| 2026-12-10 | Claude (building Part 1) | The Sports Content Studio page said in-house editing was "under discussion"; the source says "agreed in principle". DEC-05 also presented a separate note as the "Reason". | `brain-check` skill v1 and v2. | Reworded both to match the source. |
| 2026-12-10 | Claude (building Part 1) | Source email of 2026-06-09 called the Kestrel contract "new", but the contract summary says it was signed 2026-06-20. | `brain-check` skill raised it as "I'm not sure", which was the right call. | Changed the email to "the contract we are about to sign". |
| 2026-12-10 | Claude (headless, brain-check v1 run) | Its own log had a fact breakdown that did not add up. It then tried to edit the log afterwards and the edit was blocked. | The skill said so itself in its reply; confirmed by reading the log. | Skill v2 requires a per-page tally that must add up, and a single write. Fixed in the v2 run. |
