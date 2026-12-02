# Adult Fairy Ocarina — FAIRY-ADULT

**Ruling — Claude, 2026-12-02:** keep all nine [adult-Fairy response switches](#policy-nine-response-switches) **ON**, including responses not played. This is Claude's reading of Kareem's row 8 report, relayed back to Kareem so he can object. It is not a claim that Kareem tested every site. The closed Door of Time still requires the Ocarina of Time; no other age-equipment permission changes.

## Played evidence

**PLAYED by Kareem, 2026-12-01:** “Plays the Fairy fine without needing to equip, Sun Song works”. Unmodified game, Longshot 3.2.0, no mod or randomizer seed. Adult Link took out the **preselected** tan Fairy Ocarina in **Hyrule Field**, outdoors, with no Ocarina of Time, and played Sun's Song. The screenshot shows him holding the Fairy Ocarina and the recognition banner “You played the Sun's Song!”.

The save was a private copy of his natural 17 November adult Market backup, which originally owned both instruments. **Four fields were edited:** Time stock → 0, Time ownership → false, Time get-history → false, and the D-pad selection Time → Fairy. Fairy stock, ownership and history, Sun's Song and all other save bytes were untouched (`work/r26-ocarina-handover/rows/FAIRY-ADULT/PLAY.md`, `BOOT.md`, `baseline.json`). This is not a naturally never-owned-Time adult. An adult with Fairy but no Time is not reachable in unmodified progression; only a seed with early age access can create it. cs25a's readback of `20261201-233912-889806` (log lines 13, 2238, 2240, 2244; selected slot 05 and newer autosave 00) found no mods, adult Market, Fairy stock 1, Time stock 0, Sun owned. A boot readback establishes the starting state, not a successful use.

Row 7 establishes Sun's Song **recognition** in free play in Hyrule Field. It did not measure the clock or test equipping from an empty selector.

**Row 8 — PLAYED by Kareem, 2026-12-02, stock game, fresh private copy of the FAIRY-ADULT pin.** Claude requested Epona's Song in Hyrule Field, Song of Storms at an unopened hole, and Zelda's Lullaby at a Great Fairy. Kareem reported: “All songs played with their expected effects, perfect. Song of Time blocks have been pared down in the remake, not sure any remain to test. Fairy ocarina is working anyway.” The three requested responses count as played on his report. It does not establish that no Time blocks remain or that one moved.

Separate evidence, not FAIRY-ADULT:

- **Lesson.** Kareem's 2026-11-20 adult-Fairy Minuet control ([scene checks](r19-scenes.md)) played the native **lesson** and granted its reward. Lessons use their own learning input (`LearningOcarinaFollowExample`), not ordinary `can_play`, and a lesson is not a Minuet warp. Lesson admission in `remake/song_lessons.toml` rests on that dated receipt, independently of this round and of the switches below.
- **Issue #34 check13.** Adult Sun's Song with Fairy selected after a repeated Fairy receipt, with **Time also owned** ([check13](r18-equipment.md#check13-acceptance-and-combined-integration)).
- A first-ever adult Fairy pickup with an empty selector followed by play is not FAIRY-ADULT either. Native grant selection and the earlier adult chest receipt with Time owned support it; neither is that exact play (`r18-equipment.md` check13; `work/r18-issue34/findings.md:80–81`).

## Policy: nine response switches

The solver splits an adult's use of a learned song on Fairy by **response kind**. Nine one-line helpers in `data/world/world.toml`, all `"True"`, feed the overrides in `data/world/remake/adult_fairy_ocarina.toml`: the translated `can_play`, `can_play_ocarina`, `can_play_item`, `can_ride_epona` and gossip-fairy helpers, and the `ToT Entrance` Fairy event. Setting a helper to `"False"` requires the Ocarina of Time for that response as adult. Children, lesson admission and the closed Door's ordinary Time guard are unchanged either way.

`can_play(song)` selects the usual site response by melody name at compile time. An unclassified melody does not grant an adult-Fairy site response. Free play and the clock share a switch; riding uses the Epona switch. Gossip stones use `gossip_melody`: switching off a Lullaby puzzle need not switch off Lullaby at a gossip stone, or vice versa.

| Enabled switch | Evidence label | What was observed with an adult holding only Fairy |
|---|---|---|
| `adult_fairy_clock` | PLAYED | Row 7: Sun's Song recognized in Hyrule Field. No controlled clock reading; the solver also credits the day/night shortcut. |
| `adult_fairy_epona` | PLAYED | Row 8: Epona's Song in Hyrule Field, expected effect reported. Not a separate test of a race, cow or valley crossing. |
| `adult_fairy_storms` | PLAYED | Row 8: Song of Storms at an unopened grotto cover, expected effect reported. The Colossus oasis was not tested. |
| `adult_fairy_lullaby` | PLAYED | Row 8: Zelda's Lullaby at a Great Fairy, expected effect reported. Not a test of the waterfall, boat or other puzzles. |
| `adult_fairy_warp` | HEADLESS | PASS: Prelude from Hyrule Field arrived at the Temple pad; Minuet from **inside** the Temple arrived at the Meadow pad. `work/r26-fairy-probe/F-warp/log.txt:1–25` records both arrivals and Fairy stock 1 / Time stock 0. Not a playthrough of every escape. |
| `adult_fairy_time_block` | INFERRED, NOT PLAYED | Song of Time **recognition** was HEADLESS; no block response tested. Recognition is not a block moving or an altar opening. |
| `adult_fairy_scarecrow` | INFERRED, NOT PLAYED | Pierre's summon was not testable on the pin. The required grapple tier remains. |
| `adult_fairy_mido` | INFERRED, NOT PLAYED | Saria's Song moving adult Mido was not testable on the pin. |
| `adult_fairy_gossip` | INFERRED, NOT PLAYED | No gossip-stone fairy response reported. The row 8 Great Fairy fountain is a Lullaby site, not a gossip stone. |

The release review (`work/r26-review/adult-fairy-ocarina-review.md`) traces a shared melody input path. It found no second Time-ownership check in the native site flows. The generated owned-stones Door has its own explicit guard. In particular, the native warp dispatcher asks `EventQueryPlayerIsAbleWarp`; its implementation is opaque. Recognizing the right tune is not evidence that the engine permits the warp.

**Safety.** Warp dispatch, the escape checker and the first-return proof share `adult_fairy_warp`. Prelude and Minuet have headless arrival receipts, including one indoor departure. Other origins, destinations and restrictive game states remain inferred. For instance, an early-Door seed can count Prelude as the way out of the Colossus; that particular return was not tested. Defaults and Recommended require Time on the normal first pull.

Per-kind negative regressions: `tests/test_adult_fairy_policy.py`.

## What changed

**Branch versus main `800a4598`: 144 changed adult local rules** for a Fairy-only adult: 66 checks, 29 region-qualified events, 48 exits and one hint stone. Counted by distinct region and rule in Inventory A of `work/r26-review/adult-fairy-ocarina-review.md`. The nine switches preserve that reviewed behavior when all are on; row 8 changed the evidence, not a predicate. This is not a count of changed placements, downstream reachable checks or individually played sites.

- Removed the three remake overrides in `data/world/remake/age_ocarina.toml`; the pinned port in `data/world/helpers.toml` counts either instrument in `can_play`, `can_play_ocarina` and `can_play_item`. The review response routes those helpers through the nine switches above; all on keeps the either-instrument rule for every classified melody. Notes, disabled trick settings, lesson admission, age travel, item grants and native equip selection are unchanged.
- The tracker already reads each ocarina's **stock** (`tracker/state.py`), maps its fixed tier to a specific item (`data/tracker_logic.toml`), then searches the same compiled world (`tracker/logic.py`), switches included. Fairy supplies tier 1, never tier 2. No tracker-only rule or save migration. Removed the separate false Fairy entry in the first-frontier wrong-age pickup warning; it never controlled fill or permissions. Other items' warnings are unchanged.
- Player help, logic, settings and tracker docs distinguish Kareem's plays from headless evidence and inferred site responses. Focused regressions cover adult Mido, Storms, the clock shortcut, safe warp arrivals, indoor escape, tracker inventory and wrong-age pickup reporting.

## What the native fields mean — and what not to change

**Checked in the dump:** build `e0f3ccfa`, `UI/Pouch/PouchTable/PouchTable.game__ui__PouchTable.bgyml`, `OcarinaArray` actor variants. Each actor has its own `IsUsableChild` and `IsUsableAdult` pause-cell metadata. A missing age field reads false through the native property reader (`0x033a25a0..0x033a2660`; [r9 item-bar audit](r9-itembar.md#established-contracts), lines 23–25), not another variant's value. Fairy sets child true and **omits** adult; Time sets both true. These bits describe UI availability; they are not an execution test. FAIRY-ADULT played Sun's Song recognition despite Fairy's omitted adult bit. Independently, `world.toml`'s `dc_bomb_flower` rests on Kareem's played adult lift with the child-flagged Goron Bracelet, no adult gauntlets ([r22 strength inspection](r22-logic.md#authorized-played-save-strength-inspection)). The ocarina has a separate shortcut, not an ordinary ZR item button; [every ordinary button-item family](r9-itembar.md#every-ordinary-button-item-family) covers those buttons.

| Other rows with Fairy's effective age bits | Complete carrier list (excluding Fairy itself) |
|---|---|
| Same spelling: `IsUsableChild: true`, no `IsUsableAdult` | `Item_DekuStick`, `Weapon_Range_SlingShot`, `Item_Boomerang`, `Item_MagicBean`, `Item_ZeldaLetter`, `Item_AlarmCucco` (Chicken), `Item_WeirdEgg`, `Item_DekuSeed`, `Armor_Child_Gauntlet_Goron` (Bracelet). |
| Same effective bits, **explicit** adult false | `Weapon_Sword_Kokiri`, `Weapon_Shield_Deku`, `Obj_Armor_Child_Normal`. |

These are UI variants, not twelve gameplay tests. Only child Bow item-bar lock/reload recovery is game-confirmed (`generate/itembar.py:1–5`). **Adult Sticks, Slingshot and Boomerang jamming is Kareem's expectation, not PLAYED**; the strict rules and the precautionary pickup warnings follow his clarification. The old Save-and-Continue advice in `docs/settings.md` (wrong-age pickups) covers the fixed child Bow → Boomerang case; it does not show that other reverse-age locks cannot occur in a new save.

**Other direct rule citations, unchanged:** `world/world.toml`'s `adult_sword` uses sword metadata alongside other evidence. `world/remake/master_sword.toml` explicitly cites the Kokiri Sword age bit in these 31 helper sources:

- `can_cut_shrubs`, `can_stun_deku`, `can_mow_the_lawn`, `can_jumpslash`;
- `can_kill_` + `armos`, `stinger`, `tektite`, `skulltula`, `wolfos`, `redead`, `keese`, `keese_stationary`, `scrub`, `green_bubble`, `floormaster`, `wallmaster`, `like_like`, `lizalfos`, `lizalfos_with_bombs`, `dinolfos`, `withered_deku_baba`, `dodongo`, `dodongo_with_bomb_flower`, `gohma_larva`, `baby_dodongo`, `stalfos`, `iron_knuckle`, `guay`, `flare_dancer`, `torch_slug`, `freezard`.

`adult_weapon` and other consumers inherit their sword restriction. **Retained gear is not adult equipment:** Kareem distinguishes **retaining** a Kokiri Sword or Deku Shield after a forced boss-cutscene age change from **normally equipping** either as adult. The explicit false UI bits, `adult_sword` and `master_sword.toml:8–11` model normal equipment; “never arm a swordless adult” is a solver convention, not a played prohibition on retained gear. The world models no forced age change after a boss (`world/search.py` follows each exit at the same age), so no rule changes.

`remake/gifts.toml` **does** use the age bits. Its R13 note (lines 25–31) cites the trade-cell picker `0xa6ef20`: an adult shows the first owned **adult-usable** variant and a child the first owned variant usable at either age, not plain table order. `LW Trade Cojiro`, `ZD Trade Prescription` and `LH Trade Eyeball Frog` (lines 79–92) cite the adult-only usable trade variants and native hand-ins (`r13-item-grants/trade/REPORT.md` sections 3–4); their `is_adult` giver-age rules stay. The port's `_is_child_item`, `_is_adult_item`, `_is_magic_arrow` and `can_use` are explicit item lists/logic, not native table readers. Child/adult trade windows, child planting, ammunition, bracelet strength and native get/selection are separate questions. The non-Fairy pickup report in `data/itembar.toml` intentionally still uses the UI age bits as a **precaution**, not as played evidence. Removing Fairy's wrong-age warning is presentation for the D-pad instrument, not a placement permission. **No weapon, trade, bean, shield, bracelet or other equipment rule was relaxed.**

## Guards: what a Fairy-only adult can and cannot bypass

| Consumer | Assessment |
|---|---|
| Closed Door of Time and dungeon reward variant | Safe: both check Time ownership `(Ocarina, 2)` independently of `can_play(Song_of_Time)`, plus stones and `Met Child Zelda`. Fairy alone cannot open the closed Door. The closed pre-pull/child-return kit retains tier 2. No switch touches these. |
| Early Door modes | Song-only counts either ocarina and the learned Time song at either age, independently of `adult_fairy_time_block`: the returning adult traverses the Door the child opened, not a Time block. Open does not require music. Both retain the Impa send-off and Field Owl Arrival clock latch. |
| Song of Time blocks | With `adult_fairy_time_block` on, learned Song of Time and Fairy satisfy the adult instrument check at a block; notes and other site requirements still apply. Recognition was headless; no block response was played. Turning off only this switch requires Time at the block, not at the song-only altar. |
| Day/night fix `6d3c0030` | Keep `Compiler._time_of_day`: with `ensure_tod_access` enabled it compiles `can_play(Suns_Song)`, not raw possession. Reached time still suffices; opposite time needs playable Sun (including notes), and `adult_fairy_clock` decides whether adult Fairy supplies it. Dampé's special window still requires reached night. With enforcement off, the existing time shortcuts remain unconditional. The separate actual-seed entrance validation is untouched. |
| Warp escape | Bolero's arrival still needs a usable Hookshot or a safe song already playable; Colossus needs one of the four safe songs. No self-rescue with the landing's reward or an assumed Farore point. The two demonstrated warps support, but do not exhaustively verify, that escape policy. |
| Mido, Storms grottos and other song checks | While their switch is on they open for the learned melody and either instrument, not a bare instrument. Their non-musical requirements and native story checks stay intact. |

`patch/door.py`'s owned-stone Door checks `IsGet.Item_Ocarina_Time` independently; the port's `oot_sot` / `stones_oot_sot` predicates also require tier 2. `patch/door_stage.py` keeps the early-mode story latch, and the fill/search still prove the first adult return without borrowing optional child items. The moat song remains a child story/lesson check; Dampé's race still requires Hookshot for the windmill exit, not Song of Time. Scarecrow and Distant Scarecrow still need the song and the correct grapple tier. None is a grant made by the new instrument rule.

## Historical references (not the current contract)

These dated records describe the deleted Time-only adult rule and stay as written, apart from the noted cross-references:

- `plans/03-game-data.md` section 41 (“Door modes and instrument ages”): the earlier-Door tier-2 override in every Door mode. Marked historical, pointing here.
- `rounds/r10-agetravel.md:65–68`, `rounds/r18-logic.md:52–55`, `rounds/r18-story.md:162`: the original UI-derived adult exclusion.
- `rounds/r24-pr43.md:80`: a diagnostic run under `age_ocarina.toml`.
- `rounds/r25-audit.md:110` and L3 (`:209`, `:360`): the stale-reason finding that led here. Each now points here; `:110` notes the file's removal.
- `rounds/r25-entrances.md` S3 and its sweep interpretation (“adult Fairy-only Sun's Song”): the then-current opposite-time rule, in which adult Fairy-only gave no shortcut. S3 now carries a then-current note; `adult_fairy_clock` governs that case.

## What to compare in Claude's sweep (predictions, not results)

Compare identical recipe and seed against **`800a4598`**, the actual merge base, not a changed batch; `109d8cbc` includes unrelated changes. The review generated no comparison seeds. With all nine switches on, at fixed inventory and placements this edit only adds an adult capability; it cannot remove a previously reachable check. A fresh fill need not be monotonic: when a candidate or a return witness changes, later placements and sphere numbers can move either way. Check beatability, child return and trap audits separately from comparing spoilers. No exact moved count predicted. A switch turned off removes only its own response's new admissions.

| Recipe | Expected comparison |
|---|---|
| Defaults, native or paired | Closed Door forces Time before normal adult progression; expect no final placement or sphere movement. No source or pool changed. Paired's enforced time-of-day should be masked by Time ownership. |
| Recommended, native or paired | Also closed Door, even with shuffled gifts. Expect unchanged realized adult progression from this rule; check for possible assumed-fill differences rather than promising identical spoilers. The separate Fairy pickup warning can disappear even when placements match. |
| Broad, native | Open Door, songs anywhere. A Fairy-only adult with an appropriate song may reach Mido, Storms checks or a warp/escape sooner. Earlier checks, different return witnesses and cascading fill moves are plausible, not guaranteed. Public native rules don't enforce the opposite-time shortcut here. |
| Broad, paired Forest/Fire | Same exposure plus paired `ensure_tod_access`: Sun + Fairy can supply opposite time; a verified escape song can qualify the Crater approach. Compare early spheres and return witnesses on the **same numbered map**. No new map, pair, doorway or unconditional escape. |
| QoL / Broad with QoL switches | Same open-Door exposure as its Broad base. Skip/presentation options do not themselves grant either instrument or a song. Expect possible placement/sphere differences for the same reason, not a QoL-specific logic change. |

No new exhausted seeds or permanent lost checks expected from the instrument relaxation. This is not a sweep result, an entrance qualification or a promise that every former refusal becomes constructible.

**Focused rerun after row 8:** 51 passed in 11.64s, with two pytest collection deprecation warnings. The rollback tests disable each response separately, preserving child and Time controls; other cases cover the closed Door, lessons, reached time, tracker inventory and indoor escape. This verifies the solver, not additional native responses. No seed build, sweep, gate or boot by this track.

**Altar rollback fix (cs25j review of `8c17fd31`):** The adult song-only altar no longer consults the Time-block switch. With all nine switches ON its instrument and note check is equivalent to the former `can_play(Song_of_Time)`; this fix changes no all-on seed logic. The count against `800a4598` remains 144 local rules. Focused rerun: 53 passed, two pytest deprecation warnings. With the block switch OFF, adult Fairy failed the Ice Cavern block but passed the song-only altar with both story flags; at the closed Door even all three stones were insufficient without Time. No seed, gate, sweep or boot.
