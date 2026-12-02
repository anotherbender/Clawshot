# Round 25 — world pickups (cs25a): private fixed-major slices

Branch `r25/world-pickups-hammer`, separate worktree `E:/OOTRemake/clawshot-r25/world-pickups`,
starts from merged main `6d19b058c4fd8952d9c2b97f2344b52ce6047e8c`; targets **0.3.2**.
The original Boomerang branch started from `89490a72`; its staged artifacts and historical
receipts below retain their original heads. Hammer authorization and scope are in section17.
Model: `openai-codex/gpt-6.1-sol`. Requested by Claude,2026-11-30, relaying BBender.
This new instruction supersedes the generic-pickup deferral in `r25-overview.md:31-33`;
it does not authorize pot shuffle, runtime changes, a gate, or contacting BBender.

**First slice approved by Claude,2026-11-30:** Boomerang only, saved Freestanding heart-piece
sources, private seeds, WP-L5min + WP-K10min, optional native-PoH main controls. Build/test/stage,
then post READY with mod roots for Claude's boot-check. **No public admission and no gate until
Claude assigns a line.** Other families/kinds remain proposals. Private read-only findings:
`E:/OOTRemake/work/r25-world-pickups/native-family-facts.json`.

**Played update:** Kareem reported WP-L and WP-K PASS on2026-11-30, about19:00,
Longshot3.2.0, original candidate build `a16763a176`; exact quotes and unreported checks
are in section15. This is not public admission or a Fairy exclusion lift.
OC1–OC3 remain a separate, already boot-checked delivery batch; do not add these rows to it.

## 1. Goal and safety boundary

Give the existing logical item catalogue consistent world representations, based on the
sanitized `Obj_Arrow_Fire` pickup recipe used by songs/ocarinas. The complete goal includes
fixed equipment, Hookshot/Bow and other progressive families, bottles and contents, and
consumables; the first slice below is deliberately not a claim to have finished that goal.
Source kinds retain their own persistence, spawn and collection mechanisms.

Three identities must stay distinct:

- **Source**: existing file/actor Hash, or the existing source-specific completion contract.
- **World representation**: a generated actor, proposed `Obj_Clawshot_Item_Boomerang` first.
- **Grant**: the canonical native inventory actor, or a correctly resolved progressive tier.

A model that looks right does not prove a usable grant, a tier resolver, or source retirement.
Never place inventory-only `Item_*` actors or the bare `Obj_Arrow_Fire` as floor pickups.
The latter's historical crash and its sanitized descendants' successes are separate facts
(`drops.py:3-8`; `ocarina-song-drops-everywhere.md:43-61,314-325`).

Proposed compatibility default: add representations/admissions for missing rewards, **not**
mass-replace existing vanilla rupee/heart/token actors. Whether BBender wants those bodies
replaced too is an explicit product question in section8, not silently decided here.

## 2. Checked donor recipe and resource contracts

Evidence: `patch/ocarina_pickup.py:85-182,185-208`, `patch/songs.py:493-542`,
`patch/actor_packs.py:81-145`, `patch/getitem.py:108-146`.

1. Retain the arrow's item-base/AI/physics pickup mechanism; remove arrow-specific
   GameParameterTable/SLink/Capture references as the existing builders do. Do not import
   a weapon's, equipped boots', or native moat ocarina's physics just to get its model.
2. Use the item's actual ModelInfo and its dependency closure. Copy its native animation
   resources, not `f"{actor}_Animation"`: Bow names `Weapon_Range_Bow_Animation`, boots
   name `Armor_Adult_*_Animation`, and Longshot shares Hookshot animation and has a
   different native AS graph. `getitem.animation_param` is ocarina-specific, not a generic API.
   The world body needs a checked spin-compatible AS/ASInfo; the get-model actor remains
   canonical. Native tunic names beginning `Obj_` are not by themselves proof of floor safety.
3. Give the generated actor its own pouch child, using the item's inherited pouch contract,
   canonical grant identity and the arrow's get offset. Preserve bundle semantics: the
   existing `tokens.pouch_grant` deliberately returns no forced PouchActor for unnamed
   bundles (`tokens.py:497-510`). Blindly assigning every bundle its own PouchActor is wrong.
4. For **new generic wrappers**, propose explicit typed **Large GetType** in the generated
   pouch component and **Large PouchGetType** in its generated registry row, read back after
   inheritance. This is a presentation/dispatch contract, not a quantity or category change.
   Keep canonical native rows and parents unchanged; preserve SpecialDeal, equipment targets,
   bottle contents, BundleActor/BundleActorNum and capacity behavior. Existing native small
   pickups and the native token are not globally reclassified by this proposal.
5. Register ActorInfo with canonical ActorName/model/animation/ELink, GameActorInfo with the
   item-body behavior, and PouchActorInfo with the checked grant semantics under the new row ID.
   **Do not blindly retain arrow heap budgets**: the read-only probe found Boomerang's native
   render-info budget greater than the arrow's. Establish/check model and body allocation
   budgets per representation; a donor maximum is a conservative floor, not a sufficiency proof.
   NewFile/RSTB member sizing and actor heap budgets are different contracts.
6. Copy member provenance through `NewFile.copied`, resolve inherited/external dependencies,
   size changed/new members with existing measured formulas, compose table transforms without
   duplicate rows, and include native inputs in `pack/source.working_files:299-345`.
   Missing model/animation/row/size support fails before writing; no invisible fallback.
7. Reuse the ocarina warm-white ground-light policy: one namespaced ELink user per new
   representation, `Wait` floor light and no get-pose light, no arrow sparks/aura. Compose
   shared static/light clones once. Keep floor lift separate from admission:0.3m is the existing
   body offset, not proof that every size, roof, current or underwater surface works.
   BBender's pot-break VFX must be independent of pickup `Wait`/`GetDemo` and cleanup.

### Round22 lesson, without repeating the Fairy experiment

`r22-pr42-integration.md:169-198` distinguishes the component GetType from the registry
PouchGetType; setting only one can leave a mismatched contract. Both new-wrapper values
must be checked. **However**,179600d's generated-Fairy Large normalization failed to repair
the observed case and was reverted (`:319-340`). It is not a fix to retry or an explanation.

Fairy remains Token+BossHeart only, not Freestanding; the pending rupee port also excludes it.
The empty original-child **Kak Impas House Freestanding PoH**, Hash17926402522258180222,
is unresolved, not DMT and not proved an engine bug. This known item/placement-dependent risk
motivates a roof discriminator for a new family; it does not authorize lifting Fairy's hold.
Existing song/ocarina names, classification exceptions, receipts, policies and output bytes
must survive a mechanical shared-composer extraction unchanged. No global Large rewrite.

## 3. Item families and the work each actually needs

Code policy/evidence anchors: `data/item_actors.toml:17-68,106-194`,
`data/token_rewards.toml:1-49,56-118`, `progressive.py`, `patch/bags.py:1-23`,
`data/world/world.toml:142-162`. Token/chest play is useful prior evidence, **not a floor PASS**.

| Family / examples | World grant/display requirements | Admission proposal |
|---|---|---|
| Fixed single majors: Boomerang, Hammer | Canonical assignable item, Large, one grant, immediate usable tool; native get-model/animation | Boomerang first; Hammer later |
| Fixed equipment: Iron/Hover Boots, Mirror Shield, Kokiri/Biggoron Sword, tunics | Preserve ChildEquipment/AdultEquipment, equip ownership versus currently equipped, age restrictions and native get-model quirks | After first slice; boots need adult use plus child-storage proof |
| Hookshot/Longshot; Bow/Slingshot; strength, scale, wallet, bomb bag, magic | These enter seeds as eight progressive copy families. Resolve tier **before** text/model/add, preserve first-weapon/Bracelet rules, clamp max and mixed native bonuses | Hold current chest-only destinations until a qualified world resolver exists; no fixed-Hookshot shortcut |
| Bow/Slingshot first acquisition; sticks/nuts that establish capacity | World receipt must establish missing quiver/bullet/stick/nut bag where the existing contract requires it, without overwriting larger capacity | Separate first-container proof, not inferred from the model or pouch row |
| Fixed capacities: nut/stick upgrades, native minigame bag prizes | Keep explicit fixed tier distinct from progressive copies; preserve native ownership-dependent minigame selection where relevant | Own capacity slice; no alias to a progressive counter |
| Ammo/refills: bombs, Bombchus, arrows, seeds, sticks, nuts | Preserve canonical bundle and actual count, container/capacity requirements, full-pouch outcome and one source retirement; Large wrapper must not multiply or re-add contents | After quantity and container proof on the world receipt paths |
| New empty bottle / Bottle with Milk | New owned slot, preserve existing slots and contents; Milk content stays MaxMilk, can drink to Empty, test exhausted slots | Separate new-container slice; these two already exist in the logical pool |
| Bottle contents, fish/bugs/potions/Blue Fire; Ruto's Letter | Distinguish new bottle from filling an owned bottle. Shop NotPushToPouch content is not a bottle. Letter retains story/source restrictions | No new pool entries or promotion of Buy items; further content members need Claude's policy choice and adapter proof |
| Spells, magic arrows, Lens, Agony Stone, Double Defense | Preserve special deals, MPMax/magic side effects, canonical ownership, equipment usability and age; do not grant unrelated capacity | Family-specific follow-on rows; Token analogies are labelled as such |
| Rupees, hearts, magic recovery, Scrub Business Seed | Keep denomination/bundle amounts, wallet overflow policy, quarter-heart/container processing, magic refill and seed semantics | Preserve existing native representations first; any body normalization is a separately approved family change |
| Gold Token reward | Preserve TokenGold special deal/count; a Token check keeping Token stays native | No global token-body replacement |
| Dungeon keys/maps/compasses, Fortress keys, stones/medallions, Master Sword | Source-bound dungeon credit, named jail credit, reward/pedestal/story holds are not carried by a model | Keep existing adapters/destinations; no generic admission without their own approved credit mechanism |
| Trade items, masks, Gerudo card, foreign/Nothing | Existing trade/timer/equipment/multiworld/NotPushToPouch contracts and pool exclusions | Not made shuffleable merely because a renderer can be built |

Quantity facts are not inferred from labels: native “Deku Nuts(5)” gives3 and “Deku Stick(1)”
gives3; native Bombs(5) gives5 and Bombchus(20) gives20. Keep these existing semantics unless
Claude explicitly changes the logical item definitions. See `item_actors.toml:58-68` and
`token_rewards.toml:39-40`. Bottle refill and capacity-max refusals must not consume a source
without the intended reward; existing native overflow/consumption policy must be specified,
not silently changed for all families.

Before admitting refill bundles at new floor kinds, extend the **existing** counterfactual
container screen to those world receipts: today bombs/Bombchus are screened everywhere,
other ammo at Token (`generate/fill.py:826-850`). Do not assume Large gives a quiver,
seed bag or stick bag; do not turn a refill into a first-container grant. Keep sourced
starting-container facts and the distinction between a capacity/weapon acquisition and ammo.
This screen change belongs to the later ammo slice, not the fixed-Boomerang first slice.

### Progressive and container blocker is grant timing, not modelling

`patch/progressive.py:1-5,79-129,178-212` compiles chest-bound selection before the get window;
`world.toml:162` holds all eight chains to Chest. A fixed actor swap does not implement that.
World Large pickups **do** have EVFL receipts: `Dm_SY_Get` and `Dm_SY_Get_WithoutPlayer`
use `PouchContentGuestPerformer.EventTriggerAddOwnToPouch`
(`ocarina_pickup.py:308-328`). They are not the chest's named `GetPouchContent` add; current
bag guards cover that flow, GetInEvent and literal grants, not automatically the guest own-add.

Required later research/implementation: qualify a pre-grant dispatch that latches one selected
canonical tier for both display and the single add, runs required first-container guards,
and returns through the original source cleanup in normal/WithoutPlayer/remote/full/repeat
contexts. Do not add a second generic grant after own-add: that could double ammo/bottles or
advance two progressive tiers. The ocarina-specific extra receipt is not a generic template.
If RomFS cannot select/suppress the own-add early enough, report the limit and propose a small
upstream Longshot interface through Claude; never vendor a runtime or lift the Chest hold on
an unproved substitute. Static pack support alone must not be advertised as progressive delivery.

## 4. Kinds, logic and tracker contracts

| Stage | Source kinds | What remains protected |
|---|---|---|
| First code/play slice | **Freestanding only**, saved heart-piece sources, Boomerang only | No BossHeart/Rupee/Token widening; no new source kind or locations |
| Follow-on independent kind approvals | BossHeart, then Rupee after cs24d merges; fixed families first | Boss create/delete/warp gates; rupee catalogue/route/copy/wiring checks |
| Token donor normalization | Feed checked generated representation into existing `tokens.GeneratedDonor`/composer | Keep native token mechanism, source pair/callback/death procedure and Rotate_Obj; no literal Fire Arrow physics substitution |
| BBender pots, later | Consume representation names/metadata from the same catalogue | Pot break versus reward collection, repeatability, save identity and VFX need his source contract first |

- One per-item/per-kind admission matrix must govern fill palettes, screened external
  placements, raw writer acceptance, generated-donor selection and emitted dependencies.
  Distinguish a renderable/supported actor from a production-admitted destination.
- Preserve pool multiplicities, native fixed rewards, progressive copy-only/tier/first-item
  rules, D25 container screens, exclusions, age/return rules and beatability. Extending the
  floor palette is a destination change, not permission to remove a prerequisite or a hold.
  Existing `location_type_items`/world/user restrictions intersect the new ceiling; they
  cannot widen it. Externally supplied assignments face the same refusal.
- Keep settings-selected construction and fail-closed placement coverage (PR41 option2).
  A Chest+Freestanding fixed-tool recipe must not accidentally require Gift just because the
  ocarina builder does. No new user setting proposed: Freestanding remains opt-in/off by
  default. Existing unaffected recipes/optional-step labels must retain their behavior.
- Preserve file/Hash/Phive placement ID, anchor links, Presence, instance parameters and every
  age/Alternative copy. BossHeart keeps its original AiGroup, Simultaneous/FarDelete and
  death-bound Gohma flag; neither boss defeat nor quest completion is replaced by item ownership
  (`r7-drops.md:13-34`; `r8-freestanding.md:20-23,64-77`).
- Tracker source completion remains the existing source key, not IsGet of the reward and not
  a generated actor-name hash. Two sources giving the same item stay independent; unknown stays
  unknown. Inventory uses canonical saved ownership/stock, bottle-slot structs, capacities and
  native tiers; do not create synthetic progressive/source flags to cover a grant mismatch.
- Pots, renewable drops, scripted keys, native moat/letter, minigames and puzzle Silver Rupees
  are not ordinary permanent floor sources. Rendering support does not create tracker checks
  or admit progression there. Pot break/kill alone cannot certify reward collection.

## 5. cs24d rupee-port seam — merge dependency, not a replacement

At research time `r24/rupees` is `a0489ad7496fc404fd6ef3a844be8fcb7e27a61e`, unmerged.
References in this section are to **that worktree**, not current main.

- Rebase onto its reviewed merge before implementing a Rupee extension. Retain its109-source
  all-or-nothing qualification, checked copies/positions, native saved Hashes, source rules and
  exact letter-prefab bindings. Do not fork its census/catalogue/tracker or add a new generic
  source kind (`patch/__init__.py:124-136`; `patch/rupees.py:82-108,204-270`).
- Its authorized existing ceiling is9 items /21 with songs-anywhere; Fairy and raw majors remain
  excluded (`r24-rupees.md:1477-1486`). These approvals do not certify new Arrow-body majors.
- **Leak to prevent before adding any actor**: `rupees.PICKUPS` unions `drops.PICKUPS`
  (`rupees.py:39-45`), while the shared `drops.floor_items` supplies kind palettes. A global
  set addition could silently expand raw Rupee acceptance, even if fill appears narrower.
  Explicit per-kind acceptance must protect every consumer; keep generated-body/lift
  classification separate. No Boomerang at Rupee/BossHeart until that kind is approved.
- Preserve same-Gyaml no-op and native colours/amounts. Do not lift or rebuild untouched native
  rupees, shields, heart pieces or containers. Generated-body lift happens only after kind
  validation (`rupees.py:180-201,254-270`).
- Existing body-family play includes shallow/deep/current/race/letter surfaces, but not all
  persisted results are complete: B2 has4/5 saved, B4 has0/5 saved despite the human reset report,
  B5 C has1/2. Do not transfer blanket persistence to new bodies or suppress these limits
  (`r24-rupees.md:1417-1444`). cs24d/Claude own the disposition.
- A later simple Rupee pilot can use **KF Kokiri Shop Back Corner Rupee**,
  Hash14381003020707329822, child dry floor; its existing route has played no-equipment access
  (`rupee_routes.toml:584-591`). Underwater/current/race/letter/new-family approval remains
  separate from that pilot; do not casually reintroduce per-surface production holds.

Before editing owned builders, exact ranges are posted to cs-r25. Approved private integration
changes only `drops.py`'s import/LIFTED classification and `freestanding.py`'s explicit private
writer/setup options; `drops.PICKUPS` and public `floor_items` remain unchanged. No Rupee lines.
0.3.1 still releases independently from the rupee port.

## 6. Approved smallest implementation slice

**One new reward identity, Boomerang; one source kind, Freestanding.** It already has a
native common get model, explicit Large component/registry, quantity1 and no SpecialDeal;
it avoids progressive selection, bottle allocation and ammo/container changes. Native Token
Boomerang has played use/persistence evidence (`token_rewards.toml:29,56-59`), not new-floor proof.

Approved code boundary, with explicit private opt-in rather than a public palette expansion:

1. Add a small checked world-representation catalogue/factory in `patch/world_pickups.py`
   and data, using existing actor-pack/provenance/table helpers. Factor the duplicated
   mechanical Arrow-body construction from songs/ocarinas into this shared composer, migrating
   both callers in the same head, with **byte-identical old packs/rows/ELink/native preservation**
   proof. Keep their specialized animations/glow/classification/admissions and receipt logic;
   no aliases, replacement of get-model policy or unrelated renderer framework.
2. Add Boomerang's new pack/rows/glow and selected build integration/native inputs.
   `make_seed(..., private_world_pickups=True)` opts a private seed into the approved
   Freestanding experiment. Default false: public palette and raw writer acceptance stay
   unchanged; no app/CLI setting. The same opt-in flows to Freestanding setup/writer, and an
   explicit private patch step records provenance. User palettes still intersect the private
   ceiling. `drops.LIFTED` classifies the body without adding it to `drops.PICKUPS`, preventing
   the pending Rupee union from widening admission. No BossHeart/Token admission changes.
3. Reuse the current saved-heart writer/lift and source IDs. No location, route, source flag,
   save format, source count, pool, world-rule or Token catalogue change is needed for this slice.
   Proposed owned/shared files: world-pickup module/catalogue, `songs.py`, `ocarina_pickup.py`,
   `drops.py`, `freestanding.py`, `patch/__init__.py`, `pack/source.py`, focused tests and
   corresponding docs. Any rupee raw-ceiling protection is coordinated after its merge.

### Approved first play offer — stage separately from OC1–OC3

Read-only preflight of the untouched original row-c natural child baseline confirms child,
Boomerang stock0 / IsGet=false / get-history=false and **both** source Hashes unset.
The baseline starts in Kokiri Forest, not at either pickup. Record source hashes again when
staging; copy it fresh into two independent profiles with account/options/one selectable save.
No inventory/story/era/position/source edits or tool kit; travel-only teleport may approach,
then normal entry/route with noclip off. Never reset an attempted profile.

| Row | Source / purpose | Candidate / main control | Candidate cap |
|---|---|---|---:|
| WP-L | LLR Freestanding PoH, Hash9814903750835309225; enclosed ground-level first acquisition | Generated Boomerang / unchanged native Piece of Heart | 5min |
| WP-K | Kak Impas House Freestanding PoH, Hash17926402522258180222; roof/body-origin discriminator | Same generated Boomerang / unchanged native Piece of Heart | 10min |

Total **15 candidate minutes**, including approach, get, immediate throw/retrieve, source-once,
leave/re-entry and one Save/title/Continue. Controls ship and are optional; stop at the cap.
WP-L walks normally into the ranch tower/storage room. WP-K approaches the DMT summit and
uses the owl to Impa's roof, then the cow-shed roof; no invented cucco route or DMT source mixup.
Definitions: `data/locations.toml:1573-1579,2021-2027`; route boundary:
`data/world/remake/child_kakariko.toml:21-28`.

**Control construction when main refuses Boomerang at floors:** same private seed/base recipe
and natural baseline, but restore native PoH at the source and reverse the pool-preserving
Boomerang/chest exchange. Generate control from current main with its unexpanded ceiling;
record both effective settings/palettes, not false exact-CS1 equivalence. Both arms must pass
production pool/admission/goal/age-return/tier oracles; no permissive validator or logical
item substitution to manufacture a control. No unsupported generated pack is needed by main.

Pass needs the runtime's source-Banc and generated-pack load evidence **and** observed:
visible pickup/no invisible grab box; correct Boomerang model/text and full Large get;
movement restored; usable throw/retrieve **before reload**; canonical ownership/stock once;
no heart/token/arrow/magic reward; only the intended source retires, stays gone and remains
correct after Continue. Observe the uncollected pickup after re-entry if time allows.
A missing actor, small-popup-only first get, wrong stock/effect, duplicate grant, lost callback,
crash or lost persistence fails/stops. Title boot and flag existence alone are not a pass.
These rows do not prove an adult-only item, remote retrieval, underwater collection,
progressive resolution, bottle capacity, or that Fairy's disappearance is fixed.

## 7. Follow-on slices and acceptance before any READY claim

- Fixed equipment/side-effect families follow with their own canonical grant and immediate-use
  rows. Bottles require empty/new-Milk/full-slot cases; bundles require actual-count, missing/
  owned container and full-capacity cases. Progressive families require the qualified dispatch
  above, two successive copies, pre-owned high tier without base weapon/Bracelet, max tier,
  mixed native bonus, age-return and no-player/remote proof. No blanket admission by visual analogy.
- BossHeart addition must show delayed native spawn, unchanged boss/warp/quest progression and
  saved retirement. Rupee addition uses the merged port and authorized family/surface policy.
  Token normalization uses `GeneratedDonor` with native token mechanism and callback intact
  (`tokens.py:288-301,535-563`); keep uncollected recovery and non-token count unchanged.
- Pot-facing contract: deterministic generated actor names, canonical grant/family/amount,
  resource dependencies, VFX user and lifetime, origin/lift/physics metadata, supported kinds
  and explicit exceptions. Bender's spawn/drop selector can consume it without reimplementing
  inventory grants. No pot table, pot-source identity, VFX or logic work is done in this plan.
- Focused synthetic contracts: copied closure and missing-resource refusals, inherited Large
  in both representations, quantity/target preservation, native rows unchanged, per-kind raw/
  external refusal, stable source copies, and unchanged old song/ocarina serialized outputs.
  Extend existing semantic tests; no wiring/source-text snapshots or tests deleting old coverage.
- Native dump checks: actual model/animation/pouch closure, rows, resource sizing/working-set
  coverage, source inverse-diffs/whole-placement roundtrips and event registration where touched.
  Planned end-to-end proof includes deterministic output and immutable dump/save sources.
- **No gate or sweep now.** After approval/code: rebase current main, focused checks, post
  FROZEN, wait for Claude's assigned gate line and explicit acquire permission. Full required
  gates then Broad200 + Defaults50 + Recommended50 and an additional binding cohort proposed
  as200 seeds with the new item actually on admitted floors. Report zero exhausted, retries,
  all oracle results, actual binding placements and placement/sphere comparison counts; changed
  palettes do not imply identical digests. Follow round25 load caps and no sweeps during play.
- Every behavior remains built/not played until Kareem's result. Claude boot-checks isolated
  copies before play. Keep implementation/refactor evidence distinct from admission/play;
  later families remain proposals; the approved private Boomerang slice has its own evidence below.

## 8. Decisions/questions for Claude, with BBender questions relayed only through him

1. **Approved by Claude**: fixed Boomerang, Freestanding only, WP-L/WP-K,
   15 candidate minutes, before more families/kinds; private opt-in only, no user setting.
   This is the smallest grant-safe vertical slice, not a substitute for the full goal.
2. **Meaning of normalize**: recommend stable representations for missing rewards while
   retaining correct native rupee/heart/token bodies initially. Does Bender also require existing
   native bodies to be replaced? A literal Fire Arrow body for Token would lose its mechanism;
   recommend common donor/display with the protected token wrapper instead.
3. **Progressive contract**: confirm renderer support does not count as placement support.
   Is Bender expecting us to supply a world pre-grant resolver, or does his future pot side
   expose a qualified pre-add choice of canonical actor? Until that is concrete, all eight
   progressive families keep their current Chest destination rule. No invented runtime hook.
4. **Bottles/contents and Small consumables**: recommend only currently pooled new Bottle/Milk
   initially, no new Buy/content pool entries; propose Large only on new generic wrappers,
   preserving amounts/native rows. Confirm any wider new-container/refill/overflow policy.
5. **Pot VFX interface**: which actor-name convention and spawn-origin/lift ownership does
   Bender need, and is pot-break VFX separate from pickup Wait/GetDemo lifetime? What stable
   source/collection acknowledgment exists for a spawned reward? Questions go through Claude;
   no contact with Bender and no pot progression admission without that contract.

## 9. Private first-slice implementation and focused proof

Implemented by cs25a after Claude's approval; no public admission:

- New `patch.world_pickups` builds only `Obj_Clawshot_Item_Boomerang`, canonical grant
  `Item_Boomerang`, explicit typed Large in the pouch child and Large in the registry.
  Native model/animation/dependency closure, canonical one-item grant, native-row preservation,
  source-body AS compatibility and copied-member provenance fail closed.
- The shared mechanical builder is `songs.arrow_pickup_pack`; old song/ocarina wrappers keep
  their specialized display/classification/receipt policy. Warm-white glow reuses the ocarina
  glow compositor. Native baseline captured before extraction proves all14 old new-pack bytes/
  provenance and22 old file transforms byte-identical (songs12/17; ocarinas2/5).
- New body's instance heap reserves both native budgets summed; render-info heap reserves the
  larger. These are conservative reservations, not a measured minimum or a gameplay claim.
- `make_seed(..., private_world_pickups=True)` is the only seed-level opt-in, requires
  Freestanding shuffle, reaches its setup/raw writer and records `private_world_pickups` in
  the spoiler's patch steps. Default false; no app/CLI setting and no public palette expansion.
  Source Hash/Placement/Presence/age copies remain native; only the new Gyaml and0.3m lift change.
- Shared builder edits pre-posted to cs-r25: `drops.py` original import19 and LIFTED50–51;
  `freestanding.py` original import19, changes58–74 and seed_setup107–145. No Rupee lines.
  `drops.PICKUPS` and public `floor_items` remain unchanged, so cs24d's pending union cannot
  inherit the unplayed Boomerang. Fairy remains held, including private floors.
- Changed-file Ruff format/check: **11 files passed**. Focused synthetic+dump checks:
  **340 passed in167.50s**, `-n2 --dist loadfile`, `CLAWSHOT_WORKERS=1`,
  `OOT_ROMFS=E:/Games/Hookshot/romfs`, BelowNormal/windowless. Files: world/private-world
  pickups, floor ocarinas/songs, ocarina pickup, songs, songs composition, tokens, native
  ocarina/song drops, and native Freestanding. Log:
  `E:/OOTRemake/work/r25-world-pickups/focused-tests.log`.
  The new worktree lacked pytest-xdist: initial parse printed unrecognized `-n/--dist` and
  ran no tests; corrected with frozen ephemeral `--with pytest-xdist==3.8.0`, no dependency edit.
- Untouched original-child preflight passed: Boomerang stock0, IsGet/get-history false, both
  source Hashes unset, life12/pieces0. Four independent human profiles and four separate
  bootcheck copies staged from the whole natural account/options/single-save baseline;
  no inventory/story/era/position/source edit. Source checksums retained outside the repo.
- Independent native smoke proof passed:51 pack members,48 copied members verified against
  their native origins; typed Large/canonical grant; native rows and input files unchanged.
  Heaps: instance260840, render-info29192. Receipt:
  `E:/OOTRemake/work/r25-world-pickups/native-contract-proof.json`.
  Its first external-dependency comparison used the raw Arrow rather than the sanitized
  item body: it printed the inherited resident `Obj_Item_Base` GameParameterTable. Corrected
  the proof baseline to include the byte-identical, already-qualified Time pickup's body;
  one cause-directed rerun passed. No product fallback or dependency suppression was added.

Private mod builds and launcher dry-runs follow these focused checks. No full gate, sweep,
native launch, gameplay PASS, public admission or Fairy repair is claimed here.

### Private recipe correction (cs25a)

Both first constrained exchanges failed the full goal oracle **before candidate writing**.
They used the default closed forest; main's one Boomerang was at Mido's Top Right Chest,
sphere0. Moving it outside the forest stopped both searches at51 collected checks/2 spheres:
neither source was reached (main controls reached LLR at sphere1 and roof at sphere5).
The printed settings, placements and frontier are retained in `delivery-build.log` and the
two original numbered attempt directories; this was an invalid private constraint, not a
pickup/engine result and not waived. The source rule itself is child-only at LLR Tower;
the upstream forest escape rule retains its Gohma/equipment condition when closed.

Fixture correction proposed by cs25a and **approved by Claude**: use the existing
`forest=open` setting in **both** arms, with unchanged seed numbers9252101/9252102.
This is a private fixture choice, not a product/default change. No rule, goal/age/tier/
admission oracle or natural save is edited. New attempts use `<seed>-forest-open`; old
failed attempts/controls are retained and never selected for play.
`delivery-build-forest-open.log` records the **single** rebuild after this printed cause.
Claude's boundary: if this corrected rebuild fails, stop and post the cause; do not repair
again or reroll. **Both corrected rows passed**, with no additional rebuild or seed change.

## 10. READY for Claude boot-check — private, play-held

Built code head `a16763a176`; optional native-PoH controls from main `89490a72`.
The single approved forest-open correction passed all four arms' full beatability/tier/
pool/admission checks. Each pair differs only by the source/Boomerang-chest exchange,
with identical fixed placements and pool; effective palettes differ intentionally.

| Row / seed | Boomerang donor chest | Candidate spheres | Control spheres | Target sphere (both) |
|---|---|---:|---:|---:|
| WP-L9252101 | KF Midos Top Left Chest | 27 | 27 | 0 |
| WP-K9252102 | Jabu Jabus Belly Boomerang Chest | 27 | 26 | 4 |

All four written-artifact checks passed: source actor trees match native values
except the candidate Gyaml/0.3m lift on every copy; stable Hash/Placement/Presence preserved;
canonical Large component/registry/pack rows present only in candidates; pool and manifest
checks passed; original saves, staged human profiles and native inputs unchanged.
All **38** real cmd.exe launcher safety dry-runs passed; no game process started.
Four human profiles and four isolated bootcheck copies retain one untouched natural save each.

Candidate mod roots for Claude:

- WP-L: `E:/OOTRemake/work/r25-world-pickups/delivery/builds/WP-L/9252101-forest-open/candidate/mods`
- WP-K: `E:/OOTRemake/work/r25-world-pickups/delivery/builds/WP-K/9252102-forest-open/candidate/mods`

Each root holds one mod. Candidate bootcheck copies:
`E:/OOTRemake/work/r25-world-pickups/delivery/rows/WP-L/candidate/bootcheck-profile` and
`E:/OOTRemake/work/r25-world-pickups/delivery/rows/WP-K/candidate/bootcheck-profile`.
Optional control roots/copies substitute `control` for `candidate`. Never boot human profiles.

Packet `E:/OOTRemake/work/r25-world-pickups/PLAY.md`; written receipts
`delivery/written-proof.json`, `delivery/dry-runs.json`, `native-contract-proof.json`;
selected builds under `delivery/builds/<ROW>/selected.json`. Caps unchanged:5min ranch +
10min original-child roof,15 candidate minutes total; optional controls ship separately.
Independent `WP-Session.bat` defaults to a dry plan and never advances automatically.

**Claude boot-check PASS, title-only; not played.** See section12. No full gate or sweep run;
no public admission, Fairy exclusion lift, Bender contact or in-game success claim.
Any public admission needs separate approval/play evidence.

## 11. FROZEN integration after main/v0.3.1 — target0.3.2

Claude announced `MAIN MOVED89490a72 -> be731122`, published tag `v0.3.1`, and directed
agents to merge main only at FROZEN/before their assigned gate line. This branch was already
FROZEN/READY for private boot-check, so cs25a merged once with `git merge --no-ff main`.
Merge **`dd61aacb5e9bd8d2e769279c6c7e688e4dda6239`**, parents `12274ad003` and `b5cbce159`.
Between notice and merge, main advanced from `be731122` to `b5cbce159` with only the rupee
release-map comparison receipt; the merged main includes the published v0.3.1 code.

- Merge completed cleanly; no manual production conflict edits. Inherited all109 Rupee
  sources, their catalogue/routes/bindings/tracker wiring and main's0.3.1 package version.
  Release target is0.3.2; the maintainer owns the later release-version bump.
- Main's Time/song Rupee admission is retained. `rupees.PICKUPS` still unions only the public
  `drops.PICKUPS`, **not** `drops.LIFTED`; the private Boomerang body remains rejected at
  Rupee/BossHeart and on default/public Freestanding paths. No new public item admission.
- Extended existing Rupee semantic contracts: raw writer refuses both `Item_Boomerang`
  and `Obj_Clawshot_Item_Boomerang`; its effective palette also excludes logical Boomerang.
- Changed/shared Python Ruff format/check:12 files passed. Post-merge focused rerun:
  **498 passed in133.71s** across the previous nine-file set plus the merged Rupee writer
  and song-selector tests, `-n2`, one generator worker, native dump enabled,
  BelowNormal/windowless. Log:
  `E:/OOTRemake/work/r25-world-pickups/focused-tests-post-main-031.log`.
- **No delivery recut:** existing staged candidate mods are still from `a16763a176`, controls
  from `89490a72`. Their receipts/roots/profiles are unchanged and are not relabelled as
  post-merge or0.3.2 builds. The single approved forest-open fixture rebuild already passed;
  no further staging rebuild or save reset is run here.
- No gate acquisition/sweep, public admission, native game launch, Bender contact or play claim.
  Gate lock being free is not an assigned gate line.

## 12. Claude title-only boot receipts

Claude reported both candidate boots PASS on Longshot3.2.0 headless, in his tagged scratch
users (`work/bootcheck/userwp-l` and `userwp-k`), **not this packet's human profiles**.
Receipt: `E:/OOTRemake/work/rounds/r25/bootcheck-world-pickups.txt`.

| Candidate | Crashes | Fatals | Save mounted | Mods | Runtime RomFS entries |
|---|---:|---:|---|---:|---:|
| WP-L | 0 | 0 | yes | 1 | 171 |
| WP-K | 0 | 0 | yes | 1 | 173 |

PLAY.md now says **boot-checked, title-only**. This proves startup/mounting, not a loaded
natural start, visible pickup, Large receipt, immediate tool use or persistence.
The checked artifacts remain the original `a16763a176` candidate builds; merging main does
not relabel them. Optional controls have no new boot claim.

Both rows are on Kareem's page as WP-L/WP-K (`WP-Session.bat --live <ROW>`); caps remain5+10
candidate minutes. Main integration and focused rerun are complete; **FROZEN, targeting0.3.2,
idle until Kareem's results**. No public admission, Fairy lift, delivery rebuild, gate or sweep.

## 13. Viewer donor-safety follow-up — facts only, no code

Source: **BBender's effects notes, 2026-11-30, Actors from outside: create, scale, delete**,
and the associated viewer bad-actor catalogue at
`E:/OOTRemake/ext/longshot-viewer/tools/viewer/models_bad.json`.
Only that catalogue and the named notes section were inspected. No Longshot source was
read, nothing under `ext` was written, and no source text/code/catalogue was copied.

Independent check: Kareem's `E:/Games/Hookshot/romfs`, using Clawshot's own BYML/SARC
readers on ActorInfo.Product.111 and the relevant native actor packs, with bytecode writes
disabled and no output file. This confirms the identities/inheritance below, **not the
reported runtime failures**.

| Planned family | Dump-confirmed distinction | Follow-up, not an admission change |
|---|---|---|
| Hookshot / Longshot | The reported `Shootable_Hook`/`Shootable_HookLong` candidates have registry rows and packs, but are different actors from `Item_Hookshot`/`Item_Longshot`. Their model project matches while their animation graphs differ; the inventory actors inherit the event-item base. | Do not choose a body by model-name equality. Keep shootable/weapon-side actors distinct from inventory/get representations; qualify the required animation and pre-grant tier contracts before any later donor work. The dump does not establish their failing creation context or a safe direct-spawn alternative. |
| Swords / weapon-based equipment | Packs exist for the reported generic weapon/sword bases despite missing ActorInfo rows. Master Sword's native parameter ancestry includes `Weapon_Base`, `Weapon_Sword_Base` and `Weapon_Sword_Metal_Base`. The Kokiri/Biggoron inventory actors instead inherit the event-item base. | A base resource is not a ready-to-spawn pickup. Keep the existing Master Sword pedestal hold; assess concrete canonical display/grant actors rather than transplanting generic weapon bases. This is not a claim that every derived sword crashes. |
| Large-object body candidates / ocarinas | The two reported generic large-object base names have native packs but no ActorInfo rows. Both `Obj_Arrow_Fire` and `Obj_Ocarina_Time` instead resolve through `Obj_Item_Base`. | Do not infer instantiation safety from pack existence, or confuse a large rigid-body shape with that base-name family. This provides no cause for Fairy's empty roof case and changes no donor or exclusion. |

The current Arrow donor and canonical Boomerang are not named in the supplied bad-actor
catalogue; both have native registry rows/packs. Neither omission nor registry presence is
a runtime safety proof: the shootable hook candidates also have rows/packs.
The inspected Bow/Slingshot, Hammer, boots and bottle inventory representations use the
event-item base; that ancestry does not qualify them for world pickup admission.

The notes also distinguish an externally requested actor's activation from its visible/
running lifetime, and describe context-sensitive failures during external manipulation.
**Unconfirmed here:** those runtime handle/activation, scaling, pause/gravity, deletion and
crash observations cannot be established from the inspected dump metadata. Treat them as
future investigation caveats, not explanations for an invisible placed pickup or grounds
to change the private recipe. No runtime manipulation, actor spawning or binary analysis
was attempted.

Current state unchanged: no product/test code, mod rebuild, new family/kind admission or
Fairy fix. WP-L/WP-K remain title-booted only; idle until Kareem's results. Any later use of
these reported runtime behaviors needs its own authorized confirmation before reliance.

## 14. Re-FROZEN after audited main — target0.3.2

Per Claude's17:44 cs-r25 instruction, merged main
`fdf0307995685a53e2b42316bf244594204c5376` with **`--no-ff`** from frozen
`c145c2bc5a`. Clean merge; no manual production/test changes.

- Scanned tests and private delivery/verification fixture scripts for the changed DC
  routes and dependent checks, Shadow block/hearts, Forest blue warp/Kokiri landing,
  SFM entry/chest/stone, and Din's Fire/helper/receipt names. No additional fixture edits
  were needed; the closed-forest comment in the old delivery recipe remains historical.
- Ran the **same11-file focus once:498 passed in170.84s**, exit0, `-n2`,
  `CLAWSHOT_WORKERS=1`, native dump enabled, windowless. Windows reported the child at
  BelowNormal (`0x4000`). Receipt, including exact command:
  `E:/OOTRemake/work/r25-world-pickups/focused-tests-post-main-fdf03079.log`.
- **Re-FROZEN, target0.3.2.** Claude reports294/300 placements changed versus old main;
  any future paired comparison must use the audited main baseline, not the old packet's
  control. No comparison/generation batch, sweep, boot, gate or additional heavy run here.
- Staged play packets, mods, launchers, profiles and build-head labels remain unchanged:
  candidates `a16763a176`, controls `89490a72`. The existing title-only boot receipts do
  not become audited-main or gameplay evidence. Idle for Kareem's results.

## 15. Kareem played WP-L / WP-K — reported PASS

Claude relayed Kareem's play on2026-11-30, approximately19:00, Longshot3.2.0.
Both candidate packets were built on **`a16763a176`**, not the subsequently merged main.
WP-L is seed9252101 at LLR Freestanding PoH, Hash9814903750835309225; WP-K is seed9252102
at Kak Impas House Freestanding PoH, Hash17926402522258180222. Both retain the approved
private `forest=open` fixture and original-child natural start. Optional controls were
not reported played.

**WP-L — PASS, verbatim Kareem:**

> Wow this is really cool too, spinning boomerang on the ground, full itemget, works, stays working after reload with no repeat item at the spot.

**WP-K — PASS, verbatim Kareem:**

> Same, perfect.

Record WP-K as the same reported success, not as a separately narrated checklist.
The report supports visible spinning Boomerang, full item-get, usable reward and use
after reload without a repeat item at the source. **Leave-and-return was not separately
reported. Heart-piece count was not reported**: do not infer a zero delta or that every
unrelated counter stayed unchanged. This relay supplies no new per-file overlay-load
lines, typed before/after readback or capture receipt; none is claimed here.
The reported PASSes stand; missing details remain missing rather than becoming failures
or invented observations. No extra play is requested by this record.

**Roof inference (Claude, consistent with these data):** a non-ocarina generated pickup
can draw and work for original child Link at the same Impa roof source where Fairy was
empty. This contradicts a blanket explanation that this spot cannot support a generated
world pickup. An item-specific generated-Fairy actor/resource/dispatch problem is the
leading inference, **not a diagnosed defect in the canonical Fairy actor**. These packets
do not isolate its component, animation, grant or resource cause, or prove every actor/
placement combination safe. Fairy's Freestanding exclusion remains; Boomerang's success
does not lift it. No failed Fairy normalization is being retried.

## 16. Next-slice proposal — documentation only, awaiting scheduling

Proposed by cs25a at Claude's request after the two reported PASSes,2026-11-30.
**No implementation, admission, build, generation or boot is authorized by this proposal.**
Claude schedules any execution after tonight's gate; existing packets/profiles stay as
played, with their original build labels. Public/default ceilings remain unchanged.

### Items and source boundary

1. **Next executable slice: Megaton Hammer only**, canonical `Item_Hammer`. It is the
   next fixed-major contract: existing `token_rewards.toml:61-64` records the same
   Large/single-item grant fields as Boomerang with Hammer's assignable identity.
   This reduces grant-family changes; it is not prior floor-play evidence.
2. **Following, separately approved equipment slice: Iron Boots, then Hover Boots**,
   canonical `Item_HeavyBoot` / `Item_HoverBoot`. Existing reward facts at:91-99 require
   their distinct AdultEquipment identities, not merely an owned material item.
   Prove ownership versus current equipment and adult usability; child storage/age
   transition needs its own natural-save check before claiming age-independent delivery.
   Do not bundle boots into the Hammer PASS or infer one boot from the other.
3. Keep the next slice to **existing saved Freestanding heart-piece sources**. Prefer
   Hammer at the Impa roof source above, using a natural adult save with native Hookshot
   access and an unconsumed source. Approach, collect, return and demonstrate Hammer use
   on safe ground with travel helpers off. Preflight must show Hammer absent; the new
   reward cannot be its own access prerequisite. Do not use Hover Boots to reach a test
   whose reward is Hover Boots. No save/flag/age edits or new locations.
4. Do **not** reuse WP-L as an adult row: the current LLR tower heart-piece rule is
   child-only (`world/lon_lon_ranch.toml:76`). Any child acquisition followed by adult
   use needs a legal natural age transition and a separately budgeted check, not a rule
   relaxation. A suitable unedited save and permitted source are staging prerequisites,
   not asserted available in this proposal.
5. BossHeart and Rupee are later independent **per-item/per-kind** approvals with their
   own spawn/cleanup/warp or denomination/route contracts. Token retains its existing
   donor mechanism; pots require their own source contract. No new progressive, ammo,
   bottle, spell, sword/pedestal or Fairy admission; no new logical pool entries.

### Donor-body risks and evidence required

- Reuse the **sanitized Arrow pickup mechanism**, not the bare arrow, an equipped weapon
  or boot body. Section13's dump check distinguishes inventory/event-item actors from
  shootable hooks and generic weapon bases, even when model names match. The reported
  external-creation failures remain unconfirmed runtime warnings, not a new blacklist
  implementation or a reason to manipulate runtime actor handles.
- Take the chosen item's checked model/animation dependency closure. Boots' model and
  equipment names differ from their inventory names; Longshot's animation exception is
  another reason not to fabricate resource names. A pack or registry row is not a safety
  oracle. Do not import weapon/boot physics to obtain its appearance.
- Verify both generated Large fields, canonical single grant, inherited native equipment
  fields, spin/get animation compatibility, namespaced light cleanup, actor heaps and
  member sizing. Keep native rows/parents intact and avoid a second post-own-add grant.
  An invisible wrapper or missing dependency must fail closed, not use a fake fallback.
- Leave the tested Boomerang and old song/ocarina outputs unchanged. The roof result
  justifies a targeted Fairy investigation only when separately assigned, not an
  automatic body swap or an exclusion lift.

### Proposed play checks after authorization

One bounded candidate row per item, starting with Hammer; optional native-PoH control.
Budget proposal: Hammer10min; later boots10min each, approved/scheduled separately.
Before staging, verify the natural save, age/access, absent target, unconsumed source,
existing equipment and **numeric hearts/heart pieces**. Freeze the recipe/build head;
any controls use that scheduled main baseline, never the historical `89490a72` control.

Require the source Banc and generated pack overlay-load evidence, visible correct body,
full correct Large get/text, restored control and exactly one usable canonical reward.
For Hammer, equip/assign and swing before reload, then demonstrate normal Hammer behavior
on a safe, already-supported target; do not test a new logic shortcut. For boots, equip/
unequip each independently and demonstrate its native adult effect on a safely returnable
route; no underwater source admission is implied by testing Iron Boots in safe water.
Explicitly record **leave and return**, then Save/title/Continue, retained ownership/use,
source absence and no duplicate. Compare before/after heart-piece and unrelated stock
counts; capture logs/save evidence rather than treating verbal silence as zero change.
Stop for a missing body, bad grant, control loss, repeat, crash or exhausted time cap.

### Gate and admission needs

- First obtain Claude's item/source/recipe/save/budget approval and execution slot after
  tonight's gate. Implementation then needs narrow semantic checks of raw/effective
  refusal ceilings, native grant/resource composition, cleanup and deterministic bytes;
  preserve existing builders' byte/provenance contracts. No run starts from this document.
- Scheduled artifacts need written-output/readback proof and Claude's isolated title boot
  before a human row. Only the approved candidate needs play; controls remain optional.
  Record omissions explicitly, as for WP-L/WP-K.
- Production admission or any exclusion lift is a **separate approved head**, after its
  exact item's source-kind evidence and required gates. Claude decides whether the two
  unreported Boomerang details need supplemental evidence for that decision; this record
  neither invents it nor downgrades his reported PASS.
- Full format/lint/synthetic/dump and any paired placement/beatability sweep require an
  assigned gate line, explicit GO and the shared lock after the current gate releases.
  Compare against the then-current approved main (currently audited `fdf03079`), with
  constrained workers/windowless BelowNormal and no overlap with Kareem's play. No gate
  acquisition, generation batch, sweep or boot now.

## 17. Hammer GO — private follow-on from merged main

Claude authorized this slice2026-12-01 after merging Boomerang in batch1:
new branch **`r25/world-pickups-hammer`** starts directly from
**`6d19b058c4fd8952d9c2b97f2344b52ce6047e8c`**, not from the old staged packet.
The frozen Boomerang head's `git merge-tree` against that main completed without conflict;
it was not rebased or rebuilt.

Approved scope: **Megaton Hammer only** added alongside Boomerang behind the existing
`make_seed(..., private_world_pickups=True)` keyword, default false. Only saved
Freestanding heart-piece sources; no app/CLI option, public/default palette expansion,
BossHeart/Rupee admission, boots, progressive families or Fairy lift.
Reuse Hammer's canonical single Large grant, checked model/animation/pouch closure and
sanitized Arrow mechanism; native rows/parents and the original source identity survive.

Main now admits Hookshot access/return at GC Grotto Platform and its five checks:
GC Deku Scrub Grotto Left/Center/Right, GC Grotto Beehive, and
Goron City Chest (TBox_Rupee_Purple) #2. Claude reports300/300 placements changed versus
`fdf03079`; new work uses the new main, never regenerates an old play row.
Static scans covered these names in tests, fixtures and guards. Main's ocarina dump test
already selects its own step by transform/file identity and composes later changes;
no literal `extra_changes[-1]` remains in the scanned tests/delivery helpers. Native
world-pickup changes and the last Fortress-arrival step must not be mistaken for another
writer's own step.

Delivery limit: **one new WP-H candidate, at most5min**, independent writable copies of
an unedited natural adult save, Hammer absent, native Hookshot access, target unconsumed.
No LLR adult shortcut, inventory/age/flag edits, or reuse/reset of a played profile.
Staging requires typed prerequisites, focused proof and written-artifact/launcher checks.
Claude performs the load check **before** Kareem sees the row; cs25a does not boot.
No gate, sweep or generation batch is authorized; only the single scheduled play fixture.

### Natural adult prerequisite and visual limits

Read-only preflight found the unedited main Fire Temple backup used by PRODUCT-01:
`work/save-backups/2026-11-10_1254-main-fire-temple`, slot05, progress digest
`62dcbb17...cd68`. Typed state: adult, Hammer stock0/IsGet false/history false, native
Hookshot1 with ownership/history, Impa source unset,7 full hearts and0 heart pieces.
The OC adult source already owned Hammer and was not used. No save edits or kit.
The prior PRODUCT-01 source manifest supplies provenance; this is not an independent
claim about every historical action on Kareem's original main save.

The Hammer model uses the common item animation graph and canonical Large single grant.
Its checked native heap budgets are92488/7608, versus the Arrow body's145992/13136;
the existing conservative sum/max rule reserves238480/13136 for its generated row.
The wrapper still uses Arrow radii45/45/145 rather than Hammer's70/70/170, and Arrow
get offsetY0.23 rather than Hammer's0.4. These differences are **visual risks, not
observed runtime failures**. The play row checks approach/camera visibility and the
full held get pose, records anomalies, and makes no guessed scaling or runtime fix.

The five-minute row uses the inherited adult Hookshot route to Impa's roof; that route
has no separate remake play receipt. Travel-only teleport to Kakariko is within the
existing test rules, switched off before approach/get/use. No noclip fallback is
authorized: stop if the Hookshot approach fails within90s, without weakening logic or
calling a route failure a pickup failure. This risk goes to Claude with the load-check
handoff; old WP-K's child-owl PASS does not establish the adult route.

### Focused implementation proof before staging

- Private catalogue now supports canonical `Item_Hammer` alongside Boomerang; no public
  ceiling, setting, logic or location change. Synthetic/native tests cover each canonical
  grant independently, palette intersection, source identity/copies, native-row retention,
  heaps/resource sizes and public Freestanding/BossHeart/Rupee refusals.
- Changed-file Ruff format/check passed,6 files. The16-file focus ran once with the native
  dump, `-n2`, `CLAWSHOT_WORKERS=1`, observed BelowNormal0x4000 and no console window:
  **683 passed;2 newly added tests failed solely on incidental palette tuple order**,
  1215.58s. Exact mismatches were printed (item precedes Piece of Heart). No product
  defect or production change resulted.
- Removed the incidental ordering assertion, not the admission contract: the tests still
  require the correct canonical body and reject palette-excluded rewards. Cause-directed
  rerun of **only `test_private_world_pickups.py`:23 passed in2.18s**, same process caps.
  The expensive focus was not repeated; no full gate or sweep.
- Receipts: `work/r25-world-pickups-hammer/focused-tests-hammer.log` and
  `focused-palette-cause-fix.log`. Native composed Hammer/ocarina output checks passed
  in the initial focus; visibility, get pose and usable/persistent Hammer remain unplayed.

### WP-H READY for Claude's load check — play-held

Artifact code **`b45f3be8f410f79e2b8574ad8dde76a451616732`**, based on main
`6d19b058`. One new seed9252103, existing private forest-open/Chest+Freestanding recipe,
explicit floor palette Piece of Heart + Megaton Hammer. No old row was regenerated.
Main's original map places Hammer in **Jabu Jabus Belly Compass Chest**; the candidate
makes only its pool-preserving exchange with the Impa roof heart piece. Production
admission/goal/tier checks passed,24 spheres, target sphere4, pool and fixed map preserved.
One candidate mod,133 manifest files; no control mod/play row.

- Written proof passed: every catalogued source copy retains its Hash/Phive/other fields,
  with only Gyaml and the existing0.3m lift changed; canonical native Hammer rows are
  untouched and the generated component/registry agree on the single Large grant.
- **Before staging profiles/launchers**, an isolated same-head/same-seed scratch replay
  passed: identical file manifests, placements, pool, fixed map, settings and sphere
  digests, **0 differing files**. This did not replace the selected output or an old row.
- Human and separate load-check scratch profiles are byte copies of the natural four
  files plus INI. Actual no-write `r+b` opens, attributes, independent file identities and
  one-link checks prove both are writable copies, not hardlinks or read-only saves.
  Originals and dump inputs remain unchanged; no inventory/flag/position/age edit.
- **14 real launcher dry scenarios passed**, never-launch guard active, no new game
  process and no profile mutation. Closing a game starts nothing else; the used human
  profile is never reset/recopied. **No runtime or game was launched by cs25a.**

Load-check root:
`E:/OOTRemake/work/r25-world-pickups-hammer/delivery/builds/WP-H/9252103-forest-open/candidate/mods`

Claude-only scratch `--user`:
`E:/OOTRemake/work/r25-world-pickups-hammer/delivery/rows/WP-H/candidate/bootcheck-profile`
with its own `longshot_options.ini`, pinned Longshot3.2.0. Never use the human profile
for the load check. Packet:
`E:/OOTRemake/work/r25-world-pickups-hammer/PLAY.md`; future human entry `WP-H.bat --live`
only after Claude's PASS and explicit offer.

The **5min total** checklist records visible spinning body through camera motion,
unclipped full get pose, one owned/assignable Hammer and swings before reload, numeric
capacity/pieces/other stocks, explicit scene leave/return, Save/title/Continue, retained
use and no repeat source. Ordinary travel damage is separated from a grant/capacity
change. Required source/pack overlay-load lines and before/after capture are still
**pending**, not inferred from files or a title screen. Adult Hookshot approach remains
the disclosed route risk; stop within90s if blocked, no noclip fallback.

Receipts under `work/r25-world-pickups-hammer`: `build-candidate.log`,
`verify-and-stage.log`, `delivery/written-proof.json`,
`replay/b45f3be8f4/determinism.json`, `delivery/rows/WP-H/candidate/profile.json`,
and dated `delivery/dry-runs-*.json`. Code is FROZEN; this documentation tail does not
relabel the artifact. **BATCH readiness: no, pending WP-H played acceptance (Claude
load check first)**. Adds Hammer only under the existing default-false private keyword;
public options, Defaults/Recommended ceilings and Fairy hold remain unchanged.
No gate, sweep, generation batch or boot is started here; await Claude/Kareem.

### Claude WP-H load-check PASS — Hammer still unplayed

Claude reported the headless Longshot3.2.0 check using this packet's scratch-profile
bytes and unchanged `b45f3be8f4` candidate. **LOADED in23.5s**: FireTemple, adult,
7 hearts, Hookshot on X. His bridge teleport reached `KakarikoVillage_Adult` in
282 frames at about(-119,97,59),60fps, with0 fatal/crash lines and130 candidate
RomFS files. He confirmed all12 staged `.sav` files writable, none stuck.

**Corrected route fact:** this teleport lands at the **village gate, Hyrule Field
side**, not near Impa's house. PLAY.md step2 now says to turn travel tools off there
and walk through the village toward Impa's house. The overall5min cap is unchanged.
He did not visit the roof or see the pickup: this proves loading and the Kakariko
scene, **not Hammer visibility, collection, use, persistence or the adult roof route**.

Receipt: `work/r25-world-pickups-hammer/loadcheck/results.json`; scene image:
`work/r25-world-pickups-hammer/loadcheck/kakariko-after-teleport.png`.
PLAY.md now says **LOAD-CHECKED, KAREEM'S PLAY PENDING**; WP-H is on his page as
the5min `--live` row. Source/mod/profile build labels remain unchanged. BATCH remains
no pending his played acceptance, not pending another load check. This update is
documentation only: no test, generation, rebuild, boot or gate; nothing else until
Kareem plays it.

### Kareem WP-H played PASS —2026-12-01

Claude relayed **PLAYED PASS**, Longshot3.2.0, the unchanged seed9252103 artifact built
on **`b45f3be8f410f79e2b8574ad8dde76a451616732`**. Kareem, verbatim:

> WPH: Hammer spinning on roof, pretty cool, picks up with correct itemget/text, no return after reload, hammer still in inventory.

Claude also reported Kareem's screenshot: the spinning Hammer on the cow-shed roof,
Take prompt,7 hearts. This is actual pickup evidence, not the earlier scene-only
load check. His capture is
`work/r25-world-pickups-hammer/delivery/captures/20261201-093747-013023/capture.json`.
Its saved-state evidence is combined with Kareem's report for the played verdict:

| Snapshot | Hammer stock | IsGet / get history | Source consumed | Life / max life | Heart pieces |
|---|---:|---|---|---|---:|
| Natural start, slot05 | 0 | false / false | false | 28 / 28 | 0 |
| Played saved slot01 | 1 | true / true | true | 28 / 28 | 0 |
| Played saved slot02 | 1 | true / true | true | 28 / 28 | 0 |

No other **captured** stock changed; the capture's source profile was unmodified by
the copy and its copied bytes matched. The captured runtime log proves actual loads
from the selected candidate mod: Kakariko adult Static at line3332 and generated
`Obj_Clawshot_Item_Hammer.pack.zs` at line4057, with the adult Kakariko map entry.
No Alternative-load claim is needed or made.

The reported reload/source absence, inventory retention, visible model and correct
item-get/text are now played PASS. Assigning/swinging, a distinct scene leave-and-return
and the exact approach/latch method were **not separately reported**; do not infer
those from stock flags or the screenshot. In particular this is not a new Hookshot
route/logic receipt, all-camera culling proof, child-Hammer proof or another source-kind
qualification. The reported PASS stands within these limits.

PLAY.md now says **PLAYED PASS,1Dec**; preserve its used profiles, captures and frozen
mod. No replay, reset, generation, test or boot accompanies this documentation update.
**BATCH readiness is now yes for the private-only Hammer head**, subject to Claude's
combined gate. The final handoff supplies that frozen head and its explicit merge-tree
result against main `6d19b058`; no rebase or code change. Merging adds Hammer alongside
Boomerang under the existing default-false `private_world_pickups` keyword only:
no app/CLI/public option, default palette/logic change or Fairy exclusion lift.

## 18. Bender whole-feature spec reconciliation — docs only, 2026-12-01

Source: BBender's Clawshot contribution document,
`E:/OOTRemake/work/rounds/r25/bbender-world-pickups-spec.md` (193 lines).
Its “Claude, accepted” means **Bender's own Claude and Bender**, not this round's
orchestrator or Kareem. Claude relayed Kareem's actual answers verbatim:
**“W7: sounds good, W10 agree, W13 that seems fine”.** Implementation ownership
is unconfirmed. Claude recommends Bender implement from main after today's merge,
one phase per PR; that is a recommendation, not an assignment.

The spec supersedes section16 and answers section8 questions2–5. **HOLD all new
world-pickups code commits**, including the factory, drops/rupees palettes,
`tokens.GeneratedDonor`, `data/token_rewards.toml` and `tests/test_world_pickups.py`,
until Claude says otherwise. Frozen private Hammer head **`58d122ed12`** stays
in batch2; this section neither replaces it nor implements P1. No Bender contact.

### (a) Snapshot differences and decisions requiring explicit migration

Read-only comparison main: **`6d19b058c4fd8952d9c2b97f2344b52ce6047e8c`**,
as reported by `git -C E:/OOTRemake/Clawshot rev-parse HEAD`. Code citations
below are relative to `src/clawshot/` in that main checkout, not the Hammer
branch; local section references refer to this record. Prospective requirements
are distinguished from errors in the spec's “Current state” snapshot.

| Spec reference | Difference / required handoff |
|---|---|
| Current-state line18; P1 line72 | “Builder builds one item” is correct **on this main**, where `patch/world_pickups.py:43–47` contains only Boomerang. It is stale against the pending private Hammer work: sections17 and its played tail, frozen `58d122ed12`, already add/play Hammer. P1 must start after batch2 and incorporate that slice, not implement or advertise Hammer as a new unplayed item. Neither item is publicly admitted by those private heads. |
| Current-state line19 | “Generated items explicitly refused” is too broad. Generated **Time and songs already work through the Rupee writer**; it refuses Fairy and generic majors. `patch/rupees.py:1–7,39–45` explicitly includes `drops.PICKUPS` minus Fairy, whose generated members are defined at `patch/drops.py:38–48`. The9/21 palette counts do not imply all nine are native actors. |
| Current-state line22; W4 line48 | Shop and Scrub cannot share “native goods only” as a present-tense limit. One-time Scrubs already grant non-shelf rewards, including ocarinas: `patch/scrubs.py:103–117` rewrites the ActorName, and OC AT/AF played their adult40rupee Time/Fairy purchases (`r25-ocarina.md:276–287`). Keeping both kinds **out of this feature's widening** is consistent; do not narrow or remove their existing admissions. |
| Current-state lines24–25; W2 line46;2.1 lines100–101 | A mechanical common body builder already exists: `patch/songs.py:494–569`, called by songs at580, ocarinas at `patch/ocarina_pickup.py:96`, and Boomerang at `patch/world_pickups.py:130`. Section9 records its byte-preserving extraction. P1 still needs unified representation/admission ownership, not a second Arrow composer or a claim that the shared-body extraction is new. |
| Design lines29–31; W13 line57;2.2 lines102–103 | A uniform `Obj_Clawshot_Item_<X>` name/shared ground glow is not today's song/ocarina output. Ocarinas use `Obj_Clawshot_Ocarina_*` (`patch/ocarina_pickup.py:45,56–74`); songs use `Obj_Clawshot_Melody_*` and their own floor/get effects (`patch/songs.py:1–18`). Songs' effective display packs are transformed before body construction (`:703–708`), not their raw native green-rupee models. Preserve those identities/effects in the shared recipe or list each intentional byte/name/effect change with its reason under2.2; W13 does not imply deleting non-builder song effects or receipt policy. |
| W10 line54;2.2/2.4 lines102–107 | Large for **every** generated pickup is a deliberate change from legacy inheritance, not a byte-identical extraction. `patch/ocarina_pickup.py:96–107,137–145` keeps the native pouch classification; Fairy's Small versus Time's Large is recorded in `r25-ocarina.md:55–60`. New generic wrappers already require both Large fields (`patch/world_pickups.py:126–141,200–210`). Kareem agreed W10; enumerate normalization exceptions to2.2 while leaving native rows unchanged. The prior Fairy Large experiment failed and was reverted (section2); Large alone is not an established roof repair. |
| W7 line51;5.4 lines147–148 | Automatic public admission/removing the private keyword is new policy implementation, not the current state. Sections9/17 retain the default-false private experiment and public refusals. Kareem agreed W7, but proof-qualified per-kind widening and private-flag removal need the scheduled implementation/gate; no palette or exclusion changes follow from this note. |
| W8 line52;6.1–6.6 lines155–169 | Per-item plus per-adapter proof with labelled inferred pairings differs from this record's conservative per-item/per-kind follow-ons (sections7/16). The existing reported PASSes also do **not** contain every new6.1 subcheck; see(b). Do not backfill those observations. Reconcile6.5's permitted inference with6.6's “unplayed row” hold explicitly: an inferred pairing needs named valid evidence/capabilities, while a failed Fairy roof remains an exception. W8 is not an independent Kareem/round-Claude approval merely because its author column says “Claude, accepted”. |
| W13 line57;6.4 lines164–166 | Fairy Freestanding is still refused, with Token/BossHeart retained (`patch/ocarina_pickup.py:51–53`); both original-child roof failure and ineffective Large normalization remain recorded (sections2/15). A byte-identical move by itself is not a diagnosed repair. W13 now authorizes the proposed shared-builder replay direction, not an exclusion lift before its original-child roof PASS. A failed replay keeps the exception. |
| W15 line59 | Foreign/Nothing at non-chests is a future extension, not existing representation support: `patch/__init__.py:460–471` explicitly refuses their non-chest placements. P2 must cover this screening/custom-item consumer too, not just add floor models or a table row. No new pool item is authorized. |
|2.7 lines111–112, with W13 | “Only actually placed packs” changes existing settings-selected construction: songs' policy is explicit at `patch/songs.py:607–628`, and `patch/__init__.py:227–246` selects song/ocarina resources from settings and builds all private catalogue items. Section4 preserves that PR41 convention. Distinguish floor representations from mandatory canonical get models (`patch/getitem.py:167–183`); a placement-pruning change needs its own output-difference record and coverage, not a byte-identical-migration claim or removal of gift-only models. |

Resolved section8 questions, without silently expanding their scope:

- **Q2 → W6:** retain played native floor bodies; generated representations fill gaps.
  The existing native five are explicit at `patch/drops.py:29–35`. Token keeps its
  enemy/drop wrapper; P6 unifies the donor, not the token's lifecycle.
- **Q3 → W5:** game-file pre-grant tier selection only; keep all eight chains
  Chest-only until qualified (`data/world/world.toml:141–162`). This supersedes
  section3's possible later upstream-hook suggestion for this spec: no runtime hook.
- **Q4 → W10/W14:** full Large get for generated wrappers, native amounts preserved;
  ammo does not award its container and the fill's container policy remains.
  This is not permission to invent new bottle contents/pool members or amounts.
- **Q5 → W11/7.x:** define actor/grant/amount/dependency/glow/lift/body metadata for
  a future pot adapter; no pot sources, logic, break effects or code. Pot-source
  persistence/collection acknowledgment is not qualified by an interface alone.

### (b) Short evidence handoff for the eventual implementer

- **Donor recipe/provenance:** sections2/9. Sanitized Arrow item-base AI/physics,
  not a raw Fire Arrow, equipment body or native moat prop; drop only the checked
  GameParameterTable/SLink/Capture refs. Copy actual model/animation/pouch closure,
  not fabricated animation names. Retain canonical grant, source Hash/copies and
  generated/native identity separation. Section13's hook/base cautions are metadata
  findings, not confirmed external-spawn crashes or an explanation of Fairy.
- **Geometry/budgets:** section17, “Natural adult prerequisite and visual limits”
  (lines719–725): inherited Arrow row radii **45/45/145**, get-offset **Y0.23**,
  versus Hammer70/70/170 andY0.4; placement lift is separately0.3m (section2).
  These are recorded visibility risks, not measured universal safe dimensions.
  Generic instance heaps sum native+Arrow, render-info heaps take the maximum;
  Hammer238480/13136, Boomerang260840/29192 (sections9/17), not minimum-budget proofs.
- **Legacy baseline:** section9: all14 prior song/ocarina packs with provenance and
 22 transforms were byte-identical at extraction. Private
  `work/r25-world-pickups/native-contract-proof.json` records51 Boomerang members,
 48 copied origins, Large/canonical/native-preservation checks. Its old
  `BUILT_NOT_PLAYED` status predates the later human results; do not relabel its head.
- **WP-L/WP-K:** section15; Longshot3.2.0,2026-11-30, build `a16763a176`,
  seeds9252101/9252102, untouched original-child baseline, approved forest-open
  fixtures. WP-L LLR Hash9814903750835309225; WP-K Impa roof
  Hash17926402522258180222. Reported spin/full get/use/reload-no-repeat PASS;
  leave/return and heart-piece delta were unreported, with no new typed capture
  or source/pack-load receipt supplied in that relay. Original receipts/paths and
  title-only boot limits remain in sections9–12; do not treat title boots as play.
- **WP-H:** section17 played tail; Longshot3.2.0,2026-12-01, seed9252103,
  artifact `b45f3be8f4`, natural adult Fire Temple backup with Hammer absent,
  Hookshot present, roof clear. Frozen delivery head `58d122ed12` is not the
  artifact's build head. Capture
  `work/r25-world-pickups-hammer/delivery/captures/20261201-093747-013023/capture.json`
  has stock0→1, IsGet/history/source consumed,28/28 life and0 pieces unchanged,
  no other captured stock delta; source Static/pack loads are3332/4057.
  Correct spinning model/get/text, inventory/reload/source absence PASS.
  Swing/use, distinct leave/return and exact adult approach were not separately
  reported; no child-Hammer, Hookshot-route or new-adapter qualification follows.
- **No evidence transfer by name alone:** section15's Boomerang roof success
  disproves a blanket “no generated pickup can work here”, not Fairy's
  item-dependent failure. None of WP-L/K/H qualifies new Rupee/BossHeart adapters,
  bottles, bundles, progressives, remote/WithoutPlayer contexts or all6.1 checks.

### (c) W13 versus the pending L/Q item-get presentation plan

The plans solve different paths. W13/2.1 migrates **floor actor construction**;
2.2 constrains output differences;6.4 replays original child Fairy at the Impa
roof before a Freestanding lift. L/Q currently performs an ordinary by-name
text receipt. A repaired/shared floor actor or Large registry field does not
make that flow create a held item. OC results and the approval-pending
GetInEvent plan remain in `r25-ocarina.md` sections4–5 (`fedbd9a14b`).

File seams (not permission to edit):

- W13's builder migration owns `patch/world_pickups.py`, the world-building
  portions of `patch/songs.py`/`patch/ocarina_pickup.py`, their palette consumers,
  `patch/__init__.py:227–258,401–445`, `pack/source.py:299–340`, and world/song/
  ocarina/floor composition tests. Preserve song effects and token donor contracts.
- L/Q's **direct proposed edits** are `patch/scene_handoff.py:425–465`,
  `patch/scene_handoffs.toml:121–164`, and `tests/test_scene_handoff.py` /
  `tests/test_scene_handoff_dump.py`; W13 need not change these. There is not
  yet a necessary same-function code conflict.
- **Shared integration/possible edit overlap:** `patch/__init__.py` if receipt
  composition/admission changes, `pack/source.py` if required resources move,
  and `patch/getitem.py` if the canonical get-model API/ownership changes.
  Both consume the same Time/Fairy canonical packs and animation/ActorInfo
  resources (`getitem.py:108–146,180–193`); the generated world pack is distinct.
  Both must preserve `patch/ocarina.py`'s keep-Time behavior and its native
  GetInEvent target (`:19–25`), plus `tests/test_getitem_ocarina_dump.py` /
  `tests/test_ocarina.py` coverage. These are shared dependencies to qualify,
  not a claim that both bounded changes must edit every listed module.
- If retiring the old builder module, preserve/relocate its **specialized**
  floor receipt (`patch/ocarina_pickup.py:279–366`): normal/WithoutPlayer
  own-add then the established ocarina by-name activation, before keep-Time
  (`patch/__init__.py:401–417`). That workaround is not a generic grant recipe.
  L/Q's `Dm_SY_GetInEvent.GetInEvent_NotTurn_NotNpc` already performs a by-name
  receipt (the played frog precedent is `patch/gifts.py:444–449`); do not copy
  the floor activation add into it or double its grant/heart handling.

**Recommended sequence, awaiting Claude/ownership confirmation:** today's
private Hammer batch2 first; then P1 shared-builder migration with explicit2.2
baseline/difference ledger and W13 roof result/disposition; then rebase the
still-unimplemented L/Q presentation change onto that merged resource contract.
Do not wait for all six phases, and do not require Fairy roof success to permit
a separately qualified Fairy NPC get: a roof failure keeps only its existing
floor exception. Neither plan may overwrite today's played artifacts/profiles.

L/Q keeps the proposed serial full receipts: QT **Time, then Scrub Business
Seed**, with cleanup between and source histories/callback after both; QF
**Fairy, then Red Rupee(+20)**. Do not re-enter the native lesson after the
first instrument arrives. W13 does not qualify these new held presentations;
they still need their own fresh written/load/play proof after approval.

Documentation only: read spec/main/records and existing proof, no code, native
probe, test, gate, generation, boot or Bender contact. LSP references were
unavailable (no Python language server); file seams above are static source
evidence, not a claimed language-server reference inventory.
