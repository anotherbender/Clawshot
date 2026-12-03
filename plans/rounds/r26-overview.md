# Round 26 overview

Written 2026-12-02 from released main `d530e8403cb05baa45b2a53125f70912ef3a09f6`
(Clawshot 0.3.3). Work ran 2026-12-01 to 2026-12-02 on thread `cs-r25`, continuing the round-25
agent names and worktrees. The early branch base was `4c4d92dc`; release work subsequently merged main.

Kareem approved closing the round: **“That sounds perfect, thank you, we can hold on the crater
loosening for r27 instead of its own hotfix”.** Main may receive the descent after its gate, but that
is not a release: it ships with round 27, not its own hotfix.

## Outcome by track

**PLAYED** means Kareem's bounded observation, always on **Longshot 3.2.0** in this round.
**EVALUATED** means automated/headless or source evidence, not human play. **BUILT, NOT PLAYED**,
**PLAN ONLY** and **HELD** are not release admission. A private played branch is not shipped in 0.3.3.

Reports on main are linked; reports that live only on an unmerged branch are named with their branch and head.

| Track | Outcome at close | What Kareem played / evidence limit | Round file and sources |
|---|---|---|---|
| audit-tightenings (cs25l) | **SHIPPED 0.3.3**: five dungeon capability corrections; no new option. | **BUILT, NOT PLAYED** for the five fresh room/escape checks. The short-Hookshot collapse observation was second-hand, not Kareem's controlled run. | [r26-audit-tightenings.md](r26-audit-tightenings.md):3-15 |
| update-check (cs25d) | **SHIPPED 0.3.3**: opt-in check and notice, not an installer; no request until Yes. | Kareem approved screenshots, not a first-launch real window or live request. **EVALUATED**: headless prompt/toggle/banner; gameplay not applicable. | [r26-update-check.md](r26-update-check.md):111-145 |
| rust-phase1 (cs25i) | **SHIPPED 0.3.3**: codec facade and selection, Python default. Native implementation remains experimental and is not packaged for players. | No play row. **EVALUATED**: codec equality and separate native sample; no player speedup or native-release claim. | [r26-rust-phase1.md](r26-rust-phase1.md):35-50,152-177,346-359 |
| adult-fairy-ocarina (cs25l; cs25a rows) | **SHIPPED 0.3.3**: either held ocarina counts for adult learned-song responses; the closed Door still requires Time. | **PLAYED**, 1-2 Dec, Longshot 3.2.0: Sun recognition, Epona, Storms opening a hole, Lullaby at a Great Fairy. **EVALUATED** only: Prelude/Minuet arrivals; other response families **INFERRED, NOT PLAYED**. | [r26-adult-fairy-ocarina.md](r26-adult-fairy-ocarina.md):7-41,49-51 |
| crater-exits (cs25b) | **SHIPPED 0.3.3**: STRICT2 requires Hammer across the summit cut and preserves the old descent approach; Fairy entrance/return independently gated. | **PLAYED**, 1 Dec, Longshot 3.2.0: Hover route to Goron City; summit reached with rocks already broken. Later 2 Dec Hover bypass did not alter this released strict head. | [r26-crater-exits.md](r26-crater-exits.md):35-90,319-330 |
| crater-descent (cs25b) | **ON MAIN, NOT RELEASED**: `8fa74919`, merged with batch 3 at `40838158`; adult Hover both ways, damage-guarded Hammer reverse alternative; ships with round 27. | **PLAYED**, 2 Dec, Longshot 3.2.0: standing left-rock Hover bypass both ways; jumping Hammer break with void-out/respawn; Fairy rock needs Hammer. A safe plain walk-down and protection at one-hit-KO remain **INFERRED / NOT PLAYED**. | `plans/rounds/r26-crater-exits.md` on branch `r26/crater-descent` (`8fa74919`). |
| dungeon-entrances (cs25f) | **PRIVATE / NOT SHIPPED**: Shadow/Spirit front-pair prototype; public 0.3.3 remains Forest/Fire only. | **PLAYED**, 1 Dec, Longshot 3.2.0: adult and child fronts both ways and reported reload persistence. Not full dungeon/boss-warp or restart qualification. The branch report predates play; use the later receipt, not its stale unplayed line. | `plans/rounds/r26-entrances.md` on branch `r26/dungeon-entrances` (`dc7c3574`). |
| entrance-hardening (cs25f) | **BUILT, NOT PLAYED / HELD**: fail-closed Forest/Fire front contracts and Forest warp metadata correction; absent from 0.3.3. | No new human landing or route proof. **EVALUATED**: focused checks and synthetic OFF-byte equality, not a new native seed-folder A/B. Shadow/Spirit integration still needs its own contracts. | `plans/rounds/r26-entrance-hardening.md` on branch `r26/entrance-hardening` (`fa05d2e8`). |
| ocarina-handover (cs25a) | **PRIVATE / MERGE-HELD**: genuine item-get presentation at two cold hand-overs; waits on BBender. | **PLAYED**, 1 Dec, Longshot 3.2.0: LF and QT item-get/text, usable rewards, persistence/no-repeat as reported. Other serial combinations are not a blanket pass. Public text-only behavior is not replaced by this private success. | `plans/rounds/r26-ocarina-handover.md` on branch `r26/ocarina-handover` (`293350fa`). |
| shops (cs25g) | **RESEARCH RECORD / NOT SHIPPED**: early shelf replacement isolation; later second-goods spike supersedes this investigative stopping point. | No new human play on this track. **EVALUATED**: orchestrator-driven shelf controls and bisection, not Kareem acceptance of an arbitrary-item shelf feature. | `plans/rounds/r26-shops.md` on branch `r26/shops` (`5e6b10e0`). |
| shops-second (cs25k; cs25a rows) | **PRIVATE SPIKE / NOT SHIPPED**: fixed Heart Container checkout; Red Rupee remains unfixed; product decision pending. | **PLAYED**, 2 Dec, Longshot 3.2.0: fixed heart purchase works; old rupee checkout reproduced void-out/heart loss. Tunic and other discriminators were **EVALUATED**, not human play. | `plans/rounds/r26-shops-second.md` on branch `r26/shops-second` (`cf7d3ecf`). |
| trade-anywhere (cs25h) | **PRIVATE WIP / HELD**: step 3 parallel delivery clocks lacks a qualified interface or approved alternative policy; no public option. | **BUILT, NOT PLAYED**: data adapters and Claim-wait proof do not establish the whole trade feature. No new human trade-chain acceptance this round. | `plans/rounds/r26-trade-anywhere.md` on branch `r26/trade-anywhere` (`3927fbb2`). |
| test-speed (cs25e) | **TEST-ONLY / HELD**: private immutable oracle reuse; product code unchanged relative to its merged base. No released speedup claim. | No human play. **EVALUATED** partial before/after measurements; player interruptions invalidated full pack-after timing. Clean matched-base pack measurement and integrated verification remain incomplete. | `plans/rounds/r26-test-speed.md` on branch `r26/test-speed` (`6120abbf`). |
| multiworld-research (cs25k) | **RESEARCH ONLY / HELD**: solo race-recipe and future Archipelago proposals; no playable multiworld or public mode. | Nothing built or played. **INFERRED** acceptance designs are future work, not Longshot play receipts; contributor outreach stays with Kareem. | `plans/rounds/r26-multiworld-research.md` on branch `r26/multiworld-research` (`c7c101b0`). |
| floor-hearts (cs25i) | **PLAN ONLY / HELD**: report plus inactive location list; no source adapter, writer, option or production integration. | No packet staged and no human play. **EVALUATED** proposal coverage/compilation only, not route, physics or pickup acceptance. | `plans/rounds/r26-floor-hearts.md` on branch `r26/floor-hearts` (`4d3d9b52`). |
| pr44-rows (cs25d; cs25j review) | **PRIVATE / NOT MERGED**: two requested pickup pairings qualified; three review items remain with BBender. | **PLAYED**, 2 Dec, Longshot 3.2.0: Hammer/Rupee spinning model, item-get, use and reload persistence; Boomerang/BossHeart model/text, item-get and use. Boomerang reload/blue-warp age not independently played. | No standalone r26 round file: [prior pickup context](r25-world-pickups.md). Private rows head `6bb8043a`. |
| review (cs25j; release alignment cs25a) | **REVIEW / DOCS**: audit and crater corrections reviewed; all 16 notes + 4 docs/help corrections applied before 0.3.3; PR #44 remains held. | No new human play. Review and source/test evidence do not promote private packets or unplayed effects. | [audit record](r26-audit-tightenings.md), [Fairy record](r26-adult-fairy-ocarina.md), [crater record](r26-crater-exits.md) |

## Integration gates and releases

All times below are 2026-12-02, using the orchestrator's recorded clock.

- **Batch 1 — merged 02:04 at `800a4598`.** Audit tightenings, opt-in update notice and Rust phase-1
  BYML facade. The 02:05 status post records the completed merge. Format/lint, synthetic (5970 passed),
  fresh tag-baseline sweeps, dump (1019 passed, 2 named skips) and the separate native sample passed.
- **Batch 2 — one failed attempt, then merged 14:44 at `a0df47eb`.** Adult-Fairy song logic plus strict
  crater Hammer gates. The first strict crater head replaced an inherited reverse-approach condition
  with Hammer alone, unintentionally opening a Goron City backdoor. The existing regression failed;
  **STRICT2 `f89628b9` restored the original condition AND Hammer**, rather than weakening that test.
  The repaired batch passed the fast tier (6014 passed), sweeps, dump (1019 passed, 2 skipped) and native
  sample before merge. Source: [crater report](r26-crater-exits.md):35-77.
- **0.3.3 — published 16:17 at `d530e840`.** [Release](https://github.com/hiKareeem/Clawshot/releases/tag/v0.3.3).
  Released the two batches with reviewed docs/help corrections and the version bump; the release-chain
  fast tier, two first starts and title-screen boot passed. That title-screen boot is not gameplay
  acceptance of the combined build. PR #44, shelf goods and crater descent were not included.
- **Batch 3 — crater descent: passed and merged 2026-12-02 21:46 at `40838158`.**
  `r26/batch-3` = `4083815897c1f9eae29d65877a6c0ed226d5caa6`, released main `d530e840` plus
  descent `8fa74919`. Fast tier 6036 passed; dump 1019 passed, 2 skipped; native sample passed.
  Against a fresh `d530e840` arm: Defaults and Recommended 0 of 50 moved with entrances off and on;
  placements moved in 4 of 200 Broad and 5 of 200 QoL seeds (6 of 200 Broad with entrances on), sphere
  order in 96 of 200 Broad; no location entered or left logic. The fresh `d530e840` arm also matched the
  stored `a0df47eb` arm in every recipe, so 0.3.3's version and help-text changes moved no seed.
  On main, not released: it ships with round 27.

## Lessons and process changes

- **A tightening must imply the old rule.** Keep inherited approach conditions when adding a gate;
  inspect reverse paths, not only the changed forward edge. Before freezing future logic changes,
  cover every synthetic test file that builds the world, not only the track's new regression.
  This process change follows the real STRICT1 failure, not a hypothetical test concern.
  Source: [crater report](r26-crater-exits.md):35-77.
- **Keep evidence classes separate.** A recognized melody is not every song-trigger response; a broken
  rock plus a void-out is not a played walk down. Name the orchestrator's inference instead of adding
  words to Kareem's report. Source: [adult-Fairy report](r26-adult-fairy-ocarina.md):7-41.
- **Pin play and shipping to the actual head.** Private shop, hand-over, entrance and PR #44 successes
  stay private until their own implementation is admitted. Release preparation now builds a receipt/
  ancestry list first, aligns docs and help second, then writes notes and checks each claim against
  rules and selectable options.
- **Name the comparison baseline.** A comparison against an intervening main is not a comparison
  against the previous release tag. Use real placement/sphere maps, not digest drift, and keep the
  release claim unresolved until its tag-baseline evidence exists.
- **Freeze probe drivers and verify the copied run.** Do not edit posted scripts while the orchestrator
  executes them. Preserve a hash-pinned baseline, fresh writable run copies and readability under the
  actual launch privileges; title-only boot success does not prove Continue loads the intended save.

## Carried to round 27

- **Crater descent:** on main since batch 3 (`40838158`); ships with round 27's release, **no separate
  hotfix**.
- **Age flip, option A:** headless Dodongo check tonight, then the fix to preserve dungeon entry age.
  Dodongo's earlier account is uncertain; the Shadow case was second-hand. This is not a human-played
  fix.
- **Shelf goods:** Heart Container fix **PLAYED PASS on spike `r26/shops-second`**, Red Rupee unfixed;
  product decision remains pending in `plans/rounds/r26-shops-second.md` on branch `r26/shops-second`
  (`cf7d3ecf`), line 236. No general shelf expansion ships by analogy.
- **Floor hearts:** plan and inactive location list on `r26/floor-hearts`, **no code** or admission.
- **Pots:** research report handed to BBender.
- **PR #44:** three review items with BBender; the two played pairings do not close documentation,
  evidence-head and regression-coverage findings.
- **Held:** adult trade step 3; ocarina hand-over (waits on BBender); entrance hardening; faster test
  suite; multiworld research. Existing private code and proposals remain separate from shipped work.
- **Adult Fairy Ocarina, unplayed responses:** Song of Time blocks, Scarecrow summons, Saria's Song at
  Mido and gossip-stone fairies. Prelude and Minuet automated arrivals do not complete those checks.
  Source: [adult-Fairy report](r26-adult-fairy-ocarina.md):27-41.
