# Round 22 — PR #42 read-only review

Reviewer: cs22c, `openai-codex/gpt-6.1-sol`, 2026-11-25. **Draft for Kareem/Claude, not a GitHub review or merge approval.**

## Scope and disposition

Reviewed BBender's [PR #42](https://github.com/hiKareeem/Clawshot/pull/42) at **ceab0744c0**, against merge base **f854c2eb5f7542bd9f50c5dbaa0e7d6567e62efd**:13 commits,31 text paths,+2,883/-151. Original commits are untouched. Comparison main is **874f30a**. Line16 comparison is cs22g's resolved, not-yet-frozen lifts working tree read at22:30; this is not a gate claim for its eventual commit.

**Recommendation: land line16 first; integrate PR42 afterward, without rebasing Bender's commits.** Kareem has now accepted the ten inferred songs by analogy and TB4 as sound/model only; both ocarinas function identically in game. Five remaining play rows are planned against the future integration (section7). The matrix still distinguishes observed play from accepted analogy.

No production edits, tests, seeds, sweeps, runtime launches, lock acquisitions, pushes or GitHub posts were performed for this review. Existing test/play reports are attributed below, not rerun or relabelled as this reviewer's proof.

## 1. Every admission change versus the recorded play

Source: PR's `plans/ocarina-song-drops-everywhere.md` (called **record** below). **P** = reported played observation, not automatically complete acceptance; **A** = analogy, not play; **N** = no evidence. A dash means unchanged admission, not missing evidence. The song columns apply only with `songs = anywhere`.

| Destination loosened | Fairy Ocarina | Ocarina of Time | Prelude of Light | Zelda's Lullaby | Other ten songs |
|---|---|---|---|---|---|
| Show-item hand-over gift | P: H2 | P: H1 | — | — | — |
| Ordinary Scrub sale | P: H1 | P: H2 | — | — | — |
| GrottoScrub sale | A: shared sale path | A: shared sale path | — | — | — |
| Skulltula | P: TB3/TB4 | Already allowed; changed donor P with TB4 failure | P: T1/TB3 | P: T1/TB3 | A: expressly inferred |
| Boss heart | P: TG2, Fairy at Gohma | A: expressly unplayed | P, partial: F3 | P, partial: F4 | A: expressly inferred |
| Free-standing heart | A: expressly unplayed | P: TG2, Time at cow pen | P: F1 grotto ledge | P: F1B-1 waterfall ledge | A: expressly inferred |

The ten inferred songs are Epona's Song, Saria's Song, Sun's Song, Song of Time, Song of Storms, Minuet of the Forest, Bolero of Fire, Serenade of Water, Requiem of Spirit and Nocturne of Shadow. None becomes individually played through a common grant shape. No new table cell lacks even a stated analogy; that does not promote A to P.

### Receipt boundaries

- **Hand-overs and ordinary Scrubs:** H1/H2 swap the two ocarinas between KF Shopkeeper Gift and LW Deku Scrub Near Bridge. Both grant paths, ownership/equip and immediate use were reported; mod-load evidence is recorded. Runtime3.1.1, debug sword/shield/rupees, not a natural full playthrough (record:200–213). No GrottoScrub run is named. Separately, Kareem's line16 gallery07/08 on3.2.0 pass with PR40 active; native Time09 crashes. Those receipts strengthen hand-over evidence, not GrottoScrub evidence (`r22-lifts.md:95–148`, read from lifts).
- **Floor ocarinas:** the original moat-based donors failed with an invisible grab box; those are not passes for the current actors. TG2 is the later arrow-based-body/lift/glow/receipt pass: Fairy at Gohma and Time at Kakariko's cow pen both usable immediately without opening a menu (record:379–387). The record explicitly says **Time at a boss heart and Fairy at a free-standing heart were not played**. Common actor construction and floor writers are the analogy.
- **Floor songs:** F3/F4 show pickup and no respawn after room re-entry at Gohma, but neither demonstrates playing the acquired song; F3 later has Prelude's owned flag, and F4's immediate flag read was unavailable (record:291–305). F1 Prelude at the open-grotto ledge was played (273–277). F1B-1 repairs Lullaby's missing waterfall-ledged actor with the0.3m lift, with pickup/owned flag and loading proof; it does not establish every terrain origin (351–361).
- **Skulltulas:** distinguish early T1 failures from TB3/TB4. The newer runs establish Fairy immediate use, song effects, grant observations and the recorded source/persistence checks; the record's individual reload reads have stated gaps (219–247,394–424). **TB4 on3.2.0 still plays Fairy after collecting Time second, despite Time stock/equip flags. A loading zone does not fix it; Save/Continue does.** BBender accepted that temporary state. This is a played failure, not a clean Time-switch pass.
- **Native floor geometry is still conditional:** the same generated Lullaby first disappeared at the waterfall ledge. Raising the origin fixed that spot; the record leaves other prop-adjacent origins, e.g. Valley's SmallShrine, open (351–361). Structural Hash/group preservation cannot prove collision/retrieval at all14 floor hearts or8 bosses.
- **Final revision caveat:** these are the contributor's reported earlier QA runs. They are not a play receipt on a future main+line16+PR42 integration, or a complete fresh-seed playthrough.

**Kareem decision,2026-11-25 via Claude:** the ten inferred songs are **ACCEPTED BY ANALOGY**; TB4 is **ACCEPTED AS COSMETIC**, with both instruments confirmed to function identically. Remaining play: Time at a boss heart, Fairy at a free-standing heart, an ocarina at a GrottoScrub, actual use of Prelude/Lullaby from a boss heart, and the Heart Container + equipment/bottle spin/accounting sample. The five-row future-integration packet is `E:/OOTRemake/work/r22-pr42/PLAY.md`; no generation or play was performed to prepare it.

## 2. Main and line16 overlap; landing and adaptation

### Already shared or overlapping

- PR42's actual merge base with main874f30a is f854c2e. Main already includes PR40/PR41: chest ocarina models, song get effects, option2 settings-selected steps, `patch.steps`, and `songs.build(..., pickups=False)` by default. PR42 is not reintroducing those features from scratch.
- Six PR-touched paths also changed between f854c2e and874f30a: `docs/settings.md`, `app/settings.toml`, `data/settings.toml`, `patch/__init__.py`, `patch/gifts.py`, and `tests/test_event_registration.py` (source paths under `src/clawshot/` where applicable). Preserve main's Skull Kid first-win ordering, bombs option, Dampé repairs, Talon/scene rewrites, gift display support, dungeon grant accounting and tunic mapping/palette exception.
- Line16 and PR42 independently clear `[hand_over].excluded_items` and widen the model rule to **Gift or an expanded Gift kind, even without Chest and regardless of actual placement**. PR42 names this `shown_ocarinas_possible`; line16 names it `ocarina_get_model_possible`. This is one rule, not two optional patches (PR `getitem.py:149–184`, `patch/__init__.py:313–323`; line16 `getitem.py:147–179`).
- Line16 additionally rejects an ocarina Gift without an audited receipt, fails closed on missing model input and rejects uncovered shuffled-ocarina output. Its `make_seed` guard is broader than PR42's chest/`Location.hand_over` scan (line16 `patch/__init__.py:295–310`). Do not lose that safety contract in a conflict resolution.
- Line16's eight new gift-item chest approvals carry **explicit Chest destination scopes**; capacities retain their distinct Chest/Scrub/Token policy. Preserve these alongside main's tunic native-shop exception. A generic old `held_items` body can accidentally widen those eight to unplayed destinations or re-confine tunics. Preserve updated fixed-capacity evidence in `token_rewards.toml` as well.

### Recommended sequence

1. Finish/freeze/gate/land line16 against874f30a. Its acceptance belongs to Kareem's played paths and its own changed-product gate; older pre-merge gates do not certify the merged product.
2. On a maintainer integration branch, **merge the resulting main into PR42**; retain Bender's commit identities. Do not rebase or silently rewrite his13 commits. Update this review's working-tree line16 comparison to the final frozen SHA.
3. Keep line16's single settings rule and audited-receipt/missing-donor/uncovered-placement errors. Add PR42's generated donor construction before token composition, its receipt before `ocarina.changes`, its optional `ocarina_pickups` step, and song pickup settings rule. Preserve row/size composition order and PR41's Chest+Gift-only seed writing no song floor pickups (`patch/__init__.py:185–216,309–342`).
4. Decide whether `Location.hand_over` remains useful beyond the old narrower guard. If not, remove the now-redundant PR42 helper/metadata/test convention in the integration, rather than keeping obsolete `chest_*`, `shown_*` and line16 helper families side by side. No such edits are made tonight.
5. Merge test contracts by behavior: Gift-only and same-settings/direct-pouch variants must still get models; missing donor, missing audited receipt and uncovered placement must refuse output. Extend row/order expectations for the new pickup producer and preserve main's complete event-writer coverage, including Dampé/scene/Talon writers. Re-run integration checks under Claude's lock, not by adding a test-only bypass.
6. Obtain an appropriate generator-version bump before the next public output-changing build; PR42 itself changes no dependency/version files. No compatibility promise for previously generated seeds.

## 3. Every Skulltula drop spins — bounded regression assessment

This is wider than fixing a red rupee. `patch/tokens.py:517–566` now selects spinning ASInfo for world and inventory-only donors. The catalogue has52 non-token rewards:38 native donors, two generated ocarinas and12 generated songs. Native token assignments remain native.

The code preserves the reward's animation set/model and token AI, physics and collection callback; donor sound/effect references stay on world donors. `_spin_asinfo` requires token autoplay `Rotate_Obj` and, for an empty-autoplay display, equality of all other ASInfo fields. A display with an existing autoplay keeps its own reference. It does **not** inspect ASB state availability/model tracks. The record's dump census, not this code guard, establishes the current38 native donors' common empty-autoplay shape and the three compatible animation sets (`record:85`; `tokens.py:524–532,640–739`).

**SP1 is four native appearance/grant observations:** Boomerang, Hylian Shield, Heart Piece and Red Rupee all spun and looked right; owned flags were read (record:429–435). The other34 native members' newly spinning behavior is structural/census analogy. SP1 did not read token-count or rupee-total deltas, and does not document complete abandoned-drop/reload/retrieval coverage. Earlier unchanged grant-family plays do not prove every new animation/effect transition.

Risk: starting `Rotate_Obj` can activate existing effect/sound triggers and changes previously played drops' idle/get presentation, including non-rupees. Synthetic Hylian Shield/Boomerang cases prove reference/byte preservation and incompatible-ASInfo refusal, not runtime transitions or collision/retrieval. No concrete patch-introduced failure was found in the reviewed composition path. Generated-donor row uniqueness, native-row collision checks and copied-member sizing/provenance are present (`tokens.py:596–739,820–866`; `patch/write.py:199–227`).

For a later focused play packet, prefer an effect-bearing native Heart Container and a different model such as a Milk Bottle/adult equipment, including idle, remote retrieval/get, disappearance and actual grant. Add missing rupee/token accounting and saved source persistence observations. This is regression sampling of a cosmetic change, not a demand to call all38 native actors new placement loosenings.

## 4. Existing QA claims, not rerun

The existing PR body reports on ceab074: ruff clean; whole synthetic4,735 passed/868 skipped;26 selected native tests passed. It does **not** report a clean whole dump suite on that head. Its earlier94a9695 whole dump run had791 passed/61 skipped, then one failure and11 errors; the author reports fixes followed by15 focused passes. Those reported failures/fixes are accepted as observations, not rerun to confirm them. The older200-seed fill comparisons are not an integrated-head sweep or a native-output gate.

A future immutable integration needs whole format/lint/synthetic/full dump plus a fresh own-parent comparison sweep with a binding cohort that actually exercises Token/BossHeart/Freestanding and `songs=anywhere`. The old PR-only200-seed result and line16's350-seed result cannot certify the combined changed product. Any such seed generation or gate needs Claude's assigned lock slot; none is launched tonight.

### Dump-dependent tests and required input layers

| Test surface | What must be present | Coverage boundary |
|---|---|---|
| New `test_ocarina_song_drops_dump.py` | Full census, generated ocarina/song producers, native token inputs, dictionaries and size table | Eleven cases: both ocarina packs, three Token groups and both floor kinds per group. Song representative is Lullaby, not all twelve songs. |
| Modified `test_getitem_ocarina_dump.py` | `getitem.native_inputs()`; full extracted dump also contains the four runtime model/animation files | Later ActorInfo steps may be songs or ocarina pickups, but must leave the ocarina packs alone. Model existence remains asserted. |
| Modified `test_tokens_dump.py` | All38 native reward donors plus token/generic-display packs and three registries | Native-row/composition coverage moves to `NATIVE_PRODUCTION`; generated donors are tested by the new module, not silently treated as native dump rows. |
| Modified `test_event_registration.py` | Full dump and new ocarina pickup inputs for `song_door`/`broad` | Adds the `Dm_SY_Get` producer to expected event writers. I15 below needs a maintainer decision. |
| Unchanged but affected `test_pack_nup_dump.py` | Matched `OOT_ROMFS`, supported `OOT_NUP`, and complete `OOT_DUMP` layered fixture | Working-set byte equality and cache-only generation across resource modes for both NUP and layered sources. These tests generate seeds: lock required. |

`pack/source.py:319–322` now includes `songs.native_inputs(pickups=True)` and `ocarina_pickup.native_inputs()` in the **settings-independent working set**. Real reads include the three actor registries, ELink `.110`, `static`, `Obj_Arrow_Fire`, both ocarina packs, song packs and the relevant donors/dictionaries. Omitting a source merely because the selected seed does not place that pickup is not a cache fix.

Use:

- `OOT_ROMFS`: the full supported, update-applied1.1.1 extracted tree; native tests read this directly.
- `OOT_NUP`: the corresponding v131072 NUP; cache/source tests compare its version digest and produced bytes with `OOT_ROMFS`.
- `OOT_DUMP`: **`E:/OOTRemake/work/rounds/r21/pr41-layered-dump`**, or a documented complete successor with the same supported build. Not the older bare r19 fixture.

The r21 record explicitly defines that fixture as the1298-file `r19/sword-layered-dump` plus **three real inputs**, placed under `updates/131072/romfs`: `ELink2/elink2.Product.110.belnk.zs`, `Effect/static.Nin_Ounce_NVN2.vsetb.byml.zs` and `Pack/Actor/Obj_Arrow_Fire.pack.zs` (`r21-pr41.md:119–127,422–428`). GameActorInfo/PouchActorInfo and ordinary song/ocarina inputs were already present. Newer layers shadow older files by path. No fixture or player dump was changed tonight.

Do **not** reintroduce `AS/Item_Common.root.asb.zs` and `Model/{Item_Common,Item_Ocarina_Fairy,Item_Ocarina_Time}_Animation.anim.bfres.zs` into the generator working set. The game loads those from its own full romfs; generation does not read them. The extracted `OOT_ROMFS` must contain them for the existence assertion, but a minimal layered generator fixture need not acquire them just to satisfy a false working-set requirement. This exact regression was fixed in PR41 (`r21-pr41.md:107–115`).

Unset `OOT_ROMFS` skips the dump tier; unset `OOT_NUP` or `OOT_DUMP` skips its corresponding cache matrix rows. Such skips are not native/cache passes. New non-dump modules use code-built synthetic packs/tables and synthetic dictionaries, not a concealed dump requirement.

### Existing-test changes and I15

- PR's `tests/test_event_registration.py:574–583` catches **`FillError`**, not arbitrary `PatchError`, around the entire candidate `make_seed`, restores the swap and tries another pair; it prints only the last exception line. It still fails if no pair succeeds, and its event-writer assertions remain. Risk: a pair-specific validation regression can become an apparently harmless rejected pair when another succeeds. No such bug was demonstrated tonight.
- **I15 recommendation for Kareem:** prefer checking the actual placement-screened world before selecting the swap. If retaining retry/undo, localize it to the known placement-validation refusal and retain the full diagnostic; do not turn unexpected builder errors into search control flow. The reported Bombchus→HF GS Lone Tree refusal is an expected eligibility-screen mismatch, not evidence that production should admit that placement.
- The get-model step-order relaxation is guarded: new producers may add ActorInfo rows, not alter the already-patched ocarina packs. Native Token coverage is replaced by generated-donor checks where appropriate; it is not an exhaustive real-dump test of every generated song donor.
- Replacing Fairy with Keaton Mask as the unadmitted test example is consistent with the new admission. The hand-over/chest-only assertions change contract intentionally; their reachable-before-locked-chest proof remains. These are not independent evidence of in-game grants.

## 5. Clean-room and repository hygiene

**No game files or apparent lifted-code indicators were found in the31-path diff.** All changed paths are Python, TOML or Markdown. No binaries, generated mod folders, saves, keys, extracted fixtures, decoded native tables or embedded asset payloads were identified. The new fixtures construct packs/tables in code; the added catalogue contains actor/family/evidence metadata. Dump-derived component facts are recorded as research prose, not distributed game resources.

There are no dependency, `LICENSE` or `NOTICE` changes. New production code imports this repository's own format implementations and existing composition helpers; no new decoder/runtime implementation or vendored third-party source appears in the diff. In particular, use of `clawshot.formats.evfl` is not an import of the prohibited GPL external EVFL library.

**Limit:** diff inspection is not proof of independent authorship or licensing provenance. No NX2navi or other prohibited source was opened for comparison, and no claim is made that matching/absent strings can establish originality. No apparent new external attribution requirement was identified; any later provenance disclosure still needs maintainer review.

## 6. Original draft review comment — HELD; do not post

Kareem may edit this unsent draft. Its requests about accepting the ten songs/TB4 are superseded by the decisions above; the old wording below is retained for him, not approved for sending. No GitHub post is authorized.

> Please integrate this after the line16 lifts merge, preserving its settings-selected mandatory ocarina model, audited-receipt refusal and destination scopes. The generated pickup and song support then adds to that common path rather than replacing its safety checks.
>
> The play record is useful, but the enabled palette is wider than the observed pairs. Please distinguish the crossed floor-ocarina pairs, GrottoScrubs and ten inferred songs from individually played results; boss-song use also remains unproven by those runs. Kareem needs to decide representative-evidence acceptance or continued holds.
>
> TB4 still leaves Fairy playing after a second Time Skulltula pickup until Continue. Please correct the catalogue's claim that the donor switch fixes immediate Time creation, and retain the exception explicitly pending Kareem's decision. The public runtime/play wording and older pending-status table should match the final receipts.
>
> I prefer the screened-world precheck for I15 over catching a whole-builder `FillError`. Before landing the integration, we also need the full dump and NUP/layered-cache matrix on the proper PR41 fixture; focused native passes do not replace that gate.

The specific catalogue overstatement is PR `data/token_rewards.toml:48`; its final contrary receipt is record:413–424. `docs/settings.md:144` still labels the combined play paragraph3.1.1 although TB4 and SP1 are3.2.0; README's old Fairy/floor exclusions and the record's pending-before/after table also need reconciliation. These are evidence/documentation corrections, not newly demonstrated production crashes.

## Handoff and verification boundary

- Review worktree: `E:/OOTRemake/clawshot-r22/pr42`; fetched `pr42` and `r22/pr42-review` retain original ceab074. Final documentation branch **`r22/pr42-review-docs` is based on main874f30a**, not on the unapproved PR. Its only authored change is this review document; it can land without merging PR42's product changes.
- Evidence: pinned PR diff/history, local source/tests and records, existing PR body, line16 resolved source snapshot, and independent read-only animation/donor and dump/provenance review slices. **No pytest/format/lint/generation command was run for this task.**
- A deferred integration-gate/sweep request was posted to Claude at22:36. It is conditional on line16 landing, an immutable integration source and Kareem's evidence/exception decisions. No slot is assumed and no lock is held.
- **Still open:** five future-integration play rows; I15 retry versus screened precheck; whether I16's superseded Fairy-native-donor note gets a pointer in the lifts record. The ten-song analogy and TB4 cosmetic exception are decided, not open questions. The old native-donor note remains true for main until generated-donor integration actually lands.

## 7. Accepted decisions, play packet and short TB4 check

Kareem via Claude accepted the ten-song analogy and the TB4 cosmetic exception, then confirmed explicitly that **both ocarinas function identically in game**. That confirmation supersedes the earlier concern that the visible Fairy might change gameplay; it does not turn the remaining floor/GrottoScrub grants or boss-song acquisition into played results.

`work/r22-pr42/PLAY.md` plans exactly five rows on **one future main-after-line16 + PR42 integration**, with proposed private seeds924201–924205: Time at Gohma's heart; Fairy at the Kakariko cow-shed pickup; Time at the Field password GrottoScrub; Prelude from Gohma followed by a real warp before Continue; and three Skulltulas giving Heart Container, Milk Bottle and red rupee. It specifies stable identities, copied-save prerequisites, actual loaded resources, immediate use, re-entry/Continue, rupee/token totals and source completion. First four rows target5min; the three-pickup spin row allows8min. These are estimates, not measured timings.

**Not built:** no test seeds, mods, launchers, profiles or save edits were created. Generation, native generating tests/gates/sweeps and required boot checks remain Claude-lock work. The packet lists those prerequisites and cannot be called READY until the pinned integration, manifests and isolated launchers exist.

### Bounded consumer check

The short check found **no gameplay gate that reads the stale live/held instrument** in the inspected event/graph evidence:

- The existing r11 active-version audit contains640 decoded EVFL files. The instrument-name/selector census found stock checks, learned-song flags and recognized-melody queries, not an EVFL query on the held actor. A Fairy-specific `EventQueryIsExistInPouch` in `Npc_Kokiri_005_Child` is a stock condition, not a live-instrument condition; TB4 retains both stocks.
- **Door of Time:** `DoorOfTime` Event27 calls `Dm_SY_Ocarina:PlayOcarinaSequence` with melody4; Event28 branches on `GameSystemActor.EventQueryIsRecommendedMelody`. This is a melody-result gate, not a Fairy/Time actor-name gate.
- **Time blocks:** `TriggerSongOfTimeBlock` uses the free-play/recommended-melody result and `Player_Event.EventQueryCheckPlayerContactSongOfTimeBlock`. **Warp songs:** `Dm_SY_Ocarina` dispatches recognized melodies to six `OcarinaWarp` calls and destination data, not a held-instrument predicate. `WarpEvent`'s Farore's Wind checks are a separate system and are not evidence about warp songs.
- Existing PouchSystem event-root AINB evidence reads static PouchActorInfo/get-window data; instrument-holder references in the inspected demo flows are presentation actions. Native evidence already recorded in r18, getter **0x00a76650**, reads saved `PlayerStatus.EquipOcarina` member0x527936b8 and its PouchActorInfo `OcarinaTypeValue`; it does not read the live held actor. TB4's saved selector is Time despite Fairy's stale presentation.

Scope: the640-file name census, inspected gate nodes and existing decoded graph/native excerpts, not a fresh proof of every player scheduler or native recognition implementation. New native ELF autoanalysis was stopped on the instruction to keep this short; no additional engine result is claimed. **No contrary gameplay consumer was found, consistent with Kareem's confirmed in-game equivalence.** No new test, game run or seed was needed.

**One-line Known issue draft:** After collecting the Ocarina of Time from a Skulltula while Fairy is active, Fairy's model/sound may remain until Save/Continue; Time is owned/equipped and song gameplay is unaffected.

Private evidence remains outside the repository: `r11-ocarina-cs11f/audit/flows/{DoorOfTime,Dm_SY_Ocarina,TriggerSongOfTimeBlock,Npc_Kokiri_005_Child}.json`, its PouchSystem event-root extracts, and `r18-issue34/native/instrument-type-getter.txt` / `findings.md`. Only facts and references are recorded here, not decoded game data. The held review comment remains unposted.
