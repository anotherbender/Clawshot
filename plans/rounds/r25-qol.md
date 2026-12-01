# Round 25 — quality-of-life feasibility (cs25d)

Branch `r25/qol`; round-start main `0203456e40af39dbce0b59cefd177145ce978a0d`.
Agent/model: `cs25d`, `openai-codex/gpt-6.1-sol`.

**Selections, provisional (Claude, 2026-11-30; Kareem may overturn):**
- **GO Big Poe count:** native5 default, integer1–9 selectable;0/10 refused. Ten is a later
  option because its bottle threshold collides with the native tenth-sale milestone; no combined-event
  chaining is implemented. Preserve that milestone untouched.
- **GO fast carpenters:** Claude's provisional post-play decision ships the observed result:
  one bottom-left/one-torch rescue remains actual; the other three cells are **empty and stay locked**,
  with no carpenter, guard or key. Their checks/keys are removed together; no starting card.
- Build both with paired logic/app/CLI/tests. **Claude's subsequent staging approval:** two separate
  natural rows, Poe≤8 minutes (hunt/bottle/sell one; closest ranch-road Poe and route specified), Fortress≤7
  minutes (natural0/4, final rescue/card/Continue plus skipped cells). **Zero save edits.**
- Then **FROZEN**, ask Claude for a gate line. No full gate/sweep before assigned order/lock.
  Played scope is limited to the2026-11-30 count1/one-rescue observations and explicit Save → Continue confirmation below.
- **HOLD later candidates:** Jabu mouth/arrival/shared-Water(J), Epona race/owned-horse/source(E),
  courtyard-only security/no-Zelda-skip(C). No product edits for these candidates.
External research: `E:/OOTRemake/work/r25-qol/`; canonical dump and natural backups read-only.

## Existing coverage, checked first

Checked the actual files `src/clawshot/data/settings.toml`, `src/clawshot/app/settings.toml`
and `docs/settings.md`, not merely the backlog or translated N64 settings. Three requested features
already ship; `shuffle_hideout_keys` is not fast carpenters. Round20's open-Fountain work was
research only, not a shipped opening option (`r20-open.md:6-7,104-130`).

- **Door:** `door_of_time = closed | song_only | open`, default `closed`. Source/app/docs:
  `data/settings.toml:40`, `app/settings.toml:96-102`, `docs/settings.md:763-815` (paths under
  `src/clawshot/` for the first two). Open does not mean before Zelda: both early modes require
  Field-arrival state and Impa's real send-off. Free travel is separate. The current app correctly
  refuses early Door + Chest-only + return guarantee; its error names immovable child checks.
  With explicit free travel, all three modes validate and replay through CS1. No new Door writer proposed.
- **Maps/compasses:** `starting_items` already accepts **20** choices, one Map and Compass for each
  of ten ordinary dungeons (`starting.py:12-23,64-70`). No separate all-maps switch is necessary
  to express the requested start. All20 validate together and replay through CS1. Each writes
  `DungeonInfo.<native dungeon>.IsGetMap/IsGetCompass = true`; every targeted native leaf is
  Bool/defaultfalse/reset8/save0, freshly checked by `verify_existing.py`.
- **Full wallet:** `starting_full_wallet = false` already exists. When enabled it initializes
  `PlayerStatus.CurrentRupee` to200,500 or1000 according to the selected native starting wallet;
  Adult/Giant selections are `starting_items`, not implied by the Boolean. All three combinations
  validate and replay. This is **New Game only**, never a reload refill or fill-on-every-upgrade switch.

Native logic policy currently refuses enabled unpaired `gerudo_fortress=fast`, `skip_child_zelda`,
`skip_epona_race`, `open_jabu` and a non-default `big_poe_count`. These probe keys do not establish
future setting names. `data/world/settings.toml` is translated logic data, not a product feature list.

## Initial feasibility table — before selections above

Eight requested settings, no duplicate implementation. Citations D/S/J/F/C/E/P refer to the evidence
ledger below; native paths and event/node IDs are citations, not copied game data.
Minutes are estimates for a **future** required candidate row on **Longshot 3.2.0**, not played timings.
Every future row ships a fresh same-recipe current-main control; an old played control is not a substitute.
No row below is staged or READY. Unqualified save prerequisites are explicit holds, not permission to edit them.

| Requested setting | Status / proposed boundary | Flag, field or flow citation | Logic effect | Skipped writes / rule(k) | Play row needed |
|---|---|---|---|---|---|
| Open Door of Time | **Exists:** `door_of_time=closed/song_only/open`; closed default. First opening/pull played; later open/send-off/escape/clock checks played with stated limits. | `Market_Child_TimeTempleDoor_Opened`, send-off/arrival predicates; `DoorOfTime` and `Market_Common_f252`; D. | Existing early-mode requirements and return-guarantee refusals already paired. No new loosening. | Open skips the opening movie, not first adult arrival or Zelda/Impa. Existing late quest/escape/moat ordering is retained. | **No new row: 0 min.** If altered later, Q-DOT, 8 min from qualified natural pre-pull save: gate, pull, natural return, moat availability and Continue. |
| Open Jabu-Jabu | **Needs a flow/scene-consumer edit; flag-only not established.** Mouth-only proposal; do not open Fountain/River by advancing the shared Water quest. | Saved `GaveFishToJabJab`, `JabJabOpenedMouth`; `Get_StoneOfWater/Event452`, native Jabu root23; Fountain41c4 nodes0/2/7/18; J. | Would remove Fish from the child Fountain→Jabu edge only after native entry proof; King/Letter and all interior tool requirements remain. Sweep required. | Feeding records fish ownership/history, performs a scene and reserves an arrival boot that writes Step09. Preserve actual belly arrival/Ruto, not a guessed Step08 default; first-arrival/Letter/diving rewinds are unsafe. | **Q-JAB, 8 min**, qualified natural child save with King already moved, feeding unplayed and no bottled Fish; approach, enter, native arrival/Ruto, exit/re-entry, Continue. Such a baseline still needs qualification; do not promise an itemless New Game route. |
| Gerudo Fortress fast carpenters | **Start-save candidate / flow edit, conditional.** Saved helped=3 reaches clear after one rescue but disagrees with remaining/rescued flags; prefer reviewed one-rescue flow contract over fake three rescues. | Helped/remaining Ints; `SageOfSpirit_RescueCarpenter`184/191 and148/152/154; native captain clear146→Step02; F. | Enabling existing `gerudo_fortress=fast` changes effective logic: one-torch rescue/one key instead of four, affects card/bridge/desert/GTG/HBA. It still requires a sweep even though translated rules already exist. | Three rescues' count, rescued/defeated flags and key spending do not run. Keep native card hand-over, captain move and Step02. Remaining rescues/key policy and no repeat-clear need an explicit contract. | **Q-GF, 10-min cap**, qualified adult pre-rescue copy, native weapon/Hookshot and first key route: one rescue, card, passive patrols, bridge/GTG entry, Continue. Existing r18 copy is a lead, not yet a new qualified packet. |
| Skip child stealth | **Needs scene/Banc consumer edit, not a saved-flag setting.** Cheapest identified route disables only courtyard security; Banc edits need Claude's scope approval under the literal flag/start/flow brief. | Five courtyard guards021/023/024/025/026 bind `HyruleCastle_FoundBySecurity_Courtyard`; the row resolves to `HyruleCastle_FoundBySecurity:FoundBySecurity_Courtyard`; C. | Guard evasion has no item predicate. Keep Egg/Talon, Zelda meeting, instrument/Impa and real send-off unchanged; **not** `skip_child_zelda`. No intended reachability loosening. | Capture writes `HyruleCastle_IsKickOut` and unsaved Navi bookkeeping, relocates player, lifts security/restores camera. Avoiding failure must not forge these or Zelda/Impa completion. Success continuation stays native. | **Q-HC, 10-min cap**, qualified natural pre-courtyard child copy, hatched Cucco/Talon route and an ocarina available: walk through normally without capture, Zelda/Impa send-off, clock/Continue. Missing items or long lesson setup must be resolved before staging. |
| Skip Epona race | **Needs flow edit; start-save Complete rejected.** Retain source/song, rental/mount, winner/escape and real owned-horse registration. Safe bypass attachment not yet proved. | `Get_Epona` race End/clean paths, win counter118, horse registration202 and Complete200; E. | Shortening race alone need not change existing adult/day/playable-song/child-Malon-source rule. A free-horse-from-start alternative would change logic and is not this proposal. | Race phase, result flags, counters, fee, cleanup, mounting, winner scene and fence escape differ. Native118 writes WinCount: it is not engine-only. Preserve202 ownership and200 completion; do not substitute an owned flag. | **Q-EP, 10-min cap**, qualified natural adult ranch-ready copy with Time ocarina, Epona song/source and enough rental/bet money: decline, accept, bypass race, escape, summon horse outside and Continue. No qualifying baseline is yet established. |
| Start with maps and compasses | **Exists:**20 `starting_items` choices; empty default. Deku Tree map/compass and repaired pause maps played in the broad start. | `DungeonInfo.<dungeon>.IsGetMap/IsGetCompass`; `starting.MAP_FLAGS`, `start_items.initial_values`; S. | Initial ownership plus equivalent pooled copies→junk, already paired. No new dungeon access. | No dungeon, chest or map-visit completion forged. Starting Sword's separate Saria/map bypass is already compensated. | **No new row: 0 min.** Optional Q-MAP, 6 min New Game if revisited: select maps, walk real Deku entrance, inspect layout/compass, Continue. No teleport directly inside. |
| Full wallets | **Exists for New Game:** `starting_full_wallet`, false default;200/500/1000 from chosen wallet.500 played; not individual proof of200/1000. | `PlayerStatus.CurrentRupee`; native Small/Medium/Large wallet selection; S. | Cash itself is not tracked as a spending economy in logic. Starting upgrade tiers separately affect ownership/pool; no change proposed. | No shop purchase, source history or repeated refill. Not a fill-on-every-upgrade feature. | **No new row: 0 min.** Optional Q-WAL, 5 min New Game for an unplayed tier: full balance/capacity, spend, Continue without refill. |
| Big Poe count | **Needs collector flow edit**, strongest isolated candidate. Propose native5 default; selected positive counts only;0 refused pending a separate free-reward design. | Saved `GhostShop_CouponNum`; collector2/21/258 +259/261/262/265; existing329 bottle vs later330/48 milestone; P. | Pair the current hardcoded5 with the approved count; adult and hunting prerequisites remain. Sweep plus binding bottled-Poe cohort/digests. | Keep sold-bottle removal, payment, +100, normal gift and autosave. Fifth-sale bottle does not complete GhostShop: later1000-point reward/completion remains native. | **Q-POE, 6 min** for count1: adult natural copy,0 credit, a bottled Big Poe. No reward before sale/after decline; sell once, bottle emptied/gift once, re-entry/Continue. Current surveyed save lacks a Big Poe: seek natural bottle or approve one documented bottle-content edit on both private arms. |

**Recommendation (cs25d):** do not rebuild the three shipped features. Pick Big Poe count first.
Fast carpenters is a plausible next flow candidate after deciding residual rescue/key behavior.
Hold Jabu shared-state initialization and Epona auto-win until the named safety contracts are resolved.
Courtyard-only security disable is a separate, narrow Banc-scope approval, not a child-Zelda skip.
None is proved engine-impossible; conditional or out-of-scope is not the same as impossible under D14.

## Evidence ledger

### D — existing Door and bypass accounting

- `r10-agetravel.md:32-63`: original song-only retains the learned-song/melody/opened/history,
  opening movie and Step06 tail. Open changes the physical gate/pedestal, not owned Stones or quests.
- Current `patch/door.py:32-43,153-204,211-267`: named opened Bool
  `Market_Child_TimeTempleDoor_Opened`, learned `IsGet.Item_Melody_TimeSong`, send-off
  `HavePlayedEvent.Dm_HrlField_0020`, mode composition and ungated attention.
- `04-world-format.md:322-355`, `docs/settings.md:763-815`: early gate also requires
  `HyruleField_ArriveEntrance`; open bypasses the opening movie, while native first-pull/adult
  continuations remain. Existing forward-only late writes and escape/moat source repair are essential;
  setting Door Complete or forging scene histories would not be an equivalent implementation.
- **PLAYED:** `playtest/answers.md:260-262`, Kareem2026-11-10: closed refusal, Fairy/Time-song
  song-only opening and sword pull, open without song and first-adult scenes. Later rc.7 open gate,
  escape/moat order and immediate child-return clock clear: `docs/settings.md:782-787`.
  First-arrival lighting and late first-Forest-exit ordering are not separately played.

### S — existing starting inventory and rule(k)

- Writers: `patch/start_items.py:272-329`; map flags use the existing typed initial-values hook;
  balance uses `PlayerStatus.CurrentRupee`; wallet tier/grants run after native New Game setup.
  Catalog/capacities: `starting.py:64-68,105-111`; logic/pool: `generate/start.py:18-30,62-75`.
- Maps/compasses do not finish dungeons or pre-open their source chests; starting pooled copies become
  junk. Full starting cash does not grant a wallet upgrade; current rupee balance is not an economy
  simulation in logic. Starting a wallet tier separately changes initial progressive ownership/pool.
- Already handled scene bypass: a starting Kokiri Sword replaces Saria's initial event door.
  The existing writer inherits all six fields of `gamedata.load()['saria']`:0045/0050/0060 histories,
  house-door-open, Saria talked-to and Kokiri visit. Without this, pause maps failed in the played start.
  Maps/wallet alone do not skip that scene. Lessons, Malon's source, dungeon/sage completion and the
  pedestal stay separate; prelearned Storms retains the first Windmill lesson.
- **PLAYED:** `r20-start.md:241-293` and current `docs/settings.md:220-226` / app help122:
  Kareem2026-11-21, Longshot3.0.0, broad New Game with six hearts,500 rupees, Adult Wallet,
  Deku Tree map/compass and the listed gear/songs; Impa/Windmill lessons and sword pull worked.
  After the Saria-state follow-up, Kokiri/Deku/Field pause maps worked. The older track file's
  final play-held wording is stale; current docs and `r21-checks.md:254-256` record A-v2 passed.
  This is not individual proof for every dungeon or200/1000 wallet starts.
- GPL facts-only lead, read before tracing: sloperinaGZ `docs/FINDINGS.md`, local
  `work/refs/sloperina-FINDINGS.md`, section1 (typed/reset/saved fields),5.7 (upgrade identity),
  5.8 (maps read on opening; a real entrance registers explored rooms). Native fields were independently
  checked; no source implementation copied.

### J — Jabu is not proved by a Water-step shortcut

Fresh flow and typed metadata: `probe_boundaries.py` / `boundaries.txt`; fresh mouth flags:
`mouth-fields.txt`. Cached graph renders: `jabu-mouth-graph.txt`, `jabu-actor-graphs.txt`.
Fountain41c4's canonical SHA256 exactly matches its decoded cache:
`4d7e5bacaa62436476879993a52e7e9d88ca8291f764a4a9a68ccc526f9dc504`.

- `GaveFishToJabJab` hash3866482910 and `JabJabOpenedMouth` hash2761733772 are **both**
  native saved Bools(defaultfalse/reset8/save0). A step-only census omits these independent fields.
- `Get_StoneOfWater/Event0` transitions to `Dm_ZoraFountain_0010`, then452 sets GaveFish true;
  Event1 reserves `InsideJabuJabuBelly_FromZoraFountain` with boot event
  `Get_StoneOfWater_ArriveJabuJabuBelly`. Its Event14 writes Step09.
  The native Jabu actor root23 writes JabJabOpenedMouth; root45 also tests its cached feeding state.
- Fountain41c4 node2's JabJabOpenedMouth feeds the generic entrance module0 and inverted deletion13.
  The open/keep-open areas8/9 instead use node18's **strict IsAfter Step08** output0.
  Attention14 likewise uses node7's after output. Therefore an initial Step08 alone does not
  establish those consumers and is not a correct “flag-only opens everything” conclusion.
- Native Step07→Step08 trigger4/5/6, fish detection15/16 and actual swallow/arrival are separate.
  Setting either named mouth Bool alone has not been shown to establish animation, collision and all
  consumers. A mouth-only consumer/flow design could preserve King/Letter and avoid a global Water advance,
  but that complete contract has not been established. The r20 Water rewinds remain actual hazards
  (`r20-open.md:72-102`), not a reason to silently precomplete Letter/diving/River.
- Rule(k) must audit `Dm_ZoraFountain_0010`'s callbacks and source histories plus the arrival boot
  before a feed-scene bypass is coded. No setting is exposed on the strength of the partial chain.

### F — fast carpenters, native clear and remaining rescues

Fresh `SageOfSpirit_RescueCarpenter` flow SHA256
`e95a8d5d6905f0b96f19cd10e092e6e771e824f46027c08b8e16fd920e67a746`;
`SageOfSpirit_RescueCarpenter-flow.txt` and `boundaries.txt` retain the read-only probe.

- Native saved Ints: `GerudoFortress_Meet_FourCarpenter_NumOfCarpenterHelped`
  hash688546338(default0/reset8/save0), companion `_02`
  hash1783000427(default4/reset8/save0). Rescue184 increments helped and191 decrements remaining.
- Clear routing148/152/154 tests helped greater than1/2/3. A one-rescue flow candidate must change
  the complete ladder, not just its final comparison. The alternative helped=3 initial default leaves
  remaining=3 after the first rescue and does not make the other three actual rescues happen.
- Native captain tail is authoritative: `r13-gerudo-card.md:100-140` gives card via
  `Dm_Gerudo_0025/Event294`, captain-first-place flag192, Step02 write146, guard017 warp292 and UI87.
  Card ownership alone is not clearance. Skipped rescues omit their shutter/rescued/defeated state,
  count updates and key use; later rescue/reward repetition must be prevented or qualified.
- **Bridge uncertainty resolved inline:** native `GerudoValley_Adult_Prefab_9e43` nodes0–5 choose
  broken/rebuilt bridge and jump actors from `SageOfSpirit_IsAfter_Step01_Exp`, not four rescue Bools.
  Canonical SHA256 equals decoded cache
  `2d6e61cb6e9235eb55e5f1e23450681d09872cdbfac8977e5c356317155b25b9`;
  `valley-graphs.txt:50-61`. In-game bridge traversal is still unplayed for a one-rescue mode.
- `world/helpers.toml:90`, `gerudo_fortress.toml:185-267` already model normal/fast.
  Admitting fast changes reachability and key demand even without rewriting those expressions.
  Keep all four native key checks versus remove/replace three is a maintainer policy choice, not
  an automatic maps-style junk replacement. Both ordinary and shuffled-jail-key combinations need review.

#### Residual rescue/key policy — proposed cs25d, approved provisionally by Claude

Public-doc fact only: OoTR's historical [Setting Information, Gerudo Fortress / Rescue One Carpenter](
https://github.com/OoTRandomizer/OoT-Randomizer/wiki/Setting-Information#rescue-one-carpenter)
says only the bottom-left carpenter must be rescued and only one Fortress Small Key exists.
Its separate “Start with Gerudo Card” mode pre-rescues all four; fast must not become that mode.
This is a public 2018 description, not a claim about current implementation; no OoTR code/diffs read.

**Current remake policy (Claude, provisional after2026-11-30 play; Kareem may overturn):** retain the
native one-torch cell's rescue. The other three cells are **empty and stay locked**, with no carpenter,
guard or key. This supersedes the earlier opened-cell proposal; nothing a player needs is behind
those three doors per Claude's decision. Do not leave three optional jail-key
sources that can still hold seed items. Remove those three checks and their three key copies from
the active seed/pool/hints/tracker together; preserve their stable definitions for normal mode.
With shuffled hideout keys, exactly one key/source remains, using today's supported destinations.
No unrelated pots, crates, exterior guards or optional items disappear.

Keep the existing three skipped rescues' saved state and helped3/remaining1; no behavior patch this round.
Their fights, key drops/spends, conversations and
walk-outs are intentionally skipped. Preserve the last actual guard fight/key spend/rescue and
the captain's native once-only card grant, Step02, patrol transition and rebuilt bridge; no starting
card, no new card shuffle, no premature quest Complete. If the remake's flags cannot realize that
without broader changes, return to Claude rather than silently retain phantom cells/checks.

Play needed: one≤10-minute qualified adult natural pre-rescue copy, candidate required/control optional:
one-torch guard/key and cell, captain card once, passive patrols, bridge/GTG, Continue; inspect skipped
cells for no captive/key check/repeated captain and verify saved counts4/0. If inspecting all cells
cannot fit, split a second short row rather than promise an unwalkable ten-minute route. Ordinary and
shuffled-key modes both need consumer proof plus the logic sweep. **Approved provisionally by Claude.**

### C — child courtyard security, not child-Zelda skip

Fresh `HyruleCastle_Static` decoded in `probe_boundaries.py`; `boundaries.txt` lists the exact actors.
The five courtyard discovery bindings are distinct from the eight approach-guard bindings:
021/023/024/025/026 use `HyruleCastle_FoundBySecurity_Courtyard`. Only023 has the existing
negated `DoorOfTime_IsAfter_Step03_Exp` Presence; advancing Door progress is not a valid stealth setting.
Preserve the outer guards and the independent Imperial/other soldiers.

Fresh capture-flow SHA256`880b18d1bdb4a40ffafb1d756413f57c39c05b44c9647583df35c151fd033dd9`;
`HyruleCastle_FoundBySecurity-flow.txt`:

- Courtyard entry invokes the common capture machinery and player relocation22 to
  `Player_KickOutPos_Courtyard`; security-lift34, traversal wait191, Navi/camera/fade restoration follow.
- Event19/132 write`HyruleCastle_IsKickOut`(saved Bool/reset9);192 writes
  `NaviChat_HyruleCastle_FoundBySecurity`(unsaved Bool/reset8/save-1).
  The absence of Challenge writes in a step-only census does **not** mean no state writes.
  These are failure bookkeeping, not successful story progression; a guard-free success should
  not initialize them just to mimic having been caught.
- Egg/Talon/Goto Complete/Letter/Impa send-off remain their actual native flows
  (`03-game-data.md` section46; `remake/child_hyrule_castle.toml:20-28`).
  Guard-only shortening leaves the existing logic intact. Deleting actors, changing Presence or
  forcing their security module off is a Banc/consumer edit, requiring scope approval; no fake empty
  capture flow is proposed, since repeated discovery could keep interrupting control.

### E — Epona requires horse ownership, not only quest Complete

Fresh native `Get_Epona` SHA256
`742fd4f64dcf425893765c987dbbf2f6cc0566bbd809a9566fb2c39310a58d0f`;
`Get_Epona-flow.txt`, `boundaries.txt`:

- Saved Enum`Step_Get_Epona`(hash2453871701/reset8/save0) spans child song source, adult
  guide/rental/race, AfterWonGambleRace and Complete. New Game Complete would erase real source
  and adult phases. Malon's actual source writes AfterGetEponaSong; remote song ownership does not
  (`r14-steps.md` / `03-game-data.md:3656,3686-3693`).
- End path reads goal flags95/96; native clean paths reset race progress102/121 and goal flags104/105.
  **WinCount has an explicit native EVFL writer118**, plus reset208/468 and readers112/140.
  A bypass must keep the right native win increment and cleanup instead of treating these as engine-only.
- Native Event202 calls`Animal_Epona_Adult.EventCopyAndRegisterOwnedHorse`;
  Event200 writes Get_Epona Complete after the ranch escape continuation. This is a concrete extra
  contract beyond the completion Enum; preserve both the horse registration and native escape/arrival.
- A reviewed race-shortening branch could retain adult source/song/payment/mounting and the native
  winner/fence/ownership tail; exact safe attachment and needed race-engine initialization remain
  unproved. Do not expose a setting based only on writing goal Bools and calling an End entry.
  Existing `remake/child_lon_lon_ranch.toml:19-34` and`helpers.toml:50` should remain unchanged for
  a pure race-duration skip. A free horse or skipped source would instead need new paired logic/sweep.

### P — Big Poe count needs a flow, not starting credit

Fresh canonical native flow: `Event/EventFlow/Npc_Hylia_048_BottleShop.bfevfl.zs`, decompressed
SHA256 `dd134325edf97ad055e5ecc34cc32d328593128da4eebd031798de0ac307f3a0`.
External evidence: `poe-flow.txt`, `poe-gamedata.json`, `poe-findings.md`; reproducer `probe_poe.py`.

- `GhostShop_CouponNum` is a saved Int(default0/reset8/save0). The bottle is the **fifth** sale:
  Event2/21/258 compare the pre-sale value to400. Event259/261/262/265 also compare400 for
  point/sale dialogue: seven comparisons must stay consistent. A positive targetN needs
  pre-sale threshold`100*(N-1)`, not`100*N`. This upgrades the current guide-only five-Poe claim
  in `data/world/remake/adult_market.toml:1-4` to direct native evidence.
- Preserve native final-sale fork250: remove selected bottle contents249, sale display251,
  native rupee credit254, +100 coupons247, existing gift329, message-log closure327 and autosave19.
  No normal get window is injected into a running scene. Refusal/cancellation/overflow branches stay.
- **Separate later milestone:** the900-point branch70 leads through another +100 at95 and the
  native200-rupee payout330, then Event48 completes`SubEvent_GhostShop` and autosaves12.
  The five-Poe bottle path does **not** complete that quest. Existing descriptive
  `patch/gift_rules.toml:304-306` originally said quest Complete. This track corrects that
  descriptive annotation to the native accepted-sale threshold; no sale or quest action is bypassed.
- Initializing coupons or quest Complete would manufacture sales and skip these effects. Prefer a
  guarded flow threshold plus honest explanatory text, preserving the later native milestone unless
  maintainers explicitly choose otherwise. Zero needs a different free-reward path; propose refusal,
  not a bogus negative threshold or silently accepting an unimplemented mode.
- Before this track, logic hardcoded5 in the remake override; translated`big_poe_count=10` did not
  patch the game. The approved top-level setting now pairs the variable sourced rule with the physical
  collector threshold; native default5 replaces the unused translated default10. Adult, bottle and
  the repeatable Epona/Bow hunting event stay. Many ordinary placements may be
  identical because`Big Poe` already represents repeatable hunting (`world/hyrule_field.toml:15`);
  compare placement/sphere digests and add a binding bottled-Poe cohort, not just the usual sweep.

## Implementation — Experimental; exact played scope below

- `Settings.big_poe_count`1–9/default5 and`gerudo_fortress=normal|fast`/defaultnormal share the
  existing dataclass/CS1/CLI/app contract. `prepare._physical_settings` pairs each physical choice
  into the world and refuses a differing value or JSON type in raw logic. Default CS1 stays`CS1`.
- `patch/big_poes.py`: guarded seven-comparison rewrite to`100*(N-1)` and four localized point
  literals. Native count5 writes nothing. Count1's bottle scene would omit the normal first-sale
  transient`Npc_Hylia_048_BottleShop_SellTalk` write(Event97; reset1/save-1); an explicit guarded
  clone inherits that actual-sale state before the native +100. No extra credit, grant or quest step.
  Sale/decline/overflow/once/tenth-milestone replay and exact inverse are covered by the new dump nodes.
- `patch/fortress.py`: append-only local arrival helper in the three adult Fortress arrival entries,
  plus`Dm_Gerudo_0000/EntryPoint0` for native first visit. Helped0 only: pre-rescue013/014/015 with
  native saved fields, found3/remaining1/helped3(last). Any prior rescue1–4 is untouched.
  The actual016/key04 rescue/card/Step02/patrol/bridge continuation stays native; no starting card.
- **Review added saved restore fields before QA, not proof of live opening:** `IsAfterHelpCarpenter`
  is an outcome, not the lock's open input. The implementation still writes six extra native saved Bools:
  `IsChainLockDoorOpen.<shutter Hash>` and`IsDoorKeepOpen.<shutter Hash>`, for
  013=`3863558049542520938`,014=`12201947902126135747`,015=`13654920463841843247`.
  The kept016's`13796324535605592497` is untouched. Fresh GDL confirms false/reset24/save0;
  Banc`Dynamic.OpenChainEvent` pins each controller/carpenter pairing. Played r20 saves show both
  fields false before rescue and true afterward, including an isolated013 rescue.
  External proof:`played-door-state.json`, `fortress-door-fields.txt`; no save edits.
- Native consumer chain: global`AI/DoorChainLock.root.ainb` reads the controller's
  `IsChainLockDoorOpen`(nodes0–2/25), then removes the lock; `Obj_SwitchShutter_A_01.root.ainb`
  reads`IsDoorKeepOpen`(96–102) into its kept state. Fresh canonical member SHA256s match decoded
  cache:`9574ffadf91ed15a4d8fea7d0ee3e643d9a2fc6872ee160c9000a4e188709c45` and
  `015f60a27a8ad6669cf0efe14f81ed823d4a65fabe0c2a2c0ad7992fb8e72166`.
  Saved fields do not prove live opening; locked/empty is accepted. Kareem confirmed the played result persisted without repeats.
- `key_families.prepare_spec` removes skipped key01–03 before world compilation. One source/copy
  remains under shuffled jail keys; absent checks also cannot appear in spheres/spoiler/hints/tracker.
  Normal-mode conservative rules and stable location definitions remain.
- Working inputs: the two flows/GDL/Fortress Banc are declared through`fortress.native_inputs`;
  existing resource patterns already cover all of them and the Poe/Mals inputs. Production broad
  registration recipe enables both settings; Fortress composes last after all earlier arrival writers.
  String-presence and implementation-only new tests were removed, not used as behavioral proof.

## Observed checks and limits

- Required project/round/spec files read; round23/24 indexes and relevant event/settings/start/logic
  integration records checked. No dedicated round23/24 qol track exists. No live-seed placement opened
  or disclosed. No prohibited OoTR/SoH/ootrr source or diffs read; the historical public-doc comparison
  was used only for feature names, not native evidence.
- Python LSP unavailable here: `lsp status` reports only Markdown marksman. No code symbols changed.
- Actual CLI `--door-of-time open --starting-items 'Map (Deku Tree)' 'Compass (Deku Tree)'
  --starting-full-wallet --print-settings` emitted CS1 without opening/generating a seed.
- `uv run python E:/OOTRemake/work/r25-qol/verify_existing.py`: app validation, CS1 round trips,
  all20 native map leaves, three wallet combinations and five unsupported-override refusals verified.
  Initial probe stopped at the printed expected early-Door return-guarantee refusal; probe was corrected
  to record that case and separately check supported free-travel combinations. No product fix or
  unchanged failed rerun. Receipt:`existing-proof.json` / `existing-probe.log`.
- `uv run python E:/OOTRemake/work/r25-qol/probe_poe.py`: actual native collector/typed-field trace.
  This is investigation output, not a gameplay pass or changed-game verification.
- `probe_boundaries.py` freshly decoded castle capture/Banc, rescue, Water and Epona flows and typed
  counter/Enum metadata. It corrected overbroad preliminary subagent conclusions before publication:
  dedicated Jabu flags exist, strict after-Step08 is not equality, capture has non-Challenge writes,
  and race WinCount has a native EVFL writer. Cached Fountain/Valley graph hashes were independently
  matched to canonical bytes before citing them. No preliminary claim is treated as a played fact.
- The first sampled adult after-Forest save had no bottled Big Poe. The retained trade census had
  not read typed bottle contents; a scout's initial blanket absence/horse/route claims were rejected.
  Main's `scan_bottled_poes.py` then read BottleA–E and GhostShop on **818 distinct payloads**:
  **0 parse errors,0 valid Big Poe bottles**. All13 Epona-Complete payloads also had Fortress4/0.
  Thus no combined natural bottled-Poe/pre-rescue baseline was qualified. Receipt:`bottled-poe-scan.json`.
- Claude approved two separate natural rows, **8+7 minutes**, no edits. `stage_profiles.py`
  created8 byte-preserving human/bootcheck copies,2 baselines×2 arms×2 kinds; every copied progress
  SHA256 equals its original. `profiles.json`, `poe-before.json`, `fortress-before.json` retain actual
  inventory/era/credit/rescue readbacks. Originals/runtime folders untouched.
- POE: r17 main-save-1/slot03, adult Ganon's Castle; Epona Complete, learned song/active Time ocarina,
  Bow1/arrows40, Empty A/Fairy B, credit0, GhostShop Ready and Poe02 uncleared.
  FAST: r18 fortress-cand-b-3/slot04, adult Fortress, helped0/remaining4/card0; all rescued/Saved/
  defeated false, Master Sword1/Hookshot1/Bow1/arrows27. These are private baseline facts, not play passes.
- Actual headless Chromium form proof: Fast and Poe1 selected and validated; entering0 left the value
  unapplied and generation blocked after async validation. No seed/game launched from the UI.
  Own screenshots viewed: `E:/OOTRemake/work/r25-qol/ui-big-poe.webp` and`ui-fortress-help.webp`.
- **Shared-arrival composition requirement (Claude):** main already edits`Dm_SY_BancChangeArrive`
  via Door story, Master Sword, scene handoff and fast start. Fortress must append additively after them;
  one focused private seed enables open Door+all four skips+shuffled Master Sword+fast mode and verifies
  every prior node survives in the written flow. `tests/*_dump.py` grep found no old inverse that enables
  fast; the new fast inverse must explicitly assert/remove its additions before native equality.

### Frozen product and staged play-held packet (2026-11-30)

- Product head`649c839e4a6b6684c65771f0b7ac77bed8f5c821`, rebased onto current main
  `89490a72c71a2a228cdd2d5d3dcd61a9dc823338`. No product edits after these checks.
- Scoped Ruff format/check passed. Post-rebase synthetic focus: **1055 passed/172.23s**.
  New native dump nodes: **18 passed/43.43s**, including native all-count collector boundaries,
  all16 localizations, typed Fortress flag/door identities and defaults, native remaining-rescue
  finish ladder, no-reset/first-visit/arrival/registration/inverse checks and focused production composition.
- Changed broad production registration node: **1 passed/246.45s**; all required writers exercised,
  no new suspected registration gaps or dependencies without a runnable EventSetting entry.
- The existing layered fixture resolves **1304 declared inputs,0 missing**. No canonical dump writes.
- The written candidate enables open Door of Time, all four skips, shuffled Master Sword and fast
  Fortress together. All537 earlier arrival nodes survive exactly, including Event37; the written
  571-node flow equals the complete production transform composition. Actual direct arrival writers:
  `master_sword`, `scene_handoff`, then`fortress`; this trace does not claim four separate direct writers.
  Actor/prior entry roots and explicit native inverse restoration are covered by the focused nodes.
- Both arms use private seed25040001; main lacks the new settings and retains native counts.

| Written arm | Checks | Spheres |
|---|---:|---:|
| Main89490a72 | 1334 | 20 |
| Candidate649c839e | 1331 | 20 |

- `E:/OOTRemake/work/r25-qol/ingame/PLAY.md` has the two approved natural8+7-minute rows,
  exact lighted ranch-road fence/Poe02 route, initial Valley-out/back bootstrap and failure/stop rules.
  Candidate mod root:`E:/OOTRemake/work/r25-qol/ingame/mods/qol-candidate`;
  main control root:`E:/OOTRemake/work/r25-qol/ingame/mods/qol-main`.
- `prove_packet.py`: **8/8 actual cmd dry-runs passed,8/8 private progress hashes unchanged,
  zero save edits,zero game boots**. Receipts:`QOL-READY.json`, `candidate-build.json`,
  `main-build.json`, `profiles.json`, all in`E:/OOTRemake/work/r25-qol`.
  The read-only helper additionally confirms the staged fast baseline found0/clear-event false/
  all four saved door flags false; the human row must prove their actual bootstrap and visible consumers.
- Posted **READY (play-held)** with both mod roots and separate`bootcheck` scratch-profile instructions.
  This is Claude's staged/dry-run milestone, **not merge-ready, not a full-gate or game pass**.
- **Claude boot-check PASS:** Longshot3.2.0 headless, tagged scratch user, crash0/fatal0,
  save mounted,one mod,193 RomFS entries. Receipt:
  `E:/OOTRemake/work/rounds/r25/bootcheck-qol.txt`. Reported by Claude; not rerun by cs25d.
  Both natural rows are on Kareem's page. Human route/aim timing and first-arrival open-state
  consumers remain unplayed. No complete gates or200/50/50 cohort have run in this track.
- **Frozen product head649c839e4a6b.** Only this evidence record changes after the verified build.
  Claude's latest instruction: the gate line comes **after Kareem's result**; no gate request or
  gate run before it. Product changes after freeze require reopening the affected proof.

### Main0.3.1 integration; refrozen for0.3.2

- Per Claude's MAIN MOVED instruction, merged released main
  `be731122b0dae1cd4c3057fb0426a0b2d7b4aa28` with **`--no-ff`**, no conflicts or rebase.
  New frozen product head:`a54ffafda6fcf8712f778faf118c3d75b2d35213`.
  This supersedes the earlier branch freeze; incoming r24/Rupee support is retained.
  Target release is **0.3.2**; inherited package version remains0.3.1 pending the maintainer's release bump.
- Repeated the same focused set on that merged product: **14-file Ruff format/check PASS**;
  **1055 synthetic passed/199.01s**, **18 native passed/39.40s**, and the changed broad production
  registration node **1 passed/392.49s**, including the incoming Rupee writer.
  Stages were sequential, windowless/BelowNormal,`-n2`/`CLAWSHOT_WORKERS=1`.
  Logs:`main031-synthetic-focus.log`, `main031-native-focus.log`,
  `main031-broad-registration-focus.log`, under`E:/OOTRemake/work/r25-qol`.
- The already boot-checked human packet, controls and private saves remain **unchanged** at their
  recorded build heads. No silent rebuild; the earlier boot receipt does **not** assert a boot of
  this merged product. Kareem's two row results remain pending report.
- Still assigned gate line4: no lock acquisition, rule-2 sweep or full gate. Both human passes and
  Claude's explicit GO remain prerequisites, even though the gate lock is free.

### Audit-main integration; refrozen for0.3.2

- Merged main`fdf0307995685a53e2b42316bf244594204c5376` with`--no-ff`.
  Verified product head:`8c1e065d8fd99a1aa31d567c9321552aa9211e91`.
  The sole conflict was Big Poe gift-rule explanatory metadata: retained the configurable bottle
  threshold together with audit's native default400-before-fifth-sale and non-Complete quest semantics.
- Read Claude's17:44 delta. A literal scan of tests and their inline fixtures used all23 approved
  route/check/metadata patterns, including dependent checks. It matched33 repository test files,
  **zero in the QOL focused files**. No separate repository fixture directory was found.
  Receipts:`E:/OOTRemake/work/r25-qol/main-audit-reference-{hits,files}.txt`.
  This is reference coverage, not a claim to have rerun those33 files.
- Ran the same focused set **once**, sequentially, windowless/BelowNormal,
  `-n2`/`CLAWSHOT_WORKERS=1`:14-file format/lint PASS,1055 synthetic PASS/176.30s,
  18 native PASS/31.68s, changed broad registration1 PASS/257.77s. Logs:
  `audit-main-focus-{format,lint}.log`, `audit-main-synthetic-focus.log`,
  `audit-main-native-focus.log`, `audit-main-broad-registration-focus.log` in the same work folder.
- Staged play packets and original build-head labels remain unchanged. No rebuild, relabel,
  generation batch, sweep, boot, gate or lock acquisition. Human passes and Claude GO remain required.
  Future paired comparisons must use`fdf03079` as baseline; earlier placement comparisons cannot
  stand in for it, because the merged audit moves placements in294/300 reported seeds.

### Kareem's played report and static-only assessment — 2026-11-30

Claude relayed play at approximately18:35–18:50 on **Longshot3.2.0**, using the staged candidate
packets (built product649c839e, private seed25040001), not a rebuilt32127cb3 artifact.

**POE, verbatim:** “Talked to collector, caught big poe in bottle, declined first sell fine, sold on
second +30 rupees, 100 points reward which was the bottle. No repeat, second talk mentions 1000 points.”

**FORTRESS, verbatim:** “Perfect, one carpenter, guard procs, key dropped, Card given. Other cells
were locked but empty.”

**At the initial relay, Save → Continue was NOT REPORTED for either row; the confirmation below supersedes that gap.** These are
Claude's relayed human observations; no game or check was rerun to confirm them.

- **Collector repeat:** `EventFlowMsg/Npc_Hylia_048_BottleShop:Talk_07`, used by Event105/111/160
  after the configured bottle threshold: “Once you've reached 1,000, I'll reward you with
  something golden! Hehehe!” The immediate bottle-grant tail Event1 uses`Talk_66`, which likewise
  promises something golden at1000. Read-only decode of native and played USen archives shows
  both labels unchanged; played`Talk_64` correctly says100 rather than native500.
  This is the separate native **tenth-sale/1000-total-points gold reward**, not another bottle
  requirement or ten additional Poes after the bottle. Event70 still compares pre-sale900 and
  the native tail grants200 rupees and completes GhostShop. Counts1–9 only move the bottle.
  **Proposal: no text/logic/src change**; these lines remain accurate and distinguish the golden reward.
- **Sale price:** native`GameParameter/PriceParam/Item_Bottle_BigPoe.game__pouchcontent__PriceParam.bgyml`
  has`SellingPrice=30` in the Item, Pouch and Weapon bottled-Big-Poe packs. The bottle sale retains
  native Event254`EventTriggerIncreaseRupeeBySell`. **+30 is native; no change proposed.**
- **Skipped doors, assessment before Claude's post-play override:** the earlier policy expected
  opened cells; the reported locked state did not meet that earlier expectation. Claude has now
  provisionally accepted locked/empty cells (decision below). The bootstrap writes saved fields at arrival, but native
  `DoorChainLock.root` reads the lock's restore flag in its Enter path (nodes24→25→5);
  the shutter's root likewise samples`IsDoorKeepOpen` into`IsKeepState` on Enter (nodes4→97→96).
  Those saved writes are not a live OpenKey/door-animation request. **[INFERENCE]** arrival-versus-
  actor-initialization timing explains the stale locked actors; static graphs do not prove the
  exact frame order; the later Continue confirmation does not establish those frame timings.
  **cs25d follow-up proposal, not applied:** establish the skipped cells' native open state before
  their actors initialize, retaining the zero-rescue guard and untouched retained cell. This would
  touch src and need approval, new consumer play and re-freeze; Claude explicitly deferred it this round.
- This assessment changed no src, staged mod, launcher, save or build-head label. No boot, rebuild,
  generation, sweep, gate or lock acquisition. The later text-only ship decision is recorded below.

### Provisional ship decision and text-only acceptance wording — 2026-11-30

- **Claude's decision; Kareem may overturn:** ship exactly what Kareem played. The three skipped
  cells are **empty and stay locked**, with no carpenter, guard or key; nothing needed is behind them.
  Do not apply the pre-init door fix this round: a behavior change would need another play session.
  The native Enter-path evidence and unapplied follow-up proposal above are retained, not discarded.
- **Experimental Fortress, played by Kareem, Longshot3.2.0,2026-11-30:** one rescue (guard fight,
  key drop, cell and talk) gave the Gerudo Membership Card at once. No added claim for shuffled keys,
  alternate arrivals, patrols or bridge travel. **Save → Continue: result unchanged, nothing repeated (Kareem).**
- **Experimental Big Poe count, played by Kareem, Longshot3.2.0,2026-11-30, count1 only:** one sale
  gave the bottle reward; repeat talk gave no additional reward. Decline worked, sale paid native30
  rupees and100 points. Native1000-point golden-milestone text remains unchanged and accurate for1–9.
  **Save → Continue: result unchanged, nothing repeated (Kareem).** No new play claim for other counts.
- Change scope: only app field/choice help in`src/clawshot/app/settings.toml`, feature prose in
  `docs/settings.md`, and this round record. No patch code, logic, settings values, tests, fixtures,
  staged mods, launchers, saves or original build-head labels change.
- `tests/` grep found no Fortress/Poe assertion of the old opened-cell or not-played prose;
  the only not-played hits were unrelated Master Sword module docstrings, not assertions.
  Tonight's gate remains Claude's, on the newly frozen text-only head after Kareem is off the PC.
- Requested diff proof against`32127cb3` passed: the only changed paths are the three above.
  Parsed app TOML differs only at`gerudo_fortress.help`, `gerudo_fortress.choice_help.fast`,
  and`big_poe_count.help`, all strings; every other app value/table is identical.
  Receipt:`E:/OOTRemake/work/r25-qol/played-text-scope-proof.json`.
- Actual Chromium settings surface visually checked for both features: Experimental, locked/empty,
  exact Kareem/build/date/scope and the then-NOT REPORTED limitations rendered at the f3265123 proof.
  Screenshots:`ui-played-fortress-help.webp`, `ui-played-poe-help.webp` in the work folder.
  Only an isolated UI preview was used; no seed/game launch from it. Owned tab/server stopped.
- One focused set passed, run once sequentially with`-n2`/`CLAWSHOT_WORKERS=1`, BelowNormal/windowless:
 14-file format/lint PASS;1055 synthetic PASS/149.78s;18 native PASS/32.45s;
 changed broad registration1 PASS/237.72s. Logs:`played-text-focus-{format,lint}.log`,
 `played-text-synthetic-focus.log`, `played-text-native-focus.log`,
 `played-text-broad-registration-focus.log`, all under`E:/OOTRemake/work/r25-qol`.
- Re-freeze contains help/docs text only relative to`32127cb3`; no behavior fix was applied.
  At that handoff Continue was NOT REPORTED; Kareem's explicit confirmation below supersedes it. No gate was started.

### Continue confirmation and combined-batch handoff — 2026-11-30

**Kareem, verbatim, relayed by Claude:** “Yeah I saved and continued for POE and FORTRESS, everything
stayed as is, nothing repeated.”

This extends only the played count1 and one-rescue rows on Longshot3.2.0, staged product649c839e.
It confirms their result persisted with no repeat after Save → Continue, not other count values,
shuffled-key mode, alternate arrivals or a new route/bridge observation. Experimental remains.
The three other cells remain described as empty/locked; the pre-init door proposal stays unapplied.

- Text-only update over`f3265123`: the same three help strings and the two documentation files.
  Prior focused results are recorded above. **All new tests/focused verification are HELD until
  Claude posts LOADCHECK DONE**; none started for this update or the batch proposal.
- Public additions: `gerudo_fortress=normal|fast`, defaultnormal;`big_poe_count=1..9`, default5.
  No private keyword-only feature is added. Defaults and Recommended retain normal/5; Recommended
  overrides shuffle kinds only. **[INFERENCE]** placements/spheres should be identical to main
  `fdf03079` under these native defaults: no skipped-key filtering, no collector patch and no added
  RNG draws. This is static reasoning, **not a measured paired comparison**; the combined sweep must check it.
- Needed binding arm: the approved Broad recipe with fast + Poe1 + existing hideout-key shuffle on,
  **200 seeds** (both new options enabled in every seed). Exact settings:

```text
CS1.eNpFkLFuwzAMRP-Fc5auHlugzd5uRUDIFiULdkSDktoGQf49JxdtJkp34LuTrjSmyJsKT9pypeHpQF7VWAPXdBYaSDfJBLXlKJo5VTkXyG5d2eXL9ywmsIMrlUt1BsYneVkaV5PupFxNMRcnm5rDqThLjk5YUpNSHxlRrHllyNgtPaVjYawa00TDlQKYezHQ3ZesNFRrcgNzsjbyZmmSfS_9iO9Rs24P1QWgvRtX2a0WAk6o-6ylHKV3P9DLLHvkK5LwnuxTjri-pdDV9x7TJ7gYH7qg-OkfxnPyoq3yIpfy2w2e5rin__3W7Q7ZvYI6
```

- Must hold: zero exhausted seeds, every seed beatable; exactly one Fortress key/source04, no skipped
  sources01–03 in the active pool/placements/hints/tracker; physical and logic counts paired.
  Standard Defaults50 + Recommended50 remain normal/5 and must retain placement/sphere maps vs
  `fdf03079`. A placement-inert option needs a binding comparison rather than a counts-only conclusion.
- Played proof: POE hunt/bottle/decline/one sale/+30/+100/bottle/no repeat/Continue; FORTRESS actual
  guard/key/cell/talk/Card, three empty locked cells, and Continue/no repeat, as relayed verbatim above.
- READY for Claude's combined gate on the text-only frozen head; the central load-check hold/GO still
  applies. No sweep, generation batch, boot or gate is started by cs25d.

### Merged disposition and static door follow-up — 2026-12-01

- Claude merged QoL`a7a897b6` into main`6d19b058c4fd8952d9c2b97f2344b52ce6047e8c`.
  The public options/defaults and accepted locked/empty behavior are already in that main.
  This follow-up adds **planning/evidence text only**, not a new option or behavior.
- `git merge-tree --write-tree HEAD 6d19b058...` completed without conflict
  (tree`efa179fe3c484c9d31caab883b52d4f3e095ef8f`). No rebase or integration merge is needed.
  Original staged packet bytes, profiles and build-head labels remain untouched.
- Claude's night receipts (`work/r25-batch1/`): before GC-HS1b, main→batch moved placements in0/300,
  logic unchanged; after that rule, placements moved in300/300 and five checks entered every seed:
  GC Deku Scrub Grotto Left/Center/Right, GC Grotto Beehive, and
  `Goron City Chest (TBox_Rupee_Purple) #2`. The QoL200 cohort had zero exhausted seeds.
  These are Claude's results, not new runs by cs25d; future comparisons use the moved main.
- Literal reference scan covered tests, their inline fixtures, and source guards. The frozen snapshot's
  shared references are in`test_world_remake_adult_goron_city.py` and`test_world_data.py`;
  none are in the owned Poe/Fortress/key-family/prepare guards or QOL focused fixtures.
  Updated shared expectations already live on main; no local test port or reintroduction of stale assertions.
  Never rebuild a staged play row from its old seed number against this changed logic.

#### Step-order failure: owned lesson, already fixed on main

Appending the Fortress step, even an empty dictionary in normal mode, invalidated the shared
`test_songs_dump.py` assumption that its own writer was globally`extra_changes[-1]`.
My earlier focused composition checks did not catch that unrelated dump consumer.
Claude's test-only`2fce7397` finds the song writer by`songs.ELINK`, then asserts no following writer
touches its files. The nine song dump tests passed on that fix; the reported earlier988 dump passes
are not a claim that a whole dump tier was rerun. No duplicate fix or failure-confirmation run here.

Before adding **any** pipeline step, scan all`tests/*_dump.py` for positional assumptions and inspect
the owning files, not only the new feature's dump tests. Static receipt:
`E:/OOTRemake/work/r25-qol/step-order-static-scan.txt`.
The old snapshot's raw tail assumptions are the two song assertions; the ocarina test's
`touching[-1]` is instead a file-filtered last writer. QOL's focused production check already selects
transforms by their flow paths/identity and composes every writer of each path.
Main now appends private world pickups, then Fortress arrival transforms **last**.

#### Door plan only — no authorization to change the accepted product

1. **Keep the released contract first:** three skipped cells empty/locked, no carpenter/guard/key,
   one actual016/key04 rescue and native card once. The opened-cell idea remains a follow-up that
   needs Claude/Kareem's explicit product approval; nothing below is applied or scheduled.
2. **Disambiguate the cause before choosing a fix.** Plan a read-only comparison of the played
   profile's six saved door fields with its baseline and native rescued saves, plus their GDL
   type/reset/struct-member identities and Banc controller links. False or reset fields would
   require investigating the setter/path/reset contract rather than assuming a lifecycle race.
   Native lock/shutter roots sample restore state on Enter, and arrival writes are not a live
   OpenKey request. Late initialization remains **[INFERENCE]**, not a proved exact frame order.
3. **Find a native pre-actor window, do not assume one.** Trace the actual first-visit, Valley,
   Wasteland, Training Ground and load/Continue paths through Banc reservation/loading and actor
   initialization. Determine whether a guarded EVFL hook can establish the three skipped controllers'
   saved open state before their native restore read. If no native hook covers the required paths,
   stop and return the limitation to maintainers; runtime hooks belong upstream in Longshot.
   Do not substitute another after-load event or a forced key-consuming unlock animation.
4. **Bound any future implementation:** fast only; preserve the zero-helped/idempotence guard and
   existing partial-save1–4 behavior; never alter retained016/key04, key counters, card ownership,
   quest completion or unrelated actors. Prefer extending the existing Fortress file-keyed transform
   step, not adding a positional convention. Declare every new input, compose additively after its
   earlier writers, and preserve the current requirement that Fortress owns the final arrival edits.
5. **Future proof, only after approval:** inspect dump-step consumers before editing; keep normal
   byte-identical, native registration and explicit whole-flow inverses; preserve earlier Door,
   Sword, fast-start and scene-handoff nodes. Exercise existing targeted guard/identity/composition
   coverage and a meaningful regression for the selected lifecycle boundary; no saved-flag-only
   assertion may be called physical opening proof. No tests or fixtures are changed now.
6. **New consumer play would be mandatory.** Stage a separately named new candidate/control only
   after permission; never replace the played649c839e packets. A future row must see all three
   skipped cells physically open/empty before the retained rescue, no phantom key/check or key spend,
   retained guard/key/cell/talk/Card once, and Save→Continue with no repeat. Retain actual resource-load
   lines plus the in-game result. A behavior change requires re-freeze and Claude's next assigned gate.

No src, tests, fixtures, settings, mods or saves change in this follow-up. No test, generation batch,
sweep, gate or boot was started. The earlier load-check hold is superseded by Claude's release, but
the current next step is **static plan only**, not an instruction to run the previously deferred focus.

## Decisions and later candidates

**Resolved provisionally by Claude:** Big Poe1–9/default5/0 and10 refused; fast residual policy above;
two natural8+7-minute rows/no save edits. Kareem may overturn these product choices.

**Does “full wallets” mean the already-shipped New Game balance, or refill on every wallet upgrade?**
Only the first is verified existing coverage; do not imply it implements the second.

**Later, not implemented this round:** Jabu requires a mouth/consumer/arrival contract without shared
Water advancement; Epona requires native horse/source/winner/escape state, not quest Complete alone;
courtyard security disable needs a separate Banc-scope approval and must not skip Zelda/Impa.

For every selected option: default-off/today's behavior; unsupported values explicitly refused;
paired logic/app label/help/CS1/CLI; settings/app/UI contracts and scoped regression proof; docs row;
resource declarations/registration coverage for every writer. Logic changes require ordered-lock
200 Broad +50 Defaults +50 Recommended plus any binding cohort before READY. A candidate and same-recipe
current-main control must be staged and dry-run, then Claude boot-checks before Kareem's required candidate
play on **Longshot3.2.0**; control play optional. No map step teleports into an unexplored dungeon and no
check uses Debug age change. No existing Door/fountain writer will be touched without a prior thread post.

## Saved-field / path / reset discriminator — static result, 2026-12-01

Claude authorized this discriminator only, **not a search for a native pre-actor window**.
Read the existing played private profile and canonical/played metadata without changing any save,
mod or source. Receipts in`E:/OOTRemake/work/r25-qol`:
`door-played-readback.json`, `door-static-metadata.json`, plus the retained
`fortress-before-door-fields.json` and native`played-door-state.json` controls.

Each door has two Bools: `IsChainLockDoorOpen.<controller Hash>` and
`IsDoorKeepOpen.<controller Hash>`. “Skipped” below means all six fields for013/014/015.

| Existing snapshot | Helped / remaining / card | Skipped six Bools | Retained016 two Bools |
|---|---|---|---|
| Baseline slot04, hash304af323… | 0 / 4 / 0 | false | false |
| Played slot00, hashe0b7fa2d… | 3 / 1 / 0 | true | false |
| Played slot01, hash029c1ec8… | 4 / 0 / 1 | true | true |
| Played slot02, hashdaaca7e5… | 4 / 0 / 1 | true | true |

The pre-card snapshot already contains every skipped door write, before the retained carpenter is
saved. Later snapshots retain them. Slot04 is still byte-identical to the staged baseline.
These files are not a frame trace and are not assigned individual Save/Continue actions by guesswork.
Kareem's explicit Continue/no-repeat report remains the human persistence evidence.

**Paths/serialization:** all eight fields exist as typed native Bool entries, not missing values
or newly invented mod flags. Both native and played GDL resolve each numeric controller member
through its parent Struct to the same full-name murmur3 leaf hash. Their defaults remain false,
`SaveFileIndex=0`, `ResetTypeValue=24`, unchanged in the played mod.
Both written arrival/first-visit helpers encode the six expected true writes to those exact paths.
The untouched016 fields change only with its real native rescue, and native r20 rescue controls use
the same door fields. This rules out absent fields, wrong serialized leaf addresses, or omitted
writes as an explanation of these captured states.

**Reset limit:**24 is the existing persistent native-door class, with the documented New Game bit8.
No custom transient/save-index reset was introduced, and no cleared skipped field appears in these
snapshots. Do not invent names for the remaining reset bits or claim snapshots exclude a transient
read-time reset; exact intervening timing was not observed.

**Consumer distinction:** `DoorChainLock.root` resolves the controller member and restores/deletes
the lock through its guarded Enter branch24→25→5. The shutter samples its saved value into
`IsKeepState` on Enter4→97→96. Their later action/update paths are not a continuous subscription to
these saved writes. Auto-data/keep-state gates also condition restoration.
**Supported conclusion:** the six writes reached correct persistent storage; the reported locked
actors are a live restore/consumption mismatch, not demonstrated loss of those saved values.
**[INFERENCE]** late arrival writes after the restore read remain consistent with that evidence,
but an Enter/cache timing cause is **not proved uniquely** over restore-gate/blackboard behavior.
No runtime branch/blackboard trace was collected, so a pre-init fix is not established by this result.

No pre-actor-window search, implementation, test, generation, staging, boot or gate was performed.
Current empty-and-locked behavior remains accepted and unchanged. Further lifecycle work needs
Claude's separate approval.
