# Round 24 — roof pickup (cs24b)

Branch `r24/roof`, source base `7ad5444b`. **READY (play-held): staged, dry-run and Claude boot-check PASS; R1 not played.** No product-code change, fix, full gate, sweep, runtime build or agent game launch. Kareem is finished playing today. The live seed's reward identity stays private; this record calls it **the roof pickup**.

## Report and scope

Kareem's report section 2 (`work/rounds/r24/kareem-2026-11-28-seed.md:23-39`) is accepted as **PLAYED**: adult ledge empty from below/afar and after travel noclip was disabled and Link settled; after a restart it was visible. Earlier child Death Mountain Trail load is resource evidence, not a child visibility result. R0's prior investigation and frozen copies are `work/rounds/r23/roof-pickup-absent-cs22d/{REPORT.md,evidence/,baseline/,mods/}`. No live source/profile was changed or regenerated.

R1 isolates the earlier-child-load hypothesis. A negative R1 result would not disprove the six-hour-session failure or establish that the actor exists but is invisible. No blind height, age, ELink, flag-clear, forced grant or global admission fix is justified before the distinguishing evidence.

## R1 packet and route proof

Packet: `E:/OOTRemake/work/r24-roof/R1/`.

- `Row-R1.bat --live`: template-derived, pinned **Longshot 3.2.0**, one copied mod, overlay unset, own private save/profile/log/cwd. Default, inherited-live-default, and explicit `--live --dry-run` all stay dry. Used rows refuse reset/replay rather than recopying a baseline.
- `PLAY.md`: about **10 minutes**, one uninterrupted child→adult sequence, Save at end, collection optional. R0 fresh-adult straight-to-ledge control is optional: Kareem's relaunch already showed it there. This faithful reproduction is the explicitly requested exception to own-seed play packets; it must use the frozen live-seed copy, not a reroll or altered placement.
- `baseline/`: another full copy of R0's untouched four-file 17:48 adult baseline; `ingame/mods/`: another full copy of its 280 mod files; `ingame/user-roof-r1/`: fresh profile, never R0's profile; `bootcheck-profile/`: independent scratch copy for Claude only. All baseline/mod/profile manifest comparisons passed; no save edits, links or live-source writes.
- Human executable is the stable `builds/stable/v3.2.0/bin/longshot.exe`, SHA1 `3c45549007d4ad5e7a6b010c0928f1a32f0372cd`, runtime source `1f0bf123`. Preflight checks those bytes/version and current game processes. Logs and identity-bearing resources stay under `work/`.

Private save facts, read through `clawshot.save`, after copying:

| Required step | Read-only proof |
|---|---|
| Start adult/uncollected | `Sequence_IsChildhood=false`; source Hash `715147239509454487` unset; save version 2982123. |
| Warp to Temple | Prelude learned; Time ocarina stock1 and selected by `PlayerStatus.EquipOcarina`. |
| Return child / draw again | Both copied Market Static age layers bind the native ungated `SpiritTemple_Prefab_5299` attention/request module. Forest `Step01` is incomplete but not this mod's gate. First adult dialogue already played; Sheik Presence excludes him before Forest completion. Native age-transition Event1 writes the actual era Bool in each direction. Missing shuffled sword stock0 does not block the patched pedestal. |
| Pass child mountain gate | Fire quest `KokiriForestIn` is later than `DeathMtTrailIn` and Letter hand-over; Letter stock1. Native `_OpenGate_Prefab_1fcc` node2 feeds `IsBefore DeathMtTrailIn` to shutter creation; it is false here. `_GateClose_Prefab_6b8b` uses the later opened-state controller. No new item is needed to walk below the ledge. |
| Pass Temple door | Door quest `Complete`, after `Step06`; `Market_Common_f252` nodes3/5/8 open and skip animation on equal/after Step06. The separately false `Market_Child_TimeTempleDoor_Opened` Bool is not the deciding input on that branch. |
| Reach roof close-up | **Not a natural bean ride from this save**: beans stock0 and `IsPlantedMagicBean_SmallFarm.18350441421271687772=false`. `SmallFarm.root` nodes34–36 read this Struct member using the soil instance ID; raw actor Bool64 absence alone was not used as the planting oracle. |

**Provisional route decision: Claude (2026-11-28), not confirmed by Kareem; Kareem may overturn it.** Child below-view and adult below-view use natural walks, real entrances and natural pedestal age change, noclip off. Only after the adult below-view, use travel-only noclip to the roof, switch it **OFF**, settle, then look up close exactly as in the original report. No bean detour or save edit. This is marked a debug travel step in the checklist, not a natural route qualification.

Route evidence: `R1/copy-receipt.json`, `route-probe.txt`, `route-finish.json`, `farms.json`, `bean-save-facts.json`, `temple-route.json`, `temple-door-graph.txt:5-10`, `smallfarm-root.txt:27-38`, `age-transition-events.json`. Native request registry rows point to `Market_Adult_Field_AdultToChild` and `Market_Child_Field_ChildToAdult`; those flows' Event1 writes true/false respectively, Event0 reserves the corresponding age scene. Source implementation references: `patch/age.py:42-82`, `patch/master_sword.py:1-5,179-199`; native quest-order facts: `03-game-data.md:886-891,3659`. sloperinaGZ `docs/FINDINGS.md`, section 1 “Memory and save data” / “Saved or not” / “Save files”, was read first as GPL factual reference only; no implementation copied.

## What the current resource evidence establishes

`patch/freestanding.py:58-104,134-143` selects a saved source by Hash across every census copy, refuses new script bindings and preserves the source identity. `patch/drops.py:50-65` changes Gyaml and adds only the generated actor's global 0.3 m lift. This is not an age-dependent placement transform.

`patch/songs.py:388-435` constructs generated ActorInfo from the world donor with display/grant identity changes, GameActorInfo from the world donor, and PouchActorInfo from the native inventory identity. `patch/songs.py:443-492` clones the world donor pack, removes the donor-specific GameParameterTable/SLink/Capture references and supplies display/animation/pouch/effect references. Native donor lifecycle metadata is inherited unless explicitly replaced; source Hash alone does not make all native lifecycle paths equivalent.

### Effective component/lifecycle comparison

Actual R1 generated/native donor/native heart packs and all three registry rows were decoded privately. **Inheritance matters:** the generated ActorParam's `$parent=Obj_Item_Base` supplies its AI, blackboard, NoRespawn, death, event performer, placement motion and ActorOnly pre-actor settings. Missing child overrides are **not missing components**. Production `patch/shops.py:61-70` resolved the ActorParam chain; `work/r24-roof/resolve_effective.py` asserted the shared persistence/death references and generated/donor AI equality. Evidence: `pack-lifecycle/generated-pack-sanitized.json:1267-1324`, `heart-pack-sanitized.json:1168-1192,1329-1356`, `effective-components-sanitized.json`. Exact generated identity is redacted.

| Contract | Generated roof pickup | Native donor `Obj_Arrow_Fire` | Native `Obj_Heart_Piece` |
|---|---|---|---|
| ActorInfo Calc / Display / Load radius | 45 / 45 / 145 | 45 / 45 / 145 | 20 / 100 / 200 |
| ActorInfo instance / pre-render heaps | 145992 / 13136 | 145992 / 13136 | 161120 / 23200 |
| GameActorInfo | IsRespawn=true, Object | same | same |
| PouchActorInfo category / get / deal | KeyItem / Small / Melody | Bow / Large / None | KeyItem / Medium / HeartPiece |
| Effective root AI | inherited DropItem | inherited DropItem | own Obj_Heart_Piece |
| Effective blackboard | inherited DropItem table | inherited DropItem table | DropActorRespawnData (`RespawnGmdHash`, initial0) |
| Effective persistence / death | NoRespawn / DropItem | same | same |
| Effective event performer | PouchContent_PickUpItem | same | PouchContentUtuwa |
| Heart-specific life setting / liftable override | no Landmark100m override; donor liftable | same | Landmark100m; LiftableRef explicitly empty |

Private row citations: `generated-rows-sanitized.json:12-21,37-49`, `donor-rows-sanitized.json:12-21,38-61`, `heart-rows-sanitized.json:13-22,39-55`. The display/load radii are smaller than the replaced heart's; that can matter for a distant view, but the saved position is not the failure's live actor/camera position. **No culling cause or exclusion is proved.**

The native heart root adds the `QueryDeathIsDead → DeathReason10 → OneShotHeartPieceTakenDeadAfter + ExecuteDeathSignalDeathProcedure` branch; the donor/generated DropItem graph contains binding/physics/rotation work, not that heart-specific branch (`heart-piece-root.txt:3-9`, `drop-item-root.txt:2-14`). The actual native heart's AINB SHA256 `4c617041ab329ce718516dbe2f129038ccaea914d63f328d6bca313f068e3a45` matches the audit's deduplicated graph (whose displayed source happened to be the GV variant). **Do not infer “no retirement” from that difference**: all three inherit the same `DeathParam/DropItem` procedure table. Its native `System/CombinationDataTableData/DropItem_game__death__DeathReasonProcedures...bgyml` inherits Default; Default's `PickedUp` cell explicitly has `IsSetRespawnFlagToFalse=true` (`common-retirement.json:2-18`, `common-retirement-defaults.json:103-110`). The compiled mapping from that field to live/saved flags is not traced here.

**Native donor spawn is separately scripted, not carried into the roof placement.** Native adult Lake Hylia donor Hash `4598657944866228526` belongs to `HyruleField_LakeHylia_Adult_Prefab_5313`: node6 creates on node24's OR of quest exactly Step03 or event EventBool, and deletes when `SubEvent_GetFireArrow` is after Step03 (node7). The sun/arrow trigger has its own time/reticle/`FireArrow_HasPass1stTarget` checks (nodes0–23). Native `SubEvent_GetFireArrow` Event1 writes Step03; Event2 writes Complete. Citations: `native-donor-source.json:2-50,53-74`, `native-donor-spawn-root.txt:4-14,22-26`, `native-donor-event.json:2-38`. The generated DMT source remains ungrouped and has none of this donor quest's AiGroup bindings; an earlier child DMT load cannot acquire this age-specific Lake module merely by inheriting the donor pack.

The source's native/generated `Bool64bitKey` metadata is byte-field equivalent: Hash `715147239509454487`, reset24/save0 (`R1/roof-save-metadata.json`), and the frozen baseline has it unset. Common `NoRespawn` is therefore **not a generated-versus-heart difference**, nor is registry `IsRespawn=true`. The generated DropItem blackboard has transient, non-recorded drop/attention flags (`generated-pack-sanitized.json:1063-1139,3067-3071`), while the heart selects `DropActorRespawnData` (`heart-pack-sanitized.json:5-9,1132-1142`). Neither inspected graph declares a per-name “already appeared” flag; inventory identity/history and the donor quest are distinct contracts. This bounded absence does not prove that compiled native code has no temporary per-Hash/per-name appearance cache.

**[INFERENCE] What could depend on the earlier child visit:** reuse/reset of the generic donor actor's live instance, streaming/culling state or unsaved per-Hash/per-name state across the two age Bancs. The shared Hash is an identity surface, not proof of a broken cache. No emitted age predicate differs: both placements use one generated pack/row set, unchanged source identity and the same lift; no age-specific spawn/retirement gate was added. The data identifies plausible state boundaries and meaningful differences from the native heart, **not the failing native instruction or a justified patch**.

The original log's child DMT Dynamic/Static loads are lines29611/29612, generated pack29619; adult Static164679 and Dynamic164680, without another logged pack line. Restarted session adult Static3755, pack4358, followed by Kareem's visible observation. Original registry overrides loaded at75–77. No actor/resource warning candidate was found in R0's adult-entry window. Retail log silence does not distinguish missing actor, retired actor, rendering/culling or lifecycle suppression.

**Important logger limit, reference-source evidence:** `work/tools/longshot-src/host/mods.c:922-930` logs each mod entry only once and caps logged entries at200; `docs/dev/reference/mods.md:89-95` documents that cap. `host/nn_fs.c:191-206` resolves mod paths on a read-only mount, and `:838-842` implements the cacheless MountRom overload. Reference checkout HEAD is `79d192c655b52ef69a42918e385ff79b6dfabd1f`, **not** the stable binary's unavailable local source pin `1f0bf123`; do not silently certify source equivalence. **[INFERENCE]** The missing second pack line is compatible with game resource reuse or logger suppression; it does not prove no second open, a living child actor, or an adult creation failure. The inspected resolver path is not a proof that the game has no cache.

The reference has opt-in successful-open tracing at `host/nn_fs.c:1084-1088,1199` (`HOS_FS_TRACE`). Its shown read trace at1250 is additionally inside a nonzero delay branch1249, so tracing every read must not be promised from that switch alone. No trace switch/delay injection was added to R1. Detailed bounded note: `work/r24-roof/runtime-lifecycle/REPORT.md`. No runtime code was copied or changed.

## Three private test seeds and exposure scope

Generated **9242401, 9242402, 9242403** with production `gifts.seed_setup → patch.make_seed → patch.write_seed`, using `shuffle=(Chest, Gift, Scrub, Token, BossHeart, Freestanding)`, `songs=anywhere`, empty fast-start, otherwise defaults. Actual workers1 / BelowNormal, sequential, **no lock**, explicitly authorized for this small investigation (not a sweep). Each stage's real process probe found no non-bootcheck player. All three writes completed with production fill/beatability; no manual placement or test-only palette. Native files and outputs remained separate; full private evidence: `work/r24-roof/{generate_samples.py,sample-generation.log,samples/summary.json}` and each numbered `*-shared-age.json`.

Written outputs contain 232/233/233 resources and 19/26/25 search spheres respectively. Durations 154.92/174.84/164.88 seconds. This proves emitted file structure and the model's search, not game visibility.

**Every actual shared-age direct generated pickup found in those three outputs:** only **GV Waterfall Freestanding PoH**, seed9242401, Hash `16129198288828948135`, present in both `Banc/GerudoValley/GerudoValley_{Child,Adult}_Static.bcett.byml.zs`, with matching `Phive.Placement.ID`. Seeds9242402/3 have none. The census inspected actual emitted Banc trees for generated direct world pickups, grouped by scene and Hash, rather than assuming that a possible palette item was placed. Skulltulas' separately spawned drops are not incorrectly described as floor actors placed in the Banc.

The full **potential** same-scene/both-age source exposure is ten native heart-piece Hashes. These are not ten observed failures or ten generated sample placements:

| Location | Source Hash | Sample with generated pickup |
|---|---|---|
| DMC Volcano Freestanding PoH | 744856631664786545 | — |
| DMC Wall Freestanding PoH | 10331043360028932045 | — |
| DMT Freestanding PoH | 715147239509454487 | — |
| Colossus Freestanding PoH | 10592092054086534681 | — |
| GV Waterfall Freestanding PoH | 16129198288828948135 | 9242401 |
| Graveyard Freestanding PoH | 2157466067026784951 | — |
| Kak Windmill Freestanding PoH | 13389209437182306002 | — |
| Kak Impas House Freestanding PoH | 17926402522258180222 | — |
| ZR Near Domain Freestanding PoH | 4189391771527808272 | — |
| ZR Near Open Grotto Freestanding PoH | 11455676800795329345 | — |

Each source is in its area's Child/Adult Static files; both Kakariko sources also have an Adult Alternative Static copy. Full census file paths are in `work/r24-roof/shared-age-native-candidates.json`. **[INFERENCE]** If R1 isolates a generic shared-age generated-floor lifecycle defect, all ten become regression candidates when their own seed emits a generated actor. An isolated DMT geometry/long-session defect would not establish that blanket scope.

## Verification and play boundary

- `uv run --frozen python E:/OOTRemake/work/r24-roof/prepare_r1.py`: copied 280 mod files and four baseline save files; all corresponding SHA256 manifests match. Source baseline/mod remained unchanged. Printed typed save prerequisites; no game launched.
- Read-only route probes inspected copied placements/flows and native metadata/cached native graphs; native gate modules' current source hashes were checked before using their cached JSON. The first historical graph-helper invocation failed because its old worktree import no longer exists; supplying this worktree on `PYTHONPATH` fixed that printed import cause. No game-data write.
- Actual `cmd.exe /d /c Row-R1.bat` matrix: default, inherited `CLAWSHOT_ROW_LIVE=1` without explicit live, and `--live --dry-run`: **3/3 exit0**, preflight PASS, dry command printed, no human-start marker. Results `R1/dry-checks.json`, individual dry logs. No native process started. Launcher contains no `hookshot.exe` launch target.
- READY (play-held) posted on `cs-r24`. **Claude reports boot-check PASS** on Longshot 3.2.0 with his own independent scratch user (not the supplied `bootcheck-profile`): crash0, fatal0, save mounted, exactly one mod, 22 mod file lines; human profile untouched. Receipt `E:/OOTRemake/work/rounds/r24/bootcheck-r1.txt`, log `E:/OOTRemake/work/bootcheck/r24-roof-R1.log`. This is Claude's startup result, not an agent launch or age-sequence play proof. Kareem plays when he chooses.
- No product change: per round instructions, **no gates**. Three explicitly authorized own samples run sequentially at `CLAWSHOT_WORKERS=1`, BelowNormal, no lock; not a sweep or release gate.

## Held outcome / next evidence

**R1 NOT RUN.** Neither “reproduced” nor “not reproduced” is claimed. Preserve the played profile/log before interpretation. Record child below, adult below before debug travel, adult close-up after noclip off/settle, elapsed times, optional collection and final Save. Keep all reward/actor identity-bearing logs under `work/`.

If R1 reproduces, identify the actual lifecycle/streaming suppression before proposing a separately committed fix, consumer-visible regression and fresh v2 packet with same-main control. Never change this staged seed or its played profile. If it does not, record **not reproduced in R1** with the actual checks; the next capture should log the source instance's creation/retirement/destruction/culling decisions across both era scene loads, not simply count pack cache loads. No runtime instrumentation or product fix is implemented here.
