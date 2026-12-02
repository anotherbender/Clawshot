# Round 26 — adult Death Mountain Crater exits (cs25b)

## Played follow-up — FROZEN private candidate, not approved for main or activated

Claude relayed Kareem's stock-game results on2026-12-01:

> 3. Reached Goron City just fine. 4. Great Fairy I think is accessible without, but the rest of the path had Hammer boulders blocking the way to the summit. Otherwise reached the summit fine.

Kareem subsequently clarified row4:

> The boulders were already gone, I was recalling that they were Megaton Hammer boulders though, for the logic.

**Evidence labels:** Goron City **PLAYED, row3**; summit **PLAYED with the boulders
already broken, row4**. Hammer-boulder identification is his **recollection plus
native data**, not a breaking action played in this row. The Fairy remark is not
a confirmed fresh-state no-Hammer cave-entry result.

### Claude's provisional ruling and exact player-facing sentences

Claude ruled on2026-12-02: retain Hover-only movement to Goron City; require Hover
plus the Megaton Hammer on the local summit branch. This is the stricter, safe
**private draft**, pending Kareem's yes to both sentences before any merge into
main. Claude will also ask whether Kareem knows bombs work there.

1. From an adult Bolero arrival, Hover Boots alone let you reach Goron City.
2. To reach the summit by the local crater route using Hover Boots, you also need the Megaton Hammer.

The native source qualification is **“authored damage table accepts Bomb at 100,
unplayed”**. It does not admit explosives under this ruling. Future approval can
change only the private summit `rule` line from`can_use(Megaton_Hammer)` to
`can_blast_or_smash`; no parallel rule, setting or fallback was added.

Main `800a4598989571b1f7610915e9f8c83b2358c983` was merged into
`r26/crater-exits` using **git merge**, never rebase; the merge completed without
conflicts. The private candidate was not installed into the active world. After that merge, the explicitly
authorized focused run passed **34 cases in9.85s**, `pytest -n 2`,
`CLAWSHOT_WORKERS=1`, BelowNormal and windowless, following a fresh successful
Win32_Process query returning zero Longshot/Hookshot processes. Four added
reachability cases reject Bomb Bag/Bombchus in place of Hammer on both the Hover
and Hookshot local summit routes while retaining their Goron City escape.
Bombchu drops are explicitly enabled in these checks, so their rejection is not
an explosives-disabled setting.

Private frozen artifacts under`work/r26-crater-exits/`:

| Artifact | SHA256 |
|---|---|
| `draft-hover-rules.toml` | `4d57574849ebe2c653e2e1f6d98a81da1307594764e810a1ad000942e343b478` |
| `test_draft_hover_rules.py` | `685d767f9355ee086131e93404cec0e94bfea1c596c22ed213a5efae737e3823` |
| `draft-rule-qa-hammer-20261202.log` | `725d61748bacf94ebae025c27e5d0766a6b51f8a5df640b91944d3e35259b42e` |

The run compiled only the candidate world through`prepare()`; no seed/output was
built. Its temporary pytest directory was deleted; the proof log is retained.
No seed build, sweep, gate, boot, push or merge into main was performed.

### Played log verification — supplied copies read, limits retained

The original access failure was real: tempfile's owner-only ACLs made the two
elevated played run folders inaccessible. Claude's form answer was a **deferral,
not a waiver**. Kareem subsequently ran Claude's elevated access command; Claude
supplied hash-matching copies in`work/r26-crater-exits/readable-logs/`. This track
read those copies, not the live run folders, and changed no played save or ACL.

Both logs report **Longshot v3.2.0, source1f0bf123** at line1; line12 reports
**mods:none** in the configured`empty-mods` folder. Options line6 and the mounted
save lines identify the intended distinct runs:

| Row / copied log | Played run / mounted-save line | Complete logged map chain (line numbers) |
|---|---|---|
| 3 / `CENTRE-longshot_log.txt` | `run-_25hq_iy`, line212 | `Market_Adult`1858 → `DeathMountainCrater_Adult`2618 → `GoronCity_Adult`4384 |
| 4 / `LADDER-longshot_log.txt` | `run-sg784xg6`, line210 | `Market_Adult`2018 → `DeathMountainCrater_Adult`2730 → `DeathMountainTrail_Adult`6799 |

Copy SHA256s: CENTRE
`4d141fc32e37e726211778a0698e563b7aea5b356d6e0cf97bec904f18c2b212`;
LADDER`640f9ec95c75ac8557105f5a86a40e1e4ca6f2056d6da50cabca5224580658a5`.
The logs corroborate those adult scene changes and the configured mod-loader
state, not the exact route or a ROMFS/exefs byte-level stock audit.

**Important limit:** both line120 entries record`HOS_OOT_CHEATS=1`; their
`cheats:` entries are inventory probes (CENTRE1859–1866, LADDER2019–2026).
This is **not evidence that Kareem used a cheat**, but it prevents a claim that
debug/cheat facilities were off or unused. No logged grant/teleport action was
found; absence is not proof of no use. Generic`[debug]` HID/Vulkan/NVN/codec
diagnostics are not gameplay cheat actions.

Neither log records the movement/item inputs, the precise local path, crossing
the GC statue/shutters, reaching a particular summit position, entering the
same-scene Fairy room, breaking fresh boulders, or independence from owned
Hookshot/Longshot/Hammer/Tunic/strength/story state. The inventory probes show the
late-game gear; they do not isolate its passive effects. Keep Kareem's reported
traversal, the pre-cleared baseline and Claude's provisional Hammer requirement
distinct from what the logs themselves prove.

### Future launcher ACL change — written only, verification held

At Claude's explicit request, private`start_row.py` now creates an exclusive
`run-<uuid>` /`check-<uuid>` directory with ordinary`Path.mkdir()` under the
existing parent, so it inherits that parent's permissions instead of requesting
tempfile's restrictive0o700 mode. Every existing .bat uses this shared script;
no staged save, old check or played run was rewritten.

Both future `--check` and live preparation additionally require a real
non-elevated child to list the new directory tree and read its copied files.
An ordinary launcher spawns an ordinary read-only child. An elevated UAC launcher
uses its linked non-elevated token with
[CreateProcessWithTokenW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createprocesswithtokenw);
the child checks its own TokenElevation before reading. No linked token, process
creation failure, read failure or timeout refuses preparation; there is **no
elevated fallback**. Only the newly created read-only probe can be terminated on
timeout. No game process starts in this check, and no ACL-edit command is used.

Successful preparation records `non_elevated_readable=true` and the check method
in its new copy receipt. **This launcher change is unverified.** At write-only
checkpoint`19bc6384e7`, no launcher import, syntax check, probe or actual`--check`
had run. The later authorized rule-only pytest does not exercise the launcher;
earlier copier/launcher passes do not cover its changed code.

After LOCK RELEASED, with Claude's authorization: check fresh preparations from
both ordinary and elevated terminals; confirm the elevated case uses the limited
child and the result is readable ordinarily. Exercise an owner-only **synthetic**
fixture refusal and two distinct fresh preparations. Never use the two played
folders as fixtures or alter their permissions. No live start is needed for QA.

### Private candidate and focused model proof

`work/r26-crater-exits/draft-hover-rules.toml` is a **private post-load test
overlay**, not registered in the product world. Proposed eventual changes:

1. Amend the existing Bolero→central block in
   `src/clawshot/data/world/remake/child_warp_returns.toml:6-9`: add
   `(is_adult and can_use(Hover_Boots))` alongside the existing usable Hookshot
   and four safe-song alternatives. Retain the production block's inherited
   `was="True"`; do not install this private overlay as a duplicate override.
   No bean, death, Requiem-only or destination-reward escape is admitted.
2. Provisionally override
   `DMC Lower Local→DMC Ladder Area Nearby` (`death_mountain_crater.toml:97`)
   from`True` to`can_use(Megaton_Hammer)`. Physical subleg attribution remains
   subject to the native barrier audit. The central Hover route then needs
   Hover+Hammer for this **local summit branch**, not for the Goron City exit.
   Another approach to lower may use Hookshot instead of Hover; the ordinary
   Goron City→DMT→summit overworld route is not globally Hammer-gated.

The inherited central→lower Hover arm already exists at line140; no change is
needed there. Reverse ladder descent(line67), direct bean→upper(line141), and
Great Fairy entry/reward are deliberately unchanged in this candidate.
The Bolero file belongs to the entrances track; this is a proposed edit for its
owner, not an unapproved cross-track mutation.

**Heat qualification remains separate.** The played checklist equips Goron Tunic
and the baseline has9/12 hearts. Native Player ConditionParam enables scorching,
with authored StartDelayFrame240 and DamageInterval60; native Goron armor has
its own ArmorEffect entries. A movement-tool-only success does not prove no-Tunic
survival. The candidate presently admits adult Hover without Tunic; its model
tests are not a played safety certificate for that broader inventory.
Native receipts: `native-heat-followup.json`, `native-route-followup-census.json`.

### Native dependency audit scope

Main read the native adult Static(**245 actors**) and Dynamic(**1310 actors**),
not just the Static landmarks. Every explicit actor Presence in those two files
is in these families: `GossipStoneDisappear.GOSSIP_DEATH_MOUNTAIN_CRATER_{01,02}`,
`Sequence_IsChildhood`, `Appear_SCARECROW_DEATH_MOUNTAIN_CRATER_{01,02}`, or
`FairyFountain_OcarinaEventOff`. No explicit actor Presence there names Hookshot
ownership or Fire-clear state. This **does not exclude AI-controlled bodies,
save-backed destruction or native player-code effects**.

The private native census additionally retains45 Static and418 Dynamic records
in the broad western corridor rectangle, plus all Static AI groups. A centre-point
rectangle is a candidate inventory, not a complete volume/path intersection:
large volumes and terrain origins outside it still require semantic inspection.
Nearby items/interactions to distinguish from route gates include two western
Hookshot targets, the bean plot/leaf, Sheik's song request, pots, lift rocks, and
the western grotto's rock/airwall. The no-enemy observation in that rectangle
does not certify a whole-scene enemy-free route.

Native GC request actor Hash13433325421747661191 has no Presence and names
`DeathMountainCrater_ToGoronCity`, destination`GoronCity_Adult` (child alternative
also authored), arrival`GoronCity_CraterSide`. Native placement/request data and
the read-only AI-cache audit are now recorded below. Actor Presence absence is
not an unrestricted safe-onward-exit certificate; the Goron City statue/shutter
and heat dependencies remain open.

### Island→Goron City: late-game/other-item candidate ledger

This is the authored dependency inventory, **not** proof that every candidate is
mandatory or that untraced native code cannot consult other ownership/state.
All native actor/parameter/flag reads were read-only; AI-cache node/string lists
do not expose complete Boolean wiring.

| Candidate | Evidence | Effect on the proposed escape certificate |
|---|---|---|
| Adult, instrument and Bolero | Adult banc; existing warp dispatch; Hover arm explicitly adult-only | Setup remains required; owning a song is not its native cutscene-history flag |
| Tunic, current/max life, damage mitigation | Native Player scorching parameters; played instructions equip Goron Tunic; baseline9/12 hearts | No-Tunic/low-life survival is unqualified; no claim bottles/Nayru/damage boosting are unnecessary |
| Passive Hookshot/Longshot | Western targets3979833549528558512/9018269636571544593 have no placement gate; native A_01 target ActorParam uses SimpleActor/ConstPassive, no AI members | No authored ownership gate found on those targets; this is narrower than proving every native player-code item dependency absent |
| Lesson/quest history on the island | Request13416397632384752550 + Area8547915031111282055; e63c contains `HavePlayedEvent.Dm_MelodyGet_Fire`/`EnterTemple`; a0e2 on Area17029609943278035348 contains `MeetSheik` | Baseline lesson flag is true. A shuffled/starting Bolero may lack it and activate story content; do not infer inertness merely from owning Bolero |
| Scene-change story branch | `DeathMountainCrater_ToGoronCity` dispatches into `Dm_SY_BancChangeGo`, whose completion query may subcall `SageOfFire_CityInFromCrater` | Entry is not just an empty trigger: completion/clear-talk and `SageOfFire_FromCrater` state must be distinguished from this late-game run |
| Statue between arrival and town | Native statue13522164356793321429 at`(-0.15,98.623,-44)`; arrival around`(-0.15,98.5,-47.35)`; answer anchor11222165340560426074 at Z−39.03 | Potential push/side-clearance confound. Native ActorLogicGoronStatue and numeric grab/movability types remain unqualified; no no-strength/no-reset claim |
| Darunia shutters | Native9505177316986819735 at Z−29.25 and3066135931501246204 at`(-9.75,97.8,-20)`; 118a contains OnOff state nodes, `SageOfFire_Step02_DoorOpen` and `SageOfFire_FromCrater` | Baseline DoorOpen is true. Neither “off-path” nor “closed gate is unavoidable” is proved; arrival-side/controller behavior may matter |
| Other city exit/bed history | Native DMT request7262138330538454915; Lost Woods requests12357059807983303051/6625613146128635810; bed16428737788097010501 | All lack placement Presence, but walking from the crater arrival to them is not certified. Lost Woods broken-wall and bed story/Prelude flags are true on the baseline, not guaranteed by new-seed item ownership |
| City NPC / quest stage | Cache118a/d9d1, adult NPC Presence `SageOfFire_IsCompleted_Exp`, DaruniaJr bomb-hit/arrival-direction fields | Changes actor/story state. Do not count an open late-game city as proof of an uncleared-city route |
| Breakables, lifting, grottos | Native barriers in the next table; lift rocks; grotto rock11477097298279134715, hole prefab, player airwalls/underground enemies | Prior destruction and possible strength/tool use must be separated from ordinary traversal. No mandatory rock-lifting/combat requirement is established; grotto content is not automatically a surface-route gate |
| Fixed terrain, room/ability volumes, lava/restart handling | Native terrain actors, SimpleActor lava; Common4204 room nodes; ability-change strip10847584763636196647; invalid-restart areas | No authored temporary bridge or Hookshot-ownership switch found in this audit. These still affect collision/abilities/hazards; death/reload is not a walking escape |
| Bean/scarecrow/gossip/Fairy state | Whole-file Presence families above and native bean flag trace | Keep separate alternate branches; none becomes a new Hover arrival certificate merely because it exists on the late-game map |

Pinned baseline Bool readback: **true** for
`HavePlayedEvent.Dm_MelodyGet_Fire`, `SageOfFire_Step02_DoorOpen`,
`HavePlayedEvent.Dm_Goron_0000`,
`HavePlayedEvent.HyruleCastle_Goto_HyruleCastle_MeetZelda`,
`Market_Adult_GetLightPrelude`, and`GoronCity_LostWood_WallCrack_Broke`;
`FairyFountain_OcarinaEventOff` is **false**. `SageOfFire_IsCompleted_Exp`
and`SageOfFire_Step01_DaruniaJr_BombHit` return **null** through the saved-Bool
reader: that is **not false**, and no completion state is inferred from it.
Receipt:`baseline-route-story.json`, using the existing pinned census copy, not
an inaccessible played save or a new copy from the player's game.

Primary/native receipts:`native-city-followup.json`, `native-passage-params.json`,
`native-logic-literals-followup.json`. City cache citations:
`Banc/GoronCity/GoronCity_Adult_Static.bcett.byml.yml:216-241,543-600,2602-2680,3239-3276`;
`Banc/BancBasedResource/StartPos.byml.yml:1303-1309`.
AI evidence:`Logic/DeathMountainCrater_Adult_Prefab_e63c.logic.module.ainb.yml:5-95`,
`…a0e2.logic.module.ainb.yml:5-68`,
`Logic/GoronCity_Adult_Prefab_118a.logic.module.ainb.yml:5-228`.
Departure registry/flow evidence:
`RSDB/EventSetting.Product.111.rstbl.byml.yml:3648-3662`;
`Event/EventFlow/Dm_SY_BancChangeGo.bfevfl.yml:285-290,551-569`;
`Event/EventFlow/SageOfFire.bfevfl.yml:510-511,1528-1553`.

**Do not activate the literal no-Hookshot Hover arrival draft yet.** Confirm that
Kareem reached the main city beyond the statue/chamber shutters, not only the
scene's crater-side arrival; distinguish closed/uncleared state from this open-door
baseline, and resolve the Tunic/low-life scope. No new DoorOpen/strength term is
invented from the audit: the native arrival branch could change those conditions.

The model currently exits `GC Darunias Chamber→Goron City` unconditionally
(`world/goron_city.toml:81`), while the forward city→chamber edge at line46
requires the adult Rolling Goron event. The native gift trace in
`remake/gifts.toml:15-18` separately records post-grant DoorOpen/MoveStatue calls.
Thus a graph PASS through that inherited reverse edge does not settle the
closed-door native case. Do not invent a requirement to stop DaruniaJr from
behind the shutters either: the arrival-direction branch may change the state.

### Fairy fork and summit blockers — pre-cleared play, fresh breakage unplayed

The Fairy room is part of the crater map, not a separate cave scene transition.
Native Dynamic hallway pieces `Land_GreatFairyFountain_Base_A_02/A_03` lead to
the north-west room; A_03 is placed around`(-37.243,121.112,25.950)`.
Matching floor-piece origins do **not** prove a gap-free approach or a no-Hover
route. Kareem's “without” is being treated as **without Hammer**, pending his
confirmation, not reinterpreted as proof of another equipment restriction.

Main read these actor records back from native adult Static/Dynamic:

| Candidate | Actor / stable Hash | XYZ, metres | Consequence |
|---|---|---|---|
| Fairy-mouth rock, Static | A_02 /12575210264974120106 | `(-35.914,121.112,25.536)` | At the hallway approach; whether walk-around clearance exists is unqualified |
| Fairy-mouth rock, Dynamic | A_02 /8679993994356197333 | `(-30.348,121.397,26.516)` | Second nearby blocker candidate, not a proven mandatory obstacle |
| Lower ascent rock, Dynamic | A_01 /10291266372915035962 | `(-13.500,122.358,26.950)` | Candidate lower→ladder gate after the Fairy turnoff |
| Higher ascent rock, Dynamic | A_01 /2109842002649137583 | `(8.500,128.279,38.510)` | Candidate ladder→upper gate; exact graph subleg still needs route confirmation |
| East-rim crack, Static | WallCrack /18030667990041421780 | `(42.909,131.693,37.024)` | Side-pocket/possible detour, not established as required on the summit route |
| Western grotto cover, Static | A_02 /11477097298279134715 | `(-50.705,117.230,-0.179)` | Bound to the hiding-hole prefab and shaft airwalls, not the GC doorway |

All six lack an explicit placement Presence. A_02 inherits A_01, which inherits
WallCrack; the native parent names`ActorGameDataSetting/NoRespawn` and
`CrackObjectCommon` death handling. The two ascent actor-Hash Bool64 keys
`10291266372915035962` and`2109842002649137583` are **set** in the actual pinned
ladder baseline`progress.sav`, SHA256
`395f635936f90c5e3f672d19389be74a0bef75831af28789f1cffd46cdf83a42`.
Native GameDataList marks both reset24/save-file0, permanent progress state.
Both Fairy-mouth rock keys are also set. This corroborates the pre-cleared
baseline confound; no played save was read or altered.

Their native`CrackStoneObject` damage table accepts Hammer85358548 at100 and
Bomb3237216321 at100. Native Player attack parameters bind HammerAttack819093340
to the former; carried Item_Bomb's ActorParam→GameParameterTable→BombFruit
AttackParam binds the latter (also used by Item_Bombchu). Thus **“authored damage
table accepts Bomb at 100, unplayed”**, not Hammer-exclusive authored damage.
Claude explicitly selected Hammer-only as the stricter provisional draft until
Kareem answers. A third nonzero damage type3429998625 at1 remains unqualified as
a traversal alternative; no thrown-rock route or hit count is certified.
A_02's native collider names`Wall_NoClamber`/`HitOnly_Player`; no climb/walk-around
bypass is certified from that label or a bounding-box gap.

Consequently the Fairy remark cannot yet remove the inherited Hammer gate
(`death_mountain_crater.toml:85`). The two mouth rocks must be distinguished from
the onward ascent pair. Cave access is also separate from its reward:
native `Obj_TriForcePoint_A_04`, Hash10790201113834074371, is present only while
`FairyFountain_OcarinaEventOff` is false. The existing remake reward additionally
requires Lullaby and Din's Fire, with the native200-rupee fee documented separately.

Evidence: `…Adult_Static.bcett.byml.yml:17-28,1415-1429,2432-2446`;
`…Adult_Dynamic.bcett.byml.yml:14-52,298-313,376-418,1684-1698`;
actor pack native parent/hammer/shape members pinned in
`work/r26-crater-exits/native-barrier-followup.json`. The draft's single line97
gate proves the requested **coarse local branch behavior in the model**, not that
every physical boulder is correctly assigned to that one edge. Physical subleg
attribution remains provisional in the frozen private candidate; row4 did not
demonstrate breaking any particular boulder.

**Historical proof before the clarification:**30 focused private pytest cases passed in7.66s with two xdist workers,
`CLAWSHOT_WORKERS=1`, BelowNormal/windowless, after a successful fresh
Win32_Process query returned zero player processes. Cases exercise native/paired
arrival, adult-only Hover, preserved Hookshot/four songs, rejected Hammer-only/
Requiem/Farore/bean/self-reward bootstraps, and the isolated local GC/summit
branch with and without Hammer. `prepare()` only compiles the candidate world;
no seed/output was built. Receipt `work/r26-crater-exits/draft-rule-qa.log`,
private test `test_draft_hover_rules.py`. No active logic, resource list, seed
build, sweep, boot or FROZEN handoff changed.

**Historical gate hold23:45:** Claude started the batch gate on`r26/batch-1 800a4598`;
the original30 private cases above finished before that hold. Claude later
explicitly authorized the narrow post-merge focused run recorded at the top,
which passed34 cases. That authorization did not request a gate, seed build,
compiled runtime build, sweep, timing run, boot, push or merge into main.

## Contract and status

- Branch `r26/crater-exits`, base `4c4d92dc931541dd3e87bb6f5dd0473cd5ec2bd7`
  (`r25/batch-3`, not yet main). Round25 branch is preserved separately.
- Read `_early.txt` and round25 shared rules. Claude holds the gate lock. Research and
  packet writing only; no logic edit, test suite, generation batch, timing run or boot.
- PLAN posted to `cs-r25`: independent read-only Hover geometry/played-comparator,
  bean soil/rail/landing, and natural-save qualification slices. Main integrates/stages.
- Before staging, budget **at most three CRATER-EXIT rows, five minutes each**
  (two Hover directions and bean). Use the unmodified game, not a new randomized seed.
  Final rows depend on actual route geometry and natural backup prerequisites.
- Save inputs only from `E:/OOTRemake/work/save-backups`; no save edits. Each live start
  must copy a hash-pinned baseline into a new writable run folder (Staging Rule2).
  No one-start lock on the baseline; never reset or reuse a played run.
- Scripts, receipts and decoded research: `E:/OOTRemake/work/r26-crater-exits/`.
  No game-derived files in this repository. Main owns this report and packet staging.

## Kareem's current play knowledge (verbatim)

> No you would be only able to access Fire and the center of the crater, needs Warp Song or Hookshot out. Dying in the remake takes you to the load save menu, so you'd just load an earlier save if you needed to. If the player made 6 manual saves in teh Crater, then it'd be a problem. I don't know if Bean or Hover Boots get you out in the remake.

The Hookshot/warp return is played knowledge; Hover/bean are unresolved. Death is
**not** a modeled escape: it opens the load-save menu, and recovery requires a prior
safe manual save. Never count the reward at the destination as its own escape.

## Existing arrival invariant — preserved

`src/clawshot/data/world/remake/child_warp_returns.toml:6-9` already requires
usable Hookshot or one of Minuet/Serenade/Nocturne/Prelude before Bolero arrival.
This base includes entrances `e2f49c02`. Neither Hover nor bean is an arrival
certificate. No change to that guard is proposed before played proof and maintainer approval.

## Evidence ledger

Read-only subagents: `MeasureHoverCrater` (geometry/comparator), `TraceCraterBean`
(soil/ride/connectivity), `QualifyCraterSaves` (natural provenance). Main executed
native decoding and read-copy save census because the scouts' kit had no Python runner.
Subagent conclusions are checked below; actor-centre distances are never called gaps.

## Fresh-run staging and checked packet

`work/r26-crater-exits/start_row.py` and `stage_packet.py` implement the stock-game
packet path, adapted from the current Longshot template. Each actual live start
validates the pinned baseline manifest and copies into a new `runs/run-*` folder;
it never reuses/reset a previous run. All copied files/directories are writable,
save hashes match, and each save passes an actual write-open without byte changes.
The explicit empty `HOS_MODS` directory isolates the unmodified game; overlay is unset.
Only an explicit `--live` may start Longshot3.2.0; default mode is dry and `--check`
does copying/preflight only. The final two stock rows and pinned baselines are staged below.

One isolated, synthetic-only copier smoke ran BelowNormal/windowless, one worker:
**six actual CLI invocations passed**, including two fresh `--check` copies with
identical pinned hashes, preservation/non-reuse of an earlier marked run, dry mode,
unknown-argument rejection, manifest-hash refusal and read-only-baseline refusal.
Zero game starts. Synthetic fixture folders were deleted after the proof;
receipt `work/r26-crater-exits/copy-qa.json`. No pytest, seed build or boot ran.

## Bean: primary native trace and unresolved exit geometry

Primary inputs read from the current dump:
`Banc/DeathMountainCrater/DeathMountainCrater_{Adult,Child}_Static.bcett.byml.zs`;
native resource hashes and selected records are pinned in
`work/r26-crater-exits/native-bean-verification.json`.

- Soil: `Obj_SmallFarm_A_01`, Hash12044463103654268862 at
  `(3.75,110.942108,-0.75)`, child-only Presence.
- Adult sprout: `Obj_SmallFarm_A_03`, Hash1344034613986367661, same placement,
  adult-only Presence. Native AI references `IsPlantedMagicBean_SmallFarm`,
  `QueryGetCurrentGameBancParam`, `QueryGetGameDataBool` and `LayerHitMask`.
  Its native AI18329-byte SHA256 is
  `0b609fbb89847514a228bfcb53391ac8d9d778ec0ec2a8b02209ac5fac25eda7`;
  the read-only decoded AI supplies the planted-state gate/physics interpretation.
- Native GameData Bool `Gimmick_MagicBeanSoil_DeathMountainCrater`, hash`0x8287759f`,
  defaultfalse, SaveFileIndex0, ResetType9. The save test uses this named Bool,
  **not** soil/skulltula collected-actor hashes or the unrelated grotto flowers.
- Adult rail5993111619076384194: **18 points**, closed. Board at
  `(3.75,110.885788,-0.75)`; long stops at `(-15.131845,127.388351,5.417070)`
  and `(1.330445,116.310631,26.516651)`, each WaitFrame180. These serve the volcano
  and wall Heart Piece anchors respectively. MoveSpeed is authored6.0; frame/time
  conversion is not treated as measured gameplay duration.
- Wall-stop-to-upper-arrival **anchor** height difference is about15.58m
  (`116.31` to `131.89`), not a measured climb wall or jump gap. A wall climb and
  mid-ride dismount onto another connected ledge remain unresolved.

The bean scout initially called lower escape refuted from distance to the lower
door/arrival; **that claim is rejected**. Native west terrain's model envelope
overlaps a westward part of the ride. No stop near the door does not rule out
dismount plus walking. Also keep separate a direct lower route and the composite
bean→upper→ladder→lower route (the last leg has its own rule/gate).
The scout corrected its19-point summary to18 and its “10-pack only source” claim:
native `Item_MagicBean` has capacity10/BundleActorNum1; planting consumes1.
The inherited logic's count10 is not proof that planting requires ten beans.

Decoded-cache citations (research outside repo):
`abyss-oot-dump/Banc/DeathMountainCrater/DeathMountainCrater_Adult_Static.bcett.byml.yml:1495-1665,5324-5610`;
`Banc/BancBasedResource/StartPos.byml.yml:288-333`;
`_summary/game_data_flags.yml:14977-14981`;
`Pack/Actor/Obj_SmallFarm_A_03.pack/AI/Obj_SmallFarm_A_03.root.ainb.yml:1-328`.
Use the primary native verification above for positions/counts/flag metadata;
cache actor agreement alone is not byte-level hash verification of an AI decode.

## Natural backup census

Main read-copied and parsed **2963** `progress.sav` files under the requested
`work/save-backups`, **777 unique hashes**, **zero parse errors**. Thirteen unique
adult states own Hover Boots. **No copied backup has the crater-planted Bool true;
no child backup currently holds a bean.** Thus no ready adult-planted bean row exists
in this source set; it cannot be manufactured by a save edit or substituted from a
different source library. Receipts: `save-census.json`, `census-copies/`.

Native readback distinguishes gear from grant proxies:
`Armor_Adult_HoverBoot` and `Armor_Adult_Goron` stocks are the equipped-family
ownership fields; song ownership is `IsGet.Item_Melody_*` Bool, not StockNum.
The safe Market adult candidate has Hover/tunic, Hookshot/Longshot, Time Ocarina,
all six warp flags,9/12 hearts, zero beans and unplanted crater soil. Source
provenance qualification remains separate from fitting the inventory.

## Described post-play patches — NO logic edits

Exact current inherited dependencies:
`src/clawshot/data/world/death_mountain_crater.toml:67` ladder→lower;
`:98` lower→central; `:99` lower→Fire; `:109` volcano heart;
`:140` central→lower; `:141` central→upper. `helpers.toml:55` defines
`can_plant_bean`; `helpers.toml:85` has a conditional Biggoron-trade escape shortcut.
`settings.toml:40` defaults `plant_beans=false`.
The remake's `adult_death_mountain_crater.toml:2-12` changes wall-heart/fairy rules,
not these walking edges; `child_warp_returns.toml:6-9` is the separate arrival guard.

If a particular escape is played FAIL, describe an override in the crater remake
file, preserving its exact inherited `was` rule and adding the played source:

- **Hover central→lower fails:** remove only `Hover_Boots` from line140's
  alternatives. Keep Hookshot and bean pending the bean outcome. A failed outward
  leg alone does **not** prove failure of reverse line98 or lower→Fire line99.
- **Bean central→lower fails:** remove both `here(can_plant_bean)` and `plant_beans`
  from line140. Keep Hover/Hookshot pending Hover's result. A settings assumption
  cannot bypass a physically failed path.
- **Both fail lower:** line140 becomes `is_adult and Hookshot`.
- **Bean central→upper fails:** line141 becomes `False`, since it contains only
  bean alternatives. Preserve any separately proved indirect route via lower/ladder.
- **Any route passes:** cite its actual direction, equipment and onward safe exit;
  do not extrapolate to the reverse or another ledge. A success reaching only the
  volcano heart does not prove either world exit, and a failed escape does not by
  itself remove the heart's served bean ride in line109.
- Audit `helpers.toml:85`'s crater-specific `at(...)` Hover/bean arms against the
  corresponding full safe route; do not delete unrelated trade-path alternatives.
  Likewise, independently test ladder→lower line67 before changing its Hover arm.
- **Upper composite fails after the central→lower Hover leg passed:** preserve that
  proved leg in line140. Identify the failed onward subleg: line97
  `DMC Lower Local→DMC Ladder Area Nearby` (`True`) or line66
  `DMC Ladder Area Nearby→DMC Upper Nearby` (`is_adult`). Describe tightening the
  actual failed edge to its observed gate, or conservatively `False` if no qualified
  route/gate exists; do not guess Hookshot/Hammer or erase a separately proved leg.

No automatic loosening of Bolero's arrival guard after a PASS: that remains the
maintainer-selected invariant. Any later default-seed change needs post-play approval
under `_early.txt` STOP rule8. There is no logic patch on this branch.

## Hover measurements, surfaces and explicit tooling limits

**The requested exact takeoff/landing collision gaps and calibrated remake Hover
range remain unqualified.** Actor/door spacing is not a gap; N64 timing is not
remake movement. This is a partial static measurement result, not completion of
those two proof requirements.

| Reference | World XYZ, metres (Y up) | Limit |
|---|---|---|
| Adult Bolero arrival | `(0.38,111.69,-8.68)` | Grounded start near pad, not cliff takeoff |
| Goron City-side return start | `(-55.52,120.44,-19.77)` | About8.75m higher; not nearest shelf lip |
| Summit-side return start | `(16.54,131.89,59.39)` | About20.20m higher; not direct-hover target |
| Lower pots | around `(-46,119.64,-18.88)` and `(-51.58,119.93,-8.64)` | Object origins, not measured floor faces |
| Ladder/scrub ledge reference | `(-23,119.14,33)` | Child Scrub origin; no adult Scrub required |

Sources: native adult Static and decoded
`abyss-oot-dump/Banc/BancBasedResource/StartPos.byml.yml:288-333`.
Entrance request actors float at y133/y145; those are not floor heights.
Native surfaces include `MinusObj_EldinHardLavaPlane_A_01`, cliff terrain, grotto
covers and player/hook air walls. Names alone do not prove damage or climbability.

Main decoded actual standalone
`Model/Land_DeathMtCrater_A.Land_DeathMtCrater_Cliff_A_02.bfres.zs`:
FVTX half-float positions and triangle indices read; aggregate vertex min/max
exactly match native ActorInfo AABB
`(-29.40625,0.798828125,-34.46875)`–`(23.28125,18.359375,13.515625)`.
The upper/rim `...Cliff_A_04.bfres.zs` likewise matches its AABB. These are
**render-model checks, not collision or climb-material decodes**.
Western `...Cliff_A_03.bfres.zs` is optimized: its FSHP vertex-buffer reference
points to zeroed standard FVTX metadata; the payload uses a quantized representation.
The bounded reader printed `min() iterable argument is empty`; inspecting its
header/pointers exposed that cause. No guessed layout/gap was substituted.
Overlapping model envelopes prove neither an open gap nor a walkable join.

Actual native collision inputs **exist**:
`Phive/Shape/Dcc/Land_DeathMtCrater_Cliff_A_03__Physical.Nin_Ounce_NVN2.bphsh.zs`
(19024 decompressed bytes), A_02 counterpart (148400 bytes), and
`Phive/StaticCompoundBody/DeathMountainCrater/DeathMountainCrater_Adult_X0_Z0.Nin_Ounce_NVN2.bphsc.zs`.
The scout's “zero Phive shape files / pack-contained BFRES” claim is rejected:
direct listings found Dcc shapes and standalone models.

### Post-freeze static supplement — no new runtime or logic change

Main's private bounded `collision_mesh.py` now decodes **seven** native
Havok20250200 `__Physical` shapes: **181 sections, 29211 triangles**. Every
section's decoded vertices fit its independently quantized native BVH envelope;
all seven aggregate bounds match their actor pack's native
`Phive/ShapeParam/<actor>__Physical.phive__ShapeParam.bgyml` AutoCalc bounds,
maximum coordinate error **4.77e-7m**. This is stronger than a render-model AABB
check, but is **not** a complete scene collision or player traversal oracle.
Only the seven named terrain actors and their Static translations were combined;
other shapes, baked-body composition, terrain holes and runtime enablement are not qualified.

Layout facts, not copied SDK/library code:
[Bphsh](https://epd.zeldamods.org/wiki/Bphsh). The 2023.2 root offsets in that
reference differ from this dump; the reader pins SDK20250200 and checks its
geometry array against the native ITEM table. One section stores290 vertex-buffer
bytes for48 referenced six-byte vertices: the two unreferenced bytes are not
interpreted as another vertex. Receipts: `work/r26-crater-exits/collision-receipt.json`,
`native-collision-binding.json`; decoded geometry stays outside the repository.

Native materials are also read against Bootup's `Phive/Config/PhiveConfig.byml`.
The western A_03 shape has Stone/Undefined and `NoStick`, **not** a Climb/Ladder
tag. This does not itself define every runtime material behavior. Upper A_04
has WireNet material variants and a separate `__AirwallForClimb` polytope whose
body uses `EnableSubLayerHitMask=AirWallForClimb`. Thus neither “ordinary wall
climb” nor “no ladder actor means no climb” is a qualified onward-route proof.

The Physical-only vertical-ray probe finds **no face under Bolero or the bean
boarding point**. This demonstrates incomplete surface coverage, not missing
ground in the game. `TerrainArc/DeathMountainCrater_01.tscb` describes85 tiles;
their `.hght` files wrap a zstd frame in a20-byte TARB header. A private
`terrain_height.py` additionally reads their R32F GPU surfaces. Nearest-sample
height checks use a0.1220703125m finest grid:

| Terrain sample near | Sample Y, metres |
|---|---:|
| Bolero arrival | 111.470 |
| Goron City-side arrival | 120.351 |
| Summit-side arrival | 131.872 |

These are **sampled terrain heights, not exact collision lips or a gap**. Shared
borders, the separate packed section/hole mask, safe materials and agreement with
the runtime collision remain unqualified; nonzero height does not prove solid
ground. The straight centre→door transect is not a walking route. TSCB/TARB
field reference: [TrackStudioWorld format notes](https://raw.githubusercontent.com/cube-one-ber/TrackStudioWorld/main/docs/format.md);
this dump differs from that game's R16 surface format. Receipt:
`sampled-terrain-probes.json`, TSCB SHA256
`621cba1067b0bae72541ba24a39443a3aa68a8e894eae3862317cc2847a43681`.

Native adult pack member
`Player/PlayerGameParam/Player.game__player__PlayerGameParam.bgyml`,
SHA256`24da0f9a042ebc51a5cf6c80545fb317ae0218d369a0969ac8c5887b0156dbc2`,
provides these actual tuning values:

| Field | Native value |
|---|---:|
| HoverBootsFloatingTime | 84 |
| HoverBootsFloatingTimeAfterJump | 42 |
| HoverBootsAccel | 0.10000000149 |
| JumpHeight | 0.6999999881 |

Receipt: `native-player-tuning.json`. Timer units, consumption/reset semantics,
ground/air speed and a played positive calibration are not established. No
seconds, maximum flight distance or automatic height gain is inferred from these
names/values. The prior “no decoded Hover parameter” limit is superseded; the
**requested exact usable gaps and calibrated range remain unresolved**.

### Played comparison: positive Hover calibration missing

No qualified positive Hover crossing was located in the inspected play records.
`plans/playtest/answers.md:74,107,111,126,149` marks the relevant Hover routes
unplayed. `plans/rounds/r22-merchants.md:479-481` says the wasteland approach used
approved noclip and is **not** access proof.
The played negative comparison is
`src/clawshot/data/world/remake/adult_death_mountain_trail.toml:1-5`:
Kareem's DMT-roof check rejected Hover and required the bean. This cautions against
N64 upward-reach assumptions but does not calibrate a flight length.
`plans/rounds/r24-rupees.md:1096` supplies a played crater Longshot return, not Hover.
The requested positive comparator remains an explicit unresolved input, never
replaced with a guide, possession of the boots or an N64 range.

## Predictions (not played facts)

| Mechanism / exit | Prediction | Confidence / deciding unknown |
|---|---|---|
| Hover, centre→lower→Goron City | Unresolved, leaning fail unless west terrain has a reachable low bench | **Low**; lip/bench collision and Hover reach missing; higher landmarks do not refute it |
| Hover, centre→upper/summit | No qualified direct ascent; centre→lower→ladder→upper may work | **Low**; shared Hover leg and onward climb/barriers unproved |
| Bean, centre→lower | Possible mid-ride western dismount plus walking, not demonstrated | **Low**; rail/west terrain envelopes overlap but no qualified landing/path |
| Bean, centre→upper | Plausible ride-assisted dismount/climb, not demonstrated | **Low** for escape; **high** for authored adult plant/ride/heart stops |

Upper has no direct Hover term in line141. The existing indirect route is line140
to lower, line97 lower→ladder, then line66 ladder→upper. Row2 therefore starts
**centre**, not at an upper-side descent; reverse line67 stays separately unplayed.
No inference that “no Ladder actor” means “no climbable wall” is made.

## Qualified baseline, missing bean prep and staged rows

Selected source:
`work/save-backups/2026-11-17_220841-r17-chest-hunt-main-save-3/5a3c9e1f0b7d24680000000000000001/slot_05`.
Progress SHA256 `395f635936f90c5e3f672d19389be74a0bef75831af28789f1cffd46cdf83a42`.
Natural finished-save provenance: `plans/rounds/r18-chests.md:18-19`,
`r17-chests-tokens.md:102`; identical manual-save hashes recur across chest-hunt
snapshots. Qualifier excluded foreign-account, edited-water, staged-sword and
generated-seed run families. No outside-root Bender save was substituted.
Account/options/caption came from the same snapshot, never a mixed account.
Caption thumbnail is unviewed; Claude must confirm the loaded map.

Primary copied-byte readback: adult `Market_Adult`, life36/max48 (9/12 hearts),
213 rupees; Hover/Goron Tunic/Master Sword each1, Hookshot/Longshot/Hammer,
Time Ocarina and six warp IsGet flags; Forest awakening/Time Temple0130 true;
beans0, beans-ever false, crater-planted false. Null song StockNum was corrected
to the native IsGet Bool read, not mistaken for missing songs.

**Bean prerequisite missing:** adult save after child planting at this plot.
No captured backup fits. Ordinary prep from that same Market backup is estimated
**10–15 minutes**, not measured: Prelude→pedestal child-return→walk to Zora River
seller/buy ≥1 bean→child Bolero→plant by pad→Prelude out→adult pedestal return→
save safely at Temple of Time. Adult Bolero then reaches the plot.
The native child warp avoids inventing a child walking crossing; adult planting
does not replace the soil's child-only Presence. Sale quantity/price is unverified;
if213 rupees are insufficient, ordinary collection adds time. No edits or fake bean
row. A new natural prep backup allows one future ≤5min bean escape row, not merely
a ride to a heart ledge.

Stock packet: `E:/OOTRemake/work/r26-crater-exits/{PLAY,BOOT}.md`.
**Two rows, ≤5 minutes each**. No generated seed/mod (stock game explicitly
authorized by the job); empty private HOS_MODS, overlay unset.

1. `CRATER-EXIT-HOVER-CENTRE.bat --live`: central Bolero→Hover→lower path→
   **Goron City scene transition**.
2. `CRATER-EXIT-HOVER-LADDER.bat --live`: same central/shared Hover leg→ordinary
   lower→ladder→upper→**Death Mountain Trail scene transition**. Skip if row1's
   common leg is unproved. Already-cleared story barriers limit generalization.

Baselines: `rows/<ROW>/baseline/`; matrix: `bootcheck/matrix.json`.
Each start gets a new writable run; no one-start lock/reset/reused played profile.
The upper-start-descent draft was corrected **before boot/publication** to the
requested centre-exit contract: only expected-goal metadata/checklist changed,
not stock bytes or executable launcher behavior.

Proof: stage copy/hash/attribute checks passed; **12 real-launcher cmd cases passed**,
six distinct native-save check copies, unchanged baselines, plus six synthetic
copier cases. Initial real-QA harness missed `import os` before any launcher call;
one cause-directed fix/retry passed. No pytest/gates/sweeps, seed builds, boots,
save edits, product or resource-list changes.
Receipts: `staged.json`, `selected-baselines.json`, `launcher-qa.json`, `copy-qa.json`,
per-row `arm.json`/`baseline-manifest.json`, `fitted-save-facts.json`, `save-census.json`.

**BOOT REQUEST for Claude:** Longshot3.2.0 loads adult Market,9/12 hearts,213 rupees,
owned Hover/tunic/Time Ocarina, zero custom mods, no crash. Loading is not an exit
PASS. Exact collision gaps, movement calibration, positive played Hover comparison
and escape outcomes remain unproven. Logic stays untouched until play and approval.

Baseline isolation limit: it already owns Hookshot/Longshot and has late-game story
history. Prohibiting their use isolates visible movement, **not** an untested passive
ownership or cleared-barrier dependency. A PASS is scoped to that inventory/story
state until native dependencies are excluded, not automatically a no-Hookshot arrival
certificate. The source set has no planted-bean baseline to supply a stronger bean test.
