# Round 26 overview

Close draft written 2026-12-02 from released main `d530e8403cb05baa45b2a53125f70912ef3a09f6`
(Clawshot 0.3.3). Work ran 2026-12-01 to 2026-12-02 on thread `cs-r25`, continuing the round-25
agent names and worktrees. The early branch base was `4c4d92dc`; release work subsequently merged main.
Sources: C:1-6; E:1-11; P:249.

Kareem approved closing the round: **“That sounds perfect, thank you, we can hold on the crater
loosening for r27 instead of its own hotfix”.** Main may receive the descent after its gate, but that
is not a release: it ships with round 27, not its own hotfix. Sources: C:1-4; P:252.

## Outcome by track

**PLAYED** means Kareem's bounded observation, always on **Longshot 3.2.0** in this round.
**EVALUATED** means automated/headless or source evidence, not human play. **BUILT, NOT PLAYED**,
**PLAN ONLY** and **HELD** are not release admission. A private played branch is not shipped in 0.3.3.
Sources: E:30-35; P:193-200,232-244,249-252.

Main's five round-26 reports use relative links. Reports that exist only on an unmerged branch link to
that branch's retained local worktree under `plans/rounds/`; the branch/head is stated so these local
links are not mistaken for files shipped on main. No private report is copied into the release. Batch branches and this close branch are integration bookkeeping, not additional product tracks. PR #44 has no standalone r26 report; its row cites the earlier round context and the later played/review receipts. Age-flip and the local-only pots handoff are recorded in the carry list, not invented as repository track reports.

| Track | Outcome at close | What Kareem played / evidence limit | Round file and sources |
|---|---|---|---|
| audit-tightenings (cs25l) | **SHIPPED 0.3.3**: five dungeon capability corrections; no new option. | **BUILT, NOT PLAYED** for the five fresh room/escape checks. The short-Hookshot collapse observation was second-hand, not Kareem's controlled run. | [r26-audit-tightenings.md](r26-audit-tightenings.md):3-15; P:187,190,200. |
| update-check (cs25d) | **SHIPPED 0.3.3**: opt-in check and notice, not an installer; no request until Yes. | Kareem approved screenshots, not a first-launch real window or live request. **EVALUATED**: headless prompt/toggle/banner; gameplay not applicable. | [r26-update-check.md](r26-update-check.md):111-145; P:191,200. |
| rust-phase1 (cs25i) | **SHIPPED 0.3.3**: codec facade and selection, Python default. Native implementation remains experimental and is not packaged for players. | No play row. **EVALUATED**: codec equality and separate native sample; no player speedup or native-release claim. | [r26-rust-phase1.md](r26-rust-phase1.md):35-50,152-177,346-359; P:200. |
| adult-fairy-ocarina (cs25l; cs25a rows) | **SHIPPED 0.3.3**: either held ocarina counts for adult learned-song responses; the closed Door still requires Time. | **PLAYED**, 1-2 Dec, Longshot 3.2.0: Sun recognition, Epona, Storms opening a hole, Lullaby at a Great Fairy. **EVALUATED** only: Prelude/Minuet arrivals; other response families **INFERRED, NOT PLAYED**. | [r26-adult-fairy-ocarina.md](r26-adult-fairy-ocarina.md):7-41,49-51; P:197,222-223. |
| crater-exits (cs25b) | **SHIPPED 0.3.3**: STRICT2 requires Hammer across the summit cut and preserves the old descent approach; Fairy entrance/return independently gated. | **PLAYED**, 1 Dec, Longshot 3.2.0: Hover route to Goron City; summit reached with rocks already broken. Later 2 Dec Hover bypass did not alter this released strict head. | [r26-crater-exits.md](r26-crater-exits.md):35-90,319-330; P:193,208,242,244. |
| crater-descent (cs25b) | **FROZEN, NOT IN 0.3.3**: `8fa74919`; adult Hover both ways, damage-guarded Hammer reverse alternative; batch 3 running. | **PLAYED**, 2 Dec, Longshot 3.2.0: standing left-rock Hover bypass both ways; jumping Hammer break with void-out/respawn; Fairy rock needs Hammer. A safe plain walk-down and protection at one-hit-KO remain **INFERRED / NOT PLAYED**. | [r26-crater-exits.md, descent branch](file:///E:/OOTRemake/clawshot-r25/scenes/plans/rounds/r26-crater-exits.md):3-54 at `r26/crater-descent` / `8fa74919`; P:244,250-252. |
| dungeon-entrances (cs25f) | **PRIVATE / NOT SHIPPED**: Shadow/Spirit front-pair prototype; public 0.3.3 remains Forest/Fire only. | **PLAYED**, 1 Dec, Longshot 3.2.0: adult and child fronts both ways and reported reload persistence. Not full dungeon/boss-warp or restart qualification. The branch report predates play; use the later receipt, not its stale unplayed line. | [r26-entrances.md](file:///E:/OOTRemake/clawshot-r25/entrances/plans/rounds/r26-entrances.md):532-566 at `r26/dungeon-entrances` / `dc7c3574`; P:193; T:2026-12-01 23:40 cs25f. |
| entrance-hardening (cs25f) | **BUILT, NOT PLAYED / HELD**: fail-closed Forest/Fire front contracts and Forest warp metadata correction; absent from 0.3.3. | No new human landing or route proof. **EVALUATED**: focused checks and synthetic OFF-byte equality, not a new native seed-folder A/B. Shadow/Spirit integration still needs its own contracts. | [r26-entrance-hardening.md](file:///E:/OOTRemake/clawshot-r25/entrance-hardening/plans/rounds/r26-entrance-hardening.md):8-66 at `r26/entrance-hardening` / `fa05d2e8`; C:4. |
| ocarina-handover (cs25a) | **PRIVATE / MERGE-HELD**: genuine item-get presentation at two cold hand-overs; waits on BBender. | **PLAYED**, 1 Dec, Longshot 3.2.0: LF and QT item-get/text, usable rewards, persistence/no-repeat as reported. Other serial combinations are not a blanket pass. Public text-only behavior is not replaced by this private success. | [r26-ocarina-handover.md](file:///E:/OOTRemake/clawshot-r25/ocarina/plans/rounds/r26-ocarina-handover.md):20,252,320-391 at `r26/ocarina-handover` / `293350fa`; P:193. |
| shops (cs25g) | **RESEARCH RECORD / NOT SHIPPED**: early shelf replacement isolation; later second-goods spike supersedes this investigative stopping point. | No new human play on this track. **EVALUATED**: orchestrator-driven shelf controls and bisection, not Kareem acceptance of an arbitrary-item shelf feature. | [r26-shops.md](file:///E:/OOTRemake/clawshot-r25/shops/plans/rounds/r26-shops.md):241-247,320 and final handoff at `r26/shops` / `5e6b10e0`; P:201-213. |
| shops-second (cs25k; cs25a rows) | **PRIVATE SPIKE / NOT SHIPPED**: fixed Heart Container checkout; Red Rupee remains unfixed; product decision pending. | **PLAYED**, 2 Dec, Longshot 3.2.0: fixed heart purchase works; old rupee checkout reproduced void-out/heart loss. Tunic and other discriminators were **EVALUATED**, not human play. | [r26-shops-second.md](file:///E:/OOTRemake/clawshot-r25/shops-second/plans/rounds/r26-shops-second.md):214-244 at `r26/shops-second` / `cf7d3ecf`; P:227,231-232. |
| trade-anywhere (cs25h) | **PRIVATE WIP / HELD**: step 3 parallel delivery clocks lacks a qualified interface or approved alternative policy; no public option. | **BUILT, NOT PLAYED**: data adapters and Claim-wait proof do not establish the whole trade feature. No new human trade-chain acceptance this round. | [r26-trade-anywhere.md](file:///E:/OOTRemake/clawshot-r25/trade/plans/rounds/r26-trade-anywhere.md):697-710,783-804 at `r26/trade-anywhere` / `3927fbb2`; C:4. |
| test-speed (cs25e) | **TEST-ONLY / HELD**: private immutable oracle reuse; product code unchanged relative to its merged base. No released speedup claim. | No human play. **EVALUATED** partial before/after measurements; player interruptions invalidated full pack-after timing. Clean matched-base pack measurement and integrated verification remain incomplete. | [r26-test-speed.md](file:///E:/OOTRemake/clawshot-r25/hints/plans/rounds/r26-test-speed.md):101-169 at `r26/test-speed` / `6120abbf`; C:4. |
| multiworld-research (cs25k) | **RESEARCH ONLY / HELD**: solo race-recipe and future Archipelago proposals; no playable multiworld or public mode. | Nothing built or played. **INFERRED** acceptance designs are future work, not Longshot play receipts; contributor outreach stays with Kareem. | [r26-multiworld-research.md](file:///E:/OOTRemake/clawshot-r25/multiworld-research/plans/rounds/r26-multiworld-research.md):3-19,125-137 at `r26/multiworld-research` / `c7c101b0`; C:4. |
| floor-hearts (cs25i) | **PLAN ONLY / HELD**: report plus inactive location list; no source adapter, writer, option or production integration. | No packet staged and no human play. **EVALUATED** proposal coverage/compilation only, not route, physics or pickup acceptance. | [r26-floor-hearts.md](file:///E:/OOTRemake/clawshot-r25/floor-hearts/plans/rounds/r26-floor-hearts.md):12-14,130-134,318-351 and inactive list at `r26/floor-hearts` / `4d3d9b52`; C:4. |
| pr44-rows (cs25d; cs25j review) | **PRIVATE / NOT MERGED**: two requested pickup pairings qualified; three review items remain with BBender. | **PLAYED**, 2 Dec, Longshot 3.2.0: Hammer/Rupee spinning model, item-get, use and reload persistence; Boomerang/BossHeart model/text, item-get and use. Boomerang reload/blue-warp age not independently played. | No standalone r26 round file: [prior pickup context](r25-world-pickups.md); P:240,244,246,250; T:2026-12-02 15:33 cs25d,16:02 cs25j. Private rows head `6bb8043a`. |
| review (cs25j; release alignment cs25a) | **REVIEW / DOCS**: audit and crater corrections reviewed; all 16 notes + 4 docs/help corrections applied before 0.3.3; PR #44 remains held. | No new human play. Review and source/test evidence do not promote private packets or unplayed effects. | [audit record](r26-audit-tightenings.md), [Fairy record](r26-adult-fairy-ocarina.md), [crater record](r26-crater-exits.md); P:190,228,235-237,245-250. |

## Integration gates and releases

All times below are 2026-12-02, using the orchestrator's recorded clock; these are historical receipts,
not checks run while drafting this close.

- **Batch 1 — merged 02:04 at `800a4598`.** Audit tightenings, opt-in update notice and Rust phase-1
  BYML facade. The 02:05 status post records the completed merge. Format/lint, synthetic (5970 passed),
  fresh tag-baseline sweeps, dump (1019 passed, 2 named skips) and the separate native sample passed.
  Sources: C:4 for merge time; P:195-200; T:2026-12-02 02:05 claude.
- **Batch 2 — one failed attempt, then merged 14:44 at `a0df47eb`.** Adult-Fairy song logic plus strict
  crater Hammer gates. The first strict crater head replaced an inherited reverse-approach condition
  with Hammer alone, unintentionally opening a Goron City backdoor. The existing regression failed;
  **STRICT2 `f89628b9` restored the original condition AND Hammer**, rather than weakening that test.
  The repaired batch passed the fast tier (6014 passed), sweeps, dump (1019 passed, 2 skipped) and native
  sample before merge. Sources: [crater report](r26-crater-exits.md):35-77; P:234-242;
  T:2026-12-02 11:40,11:58,14:44 claude.
- **0.3.3 — published 16:17 at `d530e840`.** [Release](https://github.com/hiKareeem/Clawshot/releases/tag/v0.3.3).
  Released the two batches with reviewed docs/help corrections and the version bump; the release-chain
  fast tier, two first starts and title-screen boot passed. That title-screen boot is not gameplay
  acceptance of the combined build. PR #44, shelf goods and crater descent were not included.
  Sources: P:248-249; T:2026-12-02 16:18 claude; first-parent release history at `d530e840`.
- **Batch 3 — crater descent: gate running; result recorded at merge.**
  `r26/batch-3` = `4083815897c1f9eae29d65877a6c0ed226d5caa6`, released main `d530e840` plus
  descent `8fa74919`. Started 19:26; the orchestrator holds the lock. No final result or merge is claimed
  in this draft. Conditional merge is separate from Kareem's decision to ship it with round 27.
  Sources: C:2,4; P:250-252; T:2026-12-02 19:26 claude.

## Lessons and process changes

- **A tightening must imply the old rule.** Keep inherited approach conditions when adding a gate;
  inspect reverse paths, not only the changed forward edge. Before freezing future logic changes,
  cover every synthetic test file that builds the world, not only the track's new regression.
  This process change follows the real STRICT1 failure, not a hypothetical test concern.
  Sources: [crater report](r26-crater-exits.md):35-77; P:235-237; T:2026-12-02 11:40 claude.
- **Keep evidence classes separate.** A recognized melody is not every song-trigger response; a broken
  rock plus a void-out is not a played walk down. Name the orchestrator's inference instead of adding
  words to Kareem's report. Source: [adult-Fairy report](r26-adult-fairy-ocarina.md):7-41; P:244,250;
  T:2026-12-02 15:54 cs25b and 16:08 cs25j.
- **Pin play and shipping to the actual head.** Private shop, hand-over, entrance and PR #44 successes
  stay private until their own implementation is admitted. Release preparation now builds a receipt/
  ancestry list first, aligns docs and help second, then writes notes and checks each claim against
  rules and selectable options. Sources: P:245-249; T:2026-12-02 15:37,15:43,15:49,16:06 cs25a.
- **Name the comparison baseline.** A comparison against an intervening main is not a comparison
  against the previous release tag. Use real placement/sphere maps, not digest drift, and keep the
  release claim unresolved until its tag-baseline evidence exists. Sources: P:182,245;
  `work/r33-release/diff-v032--033.txt` and `diff-v032-en-on--033-en-on.txt`.
- **Freeze probe drivers and verify the copied run.** Do not edit posted scripts while the orchestrator
  executes them. Preserve a hash-pinned baseline, fresh writable run copies and readability under the
  actual launch privileges; title-only boot success does not prove Continue loads the intended save.
  Sources: E:30-35; P:199,211,226,249.
- **The running gate owns the heavy work.** This close is read/write only: no pytest, formatting/lint
  run, seed build or boot. No current gate result is inferred from partial progress. Sources: C:2,6-7;
  P:251-252. GPL/runtime research stays facts-only and game-derived artifacts stay out of the repository
  (E:42-43).

## Carried to round 27

- **Crater descent:** ships with round 27's release, **no separate hotfix**. Merge only after the batch-3
  gate passes; do not equate a main merge with release admission. Sources: C:1-4; P:250-252.
- **Age flip, option A:** headless Dodongo check tonight, then the fix to preserve dungeon entry age.
  Dodongo's earlier account is uncertain; the Shadow case was second-hand. This is not a human-played
  fix. Sources: C:4; P:222,229,251; T:2026-12-02 10:12,10:30 cs25c.
- **Shelf goods:** Heart Container fix **PLAYED PASS on spike `r26/shops-second`**, Red Rupee unfixed;
  product decision remains pending in [the shelf report](file:///E:/OOTRemake/clawshot-r25/shops-second/plans/rounds/r26-shops-second.md). The commission cites `plans/rounds/r26-shops-second.md:227` at earlier head `93446618ce`; the same decision section is at `:236` at `cf7d3ecf`, after the played addendum. No general
  shelf expansion ships by analogy. Sources: C:4; P:231-232.
- **Floor hearts:** plan and inactive location list on `r26/floor-hearts`, **no code** or admission.
  Sources: C:4; T:2026-12-02 11:37 cs25i.
- **Pots:** research report handed to BBender. Source: C:4.
- **PR #44:** three review items with BBender; the two played pairings do not close documentation,
  evidence-head and regression-coverage findings. Sources: C:4; P:250; T:2026-12-02 16:02 cs25j.
- **Held:** adult trade step 3; ocarina hand-over (waits on BBender); entrance hardening; faster test
  suite; multiworld research. Existing private code and proposals remain separate from shipped work.
  Sources: C:4; respective branch reports in the track table.
- **Adult Fairy Ocarina, unplayed responses:** Song of Time blocks, Scarecrow summons, Saria's Song at
  Mido and gossip-stone fairies. Prelude and Minuet automated arrivals do not complete those checks.
  Source: [adult-Fairy report](r26-adult-fairy-ocarina.md):27-41.

## Source keys and draft boundary

- **C:N** = `E:/OOTRemake/work/rounds/r26/close-a.txt:N`, Claude's close commission, including Kareem's
  quoted authorization. It is the authority for tonight's carryover decisions.
- **E:N** = `E:/OOTRemake/work/rounds/r26/_early.txt:N`, original scope and shared round rules.
- **P:N** = `E:/OOTRemake/work/rounds/r25/pending.md:N`, read-only orchestrator record with verbatim
  player reports and later corrections. No private seed contents are reproduced here.
- **T:date time author** = the matching `cs-r25` thread message. The requested `--limit 400 --since 72h`
  read was capped by bermuda at200 messages; earlier context comes from P and the cited track reports.
- Repository report paths and line numbers are at the stated branch/head. A branch-only link is local
  research evidence, not a promise that the report or its product is in the published release.

This is the requested close draft, not authorization to clean worktrees, close panes, merge, push or
publish. The batch-3 result field remains for the orchestrator to fill at merge. Sources: C:2-7; P:251-252.
