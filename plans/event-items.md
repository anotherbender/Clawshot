# Events name and show the item given

Record of feature `event-items`, PR #43 (branch `feature/event-items`; spec and plan in `docs/specs/event-items/`,
kept local). Dump: romfs 1.1.1. Builds on `plans/chest-ocarina-model.md` (PR #40, whose Saria farewell known issue
this fixes) and the fix design in `plans/rounds/r21-pr40.md:429-442`. Decision IDs (D, Q, letters) and run IDs (E, S,
N) are cited by the code and tests; the full play log is outside the repository (`ootr/work/event-items/qa/`).

## Result

With a gift or reward check moved, the event that gives it shows and names the item the seed gives there:

- **Text, every seed** (D2): the event's display-only get windows and Zelda's Notes targets name the given item.
- **Lines, every seed** (D8, Q3, Q8): the words in NPC lines that name the item as given, sold, won or handed over
  are replaced by the given item's name, in each of the 16 languages whose line names it, from hand-read marks (no
  grammar fix, 5.6). Merchants' offers keep their native words; Talon's first-prize lines take main's neutral wording
  (see "Rebase onto main").
- **Models, setting `event_item_models`** (D3, D7, default on): the event's prop shows the given item's get-pose
  model (D4): container actors for flowchart and timeline props, the placed object's own model at the moat and in
  Jabu-Jabu, a hand bind for Link's look at the moat, songs as their ocarina with the song's effect (Sun's Song's
  effect does not follow a moving prop: known issue, accepted for merge by Kareem2026-11-29; see below).
- **Saria's farewell, every seed** (Q2): the bridge Saria has an actor of her own, so the farewell shows one ocarina
  (the remake's own glitch before Gohma, also without mods).

Played: 29 of 30 checks of the final run pass, plus the fairy reruns for J and K (see Evidence).

## How it is built

### Get windows and Zelda's Notes (plan task 2)

`clawshot.census.event_items.scan_displays`: 81 flows have a gift step; in them, 2 literal
`GetPouchContent:DisplayGetByActorName` windows and 11 literal Notes `TargetID`s. Each is assigned in the data
(`display` in `gift_rules.toml`, or a reward slot's `notes` in `data/dungeon_rewards.toml`);
`tests/test_census_event_items_dump.py` fails on a new unassigned one or a stale assignment. Outside gift flows (no
check, not listed): `Dm_TimeTemple_0030` Event117 window and Event209 Notes (Master Sword), `Dm_InsideJabu_Jabu_0030`
Event252 Notes (Ruto's held stone).

| Flow/event | Kind | Check | Native name |
|---|---|---|---|
| `Dm_Kokiri_0155/Event77` | window | LW Gift from Saria | `Item_Ocarina_Fairy` |
| `Dm_Kokiri_0155/Event58` | Notes | LW Gift from Saria | `Item_Ocarina_Fairy` |
| `Dm_MelodyGet_Time/Event229` | window | HF Ocarina of Time Item | `Item_Ocarina_Time` |
| `Dm_MelodyGet_Time/Event280` | Notes | HF Ocarina of Time Item | `Item_Ocarina_Time` |
| `Dm_SageRoom_0005/Event432` | Notes | ToT Reward from Rauru | `Item_Medal_Light` |
| `Dm_Kokiri_0130/Event109` | Notes | Queen Gohma | `Item_Stone_Forest` |
| `Dm_DeathMtTrail_0025/Event205` | Notes | King Dodongo | `Item_Stone_Fire` |
| `Dm_ZoraFountain_0030/Event159` | Notes | Barinade | `Item_Stone_Water` |
| `Dm_Awake_{Forest,Fire,Shadow}_Get/Event46`, `Water/Event45`, `Spirit/Event47` | Notes | the five medallion bosses | `Item_Medal_*` |

The nine reward Notes were already rewritten by `patch/rewards.py` with dungeon reward shuffle on.
`Dm_MelodyGet_Time` also grants the Song of Time; its window and Notes name the ocarina, so they belong to HF Ocarina
of Time Item. Notes go to the Nintendo Switch App, which Longshot does not connect to: they are checked statically only.

### Hand-read marks

**Which lines change.** A line changes where it names the item as what is given, sold, the prize or handed over
(Q8); lines that describe or comment on the item stay. 18 agents read every line of the gift checks' message files
for BBender (one per group of files, English first, then all 16 languages); where a language uses a pronoun, the mark
goes to the earlier box of the exchange that names the item. BBender decided the doubtful groups. This is a reading
of the text, not a play of each language: no non-English play is recorded. Rules for the doubtful cases (BBender,
2026-11-27/28; descriptions paraphrased, no game text):

- A (the prize described rather than named: by its shape, as an unnamed song, as a power): replace where it is the
  prize at the moment of giving.
- B (rupees by amount): replace.
- C (right after the hand-over, reminding or explaining: Pierre, the Gerudo pass, the prescription): keep (Q8); the
  song lessons' closing lines (Requiem, Nocturne) are replaced, like the Sun's Song lesson's reminder
  (`Dm_MelodyGet_Sun_0014`).
- D (re-offers, refusals, repeat sales: the Kokiri replacement shield, the Zora Tunic refused once Link has had one,
  Medigoron's offer after the knife breaks, the spoiled eye drops): native; to be considered when such checks can
  move.
- E (a translation names the item where English uses a pronoun): replace there too.
- F (Link's own choice answers naming the item, such as buying magic beans): replace.
- G (Din's Great Fairy naming what her sisters give): keep. BBender's idea: a later hint option.
- H (Queen Gohma's line naming both the stone's kind and its own name, `Dm_Kokiri_0130_0004`): only the item's own
  name.
- I (descriptors around the name: what Bombchus are, a bag's bomb capacity): as marked.
- J (final run, F18): a line about strengthening what Link has (the castle fairy's spin attack) is not a gift: no
  mark.
- K (final run, F19, F25): the Great Fairies' explanation lines naming the spell just given are replaced (overrides
  Q8 and C there): Din's Fire, Farore's Wind, Nayru's Love. The courage and wisdom fairies' effect lines stay (like J).

Also kept from before the reading: Queen Gohma's Key Items caption `LayoutMsg/ImportantMenu_01:T_Message_00` (Q5,
found in run E2: a layout text, the only flow opening that screen) and Ruto's line `Dm_InsideJabu_Jabu_0030_0019`
(plan 10b; names the stone by its quest-log name). Dropped: KF Shopkeeper Gift `Talk_0102` (a replacement-shield
line, D). Darunia's line describes the bracelet without naming it, so it stays (5.6).

**Storage.** `src/clawshot/patch/event_marks.toml`, one `[[line]]` per (check, file, label): `check`, `item` (a
record), `file`, `label`, and per language `marks.<lang> = { fingerprint, at = [[start, length], ...] }`. Positions
are code points in the line's raw text (`event_lines.raw_text`: text parts as they are, a declined-forms tag 201/10
as its first form, other tags left out); the fingerprint is the first 16 hex digits of the sha256 of that raw text.
No game text in the repository (a synthetic test checks every data value is a name, a hex fingerprint or numbers).
166 lines.

**Converter.** `uv run python -m tools.event_marks.convert ROMFS final.tsv extra.tsv` reads the reading sheets (game
text, outside the repository), maps each sheet check to a placement key (OoT Randomizer names, reward slots, census
names; a two-check row marks both), maps each span back to raw positions and refuses unmapped rows, spans not found
and overlaps. Its output is sorted and byte-identical on a rerun.

**Patch.** `event_lines.moved_lines`, `changes` (one transform per language with marks), `edit_line` (a fingerprint
mismatch is a `PatchError` naming file, label and language), `apply_marks` (right to left; a declined-forms tag
touched by a mark goes whole, with the 201/0 gender tag before it; the given name, `text.item_name`, brings its own).
Marks of checks that cannot move today wait in the data (Magic Bean Salesman, King Zora's prescription, Eyeball
Frog, Bowling Bombchus, census-only rupee prizes). After the rebase onto main also waiting: main's merchants
(`REPEAT_SALES`) and Talon (`WRITTEN_ELSEWHERE`), see "Rebase onto main".

### Event props (plan task 4)

Census rule (`scan_prop_actors`): every `Dm_Item_*`, `Item_*` or `Weapon_Sword_*` actor an event flowchart or
timeline binds, animates or brings on stage. Data: `src/clawshot/patch/event_props.toml`, 21 props (18 flowchart, 2
timeline, 1 placed object; LW Target's two bags one entry per branch, D13), Ruto's stone (10b), the moat's hand bind,
and three named exclusions; `tests/test_event_props_dump.py` fails on a new, missing or stale entry.

- **played** (an instrument someone plays: keeps its look, D3): Saria's own ocarinas, Sheik's harp, the Ocarina of
  Time holders in the song lessons, and Zelda's ocarina in the moat lesson (`Dm_MelodyGet_Time` Event35, bound to
  her hand: first misread as Link's look, found in run E10).
- **hand_in** (what Link owns and hands over or uses): the Eyedrops, Biggoron's broken and giant swords, Ruto's
  letter, Zelda's letter in Kakariko, the Cucco.
- **not_check** (gives no check's item: story scenes, the ending, the six medallions together).

No prop: LW Trade Cojiro (emits effects only), Market Potion Shop Bottle (only leaves the stage), DMT Trade Broken
Sword. Left out by D3: the boss heart containers in `*_BossOut` and the Goron City pot's heart piece (not gift or
reward events). Eleven props use no event animation; nine use an animation made for the vanilla model (LW bags,
Goron's Bracelet, Zelda's Letter, the three stones, both timeline ocarinas) and play it on the container unchanged.

### Containers (plan tasks 7, 9; D14-D17)

`src/clawshot/patch/containers.py`: one actor `Dm_Item_Clawshot_<model actor>` per model a seed needs
(`container_model`: a song is its own model, any other item `getitem.model_actor`, D4). `event_models.plan_renames`
renames each prop of a moved check to its container; nothing else in the flow or timeline changes. One container
serves several events.

- **Donor `Dm_Item_Ocarina_Fairy`** (Saria's presented ocarina): a timeline prop with a dummy AS and an empty
  `ModelBindParam`, so bind offsets come from each event's own bind (D6).
- **From the model actor:** its ModelInfo in a member of its own (with `ModelVariationAnims` and a reference to the
  model's own `AnimationParam`, D15), its `AnimationRef` and `ELinkRef`, its animation set unless `DemoDummy`/`Dummy`
  (D16b, so `Rotate_GetDemo` in the Light Arrows scene spins it). Rows: the donor's with the model's visual fields.
- **Physical ocarinas** (adoption, cs24c 2026-11-28, review F1; Kareem played LA-F/LA-T2026-11-29: both spin): the Fairy and Time
  ocarinas' native packs have no animation set, so their containers take the visuals of the pack the mandatory
  get-model step writes (`getitem.patch_ocarina_pack`, PR #40); the performer stays the donor's
  (`plans/rounds/r24-pr43.md`).
- **Never:** `PouchContentRef`, `ActorNameRef`, `GameParameterTableRef`, `AIRef`, `CaptureRef`, `SLinkRef`; no
  `ActorName` in the row. No native item behaviour in events.
- **Subflows:** Zelda's Letter's grant calls `Dm_SY_GetInEvent`/`GetInEvent_Zeldaletter`, whose letter is the same
  actor as the scene's prop: it takes the same container (`plan_subflow_renames`).
- `tests/test_containers_dump.py`: every item model builds; every member but the new ones is byte-identical to its
  native pack's; new paths have no native size entry.

### Songs in events (D17, D18, D20)

A song has its own container `Dm_Item_Clawshot_Item_Melody_<Song>` built from the song's pack as the song step
writes it (the ocarina's model, the common animation set; D17). Its effect:

- **Emit** (`event_models.add_song_effect`): `EventTriggerEmitXLink {ELinkKey: GetDemo}` after each bind or join, a
  timeline emit clip, an emit after a song hand bind (run S1, Saria with Song of Storms).
- **Own event user** `Clawshot_Song_<Song>_Event` with the effect on `Skl_Root` (`songs.patch_event_elink`,
  `containers.build_pack(elink_user=...)`; D18): Zelda's throw animates `Skl_Root` and leaves `Root` at the origin,
  so the effect stayed at the landing spot (S2, S2b); S2c follows the throw. The song's own user keeps `Root`.
- **Scene animation triggers** (D20): while a scene animation plays on the prop the emitted key does not show (S3,
  S4, S11). Each event user gets, in slot `AS[Lower]`, an action `<scene set>/<node>` per such animation with a copy
  of its `Rotate_GetDemo` trigger (`elink.Elink.add_action_triggers`), as `Obj_Heart_Piece` answers
  `Dm_Goron_0040_Obj_Heart_Piece/C01`. The nodes are each `EventPlayAS` the prop's flow plays
  (`event_models.scene_actions`, `plan_scene_actions`), only for checks giving a song in this seed; the set is
  `scene_as` per prop in `event_props.toml`. Pilot A passed (S12 target, S13 Darunia). Claude's choices: one set per
  seed for every event user; case-insensitive sort (as 961 of 962 native slots); native rows keep their name offsets.

### Placed objects: the moat and Ruto's stone (plan tasks 10, 10b; D5, D14 exception)

`src/clawshot/patch/placed_models.py`: `Obj_Ocarina_Time_A_01` (the moat; must stay the pickup) keeps its actor and
pack (AI, glow, physics); its `ModelInfoRef` points at a new member of its own with the given item's model **only**:
a colour variation on a placed object crashed the game on load (bisect, BBender 2026-11-26). Rows take
`MODEL_FIELDS` only. The member is sized from the pack's native ModelInfo entry plus growth.

Ruto's stone in Jabu-Jabu (`Obj_InsideJabu_Jabu_Stone_Water_A_01`, `InsideJabuJabuBelly_Static`, Hash
`15570932853683785298`; Q6) follows Barinade's reward the same way; its model reference is inherited through
`$parent` from `Obj_TimeTemple_SpiritStone_A_03`, whose file stays untouched. It keeps the Key Items screen's
animation assets.

### Link's look at the moat (D19)

Link's look in `Dm_MelodyGet_Time` (cuts C01-C04) shows his equipped ocarina through his own animation's
`HoldOcarina` key; the flow binds no item. The fix is a `[[hand]]` entry in `event_props.toml`: the given item's
container bound to `Player_Event` `Weapon_L` before C01, offstage before C05 (run E10, pilot arm A). The bind holds
the item by its middle: `TransOffset` is the template's plus (native held item's model box centre - shown model's),
from ActorInfo `ModelAabbMin`/`ModelAabbMax` of the dump rows (`plan_hands`, `add_hand_bind`; run S6). Hiding Link's
own ocarina was tried (arm B, key renamed) and did not help: a known issue. Kareem saw the own-Time hand at OF and
the own-Fairy pickup overlay at MOAT-PIECE/SHOW-SUN-MOAT on Longshot3.2.0 and accepted it for merge2026-11-29.

### Saria's farewell (plan tasks 12, 13; Q2)

**Cause.** Kokiri Forest has four Saria placements on one schedule list; its `WarpDone` entry holds
`Npc_Equipment_009` on `Weapon_R`, applied only when Saria is created, and it is drawn beside the scene's own prop:
a malformed double ocarina at the start of `Dm_Kokiri_0150` and a mirrored second one after the get in
`Dm_Kokiri_0155`. The no-mod control shows it too. Changing the shared list also changed Saria on her stump; every
change made when the farewell starts came too late (stow action, `WarpDone` flag toggle, hidden schedule copy,
scene-created Saria: matrix arms N1-N8, BBender 2026-11-25; Longshot 3.0.0 was not the cause, 12.1 dropped).

**Fix (arm N9).** `src/clawshot/patch/saria_farewell.py`, every seed: the bridge placement `KokiriForest_ArriveLostWood`
(Hash 1660754835063030086) gets its own actor `Npc_Kokiri_Saria_Child_Farewell` (Saria's pack, `AIScheduleRef` to
her own list: Saria's without `Hold` on `WarpDone`), rows copied from Saria's, and the names in `Dm_Kokiri_0150`,
`Dm_Kokiri_0155` and `Goto_HyruleCastle`, as the game does for the Sacred Forest Meadow Saria. After Gohma it behaves
as the native Saria. The writer gained `NewFile.sized_like` (a new loose file sized from a donor plus growth).

### Setting `event_item_models` (plan task 11; D7)

Catalog `data/settings.toml` (`true`), absent from `as_dict` when on so existing settings strings keep their bytes;
CLI `--event-item-models`/`--no-event-item-models`; app entry "Show shuffled items in events" (group World);
`docs/settings.md` "Items shown in events". It switches the model swaps only; text and the Saria fix always apply.
`tests/test_settings_event_items_dump.py`: on and off differ only in model files; on with every check vanilla writes
what off writes.

### Working set for `.nup`, `.nx` and dump sources

The app generates from a temporary copy of only the declared working set (`pack.source.working_files`); an extracted
romfs is used as is, which is why the QA builds missed five undeclared reads (BBender's app run, `PatchError: no
actor pack Pack/Actor/Dm_Item_Ocarina_Fairy.pack.zs`). Declared now, data-driven: `containers.native_inputs`,
`event_models.native_inputs`, `event_lines.native_inputs`, `saria_farewell.native_inputs`. A trace of the five QA
builds read nothing outside the new set; `tests/test_event_items_working_set_dump.py` builds from a copy of only the
working set and compares with the same build from the whole dump. The real `.nup` generates the Recommended preset
and the event-heavy QA settings.

## Decisions

BBender's unless noted. Spec decisions 2026-11-25, later ones as dated.

| ID | Decision |
|---|---|
| D1 | Feature name `event-items`. |
| D2 | Every display-only get window in a flow with a gift step names the given item, plus Zelda's Notes `TargetID`; always applied, whatever the setting. |
| D3 | Models: every gift and reward event whose shown prop is the vanilla item given (all three mechanisms). Played instruments stay native. |
| D4 | The event shows the model Link's get pose shows: songs their ocarina (`getitem.SONG_MODELS`), Nothing and another player's item Zelda's Letter (`custom_items.DONOR`, synthetic tests only: Nothing is placed only at chests), every other item its own actor's model. |
| D5 | Moat: Zelda's thrown prop, the object in the water and Link's look all show the given item. |
| D6 | Native bone, pose and offsets; no per-item tuning. Clipping and odd sizes are intended (it's funny), never a defect. D19 changes it for the binds this feature adds. |
| D7 | New setting `event_item_models`, "Show shuffled items in events", default **on**, model swaps only. Settings are a maintainers' call: Q1 in the PR; Kareem, 2026-11-28: stays on by default (`plans/rounds/r24-pr43.md`). |
| D8, Q3, Q8 | NPC lines that name the item are rewritten where they name it as what is given or the prize (Q8, 2026-11-27); describing lines stay. Applied through the hand-read marks and their rules A-K. |
| 5.6 | No made-up text, grammar does not matter: only the words naming the item are replaced by the given item's name; a language that does not name it keeps its line. |
| D9, Q2 | Saria's farewell fix (N9) applies in **every seed**. |
| D10 | Played checks from a shared save library (`ootr/work/saves/`), reused for every rebuild. |
| D12 | Work in the main checkout on `feature/event-items`. |
| D13 | Gift grants are fixed at generation, so the model follows the actor the grant gives; LW Target's two branches each show it. |
| D14 | (BBender proposed, Claude agreed) Props are **container actors**: one model-only actor per model, from a native event-prop donor, no pouch, pickup, get-pose or effect components. Exception: the moat object stays the pickup and gets its own model member. Why: no native item behaviour in events, no shared component path, one mechanism for every item. |
| D15 | Containers keep the item's visual animations: the donor's `ModelVariationAnims` with the model's own `AnimationParam` (the demo crash came from Biggoron's variation without its `AnimationParam`); effects through the model's `ELink`. |
| D16b | (2026-11-26, after the Light Arrows run; replaces D16, no idle animation) Every container takes its model's animation set where it has one, so a scene that plays an item animation on its prop plays it; scenes that play none stay still. |
| D17 | (2026-11-26) A song shown in an event has a container of its own built from the song's pack and row as the song step makes them. |
| D18 | (Claude, 2026-11-26; played S2c) A song container names its own event user `Clawshot_Song_<Song>_Event`, effect on `Skl_Root`. |
| D19 | (2026-11-26, run S6) Hand binds the feature adds hold the item by its middle, shift from the model boxes per seed. |
| D20 | (Claude, 2026-11-27; pilot A, S12/S13) A song container's event user starts its effect from each scene animation the seed's events play on song containers. |
| Q5 | (2026-11-25) Queen Gohma's Key Items caption is rewritten like the lines. |
| Q6 | (2026-11-25) Ruto's stone in Jabu-Jabu follows Barinade's reward, as the moat object. |
| Q7 | (2026-11-25) The Master Sword pull is out of scope (played as a vanilla control). BBender's idea for a later shuffle: the first pull shows and names the item placed there. Design only: `plans/rounds/r18-master-sword-design.md`. |
| Sun's Song | (2026-11-27) Its effect does not follow the prop in events. Kareem saw Saria/moat showcases on Longshot3.2.0 and accepted this known issue for merge2026-11-29; a fix attempt may be considered next round. |

## Rebase onto main (Claude, recommended, for BBender to confirm)

Rebased onto main `5ea1c58` (PR #42 merged with Kareem's changes), then `69dfe92` (R07 chest tunics). Backups of the
earlier branch: `backup/event-items-pre-rebase`, `-pre-rebase-2` (local).

- main's `display` rule (`_display_item`, 9e5b97a) and this branch's (`_set_display`) are one field: `_set_display`
  takes main's literal-actor checks and error wording, main's validation in `loads` stays, the two extra refs stay
  (`Dm_MelodyGet_Time/Event280`, `Dm_Kokiri_0155/Event58`).
- Merchants (`GC Medigoron`, `Kak Granny Buy Blue Potion`, `Wasteland Bombchu Salesman`, shuffled on main since #42)
  speak the same messages for the shuffled first sale and the native repeat sales: their marks wait
  (`event_lines.REPEAT_SALES`), as rule D's re-offers.
- Talon's Cucco game (main's `talon.py`): with a moved prize main writes neutral English in his first-prize lines
  (`Talk_09_2`, `Talk_29`, its D26) and keeps the repeat prize (`Talk_11`, `Talk_56`) and the milk sale (`Talk_57`)
  native. The dump suite caught the clash; all five Talon marks wait (`event_lines.WRITTEN_ELSEWHERE`). Naming the
  given item in the first-prize lines instead was a question for the maintainers; Kareem, 2026-11-28: the neutral
  wording stays (`plans/rounds/r24-pr43.md`).
- main's `test_gift_display_dump.py` checked only get windows; it now accepts the declared Notes targets too.

Suites after the rebase onto `69dfe92`: synthetic 5184 passed, 967 skipped; tunic, gift, display and event-line dump
tests 35 passed. On `5ea1c58` the full dump suite ran: 877 passed, the 7 failures and 16 errors all from Talon and
the display test above, green after the fixes.

## Test edits

Every change to an existing test, with its reason. Each test stays as strict as before for everything else.

- `tests/test_gifts_dump.py`: `_intended` also allows the events in a rule's `display` list to change (the text fix
  rewrites them on purpose); the every-step test also checks each display names the new item.
- `tests/test_gift_display_dump.py` (main's, after the rebase): accepts the declared Notes targets besides windows.
- `tests/test_event_registration.py`: `saria_farewell` (every recipe) and `event_models` (opt-in, covered by
  `broad`) added to the flow writer register; `written_world` skips timeline-only flows (Saria presenting, Zelda's
  throw), which no seed wrote before.
- `tests/test_getitem_ocarina_dump.py`: the Saria and event-model steps, and the containers' ActorInfo rows (main's
  direct-pouch ocarina seed runs them before the ocarina step), added to `ROW_STEPS`; the test applies their
  transforms to the expected table, so their rows are still checked.
- `tests/test_seed_dump.py`: the Saria fix's one field in `KokiriForest_Child_Static` expected beside the chest
  changes; size entries predicted as the writer gives them (a placed object's own model member and a sized-like file:
  donor plus growth; a new pack's members: declared donors, copies, else the formula); a loose new file read
  uncompressed; the planned file list deduplicated (a chest file a step also edits).
- `tests/test_shops_dump.py`, `tests/test_settings_prices_dump.py`: a sized-like new file's entry is its donor's plus
  growth.
- `tests/test_tokens_dump.py`: "no token output" asks whether the token step edits GameActorInfo (other steps now
  do); the token pickup comparison leaves out Saria's actor and the containers, whose rows and the placed objects'
  are expected by name; a loose sized-like new file read uncompressed.
- `tests/test_key_bindings.py`: the public-seed test builds on an invented romfs without Saria's pack; it now stubs
  `saria_farewell.changes`, as it already stubs the ocarina get model.
- `tests/synthetic_effects.py` (shared helper): gained `ActionTable`, `HEART_ACTIONS`, `HEART_ACTION_USERS`, and
  `user()` accepts an `ActionTable`; the tables it built before are byte-identical. `tests/test_elink.py`,
  `tests/test_songs.py`, `tests/test_write_new_files.py`: new tests only.

## Evidence: in game

All on Longshot 3.2.0, played by BBender; `mods:` lines and flags (bridge) read by Claude.

- **Final run** (2026-11-28, seeds `final/seed` and `final-off/seed`, setting on and off, run sheet
  `qa/final-run.md`): 29 of 30 checks pass. Check 19 (crater Great Fairy) was not reachable from its save then.
- **Reruns for J and K** (2026-11-28, rebased branch, `fairy/seed`, base 7100), all pass: castle (Iron Boots) the
  spin attack line vanilla (J); summit (Bomb Bag), Zora's Fountain (Megaton Hammer) and desert (Hylian Shield) name
  the given item in the spell's line and the get window (K); the crater fairy (Din's Fire) passes too.

Runs the code and decisions cite (earlier builds; the final run replays their cases):

| Run | What it showed |
|---|---|
| N9 | Saria's own bridge actor: one correct ocarina before, during and after the farewell; N1-N8 the failed fixes. |
| E2 | Queen Gohma: the Key Items caption is a layout text (Q5). |
| E10 | Moat: Zelda's lesson ocarina is hers (played exclusion); Link's look shows his own ocarina (hand bind, arm A). |
| S1 | Saria with Song of Storms: the emitted effect shows while presenting and in Link's hand. |
| S2, S2b, S2c | Zelda's throw with a song: the effect stayed at the landing spot until it moved to `Skl_Root` (D18). |
| S3, S4, S11 | No song effect while a scene animation plays on the prop (target, Darunia). |
| S6 | Hand-offset pilot: the heart sits in Link's hand by its middle (D19). |
| S12, S13 | Pilot A: scene animation triggers start the effect at the target and Darunia (D20). |

## Open questions and known issues

- **Q1 (Kareem, in the PR):** should `event_item_models` be a setting, and default on? (D7) Answered (Kareem,
  2026-11-28): a setting, on by default.
- **Rebase decisions** above: the merchants for BBender to confirm; Talon's first-prize lines stay neutral (Kareem,
  2026-11-28).
- **Not played:** Biggoron and the Eyedrops trade (trade chain, no save yet); the second LW Target branch (same
  container as the first, checked statically); Zelda's Notes (no Switch App connection).
- **Known issue, ACCEPTED for merge (Kareem,2026-11-29):** at the moat Link also holds his equipped ocarina beside
  the given item (D19 section). OF showed his own Time in hand; MOAT-PIECE and SHOW-SUN-MOAT showed the own-Fairy
  pickup overlay/duplicate. Acceptance does not mean the extra instrument was removed.
- **Known issue, ACCEPTED for merge (Kareem,2026-11-29):** Sun's Song's effect does not follow the prop in events.
  At the moat it stayed at Zelda's position; at Saria's farewell Kareem liked the look (“kinda cool”), with no
  ocarina grant. Sun's `Cloth_00` is built from an emitter template whose particles stay where they are born;
  pilots P1, P2 and S8 did not fix it.
- Both issues were shown and accepted on Longshot3.2.0; no fix attempted in this adoption. A fix attempt may be
  considered next round, not promised. Full Tier1 observations, including GOHMA's unreported Save/Continue and
  the supplemental Ganondorf hint consistent with core A's Light Arrows placement, are in `plans/rounds/r24-pr43.md`.
- **Later, when the checks can move:** GC Darunias Joy and HC Zeldas Letter (`keep_vanilla`) have their props ready;
  Darunia's line will keep describing the bracelet. Marks for re-offers and repeat sales (rule D) to reconsider.
- **Open:** what Queen Gohma's Key Items screen shows when she gives an item that is not a key item.
- **Not from this branch** (also on main): the pause menu's Key Items tab opens only with a Spiritual Stone, so a
  medallion first leaves it unlabelled (question marks); the Threads of Time castle quest entry shows MsgNotFound
  after the `kaepora` fast start plus the Deku Tree blue warp.
