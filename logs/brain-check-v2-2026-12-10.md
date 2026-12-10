# Brain check: 2026-12-10
> FICTIONAL DEMO DATA. Made by the brain-check skill.

## Structural (script)
Output of `python3 scripts/check_brain.py` (20 pages checked, 4 problems). The script also wrote `logs/structural-2026-12-10.md`.

| # | Severity | Check | Page | Problem | Proposed fix |
|---|---|---|---|---|---|
| S1 | high | missing source | `brain/clients/kestrel-energy.md` | Fact has no source: `Kestrel's 2027 marketing budget is GBP 400,000.` | Add (Source: sources/<file>) or remove the fact |
| S2 | medium | stale | `brain/deals/brightwater-autumn-renewal.md` | Last checked 2026-05-20 (204 days ago, limit 90) | Re-check the page against its sources and update the date |
| S3 | high | decision has no date | `brain/decisions/dec-05-inhouse-editing.md` | No '- Date: YYYY-MM-DD' fact | Add the date from the source, or mark the decision as not final |
| S4 | medium | orphan page | `brain/people/lena-fischer.md` | No other Brain page links here | Link to it from a related page |

Manual note on S1: no file in `/sources` mentions a Kestrel 2027 budget or GBP 400,000, so the fact is **not in source** anywhere. It is counted once, here, and not repeated below.
Manual note on S3: the source (`2026-07-15-notes-halden-signoff.md`) says "No final date yet", so no date can be added. Mark the decision as not final instead.

## Facts vs sources
| # | Problem | Page(s) | Source file(s) | Page says | Source says | Severity | Proposed fix | Sure? |
|---|---|---|---|---|---|---|---|---|
| 1 | Contradicts: wrong job title | brain/clients/brightwater-running.md | sources/2026-05-18-email-brightwater-renewal.md | "Account lead: Priya Nair, Senior Account Manager." | "Priya Nair / Account Director, Northwind Media" | high | Change to "Priya Nair, Account Director" | Yes |
| 2 | Contradicts: wrong start date | brain/clients/halden-fc.md | sources/2026-11-30-deals-export.csv | "Matchday Package started on 2026-08-15." | `D-003,Halden FC Matchday Package,...,84000,2026-08-01,...` (start_date 2026-08-01) | high | Change to 2026-08-01 | Yes |
| 3 | Contradicts: wrong deal value | brain/deals/kestrel-video-series.md | sources/2026-06-20-contract-kestrel-series.md | "Value: GBP 125,000." | "Fee \| GBP 120,000" (CSV also says `120000`) | high | Change to GBP 120,000 | Yes |
| 4 | Wrong source cited | brain/units/creator-partnerships.md | sources/2026-11-30-deals-export.csv (cited); sources/2026-03-01-contract-brightwater-spring.md and sources/2026-06-20-contract-kestrel-series.md (actually support it) | "Clients: Brightwater Running Co. and Kestrel Energy Drinks. (Source: sources/2026-11-30-deals-export.csv)" | CSV has no unit column (`deal_id,deal_name,client,owner,stage,value_gbp,start_date,last_update`). The contracts say "Parties: Northwind Media (Creator Partnerships unit) and Brightwater Running Co." / "... and Kestrel Energy Drinks" | medium | Cite the two contract files | Yes |
| 5 | Not in cited source | brain/units/sports-content-studio.md | sources/2026-11-30-deals-export.csv | "Client: Halden FC. (Source: sources/2026-11-30-deals-export.csv)" | CSV has no unit column; it only gives owner `Tom Reyes` for Halden. No source states Halden is a Sports Content Studio client; it is inferred from Tom Reyes "(Head of Sports Content Studio)" leading the sign-off in 2026-07-15-notes-halden-signoff.md | medium | Cite sources/2026-07-15-notes-halden-signoff.md and note it is inferred, or add the signed Halden contract to /sources | Yes |
| 6 | Wording changes meaning | brain/units/sports-content-studio.md | sources/2026-07-15-notes-halden-signoff.md | "Moving video editing in-house is under discussion." | "Moving video editing in-house: agreed in principle. Tom to confirm after the August trial." | low | Change to "agreed in principle; Tom Reyes to confirm after the August trial" | Yes |
| 7 | Wording changes meaning (time window) | brain/decisions/dec-05-inhouse-editing.md | sources/2026-07-15-notes-halden-signoff.md | "Reason: freelance editors were slow in the two months before July 2026." | "Our freelance editors were slow in the last two months." (notes dated 2026-07-15, so mid-May to mid-July). The notes also do not state this is the reason for the in-house move; the two points sit in separate sections. | low | "Freelance editors were slow in the two months before 2026-07-15 (noted at the same meeting)" | Yes |
| 8 | Misspelled client name | brain/people/priya-nair.md (Summary and Links) | sources/2026-06-20-contract-kestrel-series.md | "Account lead for Brightwater Running Co. and Kestral Energy Drinks." and "[Kestral Energy Drinks](../clients/kestrel-energy.md)" | "Parties: Northwind Media (Creator Partnerships unit) and Kestrel Energy Drinks" | medium | Change "Kestral" to "Kestrel" (both places) | Yes |

## Cross-page consistency
| Entity | Field | Values seen (page: value) | Consistent? |
|---|---|---|---|
| Priya Nair | Job title | clients/brightwater-running: "Senior Account Manager"; clients/kestrel-energy: "Account Director"; people/priya-nair: "Account Director"; units/creator-partnerships (link): "account director" | **No** (see #1) |
| Priya Nair | Deals owned | people/priya-nair: D-001, D-002, D-004; deals/brightwater-spring-2026, kestrel-video-series, brightwater-autumn-renewal: owner Priya Nair | Yes |
| Kestrel Energy Drinks | Name spelling | clients/kestrel-energy, deals/kestrel-video-series, units/creator-partnerships, decisions/dec-06: "Kestrel"; people/priya-nair: "Kestral" (x2) | **No** (see #8) |
| Kestrel Energy Drinks | Contract signed date | clients/kestrel-energy: 2026-06-20; deals/kestrel-video-series: 2026-06-20; decisions/dec-06 (dated 2026-06-09): "Prompted by the confidentiality clause in the Kestrel contract" | Unclear (see I'm not sure #1) |
| Kestrel Kickoff Video Series (D-002) | Value | deals/kestrel-video-series: GBP 125,000 (only page with a value; sources say 120,000) | Single page (see #3) |
| Halden FC Matchday Package (D-003) | Start date | clients/halden-fc: 2026-08-15; deals/halden-matchday: 2026-08-01; decisions/dec-03: "first home match in August" | **No** (see #2) |
| Halden FC Matchday Package (D-003) | Value | clients/halden-fc, deals/halden-matchday, decisions/dec-03: GBP 84,000 | Yes |
| Halden FC Matchday Package (D-003) | Sign-off date | clients/halden-fc, deals/halden-matchday, decisions/dec-03, people/daniel-brooks, people/lena-fischer: 2026-07-15 | Yes |
| Halden FC | Owner | clients/halden-fc, deals/halden-matchday, people/tom-reyes: Tom Reyes | Yes |
| Brightwater Spring (D-001) | Value / dates | clients/brightwater-running, deals/brightwater-spring-2026: GBP 48,000, 2026-03-02 to 2026-05-31 | Yes |
| Brightwater Autumn Renewal (D-004) | Value / date | clients/brightwater-running, deals/brightwater-autumn-renewal, people/priya-nair: GBP 36,000, 2026-05-18 | Yes |
| Price floor (DEC-04) | Amount | decisions/dec-04, deals/brightwater-autumn-renewal, units/creator-partnerships: GBP 30,000 | Yes |
| In-house editing (DEC-05) | Status | decisions/dec-05: "agreed in principle"; people/tom-reyes: "Will confirm ... after the August trial"; units/sports-content-studio: "under discussion" | **No** (see #6) |
| Maya Okafor | Job title | people/maya-okafor, units/creator-partnerships: Head of Creator Partnerships | Yes |
| Tom Reyes | Job title | people/tom-reyes, units/sports-content-studio: Head of Sports Content Studio | Yes |
| Daniel Brooks | Job title | people/daniel-brooks: Finance Lead (only page with a title) | Yes |
| Units | Formed date | units/creator-partnerships, units/sports-content-studio: 2026-02-01 | Yes |

## Business risks (not data errors)
| # | What | Where | Why it matters |
|---|---|---|---|
| R1 | Brightwater Autumn Renewal (D-004) open with no update since 2026-05-18 | sources/2026-11-30-deals-export.csv (`Proposal sent,36000,,2026-05-18`); brain/deals/brightwater-autumn-renewal.md | 206 days with no update, far past the DEC-02 14-day follow-up rule. The proposed Sept–Oct 2026 campaign window has already passed. Owner Priya Nair should follow up or close it. |
| R2 | Kestrel Kickoff Video Series (D-002) last update 2026-11-24 | sources/2026-11-30-deals-export.csv | 16 days ago as of 2026-12-10, so past the 14-day rule (based on the 2026-11-30 export; it may have been updated since). Contract ends 2026-12-31, so wrap-up or renewal talks are due. |
| R3 | Halden FC Matchday Package (D-003) last update 2026-11-27 | sources/2026-11-30-deals-export.csv | 13 days ago; it hits the 14-day limit on 2026-12-11 unless updated. |
| R4 | No signed Halden contract on file for a GBP 84,000 deal in delivery | sources/2026-07-15-notes-halden-signoff.md ("Contract dates to follow"; "Daniel: send contract to Halden. Due 2026-07-20."); brain/deals/halden-matchday.md | The deal has been in delivery since August, but /sources only holds the sign-off notes. Confirm the contract was signed and add it. |
| R5 | DEC-05 in-house editing still not confirmed | brain/decisions/dec-05-inhouse-editing.md; sources/2026-07-15-notes-halden-signoff.md ("Tom to confirm after the August trial. No final date yet.") | The August trial ended over three months ago and there is no confirmation on file. Tom Reyes should confirm or drop it. |

## I'm not sure
| # | Page | Fact | Why unclear | What would settle it |
|---|---|---|---|---|
| 1 | brain/decisions/dec-06-client-data-ai.md (cross-page with clients/kestrel-energy.md, deals/kestrel-video-series.md) | "Prompted by the confidentiality clause in the Kestrel contract." (dated 2026-06-09) | The fact matches its cited source, which says "the new Kestrel Energy Drinks contract has a confidentiality clause". But the contract summary says "Signed: 2026-06-20", 11 days later. The email may mean a draft contract, or one of the two dates is wrong. Not counted in the tally because the page fact matches its cited source. | The signed Kestrel contract or the draft contract history showing when the clause was agreed |

## Tally
| Page | Facts checked | Matched | Findings | Not sure |
|---|---|---|---|---|
| clients/brightwater-running | 5 | 4 | 1 | 0 |
| clients/halden-fc | 3 | 2 | 1 | 0 |
| clients/kestrel-energy | 5 | 4 | 1 (S1) | 0 |
| deals/brightwater-autumn-renewal | 5 | 5 | 0 | 0 |
| deals/brightwater-spring-2026 | 5 | 5 | 0 | 0 |
| deals/halden-matchday | 5 | 5 | 0 | 0 |
| deals/kestrel-video-series | 6 | 5 | 1 | 0 |
| decisions/dec-01-drafts-only | 3 | 3 | 0 | 0 |
| decisions/dec-02-14-day-follow-up | 3 | 3 | 0 | 0 |
| decisions/dec-03-sign-halden | 3 | 3 | 0 | 0 |
| decisions/dec-04-price-floor | 3 | 3 | 0 | 0 |
| decisions/dec-05-inhouse-editing | 2 | 1 | 1 | 0 |
| decisions/dec-06-client-data-ai | 3 | 3 | 0 | 0 |
| people/daniel-brooks | 3 | 3 | 0 | 0 |
| people/lena-fischer | 2 | 2 | 0 | 0 |
| people/maya-okafor | 3 | 3 | 0 | 0 |
| people/priya-nair | 3 | 3 | 0 | 0 |
| people/tom-reyes | 3 | 3 | 0 | 0 |
| units/creator-partnerships | 4 | 3 | 1 | 0 |
| units/sports-content-studio | 4 | 2 | 2 | 0 |
| **Total** | **73** | **65** | **8** | **0** |

Check: 65 + 8 + 0 = 73.
The tally counts Key-facts lines only. The 8 Key-fact findings are Facts #1–#7 plus S1. Facts #8 (the "Kestral" misspelling) is in the Summary and Links of priya-nair, not in Key facts, so it is outside the tally.
All findings: 12 (4 structural + 8 in Facts vs sources). By severity: 5 high (S1, S3, #1, #2, #3), 5 medium (S2, S4, #4, #5, #8), 2 low (#6, #7). Business risks: 5. Not sure: 1.
