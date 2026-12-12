# Round 30 small fixes: digging, merchant stock, names and observed logic

## Scope

Fix based on `e37819352690a408e1abd4d398669c15c232df90` (0.3.11).
A shuffled non-heart reward can rise with the original Heart Piece effects.
The maintainer approved neutralizing those effects on the dedicated digging
carrier for non-Heart-Piece, non-song rewards, without a new option. This branch
also includes the approved merchant stock-capacity, Lake shoreline wording,
observed Dodongo Hammer routes, Goron City maze and Trail bean endpoint corrections below.
No version change is included.

## Cause and change

`Obj_Heart_Piece_Digging_Hole` inherits the ordinary Heart Piece's ELink user.
Its native autoplay `Act_Dig` triggers two calls:

- `AS[Lower]/Act_Dig` → `Wait` → `Obj_HeartPiece_Wait_01`.
- `Skl[Lower]/Act_Dig` → `Digging_Hit` → `Obj_HeartPiece_DiggingHit_00`.

The appearance pass changed the carrier's model and animation libraries but
retained that user for non-song rewards. The grant is independent: the digging
NPC's `Event628` calls the normal Dampe handover with the placed item; `Event82`
stages the presentation and `Event301` removes it. This is not a generated world
pickup whose own-add or reward actor should be changed.

[digging.py](../../src/clawshot/patch/digging.py) now clones the native ELink user
into `Clawshot_Dampe_NoHeart` and changes only `RuntimeAssetName` on its `Wait`
and `Digging_Hit` calls to native `@Blank`. The carrier's private ELink member
and its `ActorInfo.ELinkUserName` both name that private user. Existing users,
including ordinary Heart Pieces, remain unchanged. The carrier's AI, native
rise animation, sound, soil smoke/trail, grant, fees, once flag and cleanup stay
on their existing paths. Song rewards retain their existing dedicated song user.
A literal Piece of Heart retains the previous transform set and bytes.

No new game input or `pack/resources.toml` entry is required. The existing ELink,
carrier pack and actor-table inputs and common resource-size writer cover this
change. No runtime-side code is needed.

## Verification

Before the maze follow-up below, scoped Ruff formatting, lint and explicit
F821 checks passed for all thirteen changed Python files. That authorized focused
synthetic selection passed **270 tests in 18.18 seconds**, two pytest workers,
`CLAWSHOT_WORKERS=1`, BelowNormal/windowless, with native-input variables unset:

```sh
uv run --with pytest-xdist pytest -n 2 tests/test_digging.py tests/test_digging_composition.py tests/test_elink.py tests/test_gifts_merchants.py tests/test_gifts.py tests/test_names.py tests/test_tracker_name_wording.py tests/test_dodongo_hammer_eyes.py tests/test_dodongo_hammer_floor.py tests/test_world_remake_hammer.py tests/test_r22_dodongo_flowers.py tests/test_r22_tracker_reports.py tests/test_starting_inventory.py::test_starting_spell_has_native_magic_floor_without_completing_its_source -m "not dump" -q --tb=short
```

The player-game hold still applies to native/dump tests and byte comparisons.
No seed/packet build, staging or game run has occurred. Native read-back is not
a rendered VFX or merchant acceptance result.

## Hand acceptance: two minutes

Maintainer supplies a new private test seed with a non-heart digging reward
(for example an arrow bundle), a private unclaimed child baseline at Dampé's
normal night schedule, and slot 3. Use normal native presentation, with runtime
cinematic skipping disabled. No player seed or save is an input to this task.

1. Pay for the first completed dig at the instructed soil. During the rise,
   require the assigned item, no Heart Piece sparkle/glow or heart-hit burst,
   retained dirt/rise/sound, and the correct receipt and actual grant.
2. Close the receipt: the prop/effect disappears and control returns. Save and
   Continue; the prize must not repeat. Retain the runtime's loaded-resource
   evidence for the carrier pack, actor table and ELink table.

A missing/wrong item, residual Heart Piece effect, missing cleanup, repeated
reward or changed grant fails the row. This row takes **2 minutes** and remains
unplayed; the separate merchant row below brings the total to **4 minutes**.

## Other retained-effect sites: record only

No changes are made to these independently researched sites:

- The moat's `Obj_Ocarina_Time_A_01` retains its native bubble/ray ELink user
  under [placed-model substitution](../../src/clawshot/patch/placed_models.py).
- Ruto's `Obj_InsideJabu_Jabu_Stone_Water_A_01` retains its stone `Wait` user;
  `Dm_InsideJabu_Jabu_0030.110/Event99` also emits its named stone effect.
- `Dm_TimeTemple_0130/Event17` explicitly starts the original Light Arrows get
  effect, independently of the moved grant/prop.
- Great Fairy and song-lesson flows retain separate source/scene effects,
  including Din's `Event282` and the lesson's played-instrument shine. These
  are candidates for source-specific review, not proof that every retained
  scene effect is a bug. Do not remove environmental or instrument effects
  globally.

## Merchant stock rewards: pre-payment capacity

The native `SimpleShopRoot_Npc_Goron_Medigoron_Adult` entry checks funds at
`Event113`, then capacity at `Event120`, before `Event157` charges the price.
The generic `SimpleShopRoot` used by the carpet seller similarly checks
`Event17` before payment. Both queries use the forwarded shuffled `ActorName`,
not a hard-coded Knife. Medigoron's outer `Event6`/`Event19` sword-ownership
queries already use the check's independent completion Bool in shuffled seeds.

Native pouch data makes rupees bounded stock: `Obj_Rupee_Green` is stockable
with `MaxNumGameData = Rupee`; blue rupees bundle that stock. On 0.3.11, a
rupee reward at a price equal to the effective wallet cap is unbuyable until a
wallet upgrade: a lower balance fails funds, a full balance fails the capacity
query before payment can create headroom. Current balance/headroom is not part
of the solver's access rule. A blocked junk-rupee check is not, by itself,
evidence of a missing unique progression item or a particular unbeatable seed.

The approved fix classifies native rupee/refill grant shapes from
`PouchActorInfo`, independently of Token destination admission. Only the private
Medigoron/carpet sale clones replace the pre-payment capacity query with its
success node. Carpet keeps its specialized buyer and success-only source flag.
Choice, funds, price, actual payment, native truncation and once-only completion
remain. Bottle and equipment capacity queries, pristine repeat transactions and
all other callers retain their original behavior. With merchant shuffle off,
this change adds no merchant transform.

### Other sale paths examined

| Source | Existing contract / affectedness |
| --- | --- |
| Medigoron | Private clone of `SimpleShop/Event120`: affected by full rupee stock before payment. |
| Carpet seller | Private clone of `SimpleShop/Event17`: same pre-payment stock test; normal price 90 is below the starting wallet cap. |
| Ordinary shops / Bazaar | Native shop palette does not admit rupee rewards; do not widen it as part of this fix. Native stock-capacity behavior stays unchanged. |
| Four shuffled one-time Scrubs | `SimpleShopSub_Scrub_Business_OneTime` has no capacity query. `Event55` is the separate repeat consume-vendor path, not an admitted shuffled once-sale. |
| Bombchu Bowling | Admission charges the minigame fee; the inspected flow has no `EventQueryCanAddToPorch`. Not this pre-payment reward gate. |
| Bean salesman | `SimpleShopRoot_3Choices/Event126` has the analogous gate, but the repeatable Bean sale remains unshuffled (`class = more`). |
| Granny | Native funds and empty-bottle gates, no pre-payment `CanAddToPorch`. Non-refill replacements already charge after granting. |

Other original-item completion guards already handled include the six Great
Fairies, Windmill's Storm lesson and the Kokiri shopkeeper's gift. Native
Goron/Zora tunic ownership queries inspected in the Sage flows control
Navi/Serenade branches, not the tunic grant nodes. No additional uncorrected
original-item completion gate is established by this research.

### Merchant hand row: two minutes

Use a new private seed with Medigoron giving a small rupee reward and a private
adult slot-3 baseline with exactly 200 rupees, effective wallet capacity 200,
and the Knife already owned. Accept the 200-rupee offer: payment must occur,
the placed rupees must then be granted, the check must complete once and control
must return. After Save/Continue, verify the randomized reward does not repeat
and Medigoron resumes the native intact-Knife response. Capture the loaded NPC
and `SimpleShop` resources. This row is unplayed; no player seed/save was read.

## Lake shoreline wording

The catalog previously had no row for `LH GS Small Island`, so player output
fell back to that legacy key. The approved display name is **Lake Hylia
Southwest Shore Tunnel Skulltula**. Directions identify the southwest shoreline
landing and crawl tunnel, not an island. Canonical key, actor Hash
`8655370827943125875`, and child/night logic remain unchanged.

Sources: Kareem's shoreline observation (2026-12-12),
[Eurogamer's remake Lake Hylia guide](https://www.eurogamer.net/zelda-ocarina-of-time-lake-hylia)
and [VGC's remake Lake Skulltula guide](https://www.videogameschronicle.com/guide/all-lake-hylia-gold-skulltula-locations-in-zelda-ocarina-of-time-switch-2/).
Naming regressions cover generated spoilers, play notes, hints and saved tracker
identity without modifying older seed files.

## Dodongo Hammer eyes and boss floor

**OBSERVED — Kareem, 2026-12-12, Longshot 4.x, 0.3.11:** adult Link opened
both eye sockets with the Hammer, without inventory bombs or Bombchus, and
entered the mouth/back side of the cavern. This supersedes the reach-evidence
hold in [the round-22 audit](r22-logic.md).
The sockets are `Obj_DodongoCave_CrackWall_A_02`, Hashes
`2004617935862037354` and `13465518230305690104`.

The [remake override](../../src/clawshot/data/world/remake/adult_dodongos_cavern.toml)
now allows `has_explosives or can_use(Megaton_Hammer)` on Far Bridge → Mouth.
The translated rules remain unchanged, explosives still work, and child
ownership of the adult Hammer is not usable access.

**OBSERVED, separately confirmed by Kareem:** he broke the boss floor with the
Hammer. The floor-only promotion removes `and logic_dc_hammer_floor` from
the first half of the remake King Dodongo event. The translated trick remains
false in defaults, and no shipped preset enables it. No player seed settings
were read. The floor change is kept in a separate commit as requested.

His clarified fight used carried arena Bomb Flowers with Silver Gauntlets,
then Hammer hits on the tongue, without a sword. The combat half stays
`((Bombs or dc_bomb_flower) and can_jumpslash)`, retaining the existing remake
local-flower capability. `can_jumpslash` already accepts a usable Hammer.
Hammer alone is not an explosive substitute in the fight. The existing OHKO
and shortcut policies are not changed.

Logic regressions cover adult/child, preserved explosives, Hammer without a
flower-lift capability, flower lift without a floor opener, and the reported
swordless Hammer/strength combination with the trick off. A source-only
two-check replay tests the spoiler/sphere consequence of opening the eyes:
the Bomb Bag Ledge Hammer chest can expose a behind-mouth chest in the
following sphere without a Bomb Bag. This is a small logical witness, not a generated
native seed or another played route.

The expanded access rules can change future fill placements, required-item
analysis and spoilers/spheres. Existing output folders are not rewritten.
The observed eyes/floor/fight evidence does not qualify unplayed staircase
Hammer ignition or any other crack-wall reach; their holds remain.

## Goron City: common brown-rock maze entrance

**OBSERVED — Kareem, 2026-12-12:** adult Silver Gauntlets without Bombs or
Hammer did not open the boulder maze. The public tester report in
[ootrr issue 85](https://github.com/ootrando/ootrr/issues/85) corroborates that
the remake has brown entrance rocks rather than a Silver-only entrance.
Its Center/Right premise differs from this repository: all three inherited
chest rules here still credited Silver alone, as did the extra fourth chest.

Native `Banc/GoronCity/GoronCity_Adult_Dynamic.bcett.byml.zs` and its
`Child_Dynamic` counterpart place the common entrance's `Obj_BrokenRock_A_01`
group at Hashes `3009822989781876601`, `3721220525082878677`,
`1144847674319821543`, `16561044195918001352`. Their pack inherits
`Actor/WallCrack`: life6; `CrackStoneObject` Bomb3237216321 and Hammer85358548
damage rates100; no inherited `LiftableRef`. Silver lifting is not a
replacement for brown-rock destruction.

| Maze branch | Stable chest Hash | Interior barrier; additional common entrance gate |
|---|---|---|
| Left, dark-rock corner | `4402942101476009858` | A02 dark rocks, including `3559172832032073716`; alternative silver row including `7587980043199731531`. Preserve Hammer/Silver inner alternatives, require blast/smash to enter. |
| Center, Gossip Stone pocket | `1176975953041865014` | Brown A01 pocket barrier `13404489088146365032`; blast/smash, not Silver alone. |
| Right, same pocket | `14647422914070455120` | Same brown pocket access as Center. |
| Fourth, silver-ringed chest | `3870071239709713434` | B01 silver rocks; require **both** blast/smash entrance and usable Silver. Native `LiftableParam/Obj_LiftRock_B_01` requests Middle `3064057055`. |

Rock-to-branch associations use placement geometry and the earlier
[maze identity audit](r4-logic-child.md).
They are not a fresh played inventory matrix. The dark A02 pack shares the
generic damage table: that alone does not qualify a new Bombs-only Left
route, so its existing inner alternatives are retained, not widened.

The approved fixes live only in
[adult Goron City overrides](../../src/clawshot/data/world/remake/adult_goron_city.toml)
and the [extra-chest override](../../src/clawshot/data/world/remake/extra_goron_city.toml).
The shared entrance gate also replaces the Silver shortcut on the maze
crate, Gossip Stone and bottled Bugs source. Bottle and crate-breaking
requirements remain; this does not establish that the old standalone rupee
crate exists, nor enable an off-by-default trick. Translated rules, location
identities and item admission are unchanged.

Focused logic/spoiler verification passed **15 tests in 1.92 seconds**:
`uv run --with pytest-xdist pytest -n 2 tests/test_goron_city_maze.py -m "not dump" -q --tb=short`,
BelowNormal/windowless, `CLAWSHOT_WORKERS=1`, native-input variables unset.
Scoped format, Ruff and explicit F821 checks pass for all fourteen changed
Python files. Cases cover no tool, Silver alone, adult Hammer, Silver plus
usable Bombs/Hammer, child Bombs, child Hammer, and bottle retention.

The spoiler regression uses a fully prepared copies-only world with a
synthetic incoming-tool chest and two owned strength copies. All four maze
chests wait until the sphere after a Bomb Bag copy, instead of receiving
false Silver-only opening credit. No native seed is built. The tightening
can change future fills, progression dependencies, hints and sphere logs;
existing output is not rewritten or certified beatable. A released seed
that relied on reaching a needed blasting tool inside this maze with only
Silver could therefore be blocked.

No native seed build, dump test or new game run accompanies this correction.

## Death Mountain Trail bean: observed endpoints, not summit access

**OBSERVED — Kareem, 2026-12-12, verbatim:** “The Bean Sprout outside
Dodongo's Cavern takes me to the Cavern Roof check, then by the entrance of
Goron City. It does not go to the summit.”

The maintainer approved removing the summit bean branch and bare
`plant_beans` trade credit after this played confirmation. Changes are in
[the adult Trail remake override](../../src/clawshot/data/world/remake/adult_death_mountain_trail.toml),
not the translated rules. Public corroboration:
[ootrr issue 284](https://github.com/ootrando/ootrr/issues/284).
No linked spoiler attachment or player seed/save was read.

Read-only native trace:

- `Banc/DeathMountainTrail/DeathMountainTrail_Adult_Static.bcett.byml.zs`:
  adult `Obj_SmallFarm_A_03` Hash `14786437737796557996` links the child soil
  `18350441421271687772` and directly references Guide rail
  `10949434005966762707`; adult-only Presence.
- The rail is closed, **10 points**. WaitFrame180 stop:
  `(-41.879,126.350,-25.461)`; WaitFrame30 stop:
  `(-27.000,125.887,-11.500)`. DestinationAnchors
  `12712417337813587535` and `17172508224328295614` align with those stops.
- Point/control envelope tops at y127.067. The first uphill brown A01 rock
  `14984065111564053892` is at y135.150; summit Gossip Stone
  `7368081947113185901` is at y198.464. These are authored positions, not
  measured jump/climb limits.
- `Pack/Actor/Obj_SmallFarm_A_03.pack.zs` identifies
  `ActorLogicBeansHoleAdultActor`. Its native AI uses the `Plant` link to
  read the soil's `IsPlantedMagicBean_SmallFarm` state and creates the held
  `leaf` actor; the unrelated underground `Obj_Plant_MagicBeanLeaf_A_02`
  exit flowers are not this ride.

The native roof reward is `Obj_Heart_Piece` Hash `715147239509454487` at
`(-39.661,122.212,-26.001)`, below the first stop. This aligns with the
played roof dismount. The city-side stop is an approach landing within
the existing `Death Mountain` region, not a new direct warp into the
`Goron City` scene. The native entrance request still names
`DeathMountainTrail_ToGoronCity` and `GoronCity_MountainTrailSide`.

The existing adult roof bean rule is retained, including child-plant and
plot-access requirements; damage/backflip and Hover alternatives remain
excluded. The ordinary Trail → Goron City exit stays `True`, so reaching
the reported city side is not lost or newly gated on beans.

Trail → Summit now needs the retained blast/smash route or existing off
Hover trick, not beans. No new mid-ride dismount/climb trick is qualified.
`guarantee_trade_path` has one direct world consumer, `DMT Trade Eyedrops`.
Its bare `plant_beans` shortcut had no independent route certificate.
Timer-disabled trade, blasting, stopped Goron, and separately guarded
Hover/Bolero/Crater alternatives remain, including the latter's local
bean clause. Other areas' bean rules are unchanged.

Focused verification passed **33 Trail logic/spoiler tests in 12.29 seconds**:
`uv run --with pytest-xdist pytest -n 2 tests/test_world_remake_adult_trail.py -m "not dump" -q --tb=short`,
BelowNormal/windowless, `CLAWSHOT_WORKERS=1`, native-input variables unset.
Format, Ruff and explicit F821 checks pass for all fifteen changed Python
files. The related Crater control file also passed all **55 cases** in the
preceding combined selection; its bean/Hammer/heat rules were not changed.

Existing roof regressions are retained; new cases cover planted/child-planted
summit refusal, real rock-breaking access, city connectivity, and trade routes.
A synthetic incoming-tool/summit pair keeps the real roof pickup in the
opening sphere while summit progression waits for the rock breaker. This is
a logical witness, not a generated native seed or a played patched output.

Native provenance is field/link readout; no dump test, native build, game,
player seed or save was used. External AINB decoding used the existing
unmodified GPL decoder outside the repository; no decoder code or decoded
native records are added here.
