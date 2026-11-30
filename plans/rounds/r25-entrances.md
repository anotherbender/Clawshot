# Round 25 — entrance shuffle research (cs25f)

Research only, `r25/entrances`, `openai-codex/gpt-6.1-sol`, 2026-11-30. Base/main at staging:
`0203456e40af39dbce0b59cefd177145ce978a0d`. No product, setting, world, fill or location changes;
no gates, sweeps, seed generation, game starts or runtime builds. Entrance shuffle remains unsupported.
**READY (merge), docs only.** Prototype built/dry-run; Claude reports title boot PASS for both arms.
Doorway routing is **not played**. One optional three-minute natural-save walk is staged, not a merge gate.

## Scope, sources and earlier evidence

Read the round lineup/ownership and architecture/orchestration/data/world/decision references before tracing.
The earlier-plan search preceded native reads. Relevant inherited boundaries:

- `04-world-format.md`, Reachability/Not carried over: exits currently name target regions, not physical door
  identities; `savewarp`/boss-room metadata were dropped. The time search exists, but current time-access
  shortcuts are not an entrance-shuffle proof. `r2-world.md:77-106` records those original decisions.
- `r9-sheik.md:8-85`: Prelude and adult return depend on Forest **quest completion**, not owned Forest
  Medallion. Free time travel changes a pedestal binding and Sheik presence, not arbitrary destinations.
- `r17-bugs.md:5-21`, updated by `04-world-format.md`'s no-save-warp certificate: indoor songs work;
  child Bolero cannot walk out; Colossus is warp-exit-only at either age by Kareem's later ruling. A reward
  at the arrival cannot provide its own escape, and owning Farore's Wind is not a saved return point.
- `r19-scenes.md:7-47`: caller boundaries, ordered story writes and event history survive a lesson skip;
  the cinematic, item reward and exit are different contracts. `r19-audit.md`, sections3a–3b, warns about
  landing/reload hangs and map-visit state; another project's report is not a reproduced Clawshot defect.
- `r23-overview.md` / `r24-overview.md` and their scene/pickup records: no entrance feature merged.
  The roof incident was closed without reproduction; it is not evidence that scene reload repairs entrances.

Native build: `e0f3ccfa`, read-only `E:/Games/Hookshot/romfs`. Private research/output:
`E:/OOTRemake/work/r25-entrances/`. Compressed native BYML was read with Clawshot's format readers;
existing decoded EVFL and complete AINB exports supplied caller facts. The Abyss AINB YAML exports contain
node/string inventories, **not complete connection/parameter evidence**; complete historical exports are
under `work/r4-fast-start/ainb_json/`. No prohibited project source was opened.

sloperinaGZ `docs/FINDINGS.md` **§1, Memory and save data**, was read before tracing. Its facts distinguish
saved fields, transient state, Struct members and BoolExp formulas; fixed String64 indices are not a
portable save schema. §§5.16/5.18 supply a concrete warning about mismatched door/pad arrival contracts.
GPL material is facts-only; no implementation or decoded game trees are committed. Public comparison
notes are not substitutes for native evidence or played acceptance.

## 1. The destination is explicit, but an entrance is more than two strings

**Yes for cross-Banc exits.** A placed `FieldAndDungeonEntranceEventRequestActor` carries instance
`Dynamic.NextBancParamNameChild`, `NextBancParamNameAdult`, `NextStartPosName`, `NextEventName`, and
`FirstEventName`. Optional first/repeat-event predicates, alternative layers, air starts and map-icon
behavior are part of the contract too. These are actual names, not N64 entrance indices.

Native sources:

- `Pack/Actor/FieldAndDungeonEntranceEventRequestActor.pack.zs`, members
  `Component/Blackboard/BlackboardParamTable/BancChangeEventRequest...bgyml` and
  `AI/BancChangeEventRequest.root.ainb`: the destination/first-event fields are instance parameters;
  `QueryBancChangeEventRequestArg` supplies the event arguments.
- `RSDB/GameBancInfo.Product.111.rstbl.byml.zs` resolves a Banc row to its load resources.
  Destination `StartPos` actors in the target Static/Dynamic Banc identify position/rotation.
  They are not interchangeable with an ordinary `DestinationAnchor` or with an event-starting actor.
- `Event/EventFlow/Dm_SY_BancChangeGo.bfevfl.zs`, **Event50** reserves the Banc with
  `NextBanc`, `NextStartPos`, `BootEventName`, and **EventStarterName = NextStartPos**; **Event0** uses
  the alternate air start while retaining the ordinary starter. The map load/arrival follows that request.
- sloperinaGZ FINDINGS §5.18: door reservations and song-pad reservations differ in starter/boot-event
  policy. Its pad crash is external evidence, not our played result. Native Event50 independently confirms
  why editing only the map/start strings can select a non-existent event starter.

Private `probe.py` scanned native Bancs, retaining **2,091 relevant actor records across151 files**;
162 records are `FieldAndDungeonEntranceEventRequestActor` placements (age/alternative copies included,
not162 distinct shuffle slots). The filter is a research inventory, not a complete entrance census.
An initially empty owning-group column came from formatting typed U64 Hashes with `str` instead of
`int`; the printed zero exposed it. The corrected comparison found947 records with owning groups.
The prototype never depended on that diagnostic column.

### Feasibility by transition kind

| Kind | Native storage / qualification | RomFS feasibility and first-pool decision (proposal) |
|---|---|---|
| Cross-area loading zones, dungeon mouths | Instance Banc destination/start/arrival bundle, shared Banc-change flow, target GameBancInfo/StartPos | **Direct data edit demonstrated structurally in both directions.** First candidate pool: explicit, generic-departure paired dungeon mouths; not all doors. |
| Ordinary house/shop or in-dungeon room doors | Physical door actors/AI and movement/open flows; not necessarily a Banc boundary | **Not a generic destination-string shuffle.** Separate census required; do not mistake opening/room streaming for a cross-scene exit. Keep out initially. |
| Grottos | Placed request actors link local anchors; `GimmickFlow_Common:HidingHole_Entry_01` / `HidingHole_Exit_01` warp locally inside their overworld Banc | Same-Banc anchor reassignment is plausible; cross-Banc grotto shuffle needs a new transport/event contract. **Not demonstrated by the dungeon prototype; exclude first.** |
| Boss entrances | Boss arenas and door/room/encounter machinery belong to the dungeon; a physical boss door is not automatically a separate scene row | More than an exterior destination swap; completion/respawn/reward coupling must be separated. **Exclude first.** |
| Warp songs | Shared ocarina warp dispatcher, named destination starts, pad-specific arrival | Data-retargetable caller, but one-way, age/instrument/return safety and distinct starter policy. **Separate later pool.** |
| Owl flights | NPC/cinematic flows and explicit landings, not ordinary two-way doors | Data candidates with source/story/camera dependencies; **exclude first**. |
| Blue warps / sage returns | Boss clear, sage/reward/quest chains and reserved landings | Destination exists, but changing it must retain completion, reward and world-restoration order. **Exclude first; do not pair by boss location alone.** |
| Sheik scenes / free time travel | Song lessons, story transitions and pedestal era change are distinct mechanisms | Free time travel is not free destination travel. Keep native lesson/return policy; **exclude from entrance pool**. |

The latter rows are refined by the caller trace below. Feasibility means a writable native contract,
not a claim that every combination works on Longshot or emulators.

### Ordinary doors and grottos are not all scenes

`Common_Dungeon_OpenDungeonDoorSingleMove.bfevfl.zs` **Event27** moves Link to `PreOpenPos`;
Events36/0 use `EventPlayerOpenDoor`. This is local movement/opening, not a Banc reservation.
Kokiri house doors are placed in the same forest Banc as their interiors; the special opening-house
`Obj_Kokiri_Door_A_01` uses `OpenEventName = Dm_Kokiri_0045`, with the Saria/visit-state scene described
in `03-game-data.md` §14. Do not globally replace that event to obtain an interior shuffle.

Concrete grotto chain: `DeathMountainCrater_Adult_Static`, request actor **9691223358851344835**
(`HidingHole_Entry_01`), its `Gimmick_Ocarina_Appearance_01_Common_2983` group and linked local anchors;
exit request **4032113440286377236**, `Gimmick_GetOnMagicBeanLeaf_A_02_Move_65e4` group.
`RSDB/EventSetting` maps both requests to `GimmickFlow_Common`. Its **Event59** uses
`EventPlayerWarpToStarterLinkAnchor(DestinationAnchor, HidingHole_HoleEntrance)`; **Event90** targets
`HidingHole_HoleExit`; **Event190** walks toward `HidingHole_FieldExitGo`. There is no destination Banc
in that local transport contract. Link references disambiguate repeated anchor names among grottos.
Preserve the trigger/cover, local binding, exit staging, horse handling and autosave, not just an anchor's Name.

### Warp callers, rather than an entrance-number table

Current-native flow/pack probe: `work/r25-entrances/warp_probe.py`, `warp-probe.json`,
`reserve_banc_change.json`, and `warp-findings.md` with per-entry/event citations. The traced flow
reservations share `GameSystemActor.EventReserveBancChange`; its pack module writes unsaved
`Sequence_Reserved*`, then Sequence performs the load. Named starts are mirrored in
`Banc/BancBasedResource/StartPos.byml.zs` (and the AoC1 table). The runtime's table-versus-actor
lookup is not established, so this prototype reuses both existing names and existing coordinates.
Flow warps normally use an **empty starter** plus PlayerPos/timeline arrival; native empty boot
events also exist. That does not make a door's StarterPos arrival safe at a song pad.

**Warp songs:** `Dm_SY_Ocarina:PlayOcarinaFree` calls `OcarinaWarp` with explicit
`ChildBanc`, `AdultBanc`, `NextStartPos`, `MessageId` parameters:

| Song | Call event | Destination family / start |
|---|---|---|
| Minuet | Event77 | SacredForestMeadow / ForestMinuet |
| Bolero | Event15 | DeathMountainCrater / FireBolero |
| Serenade | Event16 | HyruleField / WaterSerenade (Lake is within Field) |
| Requiem | Event17 | DesertColossus / SpiritRequiem |
| Nocturne | Event18 | Graveyard / ShadowNocturne |
| Prelude | Event20 | Market / LightPrelude |

Reservation events22/291/296 choose the age/story path. Retargeting is RomFS-feasible but **not merely
changing the three destination strings**: ordinary arrival branches on the melody played, not the
place reached. Adult Prelude can invoke `AllSage:GetArrowLight_OcarinaBackTimeTemple` (Event311);
child Prelude after Nabooru's capture can boot `SageOfSpirit_OcarinaBackTimeTemple`, using Temple
coordinates. Serenade/Requiem set `HidingHole_AFK_ON`; Prelude also resets Richard's timer.
Warp prompts would otherwise name the old destination. `EventQueryPlayerIsAbleWarp` remains opaque;
do not broaden permissions or remove the existing instrument/return guards from this scan.

**Owls differ:** Trail owl actor **12462382357514187119** uses
`Npc_Kaepora_DeathMountainTrail/Event45` to reserve Kakariko child at `FromMountainTrail`, booting
`Dm_DeathMtTrail_0035`. That boot contains Kakariko-specific Link/owl positions, so it cannot travel
unchanged with an arbitrary new map; preload must change too. Lake owl **8515476870752834170**
instead reaches `Dm_LakeHrl_0011/Event53`, a local position/rotation warp within HyruleField child,
plus terrain/camera/owl handling. Cross-Banc Lake owl shuffle would add a transport, not retarget a
native exit row. Existing `owl_skips.py` owns talk changes in both NPC flows; future edits must compose.

**Blue warps:** `Gimmick_Warp_FromDungeon_061c` binds a boss-room area, pad and request actor.
`RequestEventName` resolves through EventSetting to `Dm_SY_BancChange_EscapeDungeon`; Jabu's first
escape also uses `Dm_InsideJabu_Jabu_0050`. First/repeat-clear branches differ. Child stones are granted
by destination scenes; adult medals are granted in SageRoom, followed by completion/restoration and
literal exterior landings. Repeat arrivals still have destination-specific timelines. Rewriting only
the final Banc can lose rewards/quest writes or run a cutscene in the wrong geometry. The same request
names also appear in DreamWorld boss-rush stages; their override behavior is not established here.
RomFS feasibility is **partial**: a later design could preserve the complete first-clear chain and
append an age-correct hop after its final native arrival (extra load), with a separate repeat branch.
That is an unbuilt proposal, not permission to omit any completion, reward or clock writer.

**Sheik / free travel:** Sheik lessons have no Banc reservation; Link's local staging and Sheik's
disappearance are not a new destination. Nocturne's Kakariko handoff is instead attached to seven
Kakariko-bound exit actors through `AddEventFlag`/`AddEventName=KakarikoVillage_Arrive`, then
reserves the burning/Alternative scene chain. These keys belong to the target, not the physical source.
Pedestal travel reserves Market child/adult with **absolute vectors and empty start names** in
`Market_Child_Field_ChildToAdult` / `Market_Adult_Field_AdultToChild`; the first pull separately passes
through `DoorOfTime`'s SageRoom/Rauru chain. Existing `age.py`/`door_story.py` preserve those contracts.
Free-time-travel is not a general warp pool. Farore's Wind uses its native established point and
`FaroreWindArrive`/Banc extra state; owning it alone remains no return certificate.

**Dungeon/boss distinction:** Jabu has both the normal entrance actor and the fish/eating flow
`Get_StoneOfWater:StoneOfWater_JabuJabuEat/Event1`; both would need retargeting. Main-game boss rooms
are inside their dungeon Bancs, with boss-room StartPos/GameSafety/encounter state, not separate
`*Stage` scenes. DreamWorld's similarly named stages are boss-rush areas, not replacement main-game
boss destinations. Boss shuffle would add cross-Banc transport and encounter/respawn handling.

## 2. Save, respawn, reload, time and state

Evidence: current `GameData/GameDataList.Product.110.byml.zs`; full native `Sequence` graphs,
`Banc/GameBancParam/*`, `WorldMgr/WorldParam/*`, `RSDB/GameSafetySetting` and arrival flows.
Detailed private citations/node indices: `work/r25-entrances/save-time-findings.md`, with current
full decodes in `ainb_json/Sequence/` and readable `seq_txt/`. A parent read-only probe independently
confirmed the location/reservation save indices below and **18/18** key Sequence exports byte-matching
the historical full exports. Event-flow references below use historical same-build exports; this is
static evidence, not execution. No binary/runtime experiment was done.

### What location survives a save

The schema marks `Sequence_CurrentBanc` (String64), `PlayerStatus.SavePos` (Vector3),
`PlayerStatus.SavePosRadY` (Float) and `Sequence_IsChildhood` (Bool) saved in progress file0.
The `Sequence_ReservedNextBanc`, reserved start/position/starter/boot-event fields are **unsaved**
transition requests. No saved entrance-name/previous-door field was identified in the traced schema
and callers; that is not proof that every unnamed/native state field has been explained.

`PlayerStatus.CurrentPos` has save index **-1** in the native schema, unlike `SavePos` (index0).
This contradicts sloperinaGZ FINDINGS §9.7's statement that a save stores both; the schema and
the actual Continue caller, not that external sentence, are the basis here.

| Operation | Traced native mechanism | Consequence after a moved door, not played |
|---|---|---|
| Save then Continue / + menu Load | `TitleToMainWithLoadSave` nodes5–12 and `_LocalModule_bde133631675` build `ChangeBanc` from saved CurrentBanc, SavePos and facing; empty start-name, no arrival boot request | Returns to the saved **destination Banc's safe point**, not automatically the old exterior or the shuffled source mouth. The safety search can adjust the final position. |
| Death → Retry | `DmF_SY_GameOver` returns Retry; `Retry.module` uses CurrentBanc/SavePos/facing, with optional last-game-over save and `OnLoadGameSaveData` | Reloads the actual selected saved destination state, not the shuffled source. Native life refill to three hearts is separate. Do not promise the exact death tile or last door. |
| Void-out | `DmF_SY_FallDown`: PlayerAbyss → TraverseAroundAndWaitCreateActor → PlayerPostAbyss, no Banc reservation | Same-Banc restart point, which local restart-area/anchor logic can update or invalidate after entry; not a general savewarp home. |
| Scene reload | A save reload follows Continue; a physical re-entry or same-scene warp instead follows its requested start/arrival contract | “Reload” is not one operation. No reserved entrance survives an ordinary save load; re-entering the moved mouth still uses the patched route. |

`OnLoadBancParam` selects an explicit valid start-name or the provided vector; `SceneBeginning` runs
`SeqQueryPlayerSearchSafetyPlace`. Local `InvalidateRestartArea`, `HoldSensorHitInfoSendSwapRestartPos`
and `HoldSensorHitInfoForceEnableRestartPos` mechanisms matter after landing. Quest-selected
`GameSafetySetting` no-escape areas/anchors and warp prohibitions remain live. Therefore “Continue
uses the new dungeon” is a caller deduction, **not certification that any arbitrary landing/save is safe**.

**Concrete entrance-keyed exception:** `HountedWasteland_Field_Restart` chooses the Fortress/Colossus
restart side using saved `HountedWasteland_ArrivedFromColossus`. Arrival entries
`FromColossus_ArriveWasteland` / `FromGerudoFortress_ArriveWateland` write it. Keep it with the
destination-side entry contract; no universal “respawn ignores entrances” claim is justified.

### Age, clock, music and persistent scene state

- `LoadBancImpl` nodes19–36 applies destination GameBancParam `IsForceSwitchChildOrAdult` and
  `IsChildWhenChangeBanc`. The traced overworld child/adult variants force that era; ordinary dungeons
  preserve incoming age. Doors choose their age-specific destination row, and some additionally select
  an Alternative variant. No era may be manufactured with Longshot's debug-age control.
- Ordinary door transport does not imply a clock reset. WorldMgr time is global, but per-Banc sun/moon,
  indoor/fixed palettes and `IsSunSongMakesMiddleTime` affect presentation/song behavior; story flows
  can explicitly set time. Dodongo clear sets noon; Water's escape sets5:30. The saved clock field was
  **not identified**; no guessed field is proposed for writing.
- Preserve the existing clock-ready chain (`04-world-format.md`, Time of day / Door modes;
  `r16-time.md`, superseding rc7 follow-up): `HyruleField_ArriveEntrance`, Impa's real send-off and the
  first-adult hold are distinct. A relocated entrance or warp can bypass their native writers. Do not
  infer that a daytime fixed-palette scene proves a working global clock, or pre-mark the writers.
- `Dm_SY_BancChangeGo` changes scenery using the target Banc; `OnLoadBancParam` node21 applies its
  `SoundSceneryName`. `AfterLoadSaveData` resets/synchronizes sound. Music also depends on global
  story flags: the inherited missing-owl-panorama BGM interval in `03-game-data.md` §46 is a concrete
  example. No generic per-door music table was identified; wrong arrival history can still affect music.
- Arrivals write saved state keyed to **how** the destination was entered. Native
  `Dm_SY_BancChangeArrive_DeathMountainTrail_03` starts Event393→392→394: GoronCity=false,
  DodongoCavern=true, MountainCrater=false in the `MountainTrail_ArriveFrom*` family; those flags affect
  Tektite creation/presence. River arrivals affect blue Tektites; Training Ground records entrance
  use; first adult Field and Lost Woods arrivals have their own histories. Specialized departures
  reset Kakariko Cuccos or record Goron City approach. Treat arrival and departure as separate writers.
- Banc-change/load reset calls include reset types0 and8; day change uses type1 (NPC schedules).
  Their interpretation as reset-mask bits is an inference supported by call sites, not a claim that
  every persisted puzzle resets. Permanent collection/quest state retains its native flags and IDs.
  Visit/title-card and explored-room state must still be checked by normal entry, not teleport.

**Prototype-specific risks:** neither dungeon forces age, but Gohma's native blue warp reserves
`KokiriForest_Child` without an age branch; the forced-child destination implies an adult Deku clear
could become child. King Dodongo's escape independently chooses its native Trail landing and noon.
The prototype moves the Deku first-arrival/quest bundle to Trail's entrance as intended, but neither
blue warp is retargeted. **Do not clear bosses in WALK-01.** Native `OptimizeChangeBancUnits` prefetch
metadata in GameBancParam is also unmodified; exit-linked prefetch anchors remain in place.
Whether stale prefetch merely wastes work or affects loading is **unproven**, and title boot does
not exercise those routes. Production must trace/update prefetch along with routing.

## 3. Minimal implementation proposal — not product authorization

Proposed by cs25f; maintainers decide admission/defaults. **Should a first experimental option shuffle only
paired generic-departure dungeon mouths, leaving boss doors, blue warps, grotto/local doors, songs and owls
native?** Posted to the round thread; no option is added here.

1. **Physical entrance definitions, separate from translated world files.** Stable ID = source Banc path plus
   actor Hash, or flow/entry/event for an eventual flow-based endpoint. List every child/adult/alternative
   copy, source world region, source rule, reverse endpoint, target Banc/StartPos, arrival/starter policy,
   optional first-visit predicate and evidence. Distinguish a room door, local teleport and cross-Banc edge.
   Never use a list position, visual door name alone or an N64 entrance index as its identity.
2. **Paired topology before item fill.** A permutation of paired endpoints changes both outward and return
   edges atomically. Swapping A→a and B→b gives A→b, b→A, B→a, a→B; it does not silently make an
   independently shuffled one-way pool. Validate all age/layer copies, safe landing, target starter and
   target availability; forbid unsupported age/air/story combinations rather than guessing.
3. **World model.** Resolve entrance IDs into the seed's actual target regions before reachability/fill.
   Source physical access/locks remain at the source; dungeon traversal, checks, keys, boss completion and
   hints remain with the destination dungeon. A moved door does not move its checks or change their IDs.
   Add explicit arrival/time/age/return metadata where the existing region-only edge loses information.
   Do not enable `entrance_shuffle` while leaving `ensure_tod_access` shortcuts or native edges active.
4. **Fill and proof.** Use the resulting topology for every assumed-fill stage, key constraints, first-pull
   minimum/return-kit proof and sphere/softlock replay. Preserve child-prefix chronology and age-usable
   escape inventory. The native verified-trap scope is not enough to certify newly created entrance traps:
   qualify and include all new arrival/return components. No unconditional savewarp edges; Farore's Wind
   ownership supplies no established return point. Songs cannot rescue their own acquisition frontier.
5. **Patch.** Validate expected actor/type/route values; compose route changes with existing Banc writers;
   transplant the compatible destination bundle, including first/repeat events, while retaining source
   triggers/anchors/Hash/locks. Write both reverse directions and every layer copy, update resource sizes,
   and decode/inverse-check the complete written trees. Add every new input to pack-source declarations;
   future production work needs the pack dump test, not a folder-dump-only claim.
   Trace the GameBancParam optimization/prefetch units and exit-linked preload anchors too, plus the
   native Init/Add/Next event selector (its priority is not established here). Reuse existing start names
   until the relationship with `Banc/BancBasedResource/StartPos.byml` is proven; its lookup implementation
   was not traced. An arbitrary new placed StartPos is not assumed sufficient.
6. **Serialization.** Save the deterministic entrance permutation and its version in private spoiler/play
   records so fill and writer consume one topology, not separate RNG draws. Off must retain today's graph
   and bytes. Candidate permutations must satisfy connection and age/return invariants before any output
   is published; an unsatisfied proof is a generation failure, not a vanilla fallback.

No current settings/fill/world API is changed. Production qualification would require focused synthetic
contracts plus the ordered full gates and at least200 broad +50 Defaults +50 Recommended seeds (zero
exhausted), with a cohort where the new topology binds. None is appropriate to run for this docs track.

## 4. Private prototype and observed offline proof

**One candidate prototype:** paired Deku Tree / Dodongo's Cavern mouth swap, no seed, vanilla items/story.
An accompanying native/main control preserves the old behavior. Private root:
`E:/OOTRemake/work/r25-entrances/ingame/`; `CHECKLIST.md` is Claude's boot handoff.

| Source actors (Static Banc) | Candidate route |
|---|---|
| Kokiri child **5055470052273839817**, adult **11591212048579065524** | Dodongo entrance |
| Trail child **14899609633248452346**, adult **7450436466790279046** | Deku entrance, retaining the native Deku first-visit arrival bundle |
| Deku interior **7202597688446125475** | Trail's Dodongo-mouth landing |
| Dodongo interior **13182986850363170417** | Kokiri's Deku-mouth landing |

All six departures already use `Dm_SY_BancChangeGo`; no specialized departure is borrowed across sources.
This is why Well (Kakariko alternative handling), Jabu (special departure) and Ice (two mouths/air paths)
were not used for the first diagnostic. Source blockers, geometry, anchors, actors, AiGroups, dungeon
state and blue-warps stay native. A boss clear would therefore still use its vanilla blue-warp route;
this is deliberately **not** a playable shuffled-dungeon seed.

Observed commands/results (research scripts outside the repo):

- `uv run python E:/OOTRemake/work/r25-entrances/probe.py`: native census above.
- `uv run python E:/OOTRemake/work/r25-entrances/stage.py`: **exit0**; six route edits only, exact
  inverse whole-tree equality, target GameBancInfo rows and unique named StartPos resolve at both ages,
  written compression/BYML readback and all resource allocations pass. `prototype-proof.json` stores the
  detailed private receipt/hashes. Output per arm: six Static Bancs plus resource size table, **7 resources**.
- Candidate built through existing `patch.write.write(Plan([], [], []), extra_changes=...)`; **no fill**.
  Control uses the exact same seven native resource paths/bytes from the supported dump (main's native
  entrance behavior); no seed or game flag changes in either arm.
- Real `cmd.exe /d /c` invocations with `CLAWSHOT_DRY_RUN=1`: **4/4 exit0**, candidate/control × human/
  bootcheck profiles. `launcher-dry-runs.json` records actual output; no executable was started.
  Both copied/adapted the current Longshot template, pin **Longshot 3.2.0 stable**, clear
  `HOS_FS_OVERLAY`, and select exactly one real mod directory. Launcher inspection found no
  `hookshot.exe` target. Human and bootcheck profiles are separate empty `save/` folders; no original
  seed, save, account/options or installed runtime folder is written.

Launchers: `Test - entrance-candidate.bat`, `Test - entrance-control.bat` in that private `ingame/` folder.
`CLAWSHOT_BOOTCHECK=1` selects independent `bootcheck-candidate` / `bootcheck-control` profiles.
Claude's receipt `E:/OOTRemake/work/rounds/r25/bootcheck-entrances.txt`: **candidate/control title boot
PASS**, Longshot3.2.0, crash0/fatal0, save mounted, one mod and13 RomFS entries each. The13 are the
runtime's overlay entries, not13 authored files (there are7 files per arm). This proves discovery/load
to title only. The receipt does not show a doorway traversal or any changed Banc loading in play.

## 5. Played qualification needed before a production feature

### Optional WALK-01, staged after Claude's boot result

Claude requested one short natural-save row if it could decide routing. **Three candidate gameplay minutes
(estimate, unmeasured; startup/Continue additional), control optional.** Absolute candidate launcher:
`E:/OOTRemake/work/r25-entrances/ingame/Walk - entrance-candidate.bat`; control:
`E:/OOTRemake/work/r25-entrances/ingame/Walk - entrance-control.bat`. Same immutable mods already
title-booted, separate new walk profiles. Claude qualified WALK-01 without another boot: the same
byte-identical natural checkpoint was already played in PR43's Gohma row on Longshot3.2.0. He offered
it to Kareem as optional, candidate only. This is provenance/offer evidence, **not a traversal PASS**.

Natural source: `work/save-backups/2026-11-09_1423-seed8-bow-lock/save/<UID>/slot_04`.
Only that progress/caption plus account/options are copied, byte-identically, to independent human and
bootcheck profiles for each arm. Private written-save readback: child=true, scene InsideTheDekuTree,
Gohma undefeated, Deku mouth open. **Required items: none**; movement/turning only, no save edit.
`walk-profile-proof.json` records source/copy hashes and unchanged originals; `walk-dry-runs.json`:
**4/4 real cmd dry-runs pass**, pinned Longshot3.2.0, no game launch by this track.

Continue the sole child Deku-lobby checkpoint; walk normally out its entrance. Candidate must arrive
at Trail's Dodongo mouth, not Kokiri. Turn around and enter that same mouth: must return to the Deku
lobby, not Dodongo. Confirm movable Link at both landings. Stop after three minutes or immediately on
black fade, wrong destination, blocked entry, unsafe spawn/collision or immobility; do not fetch tools,
break the Trail boulder or use debug movement. The outside boulder's state is not assumed safe merely
because the destination StartPos exists. Control, only if needed, retains Deku→Kokiri→Deku.

Decision needs both observed candidate routes and movable Link plus `mods:` loading lines for the
candidate Deku Static and child Trail Static Bancs. Full instructions are in private `ingame/CHECKLIST.md`. No pickup, boss,
map, death/void or persistence test is bundled into this row. A pass qualifies only the child
Deku↔Trail half of the permutation, not Kokiri↔Dodongo, adult or general entrance shuffle.

### Broader qualification, not staged
A future packet must first qualify read-only natural saves and list every required item from their actual
inventory. Candidate traversal is required, control optional to play (but always supplied), on **Longshot
3.2.0**. No debug age change, teleport, flight or noclip can certify the route or minimap.

- First/repeat entry and backtracking at both paired mouths; child and natural adult states; correct
  entrance-facing pose, movement/collision, door closure, title/map/minimap and age-correct population.
- Save outside/inside, Continue and cold restart after entry; separately void-out, death and reload in a
  destination with a meaningful hazard. Record where Link lands and the actual saved scene/entrance,
  not only whether a loading screen finishes. Stop on immobility, wrong layer or black fade.
- Day→night and night→day routes, waiting where permitted, story-forced clock states and music; after
  normal entry inspect the pause/minimap and visited-room/location flags. A new seed must not assume a
  moved entrance bypasses the native first-field clock or a skipped title's visit writer.
- Dungeon completion/reward/world restoration, boss return, blue warp, alternate layouts, child return
  and a second sword pull: separate natural checkpoints, not all promised in a three-minute walk.
- For any later one-way pool, prove an age-usable escape **before** entering, including indoor songs;
  no self-rescuing arrival reward. Owls/songs need their own starter/arrival and horse/camera checks.

Split these at natural save breaks with measured budgets; do not ask Kareem to rediscover routes or
collect missing tools during an allegedly short row. A boot or data round-trip cannot replace this play.

## Handoff and evidence boundary

**READY (merge), round file only.** Prototype files are private, not part of the commit. The parent
independently read the six native song-call parameter sets, Trail owl reserve and Lake owl local warp,
as well as the saved-location schema and18 matching Sequence exports. Offline staging/readback and
eight total template cmd dry-runs passed. Claude's two title boots passed; WALK-01 is qualified and
offered, **no played routing result received**. No gates or sweeps were run, as required.

Open research limits are explicit rather than feature promises: native Init/Add/Next selector priority,
start-table lookup/position precedence for novel starts, opaque warp permission, saved clock field,
stale-prefetch behavior, boss-rush overrides and actual moved-door restart/era/story behavior.
Keep the research merge independent of optional play; do not advertise entrance shuffle from this record.
