# Round 26 — adult Death Mountain Crater exits (cs25b)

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
