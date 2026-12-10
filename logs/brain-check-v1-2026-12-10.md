# Brain check: 2026-12-10
> FICTIONAL DEMO DATA. Made by the brain-check skill.

## Structural (script)
Output of `python3 scripts/check_brain.py`. 20 pages checked, 90-day stale limit, 4 problems found.

| # | Severity | Check | Page | Problem | Proposed fix |
|---|---|---|---|---|---|
| 1 | high | missing source | `brain/clients/kestrel-energy.md` | Fact has no source: `Kestrel's 2027 marketing budget is GBP 400,000.` | Add (Source: sources/<file>) or remove the fact |
| 2 | medium | stale | `brain/deals/brightwater-autumn-renewal.md` | Last checked 2026-05-20 (204 days ago, limit 90) | Re-check the page against its sources and update the date |
| 3 | high | decision has no date | `brain/decisions/dec-05-inhouse-editing.md` | No '- Date: YYYY-MM-DD' fact | Add the date from the source, or mark the decision as not final |
| 4 | medium | orphan page | `brain/people/lena-fischer.md` | No other Brain page links here | Link to it from a related page |

Notes on the script findings (not counted again below):
- #1: No file in `/sources` mentions a Kestrel 2027 budget. Remove the fact unless someone can supply a source.
- #2: In `sources/2026-11-30-deals-export.csv`, D-004 has `last_update` = `2026-05-18`. That is well past the 14-day follow-up rule (DEC-02), so the page's "waiting for an answer" status may be out of date.
- #3: The source gives no date for a final decision: "Moving video editing in-house: agreed in principle. Tom to confirm after the August trial. No final date yet." The page should say the decision is not final rather than get a made-up date.
- #4: Good places to link from are `brain/deals/halden-matchday.md` and `brain/units/sports-content-studio.md`.

## Facts vs sources
| # | Problem | Page(s) | Source file(s) | Page says | Source says | Severity | Proposed fix | Sure? |
|---|---|---|---|---|---|---|---|---|
| 1 | Wrong deal value | `brain/deals/kestrel-video-series.md` | `sources/2026-06-20-contract-kestrel-series.md`, `sources/2026-11-30-deals-export.csv` | "Value: GBP 125,000." | Contract: "Fee \| GBP 120,000"; tracker: `D-002,...,120000` | high | Change to "Value: GBP 120,000." | Yes. The contract and the tracker agree. |
| 2 | Wrong job title (other pages disagree too) | `brain/clients/brightwater-running.md` | `sources/2026-05-18-email-brightwater-renewal.md` | "Account lead: Priya Nair, Senior Account Manager." | "Priya Nair / Account Director, Northwind Media" (the contract also says "Priya Nair, Account Director") | high | Change to "Account Director". This matches `people/priya-nair.md` and `clients/kestrel-energy.md`. | Yes |
| 3 | Wrong start date (deal page disagrees too) | `brain/clients/halden-fc.md` | `sources/2026-11-30-deals-export.csv` | "Matchday Package started on 2026-08-15." | `D-003,Halden FC Matchday Package,...,84000,2026-08-01,...` | high | Change to 2026-08-01 so it matches `deals/halden-matchday.md`. | Yes |
| 4 | Cited source does not support the fact | `brain/units/creator-partnerships.md` | `sources/2026-11-30-deals-export.csv` (cited); `sources/2026-03-01-contract-brightwater-spring.md`, `sources/2026-06-20-contract-kestrel-series.md` (supporting) | "Clients: Brightwater Running Co. and Kestrel Energy Drinks." (Source: deals-export.csv) | The CSV has no unit column. The contracts say "Northwind Media (Creator Partnerships unit) and Brightwater Running Co." and "Northwind Media (Creator Partnerships unit) and Kestrel Energy Drinks". | medium | Cite the two contracts in place of the CSV. | Yes |
| 5 | Cited source does not support the fact | `brain/units/sports-content-studio.md` | `sources/2026-11-30-deals-export.csv` | "Client: Halden FC." (Source: deals-export.csv) | The CSV has no unit column: `D-003,Halden FC Matchday Package,Halden FC,Tom Reyes,...`. The Halden sign-off notes only imply the unit, through "Tom Reyes (Head of Sports Content Studio)". | medium | Cite `sources/2026-07-15-notes-halden-signoff.md` and say the link is through Tom Reyes, or add a source that names the unit outright. | Yes |
| 6 | Understates the status (DEC-05 disagrees too) | `brain/units/sports-content-studio.md` | `sources/2026-07-15-notes-halden-signoff.md` | "Moving video editing in-house is under discussion." | "Moving video editing in-house: agreed in principle. Tom to confirm after the August trial." | low | Change to "agreed in principle; Tom Reyes to confirm after the August trial." | Yes |
| 7 | Time period reworded inaccurately | `brain/decisions/dec-05-inhouse-editing.md` | `sources/2026-07-15-notes-halden-signoff.md` | "freelance editors were slow in the two months before July 2026." | "Our freelance editors were slow in the last two months." (notes dated 2026-07-15) | low | Change to "in the two months before 2026-07-15" or quote the source. | Yes |
| 8 | Client name misspelled | `brain/people/priya-nair.md` | n/a (spelling) | "Kestral Energy Drinks" (summary and link text) | All sources say "Kestrel Energy Drinks" | low | Correct the spelling to "Kestrel". | Yes |

## I'm not sure
| # | Page | Fact | Why unclear | What would settle it |
|---|---|---|---|---|
| 1 | `brain/deals/halden-matchday.md` | "Start date: 2026-08-01." | It matches the tracker (`2026-08-01`). But the sign-off notes say "Start from the first home match in August. Contract dates to follow." The page itself says "The signed contract is not in /sources". 2026-08-01 may be a placeholder and not the first home match. | The signed Halden contract, or Halden FC's 2026-27 fixture list. |
| 2 | `brain/decisions/dec-06-client-data-ai.md` (also `clients/kestrel-energy.md`) | "Prompted by the confidentiality clause in the Kestrel contract." | The fact matches the email of 2026-06-09: "the new Kestrel Energy Drinks contract has a confidentiality clause". But the contract was only "Signed: 2026-06-20", 11 days later. The email may mean a draft contract, or one of the two dates may be wrong. | Confirmation from Maya Okafor, or the Kestrel contract's draft and negotiation history. |

## Checked and fine
63 of 73 sourced "Key facts" lines matched their sources. The other 10 are: 8 findings above, 1 script finding (the unsourced Kestrel budget) and 2 "not sure" items. Note that "Key facts" holds 74 lines in total; the 74th is DEC-06's "Prompted by…" line, which matched its source and is also not-sure item 2.
