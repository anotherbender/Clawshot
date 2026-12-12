# Dampé's digging reward: source-private effects

## Scope

Fix based on `e37819352690a408e1abd4d398669c15c232df90` (0.3.11).
A shuffled non-heart reward can rise with the original Heart Piece effects.
The maintainer approved neutralizing those effects on the dedicated digging
carrier for non-Heart-Piece, non-song rewards, without a new option. This branch
also includes the approved merchant stock-capacity, Lake shoreline wording and
observed Dodongo Hammer-route fixes below. No version change is included.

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

After the last product/test edits, scoped Ruff formatting, lint and explicit
F821 checks passed for all thirteen changed Python files. The authorized focused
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
