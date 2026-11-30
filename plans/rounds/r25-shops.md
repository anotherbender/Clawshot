# Round 25 shops — cs25g

Branch `r25/shops`; research base `0203456e40af39dbce0b59cefd177145ce978a0d`;
model `openai-codex/gpt-6.1-sol`; 2026-11-30. Research only: no product, setting, fill,
logic or runtime edits. No gates, tests, sweeps, seed generation or game launches.

Status: **READY (merge), documentation only.** No arbitrary-item admission or play-held
packet accompanies this report. Open product questions below do not block merging research.

## Decision boundary

**Native shop goods work today; arbitrary items on shelves are not supported today.**
This is not evidence that arbitrary shelves require a runtime hook. RomFS actor/model,
registry and event-flow edits offer a research path, but neither a different `GoodsList.Actor`
nor a model-only event prop is a working shop implementation. D21 stays in force.

Evidence classes below: **CODE** = current implementation; **DUMP** = native resource
contract, not a played result; **PLAYED** = the named historical human observation;
**INFERENCE** = proposed behavior still requiring a game check. No new play is claimed.

Read: AGENTS, README, CONTRIBUTING, architecture, orchestration, game-data/world-format
plans, decisions, roadmap and r25 overview; r22 shops/merchants, r23 overview and tunic-model
record, r24 overview and the shop-relevant PR43 record. There is no r23-shops or r24-shops
track file in this checkout: the merchant work is recorded in r22-merchants and its r23 merge
in r23-overview. sloperinaGZ's GPL `docs/FINDINGS.md`, private mirror
`work/refs/sloperina-FINDINGS.md`, sections 1 (typed/saved GameData, equipment and save layout)
and 2 (game files), was read before native tracing; facts only, no copied code. No OoTR/SoH
source or personal-playthrough placements were read.

## 1. Today's scope

### Shelves, goods and prices

`src/clawshot/data/shops.toml` identifies **128 physical shelf records, 72 logical slots**:
eight ordinary shops with eight slots each, plus eight unchanged Mask Shop loans. Index 0
is a real slot; old section 5's seven-slot count is superseded by section 17 of
`plans/03-game-data.md`. Age, Alternative and Kokiri short-stock copies share the logical
placement, not an invented extra reward. Stable identity remains `(Banc file, actor Hash)`.

The following are native slot order 1–8 and undiscounted prices, not a seed's placements.
Kokiri's independent cheap-shield default changes an actual Deku Shield there to 10.

| Shop / accessible era | Native shelves, in order (`item:rupees`) |
|---|---|
| Kokiri / child and adult | Heart:5; Seeds10:15; Nuts5:20; Nuts10:30; Seeds30:30; Sticks5:40; Deku Shield:40; Stick1:10 |
| Goron City / child and adult | Heart:5; Red Potion:30; Bug:30; Goron Tunic:600; Bombs5:25; Bombs10:45; Bombs20:80; Bombs30:110 |
| Market Bazaar / child | Heart:5; Magic Jar:10; Seeds10:15; Arrows10:20; Bombs5:35; Nuts5:20; Hylian Shield:80; Stick1:10 |
| Kakariko Bazaar / adult | Same native goods/prices as Market Bazaar |
| Market Potion / child | Red Potion:30; Green Potion:30; Half Milk:20; Fairy:50; Blue Fire:200; Poe:200; Bug:30; Fish:50 |
| Kakariko Potion / adult | Same native goods/prices as Market Potion |
| Market Bombchu / child | Bombchus1:15; 3:45; 5:75; 8:120; 10:140; 15:210; 20:240; 30:300 |
| Zora / child and adult | Red Potion:30; Green Potion:30; Bug:30; Zora Tunic:600; Arrows10:20; Arrows30:50; Fish:30; Arrows50:70 |

The production palette is **35 native sale variants + eight equal-quantity ammo aliases**:
Deku/Hylian Shields, Goron/Zora Tunics; heart and magic recovery; nuts5/10, sticks1/5,
seeds10/30, arrows10/30/50, bombs5/10/20/30, Bombchus1/3/5/8/10/15/20/30; Red/Green
Potion, Half Milk, Fairy, Blue Fire, Poe, Bug and Fish refills. The aliases are Arrows10/30,
Bombs5/10/20 and Bombchus5/10/20. They do not create extra item kinds or extra stock.
The masks are not an ordinary-sale palette. Canonical tunic chest/gift actors now use
`Obj_Armor_*`; shelves independently continue using `Shop_Armor_*` (r23-r07-tunic-model).

`docs/settings.md`'s Shop row and price section agree with the implementation:

- `--shuffle Shop`: selected ordinary shelves only; `--shop-slots 0..8` (default 8)
  selects the first N native indices in every ordinary shop, across every physical copy.
- `--shop-prices vanilla`: preserve destination slot price, not the incoming actor's base
  price. `affordable`: exactly 10 for selected shelves; clears conditional discounts.
- `--cheap-deku-shield` defaults on; `--no-cheap-deku-shield` disables that independent
  Kokiri-only rule, which also applies with no Shop shuffle or zero selected shelves.
- Native price = `PouchActorInfo.BuyingPrice + GoodsList.PriceOffset`, with conditional
  offsets retained in vanilla mode. Market's native Hylian discount is 20 after
  `Npc_Hylia_Soldier_003_GateOpen`. Wallets hold 200/500/1000; 600 requires the top tier.
- Slot release gates survive swaps: five Kokiri slots wait for post-Mido state; Bombchu
  stock and Market Bazaar's bomb slot retain Dodongo's gate; potion slot5 retains prior
  Blue Fire acquisition. Selected Blue Fire has an additional potion-seller gate, so its
  palette restricts it to potion slot5 or non-potion shelves. Child tunic sales remain refused.
- Bottle contents refill an existing empty usable bottle, not a new container. Seeds/arrows
  retain native container checks; Bombchu usability needs the Bomb Bag, even though payment
  without a bag can succeed. Full health/ammo and already-owned equipment can refuse purchases.

CODE: `patch/shops.py:115-191,227-322`, `settings.py:38-53`, `world/shops.py:13-98`,
`data/shops.toml:1541-1883`; DUMP/history: `03-game-data.md` sections17,24,34.
PLAYED scope: native swaps/purchases/restock (r5 overview), Castle Town nested-allocation
repair and native refills (r6-shopfix), Kokiri 10-rupee shield/nuts and restock (R6-PRICES).
These observations do not certify every item/seller/age combination or partial-shelf setting.

### Merchants are not shelves

With Gift on, Medigoron (200), Granny (100) and the Wasteland carpet seller (90) each sell
one shuffled gift once, then use their original services: replacement Knife after breakage,
Blue Potion into an empty bottle, and Bombchus respectively. Declining gives nothing; the
private completion flag survives Continue. Granny's plain potion pool contribution becomes
Rupees (5), not a fixed five-rupee reward at Granny. No wallet upgrade is needed for 200.
Carpet access retains the Fortress-side Hover Boots/Longshot route or the existing opt-in
crossing trick; a noclip approach did not play that route. Four v3 rows passed on Longshot
3.2.0, 2026-11-27; merge `a4d474b` is recorded in r23-overview. The merchant saved-transaction
pattern is useful precedent, not proof that `DisplayShop` has the same contract.
Sources: r22-merchants' final sections; `docs/settings.md:320-338`.

## 2. What changing a shelf actually changes

### Display, sale and text are distinct contracts

`patch_shelves` replaces Banc `Gyaml`, retaining shelf Hash, seller links, position and
`ShopItemIndex`. Quantity boards are replaced/removed with bundle size; sold-out boards stay.
`patch_goods` separately replaces the linked seller's `ShopRef` → ShopParam →
`GoodsList[index].Actor`, calculating a matching price offset. It preserves release/stock
fields. Seller-specific offer/refusal text is distinct from the selected actor's item name,
description and get message. A correct-looking model does not prove the selected pouch item.

**PLAYED counterexample:** the round5 experiment retained a Deku Shield display and changed
only `GoodsList.Actor` to `Item_Boomerang`; the shelf still sold the Deku Shield (D21).
That establishes failure of this stand-in construction, not the engine's exact identity
resolution algorithm and not impossibility of a purpose-built Shop actor.

Model-only PR43 containers deliberately remove pouch, actor-name, game-parameter and AI
components (`patch/containers.py:39-46`); they cannot be substituted for functional shelves.
Their registry/model grafting is a presentation precedent only. A shelf must retain shop
selection behavior and route the *canonical reward* through checks, price, payment and grant.

### Native actor/model measurement

A read-only probe of the current dump resolved the two pack closures:

- `Pack/Actor/Shop_Weapon_Shield_Deku.pack.zs` has 26 closure members, effective
  `AIInfoRef`/`BlackboardRef`/`PhysicsRef` for `Shop_Item_Base`, `Item_Shop` ASInfo,
  a shelf position calculator and an `AlwaysRespawn` ActorGameDataSetting reference.
  Its ModelInfo member names project/model `Weapon_Shield_Deku`; PouchContent points
  to canonical `Weapon_Shield_Deku`, not the shop actor spelling. Its game-parameter
  table includes equipment and shop PriceParam references. Its PouchActorInfo row is
  `Equipment` / `Shield` / `Large`, base price40.
- `Pack/Actor/Item_Boomerang.pack.zs` has 14 closure members, no effective shop AI,
  blackboard or position calculator, dummy physics and the `PouchContent` event performer.
  Its own ModelInfo names project/model `Item_Boomerang`; PouchContent points to
  `Item_Boomerang`; its parameter table describes assignability/weapon behavior, not a
  shop price. Its PouchActorInfo row is `Item` / `Material` / `Large`, with no BuyingPrice.

Thus changing only the model does not change canonical pouch/equipment identity, and
placing the raw Boomerang actor does not supply the native shelf behavior. A custom shelf
can reuse the existing Boomerang model; selection behavior, pouch/name identity, category,
price metadata and row-level visual fields must agree. Whether an engine query accepts
that new category is still unproved. This is not a measured runtime impossibility.
ActorName and AlwaysRespawn references are external to these packs; this probe did not
invent their defaults. Artifacts: `E:/OOTRemake/work/r25-shops/actor-components-parent.txt`
and `clone-prerequisites-parent-final.txt`. Identifiers and conclusions only are recorded here.

### Purchase grant, category dispatch and the engine boundary

Current native decode: `Event/EventFlow/DisplayShop.bfevfl.zs` (547 events),
`Dm_SY_ShopGet.bfevfl.zs` (79), and `GetPouchContent.bfevfl.zs` (114).
Private reproducible probe: `work/r25-shops/inspect_transaction.py`; full private graphs
under `work/r25-shops/transaction-parent/`, summary `transaction-parent.txt`.

`Root_Buy` initializes shopping, resets the session's have-played-get flag (`Event48`),
opens the buy screen and waits for a selection. `Event318` asks
`Npc_EventStarter.EventQueryCheckShopSelectItemName`; the nine explicit results0–8
select native purchase paths. Cases2/3 test bullet bag/quiver (`Event299`/`Event320`);
case4 tests the Fire stone quest (`Event327`); case5 tests an empty bottle (`Event325`);
cases0/1/6/7/8 go to the native buy-result query. This is a specialized shop classifier,
not a switch over every PouchCategory in the item database. Its code/unknown-item return
value is not present in the event graph.

The ordinary large-get path visibly contains
`Dm_SY_ShopGet:ShopGet` (`Event65`) → show shelf (`Event354`) → add sold number
(`Event147`) → pay (`Event115`) → wait for counters → classify (`Event511`) →
`EventTriggerGetItemAtShop`. Cases0/1 use `Event123(IsGetEvent=true)` and the native
heart check; other listed cases use `Event543(IsGetEvent=false)`. Separate no-demo
paths use `Event268`/`Event171` (`EventTriggerShopItemPutInPouch`), sold-number actions,
and ordinary or bottled get completion. Bottle payment `Event127` leads to
`EventTriggerGetBottleItemAtShop` (`Event133`); the refill is not a generic item gift.
The action internals are opaque: these names/order do not establish what a new shop
wrapper would receive, nor an atomic rollback on a new category's failed grant.

`Dm_SY_ShopGet/Event72` copies `Shop_SelectItemName` into `UI_MessageTargetActorName`;
`Event71` calls `GetPouchContent:OpenGetWindow`. The demo queries the selected item's
get type and branches for bottles. It does not call the general
`GetPouchContentByActorName` inventory-grant entry. Therefore native item-get model/text
support is useful but insufficient evidence that the separate seller action grants that
item. Native `GetPouchContent` has specialized token, heart and other receipts; those
cannot be assumed to run from the shop window alone.

**For a key item, song, ocarina, heart piece, trade item or token today:** fill rejects
the non-native Shop assignment (`fill.allowed:407-412`); the production writer also rejects
its missing display (`shops.patch_step:303-305`). A raw Banc substitution lacks the native
shop behavior measured above. A GoodsList-only stand-in fails the played Boomerang case.
For a genuinely new functional Shop wrapper, the native classifier/buy/get query results
are **unknown** for every one of these families; no event-graph default guarantees delivery.
The feasibility table separates the extra known family contracts from that shared unknown,
rather than asserting six unplayed failures or six working generic purchases.

### Stock and permanent collection

The current GameData schema records `Shop_SelectItemName` as unsaved String64
(reset8, save index-1) and `Shop_IsUpdatableStockNumDisplay` as an unsaved Bool
(reset8, index-1). They are session/UI data, not permanent collection. The shield
selection/tutorial Bool `KokiriForest_Shop_SelectActor_Shield_Deku` is saved
(reset9, index0), but r22 shows it can be set by a refusal as well as a successful
adult confirm. It is not a reliable purchase-completion bit.

Current shelf transforms add no permanent collection flag. The native shop actions check
stock, add sold counts and refresh boards; most native stock is unlimited (`StockNum=-1`,
including Bombchu shelves). Native shelf restock has human evidence. Neither a shelf Hash
nor an `IsGet.<reward>` flag is a valid new per-location completion record: the first lacks
an audited permanent shelf contract, and the second conflates another source of that item.
A once-only progression shelf needs its own saved source identity shared across the logical
slot's physical copies, plus UI/board behavior on return and Continue. Merely setting
`StockNum=1` is not a demonstrated permanent saved check.

### Potion-shop shield: no established cause

Kareem's original 0.2.6 report remains ground truth: adult Kakariko Potion Item3 (index2),
never-owned Deku Shield, Mirror equipped/Hylian owned, daytime English, enough rupees at10;
selection produced no prompt, while Goron City sold it. The cause is **unknown**, not fixed.

r22-shops' final controls on Longshot 3.2.0 sold that shield without a potion change,
including never-owned history, Mirror equipped, and a copied historical output with no bottle
ever acquired. Another unpatched control sold both tunics too. Missing seller labels therefore
are not a proven explanation. The proposed message fill remains unmerged; its child partial-nut
sale/refusal was played only with that held candidate. Do not advertise it as today's fix.

Two bounded leads remain: `DisplayShop/Event216`'s sold-out switch has cases1/2 but no case0;
`Event560` requests first refusal `Shop_33`, missing from both compared potion tables.
The opaque query result at the original failure was not captured. r22 explicitly closed the
hunt; no new reproduction packet is proposed here. README Known issues' warning stays valid.
This blocks a blanket seller-compatibility claim, not all shop research or a proven shield fix.

## 3. Feasibility by item family

“Needs a display model” below means a functional Shop wrapper using an existing game's model
and synchronized lookup metadata; it does **not** mean drawing new art. Every new non-native
row is INFERENCE until its actual purchase is played. There is no evidence of a universal
native fallback granting these families from arbitrary shelves.

| Family | Assessment | Evidence / additional boundary |
|---|---|---|
| Native shields, tunics, ammo and refills | **Works today**, within the existing palette | Current CODE and played swaps; native refusal/release/container rules remain. Potion shield warning is unresolved, not a universal inability to sell equipment. |
| Fixed ordinary key equipment: Boomerang, Hammer, boots, Lens, spells/arrows | **Needs a display model** and purchase-route qualification | Native item/get models exist; D21 disproves GoodsList-only stand-ins. Gift/chest grants do not certify shop selection/grant. Preserve native equip/use age rules; ownership need not equal usability. |
| Heart Piece / Container | **Needs a display model; needs a grant change if native shop route skips the heart receipt** | Native heart models exist; `Shop_Heart` is recovery, not a Piece/Container. Fourth-piece conversion, MaxLife, immediate healing and repeat prevention must be checked, not inferred from the shelf's appearance. |
| Gold Skulltula token | **Needs a display model and once-only grant contract** | Native token/grant exists, but native refilling stock cannot mint unlimited source tokens. Verify actual token count, not only IsGet; retain Token pool/bridge rules. |
| Songs | **Needs a display model and grant-route qualification** | Current Shop palette excludes every song; songs-anywhere does not override it. Effective song models/effects are built by `patch/songs`, not native Shop displays. Learning/usable song and no scene/lesson handoff must be proved. |
| Fairy / Time Ocarina | **Needs a display model and ocarina-aware grant path** | Current Shop palette excludes both. Use mandatory effective get models, not raw native fallback; preserve Time selection when Fairy is bought later, live use and Continue. `PlayerStatus.EquipOcarina`, not IsGet, is the active instrument. |
| Progressive copies | **Needs a grant change**, plus Shop display | Copies are explicitly Chest-only (`04-world-format.md`, `fill.allowed`, progressive destination policy). Must resolve tier before quote/get/grant without consuming a purchase on a failed tier; reusing a base-item visual does not implement progression. |
| Fixed capacity upgrades | **Needs a display model and capacity-grant qualification** | Played chest/token capacity receipts are source-specific. Generic “owned” or bag links do not prove capacity/refill behavior; distinguish fixed tiers from progressive copies. |
| Dungeon small/boss keys, maps and compasses | **Needs a grant change**, plus Shop display | `patch/keys.py:1-7,76-135`: target-bound saved dungeon counters/flags, not generic pouch ownership. Shelf is usually outside target dungeon; must retain dungeon attribution, indicator/text, door spending and Continue. |
| Empty bottles / bottled item gifts | **Needs a display model and distinct container grant path** | Existing Shop_Bottle actors refill, never give a bottle. Do not copy their empty-bottle prerequisite onto a first bottle reward. Verify bottle-slot addition versus content replacement. |
| Adult/child trade items, timed variants, masks | **Out of reach for safe admission today**, not proved runtime-impossible | Shared displayed trade cell and story/timer/consumption contracts remain held; native mask loans use a different system. A correct shop model cannot remove those safety holds. Coordinate with r25-trade rather than widening its scope here. |
| Gerudo Card, dungeon rewards and Master Sword | **Out of reach under current placement policy** | Card hand-over owns Fortress story advancement (D39); rewards are nine-slot-only; Master Sword is Chest-only with its pedestal/time-travel contract. Selling an inventory flag alone is not their full behavior. |

## 4. Minimal design, not a product decision

Proposed by cs25g; no setting or admission is implemented.

1. **Patch:** keep native-repeat shelves unchanged. Introduce a small allowlist of dedicated
   shop wrappers, one per audited reward model/identity. Clone a native Shop behavior donor,
   graft only appropriate effective visual components, and provide coherent ActorInfo,
   GameActorInfo and pouch/name metadata. Change Banc and GoodsList together; reuse the
   composed writer/size-table path. New inputs enter `pack/resources.toml`; same-shape-only
   `shops.member_growth` cannot silently accept new parsed ShopParam structures.
   New member paths must be wrapper-owned: native components can be cached by path, so
   modifying a shared ModelInfo to fix one shelf can change other actors. Preserve explicit
   native `GetType`/`PouchGetType` where the chosen grant requires the Large receipt; never
   rely on a generated pickup's Small default (round25 rule p).
2. **Transactions:** prove a plain fixed item first, then add a source-bound saved Bool for
   once-only rewards. Check it before offer/grant; preserve cancel, poverty and capacity
   refusal; grant and charge exactly once on success; persist completion only after the
   successful transaction. Keep old repeat services separate. No normal get window inside
   a scene/fade/NPC reaction: use native shop handover or a silent native pouch action.
   Do not claim the three merchant gift writers automatically cover this different flow.
3. **Fill:** retain one logical check per slot and a data capability palette; route every
   fill stage, swap, filler and external placement through the same `allowed` rule. Add
   audited Shop destinations to family holds only where their source-specific grant exists.
   Preserve songs mode, ammo screens, dungeon target restrictions and excluded locations.
   Selecting only Shop cannot invent a Boomerang donor; its source kind must also join
   the pool. An eventual option defaults to today's native-only behavior, and unsupported
   families fail validation rather than silently using a stand-in or weakening a hold.
4. **Pool capacity:** today's 64 ordinary native entries contain **59 Shop-only Buy stock
   entries and five actual equipment entries** (Deku Shield, two Hylian Shields, two tunics).
   Enlarging the palette alone can replace at most five stock positions with flexible items;
   it cannot yield arbitrary quantities of majors in shops. Preserve the refill reserve in
   the ordered fill stages. Replacing Buy entries with other junk or splitting repeat stock
   from once-only checks is a separate maintainer product call, not an implementation shortcut.
5. **Logic:** quote and access use the same effective rupee price and 200/500/1000 wallets.
   Keep original shop/slot release and era restrictions. Apply incoming reward's *purchase*
   prerequisites only where the native path really checks them (not blanket adult ownership).
   A once-only check gives its actual item; repeat supplies continue to mean refill access.
   Do not loosen a Blue Fire/bomb/story gate without its trigger chain or a played row.

**Maintainer questions:** should major-item shelves replace repeat stock, or use only today's
five flexible equipment positions? After the first major purchase, should a shelf stay sold out
or restore a specific native repeat service? Which item families should be admitted first?
Recommendation: one fixed-equipment feasibility row first; keep current behavior/defaults and
all trade, reward, progressive and dungeon holds until their individual contracts are proved.

### Principal risks

- **Wrong reward with a plausible model:** the played D21 mismatch is the concrete
  counterexample. Selection, quote, canonical pouch target and grant must be checked together.
- **Silent refusal:** category, stock and capacity queries are engine-owned; the potion
  report demonstrates why static labels cannot be promoted to a cause or universal fix.
- **Repeat progression / false completion:** unlimited or resetting stock is not one source
  collected once; reward ownership cannot distinguish two sources of the same item.
- **Broken source/story state:** moving a vanilla item early can skip that source's native
  branch. Before admitting it, audit the source's own-item predicates and continuation writes,
  not only the new shop receipt. Card, trade and pedestal holds are not display bugs.
- **Resource allocation / input omission:** r6's Castle Town failure was repaired by sizing
  the embedded ShopParam as well as its pack. New actor components, rows and event preloads
  need their own measured sizing/input closure; a startup-only pass does not cover the shop.
- **Fill starvation / economy:** the59 refill reserve and chest-only/progressive/dungeon
  stages remain real constraints. Wallet capacity is not a proof the player can earn every
  cumulative rupee fee; keep the existing price policy unless maintainers choose otherwise.

### Private prototype disposition

No prototype mod or launcher is staged. The cheap historical GoodsList-only construction
already failed in play; repeating it adds no evidence. A meaningful new prototype needs
functional Shop behavior plus aligned canonical identity, registry rows, messages and the
category-sensitive transaction path. Replacing the canonical Boomerang pack globally with
shop behavior would also change non-shop handovers; it is not a safe one-shelf shortcut.
The first useful pilot is S1 below after that wrapper/dispatch design is implemented
privately, with a main control and qualified natural-save copy. No fake display-only
candidate, speculative potion fix, filled-in play receipt or boot-ready claim is supplied.

## 5. Play needed before admission

All rows below are designs, **not staged or boot-checked packets**. Use Longshot 3.2.0.
Before staging, inspect the selected natural save's private copy for every item, source flag,
price and route prerequisite; disclose any unavoidable one documented edit applied to both
arms. Candidate required, same-packet main control shipped and optional to play. Claude owns
boot checks; never start the game or write a live save/seed from this track.

- **S1 fixed-equipment pilot, 5–8 minutes:** one reachable ordinary shelf selling a previously
  unowned Boomerang or Hammer for10. Main control keeps the native stock. Enter normally;
  inspect real model, selection name/description and price, decline (no debit/grant), accept
  once, verify inventory/use and exact debit, reselect, leave/re-enter, Save/Continue and
  verify no second grant. The save must actually permit use of the selected item at that age.
  A second source owning the item must not falsely mark this shelf complete. Failure to offer
  is a result to preserve, not a reason to repeat selection until it works.
- **S2 category boundaries, independent 5–10 minute sessions:** one heart at fourth-piece
  boundary (health/capacity/heal), one token (count+1 only), one song (learned and played),
  then each ocarina order (active instrument and immediate use/Continue). Never bundle these
  into an assumed generic grant pass. Existing native inventory/effective-model rules remain.
- **S3 target-aware grants, 8–12 minutes per independent session:** remote dungeon key/map/
  compass ownership, actual spending/opening or walked-in pause-map result, and Continue;
  progressive highest-tier/missing-weapon cases only after a separate grant design. No debug
  age change; natural adult saves or natural age travel only. No pause-map proof after teleport.
- **Seller coverage:** repeat the successful fixed-equipment path at a potion seller and a
  second ordinary seller before claiming a general implementation. Keep item/stock full,
  insufficient-money, child tunic and no-empty-bottle refusals intact; do not reopen r22's
  speculative potion fix as part of this row.

Every staged arm needs `mods: <changed resource> <- <that arm's path>` evidence plus actual
selection/grant/use/state results. A boot pass alone cannot prove shelf selection or payment.
Use the current Longshot launcher template, pin stable3.2.0, unset `HOS_FS_OVERLAY`, load
exactly one mod, use a private seed number and independent private users, and split at natural
breaks. A future product/fill/logic implementation would need the round's binding200/50/50
sweep, focused shared contracts, event registration and pack-input coverage before its gate;
none of those runs is authorized or claimed for this documentation research.

## Verification and remaining boundary

Read-only catalog measurement with Python `tomllib` confirmed 128/72/64/35/8 and the59/5
stock/equipment split above, including every native index0–7 and the listed prices. No game,
full suite, focused pytest, formatter, linter, sweep or seed-generation command was run.
The parent also decoded the three current native event graphs and resolved the two actor
closures/components read-only. Probe setup printed three causes before correcting them:
a literal shell `\\n`, an absent engine-default PouchContent parent, and external ActorName
references not embedded in the pack. The final component report explicitly records only
declared local fields and external references, not fabricated inherited defaults.
No game data, decoded resources, saves or logs are added to the repository. The only intended
repository deliverable is this round file. Arbitrary-item shop support remains unplayed and
unimplemented; no destination hold is lifted by this report.
