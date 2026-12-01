# Round 25 — adult trade items anywhere (cs25h)

Branch `r25/trade-anywhere`, created from current main
`89490a72c71a2a228cdd2d5d3dcd61a9dc823338` on 2026-11-30.
**Pre-code plan committed `ca51feebc4407d83cedb02d5e62efa7f72803a50`; private proof approved.**
No gate until Claude assigns a line. No Longshot-side code this round.
Kareem's direction, relayed by Claude: attempt **adult trade items anywhere**, not the
bounded route-order design. This supersedes the product question in [the research report](r25-trade.md#decision-boundary).
That report's native facts remain evidence; its one-token invariant is **not** the design here.

## Provisional decisions and approved work

Claude, relaying Kareem's direction on 2026-11-30; Kareem may overturn these decisions:

1. **YES delivery licenses:** native producers may replace remotely found timed items after
   genuine expiry; this never awards a second shuffled reward.
2. **Claim Check:** its first successful receipt starts the native 72-game-hour wait once,
   with an explicit saved started Bool. Eyedrops delivery is not an additional prerequisite.
3. **RomFS only (D14):** no Longshot-side/upstream implementation this round. An unresolved
   full-selector or parallel-clock dependency is a blocker to full admission, not permission
   for a private runtime patch. Any later issue #17 conversation goes through Kareem.
4. **GO for private A1/A2 only:** two native Valley grotto chests, Saw then Broken Sword;
   separate existing widgets; real Saw hand-in with Broken Sword retained and an independent
   once flag. Ship the matched main control, isolated natural saves, dry-run launchers and
   exact mod roots to Claude for boot-check. No gate.

## Proposed contract

- Existing native per-actor `IsGet`/`PouchData.<actor>.StockNum` remain the inventory identities.
  Independently selectable means selecting the actual held token and showing/using **that**
  token while other adult/child tokens remain held. No forced hand-in, ownership deletion,
  highest-owned substitution or advice to reload as a substitute for a selector.
- Retain native age usability. A child may find an adult token, but must still be able to
  select the child Cucco/Letter. Returning adult must expose every held adult token.
- Each native exchange is a separate once-only location, keyed by its existing flow/event ID.
  Its real input is required and consumed only on acceptance; its assigned reward can be
  unrelated. Wrong item, No, repeats, source ownership and later tokens cannot complete it.
  If the assigned reward cannot be granted, preserve input and uncompleted check; verify
  the real success branch instead of blindly setting completion after a wrapper call.
- Keep the Mushroom/Frog/Eyedrops native countdown lengths **240/150/210 seconds**, native
  expiry/removal/recovery behavior and interruption semantics. Odd Potion is **not** timed.
  A remote chest must not turn a timed item into a permanently usable, timer-free token.
- No public option or pool admission from the initial two-item diagnostic. A two-slot proof
  is evidence for its exact surface, not completion of the eleven-item feature.

## Evidence that determines the work

Citations below use supported game build `e0f3ccfa`. Native resource names/event IDs and
current product paths are in [r25-trade.md](r25-trade.md); private decoded research remains
under `E:/OOTRemake/work/r25-trade/` and `E:/OOTRemake/work/r25-trade-anywhere/`, never in Git.
No OoTR/SoH source or prohibited reference was opened. sloperinaGZ `docs/FINDINGS.md`
sections 1–2 were read as GPL factual reference only.

1. Ownership already is independent. The defect is the single native `Pa_ItemIcon_23` cell,
   whose picker chooses the first owned variant. Its child branch can choose adult variants.
   See research **Storage is per actor; selection is per cell**, `slot-FINDINGS.md` sections 3–4.
2. `IsChangeMenuIfInputLeftRight` is paired with `LeftBtnParts`/`RightBtnParts` pointing at
   other inventory panels (wallets, sticks, swords included). It is **not evidence** of an
   item-variant cycler. Native source: `UI/Pouch/PouchTable/PouchTable.game__ui__PouchTable.bgyml`.
3. The shared quest Enum is not independent progress. Native reward, wrong-NPC-show,
   refusal, retry and NPC-creation code all read/write it. Merely enabling the translated
   `adult_trade_shuffle` flag is unsound. See research **Hand-in reads** and **Lost Woods presence**.
4. Grog/Fado native creation windows are disjoint. Fresh canonical Banc read found their
   actor centers only **0.307 m apart** (`Banc/LostWood/LostWood_Adult_Static.bcett.byml.zs`,
   Hashes `11959891550395380870` / `4375222428486358625`). Enabling both stock-gated actors
   at their old anchors is not a safe independent-NPC implementation.
5. The three native delivery entries use **one** `ChallengeSystemActor` minigame timer;
   its guard also tests the exact shared quest stage. Remote acquisition, simultaneous
   timed stock, receipt during a scene, child acquisition and load/expiry all need a design,
   not three extra item names in the chest catalog.
6. Native Claim Check and wait begin together after Eyedrops. Moving either changes that
   implication. The final sword check is already shuffled, but the scene/wait chain is unplayed.

Fresh native UI archive read resolved the actual layout resource:
`UI/Layout2Archive/Common.Product.100.Nin_Ounce_NVN2.blarc.zs` (SARC, 157 members),
member `PaItemMenu_00.buil` (13,356 bytes, magic `BFFH`).
Its string-name inventory contains the same 24 `Pa_ItemIcon_*` names bound by PouchTable,
not `_13` or names beyond `_24`. This is **not** a parsed pane-tree/capacity proof.
A full layout extension would require understanding this `.buil` format and native binding
bounds; merely adding a row to the BYML is not enough.

## A. Independent selection: proof first, full UI second

### First private capability probe

Use two existing native inventory widgets with **one real actor per widget**. One is the
trade widget; the second is an explicitly labelled temporary diagnostic widget, only on
private profiles. If the spare Amiibo item widget is used, the diagnostic must disclose that
it replaces that widget and must first prove the copied save owns no Amiibo item. No native
pouch identity is aliased to Amiibo, a bottle, a mask or another trade token.

Concrete private binding: `ItemArray[22]/Pa_ItemIcon_23` gets only the native Broken Sword
variant; `ItemArray[23]/Pa_ItemIcon_24` gets only the native Saw variant. Copy the original
`ActorShort`, `PouchActorShort` and age fields unchanged. Cell24 natively contains only
`Pouch_Amiibo`, with no special deal or assignable override; keep it a plain actor-bound cell,
not a second `SwordBigGoronChallenge` special-case cell. Both canonical pouch/icon resources
already exist; do not invent RSDB identities. Reject the shortcut of placing both variants in
both cells in reversed order: after one token is consumed it duplicates the remaining token
instead of proving distinct slot ownership.

The probe asks one narrow question: does the native menu bind a widget's returned pouch actor
through assignment and the actual shown-item event, independently of the old trade-cell
position? It must survive selecting the lower-priority item, picking up the second item,
Save/Continue, and consuming one while retaining the other. A command that simply writes
`EventPlayerSetSelectedItem` is not a player-selectable inventory and does not satisfy it.

**This is not a shipping layout.** Existing item/mask/Amiibo/bottle functionality must all
survive the full feature. After the two-cell proof, either:

- extend the native inventory layout/navigation with eleven separately bound adult entries
  while leaving the three native child variants in their own cell; or
- implement a real trade-variant selector using the native menu/input path, preserving the
  chosen actor through assignment, use, pickup, source consumption and reload.

No evidence yet establishes that extra `ItemArray` rows create extra live widgets. New button
names without layout/navigation/controller bindings are not an implementation. Do not hijack
the Mask/Bottle special-case engine paths merely because they display several actors.

**Round boundary:** if RomFS cannot supply the required binding/input behavior, stop full
selector admission and describe the missing runtime interface for a later issue #17
conversation through Kareem. No Longshot-side code, private runtime patch, exefs patch,
upstream implementation, build or boot is authorized this round. Stable Longshot 3.2.0
cannot be credited with an unmerged hook. Private A1/A2 remain a data-only 3.2.0 probe.

### Selection invariants for the full implementation

- Enumerate all eleven adult actor identities, including Pocket Egg/Cucco; show current
  stock, not merely acquisition history. Retain native large-get/pouch classification.
- Keep every owned token independently addressable. The presented icon, assigned item,
  selected item and `ShowItemReplaceEventParam.ShowItemType` must agree.
- After consuming/expiring a token, clear or move only selections of **that** token; never
  replace another held token or jam a different usable item, including at the wrong age.
- Inventory selection alone never grants, consumes, completes an exchange or refreshes a timer.

## B. Independent hand-ins, retries and quest state

Introduce a data-driven table of native input actor, native hand-in entry/consume site,
per-check completion flag, ordinary availability prerequisites and assigned reward. Keep
source identity as flow/event, not an ordinal in the route. Reuse native scene/hand-over
boundaries and existing gift models/text rather than opening a normal get window in a scene.

The full rewrite must cover these contracts, not only positive gifts:

- **Anju/Egg/Talon:** native Pocket Egg offer is a check; hatching remains an Egg→Cucco
  conversion, not a new random location or extra pool item. Remote Egg acquisition must
  start/resume the real hatch mechanism without requiring Anju's grant or overwriting an
  active delivery. Pocket Cucco can wake Talon without consumption; Anju's separate check
  retains the real Talon/Epona conditions. Finding Cojiro elsewhere does not imply these
  checks were completed. Native Ready/WaitEggHatch trigger implementation is still a trace
  prerequisite; do not invent a hatch duration or synthesize quest completion.
- **Grog/Granny/Fado:** actual Cojiro, Mushroom and Odd Potion inputs; independent completed
  state; no ownership-of-output or shared-stage availability. Reconcile wrong-item/refusal
  writes. Keep Granny's separate Blue Potion sale unlocked by **the Mushroom exchange**,
  not a later token found in a chest. Provide both required NPCs with grounded, non-overlapping
  interaction positions, or another explicitly approved native interaction arrangement;
  preserve actor Hash/check identities. The 0.307 m native overlap needs a played approach check.
- **Carpenter:** retain the Fortress-stop introduction reaction gate and the real Saw input;
  remove only the global trade-stage dependency, not Spirit story progression.
- **King Zora:** retain thaw/actor access and, after Water completion, his normal post-Water
  conversation. Prescription hand-in and Frog-retry service are independent.
- **Scientist/Biggoron:** require the displayed live Frog/Eyedrops/Broken Sword/Claim Check,
  not another co-owned token or a scalar stage. Accepted exchanges finish once, preserve
  their real input prop, consume just that input, and grant their actual assigned reward.
- **All repeats:** give-up, wrong-item, first-show, NPC schedules/preloads, stage BoolExps,
  chapter transitions and native retry dispatch must be audited against the table. Every
  global read is kept with its rationale, replaced, or removed; no stale native branch may
  make a held input unavailable. Do not simply replace exact stage writes with `max(step)`.

Use saved `Clawshot.Trade.CheckDone.<source>` Bools where native independent state is absent.
The old quest cannot remain authoritative for both hatch, journal progress and delivery kind.
Its remaining native uses need an explicit compatibility adapter, while availability and
completion read the new contracts. Any projected native timer stage is **not** a claim that
all earlier exchanges occurred. Reconcile the quest display rather than writing false story
progress just to make an NPC appear.

Native give-before-remove temporarily owns two tokens inside a hand-over. The new selector
must tolerate that transaction; completion commits only after the real grant and consumption.
Preserve scene ordering. This is no longer a one-token route invariant.

## C. Timed items anywhere: preserve time, do not conceal the conflict

### Receipt and expiry contract proposed for approval

On the **actual successful grant** of Mushroom, Frog or Eyedrops, initialize its delivery
state and native-length remaining time once. Attach/start the delivery only at the appropriate
native control-return boundary; never display another get window or start an interaction
inside the existing scene/fade/NPC reaction. Unsuccessful/cancelled grants do nothing.
Repeated UI selection, save/load, unrelated rewards and retry talk cannot refill a live timer.

This must cover physical/chest gets, `GetPouchContent` wrappers, direct NPC grants,
`Dm_SY_GetInEvent`, scenes and generated pickups: the actual item received determines the
clock, not the location's vanilla output. A source formerly giving Frog must **not** start a
Frog timer when its shuffled reward is a shield. Source receipts must remain once-only.
`patch/receive_event.py` is not an existing general receipt hook: it is an optional requested
grant flow with explicitly unplayed sub-event behavior; its existence does not prove safe
runtime callback scheduling.

A successful hand-in stops **only that input's clock**. Native `BigGoronTimerStop` calls and
post-grant stage writes cannot blindly stop a different foreground timer or overwrite a new
timed reward received in the same give-before-remove transaction. Test Mushroom→random Frog
and Frog→random permanent reward with an unrelated live delivery. Expiry is not completion;
an accepted delivery is not expiry of every co-owned token.

A child-acquired timed item is still adult-unusable and perishable. Do not silently defer its
clock until adulthood. Before logic relies on it, the recovery service below must make expiry
non-destructive to progression. Exact native pause/menu/scene/Continue behavior remains to be
qualified before reproducing it in a new timer controller.

### Simultaneous delivery clocks are a hard prerequisite

One native countdown cannot faithfully represent two pickups that occurred at different
moments. Resetting it for the second item, expiring every held token together, queueing an
untimed second token, stopping the old clock, refusing an already-opened chest's grant, or
removing another held token is **not** adult items anywhere with native timers.

First trace whether there is an actual independent native timer facility; the known trade
EVFL API has no timer-ID argument. If no RomFS-only facility can implement the contract,
report that blocker with the following required interface, rather than implementing runtime code:

- retain per-item remaining native ticks/state for all three items and make each expire at
  its own deadline; use native pause/time advancement semantics, not wall-clock guesses;
- preserve those deadlines across transitions/load according to the qualified native contract,
  without reset exploits; serialized remaining state must be captured coherently with saves;
- use the existing native countdown presentation/expiry notice and normal pouch removal,
  affecting the expiring actor only; swapping the shown timer does not reset any clock;
- apply native interruption rules to all affected deliveries: warp-song conditional 600-frame
  clamp, Farore's Wind behavior, minigame/deep-sleep/time-travel/demo cancellations. Do not
  infer cancellation from only whichever item happens to be selected;
- separate actual active native timer compatibility state from per-check progress, and avoid
  overwriting an unrelated minigame's timer or the Egg hatch state.

Proposed saved state is three delivery-license Bools plus per-item state/remaining ticks and
needed resume metadata; exact types/API follow the native trace, not an invented spare field.
Only the controller owns these writes. No runtime implementation or build is authorized this round.
Saved remaining-tick fields require typed GameDataList/save-layout validation and actual
load/save readback. Existing saved-Bool success does not by itself prove new Int/UInt fields.
Do not use saved playtime or wall time as countdown time without proving their pause semantics.

Additional RomFS lead, not a solution: native `Logic/Common_FrameTimer.module.ainb`
(4517 bytes, SHA256 `8c8058fe1869c88a28d3549ab04fe73b2258eecde095c97737239106805a78a3`)
matches the read-only r14 decoded cache. `HoldGeneralTimerSwitch` accepts `BootUp`,
`ResetTimerOnShutDown`, `Frame`; the module exposes only `FinishCount`, `IsCounting`,
`NoCount` Bools and a local `IsFinishCount` Blackboard Bool with no explicit GameData binding.
It exposes no remaining-tick or save/load port. An instanced local frame timer is not evidence that
three persistent trade deliveries are implemented. This also means the EVFL singleton
alone does **not** prove a runtime change is unavoidable; the RomFS-only investigation stays open.

### Recoverability after a remote source is consumed

A once-opened chest cannot be the only way to recover a perished progression item. Proposed
policy: first successful acquisition grants a permanent **delivery license** for that item.
After genuine spoil/cancellation, the native producer (Grog / thawed King Zora / scientist)
reissues that same timed item and restarts its native timer. This does not repeat that NPC's
shuffled check and does not require turning in its original predecessor again.

License, check completion and live stock are separate. No retry while stock/timer is still
live; no extra random reward, opened-chest reset, quantity stacking or unrelated item removal.
Recipient acceptance consumes the live item and records its check done; a completed hand-in
cannot be farmed by retrying. Grant source and recovery service are both identified in private
receipts. Reacquisition of an expired item never repeats the original chest's reward.

**Provisionally approved by Claude:** native-producer retry licenses for remotely found timed
items, with no second shuffled reward. This deliberately extends the native retry unlock
condition; the conservative logic retains the native producer route even for a remote first pickup.

## D. Claim Check and Biggoron's end

**Provisionally approved by Claude:** first successful Claim Check receipt starts the native
72-hour wait. Eyedrops delivery is not required. An unset/old timestamp must not accidentally
make a chest Claim Check instantly ready.

Chosen independent-item contract: first real Claim Check receipt starts the saved wait
once; later pickup/reload or Eyedrops delivery cannot reset it. Preserve the native 72-game-hour
query, not a claimed number of Sun's Songs. Biggoron requires adult + held Claim Check + started
and satisfied wait + final check not done. No earlier native trade stages or owned sword are
substitutes. Eyedrops hand-in gives its independently assigned reward and no longer unconditionally
starts/resets somebody else's Claim Check wait. Keep the final once-only flag independent of
owning Biggoron's Sword, retain the Claim Check as native, and preserve the current Knife-take
skips. The specialized sword get wrapper still needs real non-sword reward play.
Record an explicit saved `ClaimWaitStarted` Bool with the timestamp; testing timestamp !=0
is not a reliable initialized-state contract. None of the independent exchange-completion bits
is inferred from this timestamp or from possessing the Claim Check.

If Kareem later overturns this decision, an Eyedrops prerequisite must be restored explicitly
in world and tracker. It is not part of the approved policy.

## E. Pool, logic, tracker and settings

- UI/state supports all eleven native adult identities. Normal source pool has **ten adult
  trade outputs**; Pocket Cucco is the native hatch result, not an invented extra check/copy.
  All ten may move to supported destinations once their grant/UI/timer paths are proven.
  Keep Weird Egg/child Cucco/Letter/masks native under existing policy; child/adult coexistence
  must work without the previous Anju-after-child restriction.
- Replace every native-chain `* Access` inference with the actual displayed input plus real
  source access/age/story conditions. An early Prescription does not create Cojiro, free Epona,
  complete Granny or imply every preceding check. Independent once checks prevent double counting.
- The search can remain monotone for unique consumable inputs used by one real exchange, but
  hatch/Talon and repeat services must have explicitly sourced events, not `IsGet` shortcuts.
- Timed delivery logic uses acquired license **and an accessible recovery producer and proven
  producer→recipient timed route**, not raw temporary stock alone. This conservative rule can
  leave a lucky direct chest delivery out of logic; it does not ban the item's chest destination.
  Verify the retry service is reachable without the predecessor the shuffled check now gives.
- Claim Check follows the chosen wait policy; the native wait is renewable time, not a new
  progression token or a reason to pretend the EyeDrops exchange was done.
- Tracker shows each held adult token and each independent source completion. Existing
  highest-ever-acquired trade tier is not current stock, timer state, or a collected check.
- One eventual experimental default-off setting, coherent CLI/CS1/app help and validation.
  Off must keep today's output. Do not expose a public `anywhere` value that silently holds
  timed items, omits some recipients, requires an unannounced runtime, or only shuffles five
  chain exchanges. Until all contracts work, retain validation/holds and use a private probe.

## F. Smallest end-to-end proof and stop conditions

Proposed first slice: **Broken Sword + Poacher's Saw**, two genuine nearby unopened chests,
independent native menu selection, and a real Saw hand-in while Broken Sword remains held.
Both are untimed, so selection/consumption can be disproved without disguising the unsolved
multi-clock requirement. Two chest grants avoid a save edit or debug inventory addition.

Use a private resource diagnostic, explicitly **not a public beatable seed** or a new setting:
both arms have the same native chest grants. Main control retains its one trade cell and
native UI/availability/consumption/step behavior apart from the common diagnostic reward;
candidate changes only the two-cell binding and the Saw check's independent
once/consumption handling. The Saw reward is fixed ordinary 5 rupees in both arms, avoiding a
second native Broken Sword over an already held one. No other gift location or pool changes.

Exact first-slice flow scope: `Event/EventFlow/Npc_Hylia_012_Adult.bfevfl.zs`,
entry `SubEvent_GetSwordBigGoron_Step06`. Preserve the native Fortress introduction guard
and accepted Saw take at **Event51**. The common reward change is **Event58** (not Biggoron's
Event232). Candidate replaces successful **Event54 / Step07** with the new saved
`Clawshot.Trade.CheckDone.Npc_Hylia_012_Adult.Event58` write; it bypasses the refusal's
**Event163 / Step06_03** write. Keep refusal dialogue/ordinary reaction flags, and guard the
hand-in by actual Saw stock and this check's completion, not another item's ownership.
Do not advance unrelated trade steps as proof-fixture setup. This is a one-exchange prototype,
not permission to leave the other native scalar-stage readers in the finished feature.

Only the two native chest reward fields, the two PouchTable actor lists, this caller-specific
flow transformation, its saved Bool and necessary resource allocation/input declarations are
in the proposed probe. Native actor packs/pouch identities stay unchanged. Register the new
PouchTable input in the pack list; validate old/new RSTB allocation rather than assuming UI
files are covered. Source Hashes, native chest-open flags and all other actor fields remain.

The candidate must let the player select Saw despite co-owned Broken Sword, decline without
consumption, accept once, obtain exactly 5 rupees, consume only Saw, retain/select Broken Sword,
and preserve that state after re-entry/Continue. A rendered second icon without the actual
Saw shown/consumed is a failed proof. The main control's hidden Saw is the expected old behavior.

Natural source is the qualified BBender adult Temple six-medallion `slot_03` from the research
report (SHA256 `bfd968992a3f69008e0efa386af509019d5ea37f071b0ba4b058df1e29449572`).
It has no adult trade stock, cleared carpenter reaction gate, Master Sword, Longshot, Hammer,
active Time ocarina and Song of Storms. Fresh read found `IsGet.Pouch_Amiibo=false`, stock0;
the temporary item-widget substitution does not remove an owned item or alter the Amiibo-mask
equipment cell. Full feature still must preserve the Amiibo item widget.

Both chosen chests are in **GV Storms Grotto**, native
`Banc/GerudoValley/GerudoValley_Adult_Dynamic.bcett.byml.zs`:

- Hash `17750686910716887133`, green chest (`Obj_TBox_A_01_NoBake`) → **Saw first**.
- Hash `18413589940135955604`, adult red/invisible chest (`Obj_TBox_GlassTruth_A_01`) →
  **Broken Sword second**, deliberately hiding Saw in the unchanged main UI.

The source has `save.flag('IsTreasureBoxOpen.<Hash>') == false` for both; actual native actor
Hashes were matched, not inferred from a numbered chest label or raw Bool64 set.
`data/world/remake/extra_gerudo_valley.toml:3-9,19-25` cites Kareem's played adult Storms
entrance and both chests without Lens. Time ocarina/Song of Storms open the real entrance;
Longshot covers the Valley crossing, no horse or new inventory required. Patch all census
copies of a chosen shared Hash consistently; do not patch the distinct noncanonical child red
chest by list position. Re-read the actual copied baseline before staging; never reset flags.

### Proposed first play rows — Longshot 3.2.0

Candidate required; main control built from the same diagnostic/input copy, optional to play.
Claude alone boot-checks. Separate human/bootcheck copies, no source writes; template
`E:/OOTRemake/tools/test-launcher-template-longshot.bat`, one mod, overlay unset.

| Row | Natural start / action | Pass | Minutes |
|---|---|---|---:|
| A1 — Longshot 3.2.0 | Named natural adult baseline, Time ocarina/Storms/Longshot; enter actual Valley tent grotto, open green/Saw then adult red/Broken, inspect/assign/select both, swing owned Hammer before reload, Save/Quit/Continue | Correct native chest get models/text and stock; Saw still independently selectable after Broken pickup and Continue; ordinary Hammer use not jammed | 7 |
| A2 — Longshot 3.2.0 | A1's new natural checkpoint; leave the grotto, reach carpenter, show Broken Sword first, then Saw; decline once, accept, re-talk/re-enter, Continue | Broken Sword gets a Biggoron referral without reward or consumption; No retains Saw; Yes consumes only Saw and pays 5 once; Broken Sword remains selectable and no repeat after reload | 7 |

**14 candidate minutes**, only after exact baseline/chest/widget qualification and Claude's
boot-check. If a full native menu selector needs upstream work first, do not stage a static
mockup or a forced-action substitute. Stop at the first failed real binding/use.
Travel-only Debug Teleport to the **outdoor** Valley arrival may shorten A1; walk into the
actual grotto and out again. No map/minimap, entrance-logic or natural route claim is made
from that debug travel. Do not teleport inside an interaction or use inventory/age cheats.
Copy independent main-control human/bootcheck baselines; never reset an already played arm.

A later timed proof is mandatory before feature admission: remote Frog chest receipt →
150-second expiry/retry and a different timed item acquired while Frog is live, demonstrating
separate deadlines and no loss of the other token; test live-timer Continue and child acquisition.
Those rows must use newly played natural checkpoints, include their preparation/minutes, and
be proposed separately once the controller/contract exists. The 14-minute stable-item proof
must never be reported as the timed implementation passing.

## G. Implementation order and integration boundary

1. Pre-code plan posted and committed; Claude approved retry/wait policies and the private
   proof. Native binding capacity and the two real chest flags were inspected. No public relaxation.
2. Implement **only the approved private two-item proof**; native readback/allocation and
   inverse controls first, production-recipe registration where a writer is added, then
   launcher dry-runs → Claude boot-check → A1/A2. Stop if actual selection does not work.
3. On success, investigate a RomFS-only full selector preserving every native slot, independent
   per-check dispatch/presence/once state and all acquisition/hatch paths. If runtime code is
   truly required, document the exact blocker for later issue #17 through Kareem; stop admission.
4. Prove arbitrary timed receipt, overlapping deadlines, expiry/retry/load/age and chosen
   Claim Check wait, then wire the complete pool/logic/tracker/settings contract.
5. Only after full scope is implemented: relevant focused synthetic/native-registration checks,
   rebase onto Claude's current main, FROZEN, assigned gate-order line and predecessor release.
   Broad 200 + Defaults 50 + Recommended 50 sweep, with an additional binding cohort if needed;
   placement/sphere digest counts, then exact-head full gate under the round lock.

Expected future product ownership request: a dedicated trade writer/data table; additive grant
integration only where native receipt hooks require it; gift rules/holds, chest item catalog,
world/tracker/settings lines owned by this feature; UI resources/capacity and pack input list.
Post exact shared-file lines before editing. Existing scene, rupee, hints and QoL writers stay
untouched unless an explicit integration request is approved. No new normal-get scene while
control is held by another event. Update docs/version only through maintainer release policy.

## H. Conditional runtime blocker report, not authorized implementation

Full admission remains blocked by **unproved capabilities**, not a proved impossibility of
RomFS implementation. A1/A2 deliberately do not exercise eleven slots or any delivery clock.
If subsequent native binding/graph work shows RomFS cannot supply them, a later issue #17
conversation through Kareem needs these exact interfaces:

- **Selection:** bind all eleven owned adult identities to real focusable/clickable controls,
  preserving every native item/mask slot; commit the chosen actor to assignment/show/use.
  Expose stock/age usability and selection persistence rather than substituting the highest
  owned actor. Rendering extra icons without a selected-actor input path is insufficient.
- **Receipt:** observe a successful, committed native pouch grant with exact actor, quantity,
  old/new stock and source context, irrespective of chest/gift/shop source. Run receipt-only
  Egg/timer/Claim initialization once after success, never on failed grants or reload.
- **Clock domain:** expose native simulation advance/pause and interruption/cancellation
  events, plus independent remaining ticks/state for three deliveries. Start/cancel/expire one
  actor without touching another delivery or a minigame clock; preserve native warp clamp,
  age, scene, menu/demo and interruption rules. Local wall time is not this interface.
- **Persistence and safe expiry:** atomically snapshot/resume those remaining states with
  the game's natural save/load lifecycle; remove only the expired actor through the native
  pouch path, defer any notice until safe, and present the native countdown without mutating
  another clock. Stop only the accepted input's clock on a committed hand-in.

Use existing native GameData fields/queries wherever they suffice; new exported hooks are
not presumed necessary merely because the current writer lacks a convenience function.
Record the actual failed data-only mechanism and missing native port before claiming a
Longshot dependency. No runtime code, upstream submission, build, boot or compatibility
claim follows from this interface list.

## I. Original private proof staging — before boot and play

All scripts, resource diagnostics, saves and logs stay outside the repository under
`E:/OOTRemake/work/r25-trade-anywhere/`. No product file or public shuffle rule was changed.
This is a fixed two-source resource diagnostic, **not a generated or beatable seed**.

### Exact packet and boot handoff

`P = E:/OOTRemake/work/r25-trade-anywhere/root/ingame`

- Candidate `HOS_MODS`: `E:/OOTRemake/work/r25-trade-anywhere/root/ingame/mods/A-candidate`
  (one mod, `A-candidate/romfs`, six files).
- Main control `HOS_MODS`: `E:/OOTRemake/work/r25-trade-anywhere/root/ingame/mods/A-main`
  (one mod, `A-main/romfs`, four files).
- Claude's launchers: `P/BOOTCHECK-candidate.bat --live` and `P/BOOTCHECK-main.bat --live`;
  headless, audio off, with separate `P/profiles/A-candidate-bootcheck` and
  `P/profiles/A-main-bootcheck`. **Never boot the human profiles.**
- Human launchers: `P/A1-candidate.bat --live`, then `P/A2-candidate.bat --live`.
  Both continue `P/profiles/A-candidate-human`; A2 never recopies/reset the baseline.
  Paired main launchers/profiles also ship. Candidate is required; main play is optional
  after a candidate failure, with its minutes recorded separately.
- Full checklist `P/PLAY.md`; paths/environment/provenance `P/launch-plan.json`;
  launcher proof `P/dry-runs.json`. Every real launcher is dry without exact first
  argument `--live`; `--live --dry-run` and inherited dry=1 stay dry.
- Pinned **Longshot 3.2.0**, source `1f0bf123`, executable SHA256
  `c3dadd6ccf6f06a82bcfc020438b31c81b468e611834458fcef34f2212500a26`.
  Launchers verify this pin, clear overlay/control pipe, require one RomFS-only mod,
  use their own profile as working directory and write a fresh numbered log.

**A1 Load Game selector:** `11/26/2026 1:30 a.m. — Hyrule Castle Town — manual save
(no Autosave label) — 10 heart containers, all full`. The sole copied save's thumbnail
is `P/natural-thumbnail.jpg`: adult red-tunic Link and Navi in a dim stone corridor,
facing the bright arch with three colored lights. Parent viewed that image.
Natural source SHA remains `bfd968992a3f69008e0efa386af509019d5ea37f071b0ba4b058df1e29449572`;
no inventory, era, story, position or source-flag edit. All used tools/quest prerequisites
were read from the staged copy; both exact chest-open flags false, adult trade stock zero,
Amiibo absent, carpenter guard cleared. The new done flag is absent before first play;
the added GameData definition defaults false.

The natural library has no `option.sav`. The isolated copy uses the settings-only file
already used for this same source in r24-pr43's played staging, from
`E:/OOTRemake/work/r21-pr40/saves/pre-gohma-newgame/5a3c9e1f0b7d24680000000000000001/option.sav`,
SHA256 `e4386c5a0ecfd0114e6d2ef7060ef0e6def3ecc399507a4ae0cd2f06ed95bd42`.
Account/caption/progress bytes remain natural; copied files are writable, originals unchanged.

**14 candidate minutes:** A1 7, A2 7. Stop after A1 if real Saw selection fails.
The checklist does not assume a physical position for the reused cell. After A1,
Claude relays the actual latest saved entry using this readback command; A2 loads that
entry, not the old natural save:

```bat
"E:\OOTRemake\clawshot-r25\trade\.venv\Scripts\python.exe" -B "E:\OOTRemake\work\r25-trade-anywhere\stage_profiles.py" readback candidate
```

The command was exercised before play: only the expected natural entry, exact source hash,
all eleven trade stocks zero, no pending journal, row markers or game logs. It reads `save/`,
not `save-work/`; derived selector thumbnails are written outside the save profile.

### Resource and caller readbacks

Private reproducible artifacts: `build_proof.py`, `r25-trade-inputs.json`,
`mod-receipt.json`, `verify_proof.py`, `caller-verification.json`, `stage_profiles.py`.
The private input declaration does not claim production pack/recipe registration.
No product writer/input list was added; those gates remain prerequisites for later admission.

- Both arms change only the approved source rewards and common Saw reward: green Hash in
  both age census copies, adult red Hash only, all other actor fields unchanged. Main retains
  the native shared UI and Step07/Step06_03 writes. Event51's Saw take is unchanged.
- Candidate uses native actor rows in the two existing cells, replaces Event54 with its
  independent saved done write, redirects Event52 past Event163, and guards done/current
  Saw stock before native setup. Nine unrelated entrypoint roots and actor membership stay native.
- PouchTable `14412 → 13472` bytes, native allocation **46824 retained** through the existing
  shrink-only `BuiltFile` path; no unsupported `.bgyml` formula was invented.
- Saved Bool adds exactly one key/value pair: all four applicable save-layout metadata fields
  grow by 8. GameDataList `1462888 → 1462932` bytes, allocation `1463176 → 1463224`.
  Output RSTB entries only rise; all touched resources were read back with exact edit-scope checks.
- Unchanged native Saw/Broken packs have their own model refs and native Large-get
  configuration (`1746592023 == murmur3("Large")`, Saw via MaterialDefault). Both native
  `PouchActorInfo.Product.111` rows explicitly say `PouchGetType="Large"` and bundle1.
  No generated item pack, RSDB alias or runtime resource was needed.
- Independent serialized caller walks cover No→Yes while co-owned, missing Saw, completed
  with no Saw, and completed with a later duplicate. Only accepted Yes reaches one canonical
  `TBox_Rupee_Blue` grant and one Saw take, retains Broken Sword and sets done; no native
  trade-stage write is reached. Native subflow bodies are **opaque**, not mocked execution
  or evidence that in-game grant/selection/persistence works.
- Launcher dry proof: **30 real-launcher dry runs**, plus 36 echo-only sentinel control-flow
  probes. `DRY_RUN_PASS`, no failures, profiles byte-identical, no new game process.
  Real launchers never received plain `--live`. Sentinel copies could not start a program
  and their scratch packet was deleted. No synthetic/dump test suite or gate ran.

At original staging, boot, native item-get/callee behavior, two-cell rendering/input,
ordinary item use, hand-in, saved state and Continue were unverified. Later boot and played
receipts are recorded in sections J and K. Full selector, all other hand-ins, parallel timed
deliveries and Claim Check policy remain outside this private proof.

## Status

**Private TR-A1 and TR-A2 PLAYED PASS, as reported by Kareem through Claude.**
This proves the scoped two-item diagnostic, not full adult-trade-anywhere admission.
No public option or generator keyword was added; native trade holds remain unchanged.

## What was checked while planning

- Current main/branch were identified before branch creation; only this new round plan is a
  repository edit. Previous merged trade research remains unchanged.
- Read-only canonical PouchTable inspection confirmed both cell records; a native save read
  confirmed the two exact chest flags false and the Amiibo item absent; matching native Banc
  actors established Hashes/types. Grove/Grotto mechanics cite existing played evidence,
  not a guide-derived loosening.
- Decompressed/read the native Common layout SARC and enumerated actual `.buil` member/name
  references. No layout editor, game page or rendered UI was exercised.
- Native executable DSM open rejected NSO. An external ELF analysis view was created with
  unchanged uncompressed segments and source SHA256
  `2591fb99008d0814f8056c3f36b36790048ed857ff0ae2bb3a4c1e37b960a4de`.
  Managed Ghidra analysis remained opening (9 minutes at the second attempt) and was stopped
  by its own unit ID. No database handle/pseudocode/selector conclusion was obtained; no
  instruction, original executable or installed runtime was modified.
- Timer research found no indexed timer in the traced EVFL API; that does not prove no hidden
  native facility exists. Foreground-only/dormant timed inventory is deliberately **not**
  proposed as an implementation of the requested native-timer contract.

The planning checks above preceded Claude's approval. At section I's staging point, no
synthetic/dump suites, gates, sweeps, seed generation, runtime code/build, boot or game
launch had been run by cs25h. The later integration focus and reported boot are in section J.

## J. Main audit integration and re-freeze — 2026-11-30

Claude's 17:44 `cs-r25` instruction: integrate main
`fdf0307995685a53e2b42316bf244594204c5376`, preserve staged packets and run one constrained
focused set. Clean explicit `--no-ff` merge:
`90b11568ddeaea902cd2ccadfd90b8b3dc218c16`, no conflict edits. Target **0.3.2**;
package version **0.3.1** is inherited from main, not independently bumped here.

Read the complete audit announcement and exact approved changes. Reference scan used
24 literal patterns: changed regions/exits/checks, their dependent Cavern scrub/heart/bag
checks, Din actor/item/destination metadata and staircase helpers. It found 125 matching
lines in 34 test/fixture files, **zero in the trade hold suite**. No owned trade fixture
needed correction. The tracker-report consumer was included explicitly, not missed because
it uses dependent check names.

One synthetic focus, **174 passed in 29.07 seconds**, exit0:

- `tests/test_gifts.py`
- `tests/test_r22_dodongo_flowers.py`
- `tests/test_r22_tracker_reports.py`
- `tests/test_world_remake_adult_forest.py`
- `tests/test_world_remake_adult_shadow.py`
- `tests/test_world_remake_sfm_upper_hole.py`
- `tests/test_settings_songs.py`
- `tests/test_ranged_pickups.py`

Exact merged source head above; `-n 2`, `CLAWSHOT_WORKERS=1`, dump inputs unset,
`-m "not dump"`, windowless process/new process group, observed Win32 priority **0x4000
(BelowNormal)**. Wrapper elapsed32.922s. No rerun, broad suite, gate, sweep, generation batch
or boot. Receipts outside the repository under `E:/OOTRemake/work/r25-trade-anywhere/`:
`main-fdf03079-focus.json`, `main-fdf03079-focus.log`, `main-fdf03079-scan.json`,
`main-fdf03079-name-references.txt`; runner `main_fdf03079_focus.py`.

**Re-FROZEN scope:** tested merge90b11568 plus this documentation-only receipt. Future
paired placement comparisons use **fdf03079** as baseline, not old main: audit changed
294/300 comparisons. **No staged play packet, resource, launcher, save, build-head label or
control was rebuilt, changed or relabeled**; those remain the original pre-integration
private proof and main89490a72 control, delivery record ed55dd1e98.

Claude previously reported **candidate boot PASS**, Longshot3.2.0 headless using the dedicated
bootcheck profile: crash0, fatal0, save mounted, one mod,15 RomFS entries. Accepted as reported,
not rerun; receipt `E:/OOTRemake/work/rounds/r25/bootcheck-trade.txt`. At this integration
point gameplay remained unplayed; section K records the subsequent played results.

## K. Kareem's played receipts — 2026-11-30

Claude relayed both rows as **PLAYED PASS**. Original private candidate packet, delivery
record `ed55dd1e98`, Longshot **3.2.0**; the later main integration did not rebuild or
relabel it. These are Kareem's observations, not a new run by cs25h.

### TR-A1 — independent acquisition and selection — PASS

Earlier than TR-A2 on 2026-11-30, Kareem:

> Both given, selectable.

Claude reports that Kareem's screenshot showed the Saw in its own square beside the
Broken Goron Sword. The two-item native acquisition/selection proof is played; no screenshot
path or additional per-step observations were supplied with this receipt.

### TR-A2 — native carpenter exchange and reload — PASS

2026-11-30, approximately **19:20**, on **A1's manual save**, Longshot **3.2.0**.
Kareem, verbatim:

> Refers to Biggorn for the sword, doesn't take it, takes the saw, can decline, gave saw, got blue rupee, saw in Amiibo slot gone, broken sword remains in trade slot. No repeat after reload.

**Checklist correction:** showing the Broken Sword is not a silent no-op. The carpenter
refers Link to **Biggoron**, leaves the Broken Sword with Link and awards no trade reward
for that presentation. Saw refusal and acceptance still work; acceptance gives the blue
rupee, removes only the Saw from its borrowed Amiibo item cell, leaves Broken Sword in
the trade cell and does not repeat after reload.

No new decoded save/check-done/trade-step readback or measured play duration was supplied
with these quotes; do not invent one. The earlier 14 minutes remain an estimate, not
recorded elapsed play. No main-control play or timed-item/full-selector result is claimed.

### Documentation-only completion and handoff

This commit records the two played rows and corrects the private `PLAY.md` wording only.
No product code, public option, private generator keyword, placement logic or settings
change; no resource, launcher, save or original build-head label changed.
Full adult-trade-anywhere remains a later implementation, including the complete selector,
independent hand-ins and parallel native expiry/retry clocks.

Claude already merged `97ff245c` into `r25/batch-1`; this new documentation commit rides
the next merge. **No BATCH line requested. No tests, builds, generation or boots run.**
The interrupted attempt ended after successful checklist-read and todo results; the retained
transcript contains an empty assistant entry and **no error payload**, so the reported
interruption's exact error/cause cannot be identified from retained evidence.
