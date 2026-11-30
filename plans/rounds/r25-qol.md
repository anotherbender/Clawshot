# Round 25 — quality-of-life feasibility (cs25d)

Branch `r25/qol`; round-start main `0203456e40af39dbce0b59cefd177145ce978a0d`.
Agent/model: `cs25d`, `openai-codex/gpt-6.1-sol`.

**Research only: no product edits, settings added, logic loosened, seed generation, save edits,
staged packets, boot checks, gates or sweeps. Coding waits for Claude's selection.**
All proposed behavior below is unplayed. Historical played claims are explicitly attributed.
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

## Feasibility table — selection requested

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
  `patch/gift_rules.toml:304-306` says its gate is quest Complete; that annotation disagrees with
  the native bottle once-boundary. Posted on the thread; no product file changed to pick a side silently.
- Initializing coupons or quest Complete would manufacture sales and skip these effects. Prefer a
  guarded flow threshold plus honest explanatory text, preserving the later native milestone unless
  maintainers explicitly choose otherwise. Zero needs a different free-reward path; propose refusal,
  not a bogus negative threshold or silently accepting an unimplemented mode.
- Logic currently hardcodes5 in the remake override. The translated`big_poe_count=10` is unused by
  that override and not a game patch. Count changes must update the paired sourced override; adult,
  bottle and the repeatable Epona/Bow hunting event stay. Many ordinary seed placements may be
  identical because`Big Poe` already represents repeatable hunting (`world/hyrule_field.toml:15`);
  compare placement/sphere digests and add a binding bottled-Poe cohort, not just the usual sweep.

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
- Read-only natural adult backup inspection for the proposed Poe row:2026-11-09_1347-main-after-forest,
  manual01, adult/Bow1/coupons0/GhostShop Ready,148 rupees, BottleA Bug and B Empty; C–E invalid.
  **It has no bottled Big Poe.** A hunt cannot be promised within a six-minute row. First seek a
  naturally bottled baseline; fallback proposal is one documented B Empty→BigPoe Enum edit on private
  copies in both arms. No edit, copy, launcher or packet exists yet; inventory is only a feasibility check.

## Decisions held for Claude

**Which missing settings should be implemented this round, and which values?** Preserve existing three
features rather than duplicate them. Proposals are technical options, not maintainer decisions.

**Does “full wallets” mean the already-shipped New Game balance, or refill on every wallet upgrade?**
Only the first is verified existing coverage; do not imply it implements the second.

**For fast carpenters, should the other three rescues/keys remain optional, be pre-rescued coherently,
or disappear?** This affects native remaining/rescued state, repeated captain dispatch and shuffled keys.

**May the guards-only child-stealth option edit the five courtyard Banc/security consumers?**
That is the identified narrow RomFS lever, but is not literally a saved-default or EVFL-only change.

For every selected option: default-off/today's behavior; unsupported values explicitly refused;
paired logic/app label/help/CS1/CLI; settings/app/UI contracts and scoped regression proof; docs row;
resource declarations/registration coverage for every writer. Logic changes require ordered-lock
200 Broad +50 Defaults +50 Recommended plus any binding cohort before READY. A candidate and same-recipe
current-main control must be staged and dry-run, then Claude boot-checks before Kareem's required candidate
play on **Longshot3.2.0**; control play optional. No map step teleports into an unexplored dungeon and no
check uses Debug age change. No existing Door/fountain writer will be touched without a prior thread post.
