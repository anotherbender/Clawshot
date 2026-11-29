# Round 23 overview

Recorded 2026-11-28 by Claude at the close. Round 23 had no lineup brief: it is the work that followed 0.2.9
(2026-11-26) on round 22's thread (`cs-r22`), on branches `r23/*`, with evidence under
`E:/OOTRemake/work/rounds/r23/`. None of it is released yet; it ships in 0.3.0.

| Work | Outcome | Merge |
|---|---|---|
| merchants (from round 22) | With Gift on, Medigoron, Granny and the Wasteland carpet seller each sell one shuffled item once, then return to native sales. All four play rows passed on Longshot 3.2.0 (2026-11-27). | `a4d474b` |
| PR #42 (BBender) | Ocarinas and songs everywhere but shops. Full gate and a 200-seed sweep passed on its final head. | `5ea1c58` |
| r07-tunic-model | Goron and Zora Tunic chests show the tunic in the get pose; control and fix played. | `69dfe92` |
| bender-audit | BBender's audit list: the Death Mountain Trail roof heart needs the bean route (R10), and the Lake Hylia tree wall reads `IsGet.Item_Longshot` (AbyssDragonModding's fix, credited). Full gate passed on `4a5491b`. | `e822541` |
| Ocarina delivery audit | Both ocarinas at the Lost Woods Business Scrub and as the Kokiri shopkeeper's gift passed in game (rows ST, NT, SF, NF, 2026-11-28). Twenty more rows stay staged and unplayed; the proposed hand-over exclusion was not applied. | none |
| PR #43 review | Read-only review of BBender's event-item PR: merges cleanly with `main`; one predicted defect, dialogue fragments to paraphrase, docs behind the code, three maintainer calls. | none |
| Rupee study | Goggles of Truth port study (Apache-2.0, port approved by its author) and two qualification passes over the 109 freestanding rupee candidates. | none |

Kareem's full seed on `e822541` (2026-11-28) found two issues that round 24 takes: GC Rolling Goron as Adult is in
logic with only a Bow, and a generated pickup on the Death Mountain Trail roof ledge was absent for adult Link until
a restart.
