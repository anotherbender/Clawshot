# Adult Fairy Ocarina — FAIRY-ADULT

**Decision: count either held ocarina for ordinary playing at either age.** Kareem, via Claude, 2026-12-01. A learned song and the source's other requirements are still needed. This is not a new setting or a game patch. Individual note shuffle remains unsupported (`world/rules.py`); the port's note predicates are unchanged.

**PLAYED by Kareem, 2026-12-01:** “Plays the Fairy fine without needing to equip, Sun Song works”. Screenshot: adult Link holding the tan Fairy Ocarina, “You played the Sun's Song!”. Unmodified game, private copy of the 17 November adult Market backup. Adult with Fairy but no Time is not reachable in unmodified progression; a seed with early age access can create it. The control simulated that inventory, not a natural vanilla route. cs25a's readback of `20261201-233912-889806` (log lines 13, 2238, 2240, 2244; selected slot 05 and newer autosave 00) found no mods, adult Market, Fairy stock 1, Time stock 0, Sun owned. Fairy was already selected: no *manual* equip step, not proof of equipping it from an empty shortcut. Adult Fairy Minuet lesson had separately passed on 2026-11-20. Applying the shared instrument rule to other learned melodies is the requested inference, not twelve new play results.

## What changed

- Removed the three remake overrides in `data/world/remake/age_ocarina.toml`. The pinned port in `data/world/helpers.toml` already implements the desired `can_play`, `can_play_ocarina` and `can_play_item`. No duplicated or always-true override. Notes, disabled trick settings, lesson admission, age travel, item grants and native equip selection are unchanged.
- The tracker already reads each ocarina's **stock** (`tracker/state.py`), maps its fixed tier to a specific item (`data/tracker_logic.toml`), then searches the same compiled world (`tracker/logic.py`). Fairy supplies tier 1, never tier 2. No tracker-only rule or save migration. Removed the separate false Fairy entry in the first-frontier wrong-age pickup warning; it never controlled fill or permissions. Other items' warnings are unchanged.
- Updated player help and logic/tracker docs. Added or changed discriminating regressions for adult Mido, Storms, Sun's day/night shortcut, safe warp arrivals, indoor escape, tracker save inventory and wrong-age pickup reporting. No game data or new public settings.

## What the native fields mean — and what not to change

**Checked in the dump:** build `e0f3ccfa`, `UI/Pouch/PouchTable/PouchTable.game__ui__PouchTable.bgyml`, `OcarinaArray` actor variants. Each actor has its own `IsUsableChild` and `IsUsableAdult` pause-cell metadata; an omitted bit defaults to false, not to another variant's value. Fairy sets child true and **omits** adult; Time sets both true. These bits describe UI availability. They are not an ordinary-song execution test. For native default/reader evidence see [r9 item-bar audit](r9-itembar.md#every-ordinary-button-item-family); the ocarina has a separate shortcut, not an ordinary ZR item button.

| Other rows with Fairy's effective age bits | Complete carrier list (excluding Fairy itself) |
|---|---|
| Same spelling: `IsUsableChild: true`, no `IsUsableAdult` | `Item_DekuStick`, `Weapon_Range_SlingShot`, `Item_Boomerang`, `Item_MagicBean`, `Item_ZeldaLetter`, `Item_AlarmCucco` (Chicken), `Item_WeirdEgg`, `Item_DekuSeed`, `Armor_Child_Gauntlet_Goron` (Bracelet). |
| Same effective bits, **explicit** adult false | `Weapon_Sword_Kokiri`, `Weapon_Shield_Deku`, `Obj_Armor_Child_Normal`. |

**Other direct rule citations, unchanged:** `world/world.toml`'s `adult_sword` uses sword metadata alongside other evidence. `world/remake/master_sword.toml` explicitly cites the Kokiri Sword age bit in these 31 helper sources:

- `can_cut_shrubs`, `can_stun_deku`, `can_mow_the_lawn`, `can_jumpslash`;
- `can_kill_` + `armos`, `stinger`, `tektite`, `skulltula`, `wolfos`, `redead`, `keese`, `keese_stationary`, `scrub`, `green_bubble`, `floormaster`, `wallmaster`, `like_like`, `lizalfos`, `lizalfos_with_bombs`, `dinolfos`, `withered_deku_baba`, `dodongo`, `dodongo_with_bomb_flower`, `gohma_larva`, `baby_dodongo`, `stalfos`, `iron_knuckle`, `guay`, `flare_dancer`, `torch_slug`, `freezard`.

`adult_weapon` and other consumers inherit their sword restriction. The port's `_is_child_item`, `_is_adult_item`, `_is_magic_arrow` and `can_use` are explicit item lists/logic, not native table readers. Child/adult trade windows, child planting, ammunition, bracelet strength and native get/selection are separate questions. The non-Fairy pickup report in `data/itembar.toml` intentionally still uses the UI age bits as a **precaution**, not as played evidence. `remake/gifts.toml` refers to presentation order within a shared trade cell, not the age bits. No weapon, trade, bean, shield, bracelet or other equipment rule was relaxed.

## Guards: what a Fairy-only adult can and cannot bypass

| Consumer | Assessment |
|---|---|
| Closed Door of Time and dungeon reward variant | Safe: both check Time ownership `(Ocarina, 2)` independently of `can_play(Song_of_Time)`, plus stones and `Met Child Zelda`. Fairy alone cannot open the closed Door. The closed pre-pull/child-return kit retains tier 2. |
| Early Door modes | Safe: Song-only already allows either ocarina with learned Time song. Open does not require music. Both keep the Impa send-off and Field Owl Arrival clock latch. Playing does not synthesize those events or a route back to child. |
| Song of Time | Instrument ownership is not song ownership, lesson completion, moat access or the Door event. Ordinary Time blocks/puzzles can now count **held Fairy + learned song** as adult; room, age, notes and other prerequisites still apply. This is an instrument inference, not an adult-Fairy play of every block. |
| Day/night fix `6d3c0030` | Keep `Compiler._time_of_day`: with `ensure_tod_access` enabled it compiles `can_play(Suns_Song)`, not raw possession. Reached time still suffices; opposite time needs playable Sun (including notes). Dampé's special window still requires reached night. With enforcement off, the existing time shortcuts remain unconditional. The separate actual-seed entrance validation is untouched. |
| Warp escape | Bolero's safe arrival still needs a usable Hookshot or one of Minuet/Serenade/Nocturne/Prelude already playable. Colossus needs one of those four. An indoor escape still needs a verified route home with current gear. No self-rescue by the landing's reward, no assumed Farore point, new walking edge or new safe destination. The newly credited case is a held safe song with Fairy as adult; playing each warp in that state was not part of FAIRY-ADULT. |
| Mido, Storms grottos and other song checks | They should open for the learned melody and either instrument, not a bare instrument. Their non-musical requirements and native story checks stay intact. |

`patch/door.py`'s owned-stone Door checks `IsGet.Item_Ocarina_Time` independently; the port's `oot_sot` / `stones_oot_sot` predicates also require tier 2. `patch/door_stage.py` keeps the early-mode story latch, and the fill/search still prove the first adult return without borrowing optional child items. The moat song remains a child story/lesson check; Dampé's race still requires Hookshot for the windmill exit, not Song of Time. Scarecrow and Distant Scarecrow still need the song and the correct grapple tier. None is a grant made by the new instrument rule.

## What to compare in Claude's sweep (predictions, not results)

Compare identical recipe and seed against `109d8cbc`, not a changed batch. At fixed inventory and placements this edit only adds an adult capability; it cannot remove a previously reachable check. A fresh fill need not be monotonic: when a candidate or a return witness changes, later placements and sphere numbers can move either way. Check beatability, child return and trap audits separately from comparing spoilers. No exact moved count predicted.

| Recipe | Expected comparison |
|---|---|
| Defaults, native or paired | Closed Door forces Time before normal adult progression; expect no final placement or sphere movement. No source or pool changed. Paired's enforced time-of-day should be masked by Time ownership. |
| Recommended, native or paired | Also closed Door, even with shuffled gifts. Expect unchanged realized adult progression from this rule; check for possible assumed-fill differences rather than promising identical spoilers. The separate Fairy pickup warning can disappear even when placements match. |
| Broad, native | Open Door, songs anywhere. A Fairy-only adult with an appropriate song may reach Mido, Storms checks or a warp/escape sooner. Earlier checks, different return witnesses and cascading fill moves are plausible, not guaranteed. Public native rules don't enforce the opposite-time shortcut here. |
| Broad, paired Forest/Fire | Same exposure plus paired `ensure_tod_access`: Sun + Fairy can supply opposite time; a verified escape song can qualify the Crater approach. Compare early spheres and return witnesses on the **same numbered map**. No new map, pair, doorway or unconditional escape. |
| QoL / Broad with QoL switches | Same open-Door exposure as its Broad base. Skip/presentation options do not themselves grant either instrument or a song. Expect possible placement/sphere differences for the same reason, not a QoL-specific logic change. |

No new exhausted seeds or permanent lost checks expected from the instrument relaxation. This is not a sweep result, an entrance qualification or a promise that every former refusal becomes constructible.
