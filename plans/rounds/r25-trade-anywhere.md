# Round 25 — adult trade items anywhere (cs25h)

Branch `r25/trade-anywhere`, created from current main
`89490a72c71a2a228cdd2d5d3dcd61a9dc823338` on 2026-11-30.
**Phase 1: plan before product code. No gate until Claude assigns a line.**
Kareem's direction, relayed by Claude: attempt **adult trade items anywhere**, not the
bounded route-order design. This supersedes the product question in [the research report](r25-trade.md#decision-boundary).
That report's native facts remain evidence; its one-token invariant is **not** the design here.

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

If RomFS cannot supply the required binding/input behavior, the selector belongs in a small
**upstream Longshot** change, not a vendored runtime or exefs patch. Stable Longshot 3.2.0
cannot be credited with an unmerged hook. Claude owns upstream contact/build/boot decisions.
No package may silently require a privately patched runtime.

**Product/platform decision if the data-only path fails:** is a capability-gated Longshot-only
experimental feature acceptable? An upstream selector or parallel-timer dependency would need
an approved runtime release/capability check and clear generator/Play validation, not a claim
that any RomFS-capable emulator or stable 3.2.0 already supports it. Current private A1/A2
remain a data-only Longshot 3.2.0 probe; no runtime change/build is proposed for those rows.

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
EVFL API has no timer-ID argument. If there is none, request an upstream runtime extension:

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
Only the controller owns these writes. No runtime implementation or build is part of this plan.
Saved remaining-tick fields require typed GameDataList/save-layout validation and actual
load/save readback. Existing saved-Bool success does not by itself prove new Int/UInt fields.
Do not use saved playtime or wall time as countdown time without proving their pause semantics.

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

**Product decision needed:** approve native-producer retry licenses for remotely found timed
items? This deliberately extends the native retry unlock condition; it is required for the
proposed conservative logic even when the first chest was reached with no adult route/tools.

## D. Claim Check and Biggoron's end

**Product decision needed:** when Claim Check is found early, should the native 72-hour wait
start on its first successful acquisition (recommended), or should Eyedrops delivery still
be required to start the wait? Both must be explicit in game and logic; an unset/old timestamp
must not accidentally make a chest Claim Check instantly ready.

Recommended independent-item contract: first real Claim Check receipt starts the saved wait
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

If maintainers choose EyeDrops-gated waiting instead, that **additional prerequisite** remains
in the world and tracker. Do not call early Claim Check sufficient in that policy.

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
| A2 — Longshot 3.2.0 | A1's new natural checkpoint; leave the grotto, reach carpenter, show Broken Sword first, then Saw; decline once, accept, re-talk/re-enter, Continue | Wrong input/No gives nothing; Yes consumes only Saw and pays 5 once; consumed Saw no longer selectable, Broken Sword remains selectable, independent check-done flag persists | 7 |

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

1. Post this plan and settle recovery/wait policy. Investigate native binding/layout capacity;
   confirm the two real chest flags. No public setting/pool relaxation.
2. Implement **only the approved private two-item proof**; native readback/allocation and
   inverse controls first, production-recipe registration where a writer is added, then
   launcher dry-runs → Claude boot-check → A1/A2. Stop if actual selection does not work.
3. On success, choose full selector architecture preserving every native slot, then independent
   per-check dispatch/presence/once state and all acquisition/hatch paths. Upstream runtime
   work is a separate prerequisite if required; never vendor it into Clawshot.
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

## Status

**Plan only; no product code, prototype, seed, gate, game build, boot or play in this phase.**
Private read-only probes may inspect native data; they do not establish in-game behavior.
No gate lock requested or taken. The initial proof is deliberately not release-ready items-anywhere.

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

No tests, gates, sweeps, seed generation, prototype write, game build, boot or game launch.
Next action after plan review is the approved private A1/A2 implementation, not a full shuffle
or release claim. Recovery-license, Claim Check wait and possible runtime-platform decisions
are posted to the round thread before product work.
