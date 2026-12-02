# Adult Fairy Ocarina — FAIRY-ADULT

**Provisional decision — Claude, 2026-12-02:** keep all nine adult-Fairy responses on until his per-kind headless checks, before any gate. **Kareem reported the play; he did not make this decision.** The review of `dd462aac` identified 144 local clauses affected by this inference, including checks that certify a safe escape. Each [response switch](#provisional-policy-nine-response-switches) changes one kind without granting a song or altering the game.

## Played evidence: recognition only

**PLAYED by Kareem, 2026-12-01:** “Plays the Fairy fine without needing to equip, Sun Song works”. Unmodified game, Longshot 3.2.0, no mod or randomizer seed. Adult Link took out the **preselected** tan Fairy Ocarina in **Hyrule Field**, outdoors, with no Ocarina of Time, and played Sun's Song. The screenshot shows him holding the Fairy Ocarina and the recognition banner “You played the Sun's Song!”.

The save was a private copy of his natural 17 November adult Market backup, which originally owned both instruments. **Four fields were edited:** Time stock → 0, Time ownership → false, Time get-history → false, and the D-pad selection Time → Fairy. Fairy stock, ownership and history, Sun's Song and all other save bytes were untouched (`work/r26-ocarina-handover/rows/FAIRY-ADULT/PLAY.md`, `BOOT.md`, `baseline.json`). This is not a naturally never-owned-Time adult. An adult with Fairy but no Time is not reachable in unmodified progression; only a seed with early age access can create it. cs25a's readback of `20261201-233912-889806` (log lines 13, 2238, 2240, 2244; selected slot 05 and newer autosave 00) found no mods, adult Market, Fairy stock 1, Time stock 0, Sun owned. A boot readback establishes the starting state, not a successful use.

The whole played result is Sun's Song **recognition** in free play in Hyrule Field. It does not record a menu equip from an empty selector (Fairy was preselected), a controlled clock reading, a warp, a puzzle or scene response, Mido, a successful first adult return, or Sun changing the time at every location. Rows elsewhere that name Sun's Song are site responses, not this play.

Separate evidence, not FAIRY-ADULT:

- **Lesson.** Kareem's 2026-11-20 adult-Fairy Minuet control ([scene checks](r19-scenes.md)) played the native **lesson** and granted its reward. Lessons use their own learning input (`LearningOcarinaFollowExample`), not ordinary `can_play`, and a lesson is not a Minuet warp. Lesson admission in `remake/song_lessons.toml` rests on that dated receipt, independently of this round and of the switches below.
- **Issue #34 check13.** Adult Sun's Song with Fairy selected after a repeated Fairy receipt, with **Time also owned** ([check13](r18-equipment.md#check13-acceptance-and-combined-integration)).
- A first-ever adult Fairy pickup with an empty selector followed by play is not FAIRY-ADULT either. Native grant selection and the earlier adult chest receipt with Time owned support it; neither is that exact play (`r18-equipment.md` check13; `work/r18-issue34/findings.md:80–81`).

## Provisional policy: nine response switches

The solver splits an adult's use of a learned song on Fairy by **response kind**. Nine one-line helpers in `data/world/world.toml`, all `"True"`, feed the overrides in `data/world/remake/adult_fairy_ocarina.toml`: the translated `can_play`, `can_play_ocarina`, `can_play_item`, `can_ride_epona` and gossip-fairy helpers, and the `ToT Entrance` Fairy event. Setting a helper to `"False"` requires the Ocarina of Time for that response as adult. Children, lesson admission and the closed Door's ordinary Time guard are unchanged either way.

`can_play(song)` selects the usual site response by melody name at compile time. An unclassified melody does not grant an adult-Fairy site response. Free play (`can_play_ocarina`, `can_play_item`) and clock share a switch; only Sun recognition in Hyrule Field was played. Riding uses the Epona switch. Gossip stones use `gossip_melody`, so disabling a Lullaby site leaves Lullaby at a gossip stone available, and vice versa.

| Helper | Adult-Fairy response the solver currently counts | Played with adult Fairy |
|---|---|---|
| `adult_fairy_clock` | General free-play recognition, and every `can_play(Suns_Song)` site: the opposite-time shortcut with its village, castle, shop, Skulltula and blue-warp clock edges | Recognition in Hyrule Field only; no clock reading |
| `adult_fairy_warp` | The six warp songs: warp dispatch, safe arrivals, indoor escapes and the first-return proof | No |
| `adult_fairy_mido` | Saria's Song sites: Mido, both directions | No |
| `adult_fairy_time_block` | Song of Time site responses: blocks, the checks behind them and the adult song-only altar (`Beyond Door of Time`). Not the child's opening or the closed Door's tier-2 guard | No |
| `adult_fairy_lullaby` | Zelda's Lullaby sites: Great Fairies, Water Temple levels, Zora's waterfall, Shadow boat, Royal Tomb, Spirit and Castle checks | No |
| `adult_fairy_scarecrow` | Scarecrow and Distant Scarecrow, still with the correct grapple tier; the Spirit hand also needs Lullaby | No |
| `adult_fairy_storms` | Song of Storms sites: grotto covers and the Colossus oasis Storms option | No |
| `adult_fairy_epona` | Epona's Song sites (Epona, Link's Cow) and `can_ride_epona`: riding, archery, valley crossings, Big Poe | No |
| `adult_fairy_gossip` | Gossip-stone fairies by any accepted tune, including the `ToT Entrance` adult Sun option | No |

The release review (`work/r26-review/adult-fairy-ocarina-review.md`) traces a shared melody input path. It found no second Time-ownership check in the native site flows. The generated owned-stones Door has its own explicit guard. In particular, the native warp dispatcher asks `EventQueryPlayerIsAbleWarp`; its implementation is opaque. Recognizing the right tune is not evidence that the engine permits the warp.

**Safety.** The forward solver, the escape checks (`world/softlocks.py`) and the independent first-return proof (`world/search.py`) read the same switches. With `adult_fairy_warp` on, a refused warp would mislead both for the same reason. For example, Fairy + Requiem + Prelude without Hookshot qualifies the Colossus with Prelude as its exit, and Fairy + Bolero + a safe song qualifies the Crater. That is a risk in early-Door seeds, not an observed broken seed. Defaults and Recommended keep the closed Door, whose first pull requires Time.

Per-kind negative regressions: `tests/test_adult_fairy_policy.py`.

## What changed

- Removed the three remake overrides in `data/world/remake/age_ocarina.toml`; the pinned port in `data/world/helpers.toml` counts either instrument in `can_play`, `can_play_ocarina` and `can_play_item`. The review response routes those helpers through the nine switches above; all on keeps the either-instrument rule for every classified melody. Notes, disabled trick settings, lesson admission, age travel, item grants and native equip selection are unchanged.
- The tracker already reads each ocarina's **stock** (`tracker/state.py`), maps its fixed tier to a specific item (`data/tracker_logic.toml`), then searches the same compiled world (`tracker/logic.py`), switches included. Fairy supplies tier 1, never tier 2. No tracker-only rule or save migration. Removed the separate false Fairy entry in the first-frontier wrong-age pickup warning; it never controlled fill or permissions. Other items' warnings are unchanged.
- Player help, logic, settings and tracker docs attribute the played result to Kareem and label the other responses as the solver's provisional inference. Added or changed discriminating regressions for adult Mido, Storms, Sun's day/night shortcut, safe warp arrivals, indoor escape, tracker save inventory and wrong-age pickup reporting. No game data or new public settings.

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
| Early Door modes | Safe: Song-only's child opening already allows either ocarina with learned Time song. Adult Fairy at the song-only altar (`Beyond Door of Time`) counts only while `adult_fairy_time_block` is on. Open does not require music. Both keep the Impa send-off and Field Owl Arrival clock latch. Playing does not synthesize those events or a route back to child. |
| Song of Time | Instrument ownership is not song ownership, lesson completion, moat access or the Door event. While `adult_fairy_time_block` is on, adult Song of Time sites count **held Fairy + learned song**; room, age, notes and other prerequisites still apply. This is an inference, not an adult-Fairy play of any block or altar. |
| Day/night fix `6d3c0030` | Keep `Compiler._time_of_day`: with `ensure_tod_access` enabled it compiles `can_play(Suns_Song)`, not raw possession. Reached time still suffices; opposite time needs playable Sun (including notes), and `adult_fairy_clock` decides whether adult Fairy supplies it. Dampé's special window still requires reached night. With enforcement off, the existing time shortcuts remain unconditional. The separate actual-seed entrance validation is untouched. |
| Warp escape | Bolero's safe arrival still needs a usable Hookshot or one of Minuet/Serenade/Nocturne/Prelude already playable. Colossus needs one of those four. An indoor escape still needs a verified route home with current gear. No self-rescue by the landing's reward, no assumed Farore point, new walking edge or new safe destination. The newly credited case, a held safe song with Fairy as adult, exists only while `adult_fairy_warp` is on; no warp was played in that state. |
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

**Focused verification (2026-12-02):** 51 passed, two pytest collection deprecation warnings. Each of the nine switches was turned off alone in a compiled test world: an adult then needed Time for precisely that response; Time and child controls retained their routes. Cases include recognizing Minuet versus dispatching it, a Colossus arrival relying on Prelude, and the same melody at a gossip stone versus a puzzle. Separate controls cover the closed Door, lessons, reached time, the tracker and indoor escape. No seed build, sweep, gate or boot; these results verify the solver, not the unplayed engine responses.
