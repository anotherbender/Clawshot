# Round 25 — adult trade research (cs25h)

Base `0203456e40af39dbce0b59cefd177145ce978a0d`, branch `r25/trade`.
Research only; supported game build `e0f3ccfa`. No product change, gates, seed generation,
runtime build, boot check or game launch. Private evidence: `E:/OOTRemake/work/r25-trade/`.

## Decision boundary

**Do not lift the current adult-trade holds.** Independent saved ownership does not imply
independent item selection. A shuffled later trade item can hide an earlier one needed by a
hand-in; the ordinary monotone item search cannot see that loss of access. Timed producers also
re-give their item, and global quest steps dispatch the chain. Changing gift actor strings or
setting `adult_trade_shuffle` alone is not a safe implementation.

**Product question — proposed by cs25h, not decided:** is a bounded **trade-route-order**
shuffle useful, or is the requirement adult trade items **anywhere**? The bounded design below
moves five permanent tokens only among five trade exchanges, keeps one adult token live, and
preserves the timed tail and native Claim Check/wait. It is deliberately not an items-anywhere
feature. Keep today's behavior as the default; no option is implemented by this research.

## Evidence classes and sources

- **PLAYED:** the hidden child Cucco/reload failure is the existing user report recorded in
  [README Known issues](../../README.md#known-issues). R13 also identified a native unguarded
  adult-offer ordering risk, not a newly played current-seed reproduction.
  [R13 item grants, trade-slot finding](r13-item-grants.md#decisions-and-trade-slot-fix)
  distinguishes that persistent slot problem from the separate transient item-bar jam.
- **PLAYED, bounded:** Kareem's adult Talon/Anju refusal before Epona was freed caused the
  conservative Epona prerequisite in `data/world/remake/gifts.toml:42-48`. It does not establish
  the whole chain. The Biggoron Sword **from a chest** was played; that does not play Biggoron's
  hand-in, wait, or Eyedrops scene.
- **NOT PLAYED:** [event-items, Evidence](../event-items.md) explicitly leaves Biggoron and
  Eyedrops unplayed; [R24 PR43, Tier2](r24-pr43.md#bounded-play-tiers--claudes-superseding-direction)
  did not turn those optional rows into acceptance. PR43's model/text machinery is not a trade
  logic or timer fix.
- **DUMP:** native paths and event IDs below were read from the read-only supported RomFS.
  Current flow filenames were selected through
  `Event/EventFlow/EventFlowFileEntry.Product.110.byml.zs`, not a guessed version.
- **PRIOR STATIC ANALYSIS:** R13's native picker disassembly is attributed, not called a new
  gameplay observation. Its age-byte meaning/count-query identity remain labelled inferences.
- **DESIGN / INFERENCE:** all proposed behavior and play budgets below; nothing is built or played.

Before tracing, read sloperinaGZ `docs/FINDINGS.md`, sections 1 **Memory and save data**
(GameData, field types, save/reset, save files, useful name patterns) and 2 **Game files**.
Local factual reference: `E:/OOTRemake/work/refs/sloperina-FINDINGS.md:40-66,122-142,159-166`.
GPL facts only; no implementation copied. OoTR/SoH source was not opened; the public-doc feature
comparison `work/r20-planning/feature-compare.md:73-75,235-249` establishes feature names, not
remake mechanisms or proof.

## Storage is per actor; selection is per cell

The fourteen trade actors have independent saved `IsGet.<actor>` Bools and
`PouchData.<actor>.StockNum` Ints in `progress.sav`. Acquisition history and current stock are
not interchangeable: a consumed token normally retains `IsGet=true`, stock 0. A trade token is
not a bottle content. The broken trade sword `Item_BrokenSword` is not the equipment
`Weapon_Sword_BrokenGiant`.

Native sources: `GameData/GameDataList.Product.110.byml.zs`,
`RSDB/PouchActorInfo.Product.111.rstbl.byml.zs`, actor-pack PouchContent parameters;
R13 `work/r13-item-grants/trade/REPORT.md:27-39`. The pouch rows declare distinct assignable
items, Material/Large, autosave-on-get and non-stacking stock behavior. The save reader is
`src/clawshot/save.py:4-16,101-135`; it reads, never writes.

`UI/Pouch/PouchTable/PouchTable.game__ui__PouchTable.bgyml` has one shared item cell,
`ItemArray[22]`, button `Pa_ItemIcon_23`, special deal `SwordBigGoronChallenge`. Priority is:
Claim Check, Eyedrops, Eyeball Frog, Prescription, Broken Sword, Poacher's Saw, Odd Potion,
Odd Mushroom, Cojiro, Pocket Cucco, Pocket Egg, Zelda's Letter, child Cucco, Weird Egg.
Adult variants are adult-usable; the three child variants child-usable.

R13 picker `main+0x00a6ef20` chooses the first owned acceptable variant, not the last reward
received. Its child branch accepts child **or adult** variants; adult branch accepts adult
variants. Age interpretation is the R13 strong inference, corroborated by native age readers
and the reported child failure. Consumers map that variant to its assignable item and then
check usability. Consequently:

| Owned at the same time | Consequence of the native cell |
|---|---|
| Child Cucco + any adult token, as child | Adult token wins and can be greyed out; Cucco still exists but cannot be shown to Talon. |
| Cojiro + Prescription, as adult | Prescription wins; merely owning Cojiro does not make its shown-item hand-in available. |
| Child Egg + Letter | Letter wins; child tokens also require their native order. |
| Claim Check after the sword reward | Do not assume it disappears and reveals a child token; final native flow has no explicit Claim Check removal. |

Citations: R13 `trade/REPORT.md:41-99`,
`trade/native-a6ef20-picker.txt`, `trade/native-f78a24-menu-caller.txt`,
`trade/native-1111778-get-sbgc.txt`; [R13 residual gap](r13-item-grants.md#residual-early-adult-ordering-gap).
Save/Continue recomputes the same ownership priority, so it is not a fix.
`PlayerStatus.EquipOcarina` and the other equipment strings do not represent this trade cell.
Button/selected-item enums are a separate selection layer, not independent inventory.
Fresh R25 slot probe found saved button Enums `0xbc32ce24` and `0xa0029837` inside
`PlayerStatus.AssignableItem`, plus saved `0x6bee602d` outside it; which physical button each
represents remains unresolved. `0x76f85e6d` and `0x301f7bb5` are unsaved.
`PlayerStatus.AssignableItem` also contains the bottle-slot Struct, not a single trade-stock field.
The repeated static comparison of current picker/accessor/get-time routines matched R13
(400/24/216 decoded instructions, no differences); see `work/r25-trade/slot-native.log` and
`slot-FINDINGS.md` sections 3–4. No fresh in-game selector observation is claimed.
The get-time `SwordBigGoronChallenge` selection special case can additionally cause a transient
bar problem; that must not be confused with permanent occlusion.

## Gift census and today's production policy

Fresh read-only probe:
`uv run --frozen python E:/OOTRemake/work/r25-trade/census_policy.py`.
Output: `work/r25-trade/census-policy.json`. All listed active native files are unversioned
`Event/EventFlow/<flow>.bfevfl.zs` in the supported flow-version map.

| Check | Literal grant(s), within that flow | Native output | Production policy |
|---|---|---|---|
| Kak Anju as Adult | `Npc_Hylia_049_Adult/Event264` | `Item_PocketEgg` | `swap`, held vanilla |
| Kak Anju Trade Pocket Cucco | `Npc_Hylia_049_Adult/Event234` | `Item_CojiroCucco` | `swap`, held vanilla |
| LW Trade Cojiro | `Npc_Hylia_017_Adult/Event100,Event116` | `Item_OddMushroom` | `more`, retry producer held |
| Kak Granny Trade Odd Mushroom | `Npc_Hylia_053_Adult/Event167` | `Item_OddPowder` | `swap`, held vanilla |
| LW Trade Odd Potion | `Npc_Kokiri_Fado_Adult/Event123` | `Item_PoacherSaw` | `swap`, held vanilla |
| GV Trade Poachers Saw | `Npc_Hylia_012_Adult/Event58` | `Item_BrokenSword` | `swap`, held vanilla |
| DMT Trade Broken Sword | `Npc_Goron_Biggoron_Adult/Event232` | `Item_Prescription` | `swap`, held vanilla |
| ZD Trade Prescription | `Npc_Zora_KingZora_adult/Event87,Event131` | `Item_EyeballFrog` | `more`, retry producer held |
| LH Trade Eyeball Frog | `Npc_Hylia_045_Adult/Event26,Event27,Event45` | `Item_EyeDrop` | `more`, retry producer held |
| DMT Trade Eyedrops | `Dm_DeathMtTrail_0050/Event21` | `Item_ClaimCheck` | `swap`, held vanilla |
| DMT Biggoron | `Npc_Goron_Biggoron_Adult/Event123` | `Item_Sword_Biggoron` | `rewrite`, eligible to shuffle |

`src/clawshot/census/gifts.py:1-19,171-213,308-334` follows literal positive grants through
wrappers, excludes negative consumption, and resolves active files. `patch/gifts.py:315-347`
groups **all** linked grant branches and refuses a `more` check; `:939-978` patches reward
parameters and explicit rewrite actions, not a general trade state machine.
`patch/gift_rules.toml:46-65,118-120,190-207,254-257,295-302` plus its King Zora entry classify
the chain. `data/world/remake/gifts.toml:25-92` supplies the seven holds and adult-only rules.
`patch/gifts.py:1243-1296,1382-1448` respects both classes and holds, and verifies native actor
identity before admission. Thus a `swap` label is **not** current permission to shuffle it.

Biggoron's existing rewrite skips `Npc_Goron_Biggoron_Adult/Event96,Event106`, the native
Giant's Knife/broken Knife takes; it does not remove trade-item prerequisites, skip waiting,
or make a moved Claim Check safe. PR43 changes the reward props at
`event_props.toml:73-86`; the Eyedrops used on his eyes and the knife hand-in props remain
`hand_in` exclusions (`:238-247`). Preserve those native inputs when changing a reward.

The final reward also uses specialized `Dm_SY_GetInEvent:GetInEventItemSwordBiggoron`:
`Event334` forwards the actual actor to the pouch grant, while `Event636` calls
`BigGoronSword_GetAndEquipCheck` (equipped-sword queries `Event630,Event635`).
Generic reward text is not proof this sword-shaped presentation/equipment path works for
every replacement. Private `final-wrapper.txt`, `final-equip.txt`, `final-show.txt` retain
that trace; T3 checks no unintended native sword and actual bottle credit.

Today's world defaults are `adult_trade_shuffle=false`, `disable_trade_revert=false`,
`selected_adult_trade_item='Pocket Egg'`. Its Access events intentionally infer the **native**
chain (`world/kakariko.toml:279-285`, `lost_woods.toml:12-14`, `gerudo_valley.toml:100`,
`death_mountain_trail.toml:42-51`, `zoras_domain.toml:14`, `lake_hylia.toml:77`).
`DMT Biggoron` requires adult + Claim Check. `helpers.toml:82-85` is an inherited route
approximation, not a measurement of a remake timer. The public settings validator refuses
unpaired true overrides (`src/clawshot/settings.py:15-35`, `data/settings.toml:127-137`).
The tracker trade tiers can use acquisition history (`data/tracker_logic.toml:57-75`); its
highest acquired tier is not proof that a specific token remains showable or that a timer runs.

Existing regression contracts (not run in this research): `tests/test_gifts.py:555-622` keeps
all fourteen trade items out of the pool, native predecessors fixed, and the final sword check
shuffled behind Claim Check. R24's age tightenings are recorded in
[r24-goron.md, Comparable-check audit](r24-goron.md#comparable-check-audit-and-fixes).

## Hand-in reads, consumption and native side conditions

Each actor's `GameParameter/ShowItemReplaceEventParam` routes the displayed assignable
identity through `RSDB/EventSetting` to a flow entry. Negative consumption is separate from
the positive gift census above.

| Input / recipient | Native entry / reads | Input removed at | Native state / additional gate |
|---|---|---|---|
| Pocket Egg hatch | `SubEvent_GetSwordBigGoron:WaitEggHatch_Npc_Navi_StepStart`, selected-item/player-state branches | `Event5,Event69`, **before** Cucco grant | `Event46` EggHatched; source of Ready/WaitEggHatch transition not identified in EVFL |
| Pocket Cucco → adult Talon | `Npc_Hylia_Talon_Adult_ShowPocketCucco`; reads `KakarikoVillage_CrowedCucco_Npc_Hylia_Talon_Adult` | **Not consumed** | `Event9` crowing=true; `Event23` Step01. Later Kakariko talk `Event13` checks `Get_Epona_IsCompleted_Exp`: false → Step01_01; true → departure talk / `Event20` Step02 |
| Pocket Cucco → Anju | `Npc_Hylia_049_Adult_ShowPocketCucco` / `UntilStep03_ShowItemTalk`; crowing=true and past Step01_01. Plain talk requires exactly Step02 | `Npc_Hylia_049_Adult/Event77` | `Event76` Step03; yes/no. Show-row preload condition spans Ready..Step02: an unguarded inner entry is not unconditional actor dispatch |
| Cojiro → Grog | `Npc_Hylia_017_Adult:SubEvent_GetSwordBigGoron_Step03`; yes/no | `Event25` | `Event10` Step04, Mushroom timer; retry has no upper flow-stage bound, but actor presence does |
| Mushroom → Granny | `Npc_Hylia_053_Adult:SubEvent_GetSwordBigGoron_Step04`; yes/no; `Event60` queries Mushroom stock | `Event54` | `Event53` Step05, timer stop; talk/sale routing reads shared stage |
| Odd Potion → Fado | `Npc_Kokiri_Fado_Adult:SubEvent_GetSwordBigGoron_Step05`; yes/no | `Event63` | `Event18` Step06; refusal/talk can independently write Step05_01 |
| Saw → carpenter boss | `Npc_Hylia_012_Adult:SubEvent_GetSwordBigGoron_Step06`; show row invalid while `GetSwordBigGoron_Oyakata_Adult_UnreactCojiro=true` | `Event51` | `Event54` Step07; invalidating Bool cleared by accepting `GerudoValley_StopInFrontOfGerudoFortress/Event150`; refusal writes Step06_03 |
| Broken Sword → Biggoron | `Npc_Goron_Biggoron_Adult:SubEvent_GetSwordBigGoron_Step07`; yes/no, no inner step guard | `Event26` | `Event27` Step08 |
| Prescription → King Zora | `Npc_Zora_KingZora_adult:SubEvent_GetSwordBigGoron_Step08`; `Event11` Water quest Complete | `Event84` | If Water complete, `Event10` additionally requires `Npc_Zora_KingZora_SageOfWaterClearedTalk` (normal talk `Event27`), else cancel. `Event79` Step09, Frog timer |
| Frog → scientist | `Npc_Hylia_045_Adult:SubEvent_GetSwordBigGoron_Step09`; yes/no; `Event105` queries Frog stock | `Event21` | `Event20` Step10, Eyedrops timer; retry remakes Eyedrops without another Frog |
| Eyedrops → Biggoron | `Npc_Goron_Biggoron_Adult:SubEvent_GetSwordBigGoron_Step10` → `Dm_DeathMtTrail_0050` yes / cuts C02..C09; C08 `Event113` queries Eyedrops stock | `Dm_DeathMtTrail_0050/Event58` | C09 `Event57` Step11, timestamp `Event63`; Claim Check granted in C08 **before** removal |
| Claim Check → Biggoron | `Npc_Goron_Biggoron_Adult:SubEvent_GetSwordBigGoron_Step11`; `Event49` Complete refuses repeat, else elapsed-time test | **No Claim Check take in EVFL** | `Event89` Complete after `Event123` reward; Knife/broken-Knife handling is separate equipment |

Epona is proved end-to-end by native Talon → Step02 → Anju, in addition to Kareem's played
refusal. King Zora thaw remains a conservative physical/actor prerequisite, not proved solely
by the inner Prescription entry. Every NPC exchange grants before removing input; hatch removes first.

### Lost Woods presence is a separate gate

Parent follow-through decoded `Logic/LostWood_Adult_Prefab_b5e7.logic.module.ainb`, canonical
SHA256 `4261a4ae55afbd8e97e7afa81a32f78e19e78fcf9452bbdf06cc77d897852f64`.
The existing decoded cache was used **only after exact native-byte hash matching**:
`work/r25-trade/presence_graph.py`, `presence-native.json/txt`.

- Nodes1/3/5 compare trade step with Step06/Step04/Step03.
- Grog node4 `Logic_Create` comes from node7: step == Step03, == Step04, or strictly
  between them. Native creation interval: **[Step03, Step04]**, substeps included.
- Fado node0 `Logic_Create` comes from node9: strictly after Step04 and before Step06,
  or exactly Step06. Her interval: **(Step04, Step06]**.
- Nodes8/10 supply between-stage ANDs, nodes7/9 ORs. These are creation gates; no played
  despawn latency or schedule-overlap precedence is inferred.

Giving a later-then-earlier token cannot alone make its NPC reappear. A reordered design must
replace these windows with per-route availability, retaining actor identities/anchors.
Wrong-NPC/refusal writes also need reconciliation: Granny Cojiro `Event94` → Step03_01;
carpenter Cojiro `Event164` → Step03_02; Granny Saw `Event121` / Anju Saw `Event122` →
Step06_01/Step06_02 under early-stage tests; carpenter refusal `Event163` → Step06_03;
Fado refusal/talk `Event53,Event54` → Step05_01. None may overwrite a reordered live timer stage.

Exact entry/row/branch inventory: `work/r25-trade/flows-FINDINGS.md` sections 1–4,6,
`showitem.log`, `aisched-all.log`, `steps.log`, `boolexp-trade.log`, `tree-*.txt`.
`UseBeforehandLoadCondition` and overlapping schedule priority are not fully resolved:
retain native bounds until a scoped replacement is data-proved and played.

## Native timers, cancellation and the wait

`SubEvent_GetSwordBigGoron.bfevfl.zs` uses one challenge minigame timer. Native
`EventTriggerMiniGameTimerSetting` limits are frame counts: the Cucco minigame's limit 1800
(`Minigame_FindOutCucco/Event27`) is described as 30 seconds by its native instructions;
`EventQueryIsRemainingTimerValue` also names its parameter `RemainingFrame`.
Thus the supported remake's delivery limits differ from familiar N64 values:

| Delivery | Native start | Limit | Timer-counting predicate |
|---|---|---|---|
| Odd Mushroom → Granny | `SubEvent_GetSwordBigGoron/Event24`, called by Grog `Event47,Event63` | 14400 frames = 240 seconds | quest exactly `Step04` and Mushroom stock ≥1 |
| Odd Potion → Fado | None in the native trade timer dispatch | No countdown | Odd Powder is not one of the timer predicate's three items |
| Eyeball Frog → laboratory | shared `Event30`, King Zora `Event123,Event128` | 9000 frames = 150 seconds | exactly `Step09` and Frog stock ≥1 |
| Eyedrops → Biggoron | shared `Event38`, scientist `Event18,Event68` | 12600 frames = 210 seconds | exactly `Step10` and Eyedrops stock ≥1 |

`GameDataList` BoolExp `SubEvent_GetSwordBigGoron_TimerCountingStep` is the OR of those three
stage-and-stock conjunctions. A timer attached to only a remote item grant, without its matching
quest stage, would not even be recognized by these cancellation guards. Successful stop entry
`BigGoronTimerStop` is `Event50` stop → `Event49` hide → `Event51` request autosave.

The shared failure tail `Event71` invokes native
`EventTriggerRemoveSwordBigGoronChallengeActor` and a type-18 simple notice, then writes:

| Failed item/stage | Recovery stage | Native source to revisit |
|---|---|---|
| Mushroom / Step04 | `Step03_03` (`Event62`) | Cojiro recipient in Lost Woods |
| Frog / Step09 | `Step08_01` (`Event65`) | Thawed King Zora |
| Eyedrops / Step10 | `Step09_01` (`Event72`) | Lake laboratory scientist |

These are exact **backward** `EventExecuteProgressChallengeStep` writes, not monotone stage
advancement. Native retries produce the timed item again, not a second unique location reward.
Grog's flow-level retry tests past `Step03_03` and missing Mushroom without an upper bound;
actor presence/schedules must therefore be included before declaring later retries harmless.

Cancellation entry points in that shared flow are called before timed minigames, sleep, warp
and time travel. The common check prompts before proceeding; refusing sets
`SubEvent_TimerCheck_Canceled` and cancels the attempted action. Examples:
`MiniGame_DampeRace/Event120`, `Minigame_Diving/Event159`, `MiniGame_Fishing/Event29`,
`MiniGame_HitTarget/Event311,Event417,Event212,Event388`, `MiniGame_HorseRace/Event323`,
`Minigame_HorsebackArchery/Event96`, `Get_Epona/Event440`, `LinkSleepInBed/Event87,Event99,Event254`.
Warp callers are `Dm_SY_Ocarina/Event80` and `WarpEvent/Event109`.
After Navi confirmation, the warp-song caller passes `IsFaroreWind=false`; shared
`Event118` → `Event67` conditionally sets remaining time to **600 frames / 10 seconds**
at `Event61`. It does **not** immediately remove the item or roll the stage back.
Farore's Wind passes true and returns via `Event172` without that modification.
The remaining-frame query's exact comparison is still an inference; never rely on either
warp route in timed-delivery logic. Demo/arrival cleanup also has stop-only and
remove-and-rollback variants (`Dm_LostWood_0015/Event127`,
`Dm_SY_BancChangeArrive/Event258,Event280`).

**Unresolved runtime boundary:** timer expiry itself is native rather than an identified EVFL
caller; the decoded event flows do not establish timer preservation, pause behavior, remaining
time, item removal or rollback across Save/Quit/Continue. A saved trade stage or autosave request
does not prove that the timer survives. Test that boundary; do not invent a saved timer field.

After successful Eyedrops delivery, `Dm_DeathMtTrail_0050/Event57` writes `Step11`,
`Event28` stops the delivery timer, and `Event63` records `GetSwordBigGoron_ElapsedTime`
with `EventTriggerSetDayTimeStruct`. That timestamp is a saved UInt (save index 0/reset 8).
Biggoron's `EventQueryCheckElapsedTime` checks **72 in-game hours**
(`Npc_Goron_Biggoron_Adult/Event82,Event71,Event115,Event116`); message thresholds are
60 hours (`Event120,Event136`), 36 (`Event121,Event140`) and 12 (`Event114,Event141`).
This is elapsed game time, not an assumed three conversation visits.
Whether a particular Sun's Song/clock shortcut advances that elapsed-time contract must be
proved before giving it as a checklist shortcut.

The saved quest Enum is `Step_SubEvent_GetSwordBigGoron`, hash `0x26a2e01c`,
save index 0/reset 8. Its stages include startup/hatch/Talon substeps, `Step03`..`Step11` and
`Complete`; `IsAfter_*` BoolExps mean **strictly later than**, not at-or-after.
Anju's initial `Event264` Pocket Egg offer has no child-Talon/Epona prerequisite.
Her Cojiro handover does have later Talon state and native stage dispatch, in addition to
the played conservative Epona requirement. Native Anju and Grog handovers **give before their
input is removed** (`Event234` before `Event77`; `Event100` before `Event25`).
An inverted token priority can select the old input during the new output's get.
The proposal below therefore guarantees one token **between** completed events and appends
a native selection update after consumption where needed; immediate usability still needs play.

Citations: native resources above; private read-only trace `work/r25-trade/flow-subevent.txt`
and the `flows-*` probes/results. Identifiers and factual limits only are recorded here;
decoded trees and game dialogue remain outside the repository.

## Proposed design: bounded route-order shuffle

**Recommendation, cs25h:** retain today's native chain until its unplayed tail is qualified.
If maintainers want an intermediate data-only feature, implement the bounded route option,
default off, rather than reopening the old seven arbitrary gift swaps. This is a new design,
not a claim that current RomFS writers already implement it.

### Items and destinations

| Family | Proposed scope |
|---|---|
| Weird Egg, child Cucco, Zelda's Letter | Native source, hatch, consumption and order; never pooled. |
| Pocket Egg and Pocket Cucco | Native Anju offer, hatch and adult Talon/Anju prerequisites; never pooled. |
| Cojiro, Odd Potion, Poacher's Saw, Broken Sword, Prescription | Move **only** among Anju's Pocket-Cucco reward, Granny's Mushroom reward, Fado's Potion reward, the carpenter's Saw reward and Biggoron's Broken-Sword reward. No ordinary gifts, chests, shelves, scrubs, tokens or starting inventory. |
| Odd Mushroom, Eyeball Frog, Eyedrops | Native producer, recipient, expiry and retry; never pooled or remotely granted. Odd Potion's name does not by itself establish a timer. |
| Claim Check | Always native at the successful Eyedrops delivery; never early or elsewhere. Keep native wait. |
| Biggoron's Sword | Existing supported Gift policy remains; distinguish that equipment item from trade tokens. |

Choose an ordering of **Cojiro / Odd Potion / Poacher's Saw / Broken Sword**, then Prescription.
Anju gives the first token; handing in each token gives the next. Cojiro's intermediate leg
still gives native Mushroom and its successful Granny exchange gives the next permanent token.
Prescription always starts the native Frog → Eyedrops → Claim Check → wait tail.
Every one of the five permanent-output checks must be on this single path. Reject a disconnected
cycle, repeated output, early terminal or omitted check; do not sample an unrestricted permutation
and hope beatability happens to need the omitted checks.

This gives 24 possible complete route orders. Read-only structural enumeration:
`uv run --frozen python E:/OOTRemake/work/r25-trade/route_orders.py` →
**24 orders; all 24 visit five distinct output checks/four prefix tokens; all end Prescription;
abstract maximum adult tokens between atomic exchanges 1** (`route-orders.json`).
The enumeration consumes then grants atomically; it does not model the native event interior,
where give-before-remove briefly owns two tokens, nor native flags, selection or fill.

### Slot and timer invariants

1. **Child chain finished before adult token entry.** At Anju's initial Pocket Egg offer,
   require native child Talon wake **and** native Zelda Letter delivery. Do not gate on
   `IsGet` alone: it remains true after consumption. Prefer the traced saved delivery state,
   corroborated by Letter stock 0; preserve a no-reward refusal with a clear explanation.
   Reaching adult in logic is not sufficient evidence the player actually completed a hand-in.
2. **One adult token between completed events.** No global adult-token pool or starting token.
   Each accepted exchange ends with its real input consumed and exactly one output held.
   Preserve native scene/grant ordering; for a moved output add native
   `Player_Event.EventPlayerSetSelectedItem` **after** input removal, targeting the route's
   actual output (native hatch uses this action with Item35 for Pocket Cucco). Validate the
   actor's assignable-code mapping; do not select by UI row index. This protects downward
   priority grants without removing a scene's still-needed input prop early. The ordinary
   cell then recomputes from the sole remaining token. This is proposed, not played.
   Guard the initial offer against any held adult token, and each exchange against mixed-token
   input outside its native event interior. Use check completion, not output ownership, for once
   guards. Never delete hidden tokens or promise repair of legacy seeds.
3. **Retries are not new shuffled checks.** Cojiro's Mushroom retry and the Frog/Eyedrops retry
   paths reissue only the same native timed delivery after a genuine failure. Never attach a
   second random reward or replay the preceding permanent exchange. Refusal/timeout grants no
   route output. A second timer must not replace a live first timer.
4. **No timer suppression as a shortcut.** Keep native starts, successful stops, expiry,
   cancellation and rollback. Do not enable `disable_trade_revert`, ship timed tokens without
   their timer, grant them while a scene is still running, or count a warp as a valid delivery.
5. **Claim Check cannot short-circuit the tail.** Its only producer is successful Eyedrops
   delivery. Sword-reward eligibility remains native wait plus actual Claim Check at adult
   Biggoron; reward completion is independent of owning the sword. The retained Claim Check
   after completion is harmless only because the child chain is already finished.

The supported design never produces two adult tokens. It therefore does not need menu cycling
or pretend that one hidden item is usable. A hypothetical child-first `PouchTable` variant
reordering could protect a child token, **but cannot expose two adult tokens**; adding new
buttons/rows is not proven to bind to a usable UI. Neither is a substitute for these invariants.

### Quest dispatch and logic are part of the feature

The five actor substitutions are the easy part. The single native
`Step_SubEvent_GetSwordBigGoron` is not five independent completion bits. Before implementation,
inventory every saved-step/BoolExp/schedule/flow reader for this quest. Reordered hand-ins must
remain available after earlier or later native steps, including Fado replacing the Cojiro giver
and Granny's separate Blue Potion sale unlock. A source that disappears because the player owns
its vanilla output is the same class of failure as Dampé's former Hookshot selector.

Use per-exchange saved completion state where native state is not sufficient; route each NPC's
existing shown-item entry from the actual live token plus its unsatisfied check, keeping all
non-trade conversations and refusals. Native timed sublegs/tail keep their own required stages.
Do not blindly set the shared quest backwards to match a shuffled token, reset completed checks,
or call a stage finished just because an item arrived. An exhaustive reader reconciliation is
an implementation acceptance prerequisite, not a follow-up after enabling the option.

The seed's world must contain the **same fixed route map** as its patch plan. Keep the five
outputs out of ordinary fill; use a dedicated validated trade plan rather than falsifying census
actor identity to pass `seed_checks`. Replace native-chain Access shortcuts with actual-token
hand-in requirements and explicit adult age. Keep Pocket-Cucco/Talon/Epona, thaw, region access,
time-of-day and proved timed-route requirements. Model hatch/deliverability as sourced events;
do not confuse monotone possession history with transient current stock.

The search may retain collected tokens because the route is a single consumable path with one
use per token and no forks; it must still replay all route checks, not just reach a goal that
does not need Biggoron's reward. Native timer reachability needs a played real route and
prerequisite inventory, not a nominal `disable_trade_revert` branch or inherited N64 trick.
Granny's shuffled sale must require the **actual Mushroom exchange completed**, never merely
some later token found. Keep default-off and off-valued output unchanged.

Future implementation must cover all new writers with production event-registration recipes,
resource/pack inputs and the requested locked sweep/gates, including a binding route-order
cohort. No such checks or changes were made in this research.

### If the product requirement is items anywhere

The bounded design is insufficient, by definition. Arbitrary acquisition must support multiple
adult tokens independently: a proven native selector/cycler or upstream Longshot support, or a
separately approved inventory-based NPC hand-in interaction replacing shown-slot selection.
It also needs child-slot protection, per-check availability independent of the global quest
step, exact consumed-token logic, retry separation, timed-item acquisition/start semantics and
an explicit policy for early Claim Check/wait. Restricting items to adult destinations alone,
ordering assumed-fill spheres, or showing every `IsGet` item in the tracker solves none of
those runtime obligations. Do not offer a setting value the game cannot honor.

## Natural saves: what exists and what must be played into existence

Read-only survey: **3004 `progress.sav` files, 818 distinct payloads, zero parse errors**:
2963 files under `work/save-backups/`, 41 in BBender's November 26 library.
Trade quest stages were only `Ready` (790 distinct payloads) or `Complete` (28).
**There is no surveyed natural mid-chain, Eyedrops-delivery or Claim-Check-wait checkpoint.**
Do not label a fabricated `Step11` save a natural baseline.

Principal source, read-only:
`E:/OOTRemake/work/saves/bender-2026-11-26/clawshot-saves/adult-temple-of-time-entrance-six-medallions/slot_03/progress.sav`,
SHA256 `bfd968992a3f69008e0efa386af509019d5ea37f071b0ba4b058df1e29449572`.
BBender's natural November 26 save is adult outside the Temple of Time, trade `Ready`, no adult
trade history, child Talon woken and Letter delivered. Letter/Egg/child Cucco have history true,
stock 0. Anju's first adult talk has not happened.

It owns the Time ocarina and Sun's/Epona's/travel songs, Master Sword, Longshot, Hammer,
Iron/Hover Boots, Bomb Bag and bottle access. It has 30 rupees, not a prepared horse:
`Step_Get_Epona=AfterGetEponaSong`, not Complete. Blue Fire acquisition history is false.
**No surveyed adult Ready payload already has Epona Complete.** Budget the natural Ingo rescue,
not a horse or quest flag edit. The source has **one valid Empty bottle**, four free bottle slots,
King Zora **still frozen** (`HavePlayedEvent.SageOfWater_KingZora_IsMelted_Ice=false`) despite
Water quest Complete, and Biggoron Sword history/stock both zero. Thus S1 must obtain Blue Fire
and thaw him naturally; the final candidate can give an Empty Bottle with a measurable 1→2
bottle increase, while its optional main control gives the initially unowned native sword.

Concrete negative Letter-gate source:
`E:/OOTRemake/work/save-backups/2026-11-17_155324-r16-time-walk-songonly-v4-8/5a3c9e1f0b7d24680000000000000001/slot_00/progress.sav`.
This is naturally adult, child Talon woken, Letter still held, mountain gate not opened.
There are 26 such distinct adult payloads; no surveyed adult payload has child Talon unwoken.
Do not reset Talon to fabricate that negative branch. Pre-hatch Egg and pre-wake child Cucco
backups exist, but cannot certify an adult-offer check without a natural era transition.

Actual Letter delivery state is `Npc_Hylia_Soldier_003_GateOpen`, corroborated by
`HavePlayedEvent.Dm_Kakariko_0010` and Letter history true/stock 0. Across the survey the two
flags agree; opened-state saves all show the consumed Letter. Native soldier
`ShowItem_ZeldaLetter` transitions to `Dm_Kakariko_0010`; soldier `Event3` and movie `Event18`
set GateOpen, and soldier `Event57` removes the Letter after the transition.
This is the guard's actual native event chain, not a stock-zero guess.

An after-chain control exists:
`E:/OOTRemake/work/save-backups/2026-11-20_real-longshot-profile-copy/5a3c9e1f0b7d24680000000000000001/slot_00/progress.sav`
(other slots share the lineage). It is `Complete`, Biggoron Sword owned,
`GetSwordBigGoron_ElapsedTime=65108`, Claim Check history true/**stock 1**.
It can test post-completion refusal/persistence, **not first receipt or waiting**.

Source facts and selectors belong in private `slot-*` survey receipts, not in a seed spoiler.
At staging copy the whole baseline family into independent candidate/control/bootcheck profiles,
then re-read the actual written `save/` copy (Longshot 3.1+ does not consume `save-work/` as the
starting save). Never write the sources or substitute a filename for a typed prerequisite check.

## Exact play requirement — proposal, no packet staged

**No play is requested for merging this research document.** There are no candidate binaries,
mods or launchers to boot-check. The following is the acceptance packet a later implementation
must build, not a claim that these checks have run or that the option is ready.

Use **Longshot 3.2.0**, supported build `e0f3ccfa`, private seed numbers **25083001/25083002**
(reserved here, not generated), and the current
`E:/OOTRemake/tools/test-launcher-template-longshot.bat`. Every row ships an immutable
main-built control with the same recipe/input save; candidate required, control optional
unless a candidate looks wrong. Only Claude boot-checks, using independent profiles. Enable
one mod, unset `HOS_FS_OVERLAY`, read/write only private profiles under `work/r25-trade/`.
No normal seed, game folder, original backup or shared profile is a test target.

The preparation rows make **new natural checkpoints** from the cited BBender source. Copy
each completed private manual save into a new read-only row baseline; do not reset flags to
fake a later checkpoint. Inspect the written `save/` copy before every row: actual era, source
completion, input stock, required equipment, bottle content, rupees and active
`PlayerStatus.EquipOcarina`. Record missing items as acquisition steps with minutes; no silent
inventory, age, story, horse or quest edits. No save edit is proposed.

### Candidate itinerary and budgets

These are **estimates/caps**, not measured run times. Each row is its own session, at most
30 minutes. Preparation is included: **88 candidate minutes** total if the natural routes
and elapsed-time advancement work. A failed race or unproved wait shortcut is not silently
added to that estimate: stop at the cap and retain the natural save for a re-budgeted row.

| Row — runtime | Natural start and items actually used | Steps and required observation | Minutes |
|---|---|---|---:|
| S0 — Longshot 3.2.0 | BBender adult Temple `slot_03`; Epona's Song, Time ocarina, initial 30 rupees; horse not freed | Obtain the native rental/race funds through ordinary play, complete Ingo's horse rescue, verify the usable horse outside the ranch and save. No `Get_Epona` edit. This is necessary preparation, not an already-qualified horse. | 15 |
| S1 — Longshot 3.2.0 | S0 checkpoint; one actual Empty bottle, Iron Boots, Longshot, Time ocarina/travel songs; King Zora frozen, Blue Fire absent, post-Water King talk false | Obtain bottled Blue Fire naturally in Ice Cavern, thaw King Zora, then finish his normal post-Water conversation before showing any Prescription. Save and verify the emptied bottle, native thaw and `Npc_Zora_KingZora_SageOfWaterClearedTalk=true`. No timer runs during preparation. | 8 |
| T0 — Longshot 3.2.0 | Cited natural r16 adult Letter-held/gate-closed `slot_00`; Master Sword stock1, Door Complete, Forest Step01, active Fairy ocarina; no combat/song item needed | Candidate Anju must refuse Pocket Egg without granting, completing the trade or consuming anything. Re-entry/Continue must still refuse. With free return enabled in both arms, return child **at the pedestal**, walk to/show the Letter to the mountain guard, return adult naturally and take the offer once; it now succeeds. Main control still has the old unguarded offer. Stop here; this separate profile does not enter the main chain itinerary. | 12 |
| T1 — Longshot 3.2.0 | S1 checkpoint; horse, active Time ocarina, Sun's/travel songs, Hammer/Longshot; no adult trade stock | Candidate route **Broken Sword → Saw → Odd Potion → Cojiro → Prescription**. Take Anju's Egg, hatch natively, wake adult Talon and meet Anju's real return condition. Follow the four displayed tokens; this forces three downward-priority gets and the late return of Grog after Fado. Immediately select/show the next token without reload first. At Cojiro's Mushroom leg record 4:00, Save/Quit/Continue with it live, then exercise one real expiry/retry before successful Granny delivery. End with Prescription and a natural manual save, no active countdown. Every permanent exchange consumes exactly its actual input, gives one mapped output once, and remains completed on re-entry. | 23 |
| T2 — Longshot 3.2.0 | T1 Prescription checkpoint; thawed King Zora, horse, Time ocarina, Hammer, Longshot; no debug inventory | Prescription → Frog: record 2:30 and test live-timer Save/Quit/Continue readback/recovery. Test ordinary warp warning **No** (action cancelled, delivery remains) then **Yes** (timer conditionally clamps to 10 seconds, input not immediately removed). Let that timer actually expire; verify rollback and native King Zora retry. Deliver Frog by the actual Domain/River/Field/Lake route, no warp or teleport. Eyedrops: record 3:30, test live-timer Save/Quit/Continue, expire once and recover at the lab, then ride/walk Lake → Field → Kakariko → Trail and use the owned Hammer for the mountain route. Deliver in time; native eye-treatment scene gives Claim Check once, stops the timer and records Step11/timestamp. Save before waiting. | 20 |
| T3 — Longshot 3.2.0 | T2 natural Claim-wait checkpoint; Claim Check, Time ocarina and Sun's Song; no timer active; one valid bottle | Show Claim Check immediately: no final reward. Save/Quit/Continue; timestamp and Claim Check persist and no premature reward appears. In an ordinary time-passing exterior, try **seven natural dawn/dusk Sun's Song transitions**, then revisit Biggoron and record his actual wait response. This is an elapsed-time experiment, not a promised fast-wait cheat. Once the native 72-hour condition is met, candidate gives **Empty Bottle** once: correct model/text, two valid bottle slots, each usable, no native sword granted. Main control gives the initially unowned native Biggoron Sword. Re-talk, leave/re-enter and Continue preserve the correct once-only result and Claim Check. | 10 |

T0 **requires free time travel in both private arms**: the actual r16 source has Forest
Step01, owned Master Sword and completed Door, so the ordinary Forest return gate is not met.
Read the copied prerequisites before launch; use only native pedestal age transitions.
No map/minimap row uses teleport; timed delivery routes use neither teleport nor
noclip/flight/free-cam. A debug-evaluated route is not PLAYED route evidence.

T1's reverse route changes all five mapped outputs, crosses the strongest native stage/presence
inversions and forces lower-priority tokens after higher-priority ones. Its main control
retains the ordinary Cojiro → Mushroom → Potion → Saw → Broken Sword → Prescription route.
Do not give the control a forced candidate map or patched availability just to make it follow
the same directions. Later native Frog/Eyedrops/Claim mechanics are the same acceptance
surface in both; complete only candidate unless the result needs diagnosis.

For live-timer Continue, either exact native timer continuation **or native cancellation
with a working retry** may be the eventual documented contract. A token with no live timer
and no recorded cancellation/retry, a fresh timer exploit, a duplicated route reward or an
unrecoverable lost input is a failure, not a pass. Record menu timer before/after, all relevant
stock/stage/once flags and source identities from copied saves. If expiry or Continue freezes
the route, stop and print those values before changing anything.

For T3, if seven Sun transitions do not satisfy the native elapsed query, **do not declare the
wait or row passed** and do not edit its timestamp. Preserve the natural Step11 checkpoint;
qualify the actual game-clock advancement/remaining wait and add its measured minutes before
scheduling more of Kareem's time. The 10-minute cap is honest diagnostic time, not an assertion
that a 72-hour native wait has already been shortened. Natural waiting itself remains required
until that shortcut is proved. Controls still ship even if waiting is the only difference.

Capture the runtime's own `mods: <resource> <- <row mod>` evidence for each changed source flow,
trade dispatch/schedule/module and GameData table, plus the observed game result. Logs may cap
the ordinary resource list, so stage the relevant sources early or use Claude's separately
qualified loader proof; absence of a repeated log line is not proof the flow did not load.
Retain before/after private save copies and the actual on-screen reward, not a seed spoiler.

### What this play would and would not certify

- All five reordered permanent exchanges, real input consumption, once-only behavior and
  immediate lower-priority selection; child-slot entry guard and its natural Letter unlock.
- All three native countdowns, a real failure/retry for each, a shared ordinary-warp cancel
  boundary, timer-load recovery, successful Eyedrops scene, Claim wait and final reward.
- **Not** arbitrary multi-token inventory, trade items from chests/tokens/child gifts, shuffled
  timed-item producers, early Claim Check, or a working menu cycler. Those are outside this
  design and need their own implementation and play, not this packet's acceptance.
- Static route enumeration and future full gates/sweeps still cover all route orders; one
  played inversion-heavy route does not claim 24 complete played permutations or every reward
  model/language combination.

Private evidence index: `slot-FINDINGS.md` sections 1–6, `slot-saves.csv/log`,
`slot-baseline.log`, `slot-playerstatus.log`, `slot-gamedata.log`, `slot-native.log`;
`census-policy.json`, `route-orders.json`, `time-calls.json`, `sun-flow-clock.txt` in
`E:/OOTRemake/work/r25-trade/`. The Sun's Song flow exposes native clock-transition queries
and `EventTriggerSetIsTimeElapsedToNightByOcarinaSunSong`; those action names alone do not
prove seven uses satisfy Biggoron's elapsed timestamp.

Additional typed preflight: `extra_preflight.py` → `extra-preflight.json`.
BBender chain source has active `Item_Ocarina_Time`, Master Sword stock1, Forest/Door Complete,
carpenter invalidating Bool false (its native introduction already accepted), but post-Water
King Zora talk false. S1 includes that missing conversation. The r16 guard source has active
Fairy ocarina and no need to play a song in T0; its natural pedestal return uses the paired
free-time-travel setting and native pedestal transition.

## Verification and handoff

**READY (merge) — documentation only.** No behavior is declared safe/enabled by this status.
Keep the current trade holds and native timed producers. The proposed bounded option needs
maintainer approval, source/dispatch work and the candidate play above; full items-anywhere
needs the additional independent-selection design, not this report's approval.

Observed research commands/results:

- `uv run --frozen python E:/OOTRemake/work/r25-trade/census_policy.py`: 11 chain checks,
  15 linked literal grants; seven `swap` but held, three timed `more`, final sword `rewrite`
  eligible. Default trade settings false/false/Pocket Egg.
- Direct `validate_logic_overrides` probe: both true trade-shuffle and true trade-revert-disable
  overrides refused with the unsupported-remake message.
- `route_orders.py`: 24/24 complete abstract route orders, one terminal Prescription; not a
  game/seed proof.
- `presence_graph.py`: canonical native SHA256 equals the decoded-cache source; Grog/Fado
  creation predicates traced through named output indices, not a string-only AINB scan.
- `time_calls.py`, `sun_flow.py`: exact Biggoron elapsed-query thresholds and Sun flow action
  inventory, no promise of a played wait shortcut.
- Read-only flow/slot probes: active native files and grant/consume/read/write paths; 3004 save
  files / 818 payloads, zero parse errors, no intermediate trade/wait checkpoint.
- `extra_preflight.py`: actual active ocarinas, sword/door/Forest, carpenter and King Zora
  conversation prerequisites for the named starts.

**No Ruff, pytest, dump gate, sweep, seed generation, game launch or boot check was run.**
No product code, version, roadmap, overview, source save, played seed or game folder changed.
Research scripts/decoded evidence remain outside the repository. Only this round file is
the merge deliverable; timer-load/expiry and elapsed-day semantics remain explicit play unknowns.
