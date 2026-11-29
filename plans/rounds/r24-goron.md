# Round 24 — Goron (cs24a)

Branch `r24/goron`, base `7ad5444bcf78088bbe65756d8cb0fbbf472d3b6b`.
Model `openai-codex/gpt-6.1-sol`. Research and private packets:
`E:/OOTRemake/work/r24-goron/`. No game launch, boot check or player-folder write.

## 1. Adult Rolling Goron stop: Bow removed

**PLAYED**, Kareem, Longshot 3.2.0, 2026-11-28: repeated arrow hits and Hammer swings as adult
with a Bomb Bag but no Bracelet/other strength did not stop him. Source:
`E:/OOTRemake/work/rounds/r24/kareem-2026-11-28-seed.md`, section 1.
His stronger assertion that only bag bombs/Bomb Flowers work is **belief, not played**.
Rule q authorizes this tightening without another play. Hammer was never in the stop rule.

`remake/adult_goron_city.toml` removes only Bow from `Stop GC Rolling Goron as Adult`;
strength-copy/fixed-Bracelet flower use remains from round 22's played evidence.
Bombchus through `has_explosives` (requires the Bomb Bag) and the default-off
`logic_link_goron_dins` alternative remain until RG-C/RG-D are played.

Consumers of the same persistent event:

- `GC Rolling Goron as Adult`: cannot supply its reward from Bow alone; also explicitly adult-only below.
- `Goron City -> GC Shop` (`goron_city.toml:45`): adult access now waits for a remaining stop method,
  rather than Bow alone. The child explosives/strength/child-fire branch is unchanged.
- `Goron City -> GC Darunias Chamber` (`:46`): adult access, including onward access to lower Crater,
  now waits for a remaining stop method. The child's Lullaby branch is unchanged.
- `guarantee_trade_path` (`helpers.toml:85`) also reads the event: Bow alone no longer establishes this
  trade-route alternative. Its other branches are unchanged.

## 4. Native age, search and tracker

The existing `remake/gifts.toml` table now overrides the location rule to
`is_adult and 'Stop GC Rolling Goron as Adult'`. The native source is already cited there:
adult GoronCity Prefab118a -> adult Darunia Jr schedule ->
`SageOfFire:Step02_Npc_Goron_DaruniaJr_Adult_Talk` -> Event38 fork -> Event18 tunic hand-over.
See `r22-shops.md`, Tunic gifts. Persistent stop state is not permission for child Link to collect an
adult NPC's gift. No search-engine or tracker-specific exception was added.

`tracker/logic.py::_flag_open` already asks the authoritative search separately for each age;
`ui/static/tracker.js:583-587` already renders the returned flags correctly. Neither needs a patch.
The regression feeds actual corrected world reachability through `_flag_open` and the shipped JS:
`child=false, adult=true, either=true`; details say **In logic as adult**, not both ages.

### Comparable-check audit and fixes

Proposed by cs24a from the existing native census/flow evidence. These are tightenings, not new
shuffle admissions; existing `keep_vanilla` and `more` holds remain. All use explicit age at the
location, never an age tag on a persistent event. New overrides retain the translated `was`.

| Location | Persistent requirement retained | Native one-age evidence |
|---|---|---|
| ZD King Zora Thawed | King Zora Thawed | adult red-ice EventRequest11896564388441894476 -> SageOfWater Event242; r22-shops |
| Kak Anju Trade Pocket Cucco | Cojiro Access | Npc_Hylia_049_Adult ShowPocketCucco/Event234; gifts.toml |
| Kak Granny Trade Odd Mushroom | Odd Potion Access | SubEvent_GetSwordBigGoron Step04, Npc_Hylia_053_Adult/Event167 |
| LW Trade Cojiro | Odd Mushroom Access | Npc_Hylia_017_Adult/Event100/116; 03-game-data section19 |
| LW Trade Odd Potion | Poachers Saw Access | Step05, Npc_Kokiri_Fado_Adult/Event123 |
| GV Trade Poachers Saw | Broken Sword Access | Step06, Npc_Hylia_012_Adult/Event58 |
| DMT Trade Broken Sword | Prescription Access | Step07, Npc_Goron_Biggoron_Adult/Event232 |
| ZD Trade Prescription | Eyeball Frog Access | Npc_Zora_KingZora_adult/Event87/131; 03-game-data section19 |
| LH Trade Eyeball Frog | Eyedrops Access | Npc_Hylia_045_Adult/Event26/27/45; 03-game-data section19 |
| Kak Granny Buy Blue Potion | bottle and existing trade-unlock alternatives | Npc_Hylia_053_Adult/Event12; r22-merchants |
| LW Gift from Saria | previously True; now child-only | child-level contact group -> arrival ->0155/Event68, r14-steps72-76; child participant r21-pr40:309-319 |

The eight hand-ins additionally require native adult-usable shown trade variants:
`work/r13-item-grants/trade/REPORT.md` sections3-4, PouchTable Pa_ItemIcon_23 and native
ShowItemReplaceEvents. This is more than an actor-name suffix assumption.
The Saria guard is added to its existing `remake.toml` entry, not a duplicate override.

Literal world sweep for events named `as Adult`/`as Child` finds the adult Goron stop event;
the similarly named child Goron and Anju locations already have age guards. Event-only location
audit also reviewed trade Access, mask access, boss/door/world-state and song-source rules.
Physical-state events remain shared: well drain, gates, King Zora's moved position, Fire Temple
pillar, planted beans, and this shortcut must not be relocked merely because age changed.
DMT Eyedrops/Biggoron already require adult, and Song from Windmill already has its adult guard
(native Npc_Hylia_009_Adult lesson reader, 03-game-data section19). Child Castle/gallery/frog/song
checks are age- or region-guarded. Ice Cavern's lesson deliberately permits either age.

### Kareem's age answers, 2026-11-28 (via Claude)

- **Confirmed:** Market Mask Shop Items1–8 are child-only. Add explicit location guards, retaining
  their existing quest/remote-visit requirements and persistent Mask of Truth Access event.
- **Confirmed:** Wasteland Bombchu Salesman/carpet merchant is adult-only. Retain jumpslash,
  native price/capacity and all current shuffle holds; tighten only the location's age.
- **PLAYED today as child:** Sheik at Colossus works; the native adult cutscene morphs child
  Link's model, but the lesson functions. Current rule is already `Ocarina`, with no adult guard,
  so no loosening or post-0.3.0 code change is necessary. Existing tests cover both instruments
  at both ages; append the played provenance to the lesson source.
- **Unresolved, unchanged:** LH Lab Dive. Kareem is unsure; native
  Npc_Hylia_045_Child/Event113 alone does not rule out adult shared-flow dispatch.
  Other Sheik lessons retain existing adult guards; their child dispatch is not newly certified.

Claude requested these two tightenings before 0.3.0. The candidate on `1dbbf115bf70` was
stopped at a returned-row boundary; its partial results are superseded. Baseline350 stands,
and cs24a retains the gate lock for focused tests, new FROZEN, candidate350 and the full gate.

## Focused proof so far

No non-bootcheck Longshot/Hookshot process at stage start. Locked dependencies installed with
`uv sync --frozen --extra ui`. All OOT variables unset; `CLAWSHOT_WORKERS=1`:

```text
uv run --with pytest-xdist pytest -n 2 -q \
  tests/test_world_remake_adult_goron_city.py tests/test_tracker_logic_ui.py
88 passed in 29.23s
```


Headless Chromium, shipped HTML/JS/CSS with synthetic backend metadata and the actual corrected world
flags: no page errors. Selected Either age/Child/Adult in the real Checks control; Gift detail stays
adult-only, Child row is out of logic, Adult/Either rows are in logic. Screenshots personally viewed:
`work/r24-goron/goron-{either,child,adult}-1280.png` (1280x860). Receipt `browser-proof.json`.
Initial browser launch exposed a missing newer cached browser under the isolated LOCALAPPDATA;
used the installed Chromium1234 executable. Corrected the renderer fixture's generic Chest kind
to the native Gift kind before the recorded captures. Throwaway browser runner deleted.
Scoped Ruff format/check: two files formatted, all checks passed.
Covers Bow alone, Bow+Bag, Bow+Bag+Hammer without strength; the stop event, both adult doors,
and the adult gift after a real flower-capable stop with both ages reachable.

After the core commit `523fbbbee2`, `git rebase main` reported already up to date.
The Bow regression now uses production progressive-copy counters, matching the reported Quiver:
the focused command also includes `tests/test_r22_goron_flowers.py`; **92 passed in35.29s**.
Native focused proof, OOT_ROMFS/NUP/DUMP set to the round24 paths and one worker:
`uv run --with pytest-xdist pytest -n2 -q tests/test_event_registration.py tests/test_tunic_gifts.py`:
**19 passed in294.55s**. Existing production coverage pins still bind; no re-pin.

## 2. Private rolling checks: preparation

Selected candidate natural base was copied again from the authorized r23 private baseline to
`work/r24-goron/natural-base/`. Source progress SHA256:
`1055163e77c31026e683d4034ae94ccf2276f1a678b76607cbf8946aec428e8f`.
Readback: adult, all three strength stocks zero, Bomb Bag and Bow owned; Bombchus and Din's Fire
both absent. Hammer is owned but its failed stop method is already played. No source save changed.
Viewed `natural-base-thumb.jpg`: adult Link on Death Mountain Trail beside a small dark hole,
Navi ahead, stone wall to his left. No seed placements were read or reused.

The native survey (`natural-survey.json`) read 2,963 backup progress files: none was adult with
zero strength and a Bomb Bag. Thus this newer authorized natural base is used instead. Its fire
quest is `StopDaruniaJr`, `SageOfFire_GenerateDaruniaJr=true`, lift grade `None`, magic240.
Neither stopping state nor quest/age/magic will be edited. RG-C adds only Bombchu ownership/stock20;
RG-D adds only Din's Fire ownership/stock1. Each is one item grant, not a bag or strength grant.

Each row has independent candidate/control profiles. Control is independently built from
`7ad5444b`; both arms use Chest-only shuffle, so the tunic gift and stop mechanism remain native.
These diagnose existing alternatives, not a gameplay patch: candidate/control are expected to
show the same native reaction, not an artificial fixed/control contrast. A failing alternative
will be removed later in its own tightening commit; no such future outcome is assumed here.

### RG-C — Bombchus (private seed 24010071; estimated 6–8 minutes, candidate arm only)

1. After Claude's boot check, use `work/r24-goron/RG-C-candidate.bat --live`.
   Control is **OPTIONAL**, only if the candidate looks wrong.
   Both are **Longshot 3.2.0**. Default double-click stays dry; `--live --dry-run` also stays dry.
   Never run both arms together. Load the sole natural adult Death Mountain Trail save:
   28 November2026,17:48; thumbnail described above. Do not load another seed.
2. Verify no Goron's Bracelet/Silver/Golden strength, Bomb Bag present, Bombchus20; Din's Fire absent.
   Bag-bombs-without-Bracelet is off. Do not obtain another stopping item or use a flower/bag bomb.
3. Walk up the Trail into Goron City, or use Debug Teleport to Goron City and let the arrival finish.
   No map/minimap test; no Debug age change or inventory cheat. Go to the middle ring.
4. Send a Bombchu into the rolling Goron as he approaches, so its explosion clearly contacts him.
   A miss is inconclusive, not a failed alternative. Try several clear contacts, stopping if stock is gone.
5. **Pass:** he stops rolling and talking to him starts the adult tunic/Fire Temple conversation.
   **Fail:** clear contacting Bombchu explosions never stop him and that talk cannot start.
   A brief flinch without stopping/talk is not pass. Note contact count and remaining ammo; save the log.

### RG-D — Din's Fire (private seed 24010072; estimated 6–8 minutes, candidate arm only)

1. Independently use `RG-D-candidate.bat --live`, same **Longshot 3.2.0** and natural
   profile; control is **OPTIONAL**, only if the candidate looks wrong. Load the
   DMT thumbnail. Verify no strength, Bomb Bag/Bow present, Din's Fire owned, full magic; no Bombchus.
2. Follow RG-C's approach. Stand on the rolling route and cast Din's Fire as he passes through the
   expanding fire. No other stopping method, item grant or age change.
3. **Pass:** he stops and the tunic/Fire Temple talk starts. **Fail:** several visibly overlapping
   casts do not stop him or permit that talk. Missed timing/empty magic is inconclusive; report it
   rather than claiming the method failed. The generator's Din trick remains default off.

For both rows, retain the arm's `longshot_log.txt` and its own
`mods: Banc/GoronCity/GoronCity_Adult_Dynamic.bcett.byml.zs <- <arm mod path>` proof.
No stopping/rock-damage mechanism is patched. Each Banc has ordinary shuffled chest reward fields;
all other actors match the dump, and candidate/control Banc hashes match within each row.
No need to collect the tunic or disclose unrelated rewards; the native conversation beginning decides
the stop alternative. Exit Longshot before changing arms. Save/Continue is not needed to establish a
one-hit stopping mechanism. These rows are **READY (play-held)** after20 successful dry-runs;
Claude is separately boot-checking the five candidate mods. No native reaction is certified by that.

## 3. Shortcut and 5. Sweep/gates

Native data audit is complete; no shortcut rule changes are justified. Parent freshly read the
plant/fruit/rock/Din inventory packs from the read-only dump; detailed research is
`work/r24-goron/{gc-woods-warp-trace.md,native-reaction-packs.json,native-din-runtime.json}`.

- `Obj_BombFlower_A_03` holder component creates `_A_01` fruit. Fruit
  `Life/DamageParameters/BombFlower_Fruit`: Arrow1499870550 and Fire1305706849 rates1, life1.
  Fruit-root nodes42/44/43 ->51 request death; native BombFruit attack is Bomb3237216321, power2,
  with `Chemical/ElementParam/BombFruit_ExplodeBlast` Size4.3.
- Wall `Obj_Goron_BrokenRock_A_01` inherits WallCrack; CrackStoneObject rates Arrow/Fire0,
  Bomb/Hammer100, life6. Logic `Gimmick_GoronCity_BrokenRock_4403` death node7 ->6 ->4 sets
  `GoronCity_LostWood_WallCrack_Broke`, identifying the actual tunnel blocker.
- Adult rock8668774813841012997 has nearby adult flowers5910886142396158289/3696732274688834923
  (1.71/2.75m), plus the earlier cited pair9706505068154001370/7238665186396676143 (3.00/3.35m).
  Thus Bow has a real candidate fruit mechanism, not direct rock damage. Din has a Fire-sensitive
  fruit but its actual cast registration/contact path is not established by its inventory pack.
- **Unresolved:** Size's effective damage radius/shape, receiver/LOS and in-place blast reach.
  Fruit chemistry also overrides IsBurn=false, so a generic Fire rate alone is not proof of a
  Din ignition. Retain both inherited alternatives; stage RG-WB/RG-WD, not a speculative removal.
- Lost Woods side: `lost_woods.toml:43` freely reaches `GC Woods Warp`; `goron_city.toml:58`
  sets the same event from blast/smash or Din, `:61` gates City, `:62` returns Woods.
  No flower is placed in LostWood and no second rock exists there. Direct fire damage is0,
  but reaching a City-side fruit through/behind the blocker remains a geometry/contact question.
  That side has no Bow alternative to remove; retain its Din until the separate approach check.

The Nov28 rolling fixture has `GoronCity_LostWood_WallCrack_Broke=true`; it is **not** suitable for
shortcut rows. No flag reset is hidden in the one-item allowance. A separate natural closed-wall
fixture is now qualified: the native-aged r16 Temple first-pull adult copy cited in
`r18-equipment.md:79`, SHA256 `adaaaa8a87c43514740565e6d09999aff7ca73efa0d8007ae346e8b02068afae`.
Wall remains false; no strength/Bag/Hammer/Bombchus/Bow/Din, magic0, Mido chests unspent.
No shortcut save edit: the private seed supplies the tested item naturally at Mido's near-left
chest. The pool-preserving swap passes the beatability oracle in each arm. Paired sweeps are
complete below; the exact-head full gate follows the receipt-only commit.

Age-class focused proof before final rebase, all OOT variables unset, one worker:
`uv run --with pytest-xdist pytest -n2 -q tests/test_native_gift_ages.py
tests/test_world_remake_adult_goron_city.py tests/test_r22_goron_flowers.py
tests/test_tracker_logic_ui.py tests/test_gifts.py`: **160 passed in20.65s**.
The ten extra adult checks are tested both without and with their persistent event, with both
ages able to reach the source region; Saria is tested at the bridge for both ages.
Scoped Ruff format/check: three files formatted; all checks passed.

Additional age answers focused proof (all OOT variables unset, `CLAWSHOT_WORKERS=1`, pytest `-n2`):
`tests/test_native_gift_ages.py tests/test_world_remake_adult_goron_city.py
tests/test_r22_goron_flowers.py tests/test_tracker_logic_ui.py tests/test_gifts.py
tests/test_song_lessons.py tests/test_gifts_merchants.py`: **258 passed in30.09s**.
Scoped Ruff format/check passed. The added cases preserve incomplete/completed mask requirements,
reject adult mask access after a persistent unlock, and reject a child with a jumpslash weapon
at the carpet merchant. Existing song tests already exercise child/adult Colossus with each Ocarina.
An initial shell-quoted CIM query was invalid; the corrected query printed zero player processes.
The focused run used the safe n2/one-worker cap regardless.

### Paired release-candidate sweep

Completed baseline `7ad5444b` versus candidate `f3b9dcf56f`, identical recipe strings and private
seed ranges, six workers. The baseline is the original successful350; the cancelled150-row
old candidate is excluded. Counts/digests only: `work/r24-goron/paired-sweep-counts.json`.

| Cohort | Seeds per arm | Main exhausted | Candidate exhausted | Retried, each arm | Changed placements | Changed spheres |
|---|---:|---:|---:|---:|---:|---:|
| Broad | 200 | 0 | 0 | 0 | 11 | 75 |
| Defaults | 50 | 0 | 0 | 0 | 0 | 0 |
| Recommended | 50 | 0 | 0 | 0 | 0 | 0 |
| BowEarly | 50 | 0 | 0 | 0 | 5 | 45 |

Broad explicitly has **Gift shuffle on**, including round23's merchant sales, and
**songs anywhere**. Production admission proof `broad-admission-proof.json` confirms songs and
ocarinas remain eligible for PR42's new source families: BossHeart, Cutscene, NPC, Scrub, Token
and KeyPickup; Ocarina of Time/songs also allow Freestanding. Fairy Ocarina's Freestanding hold
remains respected. These are eligibility facts, not a claim that every sampled item used each type.
The effective expanded shuffle kinds and identical per-arm recipe strings are retained in receipts.
No settings changed from0.2.9.

BowEarly is Broad plus starting Ocarina of Time/Bow, open Forest/door, free time travel and shuffled
Master Sword. It binds the change:5 placement/45 sphere deltas, and all50 lose the old Bow-only
adult gift credit. The same independent source probe loses that credit in all350 candidates.
All350 seeds per arm finished without exhausted or retried fills.

### Private packet dry-run receipt

**READY (play-held), built not played:** RG-C, RG-D, RG-WB, RG-WD, RG-WD-LW in that human order.
Kareem plays each **candidate only**; every control is **OPTIONAL**, only if its candidate looks
wrong (Claude's review, 2026-11-28). `work/r24-goron/PLAY.md` is the standalone checklist:
candidate launchers, correct thumbnail, inventory qualification, steps, pass/fail/inconclusive
criteria and one-arm estimates (C/D6–8 minutes; each shortcut12–15 minutes).

Eight independent native mod builds (candidate `f3b9dcf56f`, control `7ad5444b`) plus separate
Lost Woods approach copies yield ten user/mod pairs. All20 dry-runs passed: default launch
and `--live --dry-run`, even with parent `CLAWSHOT_DRY_RUN=0`. Each enables exactly one own mod,
loads only its own slot00, uses Longshot3.2.0 and clears HOS_FS_OVERLAY.
`packets-dry-run.json` and per-arm build/save receipts retain arguments, hashes and paths.
C/D private copies change exactly the tested item's IsGet/stock words; W copies are byte-identical
to their closed-wall base. Source save hashes remain unchanged.

A diagnostic whole-file-equality assertion failed: the generator legitimately patched four City
chests. Printed every arm/dump hash, then compared actors by Hash: only Obj_TBox_A_01
Drop__DropActor/GetEventName fields differ; stop/flower/rock actors are unchanged.
All four candidate/control Banc pairs have equal hashes; `native-diagnostic-diff.json` records
the cause. Corrected earlier "unchanged diagnostic copy" wording; no mod rebuild is needed.
cs24a did not launch Longshot. Claude is boot-checking five candidate mods in separate
bootcheck-tagged profiles; native reactions still require Kareem's play.

This receipt-only round-file commit is the final source head for one full format/lint,
synthetic and dump gate. The owned lock remains held; the detached below-normal runner checks
player CIM before each test tier and uses the requested n8/4 and n8/3 caps only with no player
game (otherwise n2/one worker). Gate results and final SHA will be posted to `cs-r24` without
another code/receipt commit, preserving the exact tested merge head.

## 0.3.1 played follow-up

Claude relayed Kareem's results on2026-11-29: **Longshot3.2.0**, supported game build
`e0f3ccfa` (Version1.1.1), the private candidate packets built from `f3b9dcf56f`;
the code shipped via `26eb1aaf` (receipt-only final head `d3d6379e`), release0.3.0 `132a10c3`.

- **RG-C PASS**, private seed24010071: one Bombchu stopped the adult Rolling Goron.
  Natural adult fixture, Bomb Bag, no Bracelet/other strength. Keep Bombchus through
  `has_explosives`; its existing Bomb Bag requirement remains.
- **RG-D FAIL**, private seed24010072: Din's Fire's cast is too slow even to hit him.
  Remove that alternative from the stop event. This does not prove fire immunity.
- **RG-WB / RG-WD NOT RUN**, not failed: Kareem reported no Bow / no Din's Fire;
  Claude is checking whether he opened the private Mido near-left chest. Do not alter
  either shortcut rule. **RG-WD-LW:** no result supplied; still pending.

At Claude's request, branch `r24/goron2` starts from main `248beae0` and targets0.3.1.
No version bump, game launch, save/mod write or packet rebuild. Native reactions are unchanged.
The stop event's remaining adult alternatives are strength/played fixed Bracelet/Bomb Flowers
and explosives. Its gift, adult shop, Darunia's chamber and trade-route consumer keep the same
event; only a forced Din-only route loses credit. Child routes are untouched.

### Sole-purpose trick withdrawal and release-note correction

`logic_link_goron_dins` had one live remake rule consumer: this stop event. Remove that branch.
The translated `goron_city.toml` and false trick declaration remain translation history, not a
live alternative. Do not edit generated files or remove the false-value input compatibility.
Existing shared `validate_logic_overrides` already refuses enabled input at CLI, app/import and
native generation boundaries; no second validation/retirement convention is needed.
`tests/test_settings_native_logic.py` already parametrizes this exact key over all four boundaries.

**One-line0.3.0 release-note correction:** players cannot enable it today:
`--logic logic_link_goron_dins=true --print-settings` exits2 with
“isn't supported in the remake yet”; no UI switch exists. Observed before edits on main248beae0.
The standalone world model already refuses explicit true too ("stays off until it is verified");
only editing a custom research specification could have made the imported branch live.
The generic CS1 codec stays generic, old explicit `false` remains accepted, and true is not silently
rewritten to off. Public settings/logic docs now distinguish this from the still-unplayed shortcut.

### Verification and default-placement impact

Focused run, OOT variables unset, `CLAWSHOT_WORKERS=1`, pytest `-n2`:
`tests/test_world_remake_adult_goron_city.py tests/test_r22_goron_flowers.py
tests/test_native_gift_ages.py tests/test_settings_native_logic.py tests/test_settings.py
tests/test_app_schema.py tests/test_tracker_logic_ui.py`.
Initial result: **951 passed,1 failed in120.68s**. The new test had incorrectly expected the
standalone model to accept true; its printed WorldError proved the existing guard at
`world/load.py:333`. Corrected that test to require refusal, not bypass it. Only the two changed
parameter cases were rerun: **2 passed in5.26s**. Scoped Ruff format/check passed.
The retained Bombchu tests cover no bag, bag alone, and bag+Bombchus without strength,
including the gift and both adult doors. Two non-bootcheck processes were observed; all focused
work stayed at the safe n2/one-worker cap. No full suites, lock acquisition or seed generation.

**No paired sweep is needed:** the trick defaults false and enabled public inputs were already
refused. `Compiler._bool_op` short-circuits false before compiling the Din operand. A throwaway
comparison reinserted the old event expression and compared compiled function code, defaults and
closures, dependency reads and effective settings against the corrected expression. All are
identical for **Defaults, Recommended, Broad and explicit legacy-false/free-time-travel**.
The event's seven dependencies contain no Din/magic count. All other rules/fill code are unchanged;
therefore default placements/spheres cannot change. This is compiler-equivalence evidence, not
a claim of a seed sweep. Receipt: `work/r24-goron/default-equivalence-031.json`.
The proof initially assumed a raw string node; printing the actual rule/source dict identified
that harness error, corrected before its one successful rerun. Throwaway runner deleted.

FROZEN will be posted with this commit; full format/lint/synthetic/dump gates await Claude's
gate-order slot. The tightening needs no new play; the unrun shortcut rows remain pending.

## 0.3.1 shortcut results

Supersedes the earlier NOT RUN / pending status: after opening Mido's near-left chest, Kareem
played the `f3b9dcf56f` candidate packets on **Longshot3.2.0**, supported build `e0f3ccfa`;
Claude relayed these results on2026-11-29.

- **RG-WB FAIL**, seed24010073: Bow does not light the Bomb Flower. Remove only Bow from the
  City-side `GC Woods Warp Open` event in its existing `remake/adult_goron_city.toml` override.
- **RG-WD PASS**, seed24010074: Din's Fire opens the shortcut from Goron City.
- **RG-WD-LW PASS**, independent original closed-wall profile, same private seed24010074:
  Din's Fire opens it from Lost Woods. Its translated event already accepts Din; no second
  override or loosening is necessary. Keep Din on both sides.

The failed rolling-Goron Din method remains a separate tightening (`1125d99514`).
This shortcut change is its own commit, per Claude. The old FROZEN head is superseded.
An ordered-lock impact audit will generate **v0.3.0 `132a10c3`**, keep its placements fixed,
remove **only** the Bow shortcut branch, and compare the complete collected-location closure
and win/return safety per seed (Broad200, Defaults50, Recommended50). No ZD/Din-stop or later
world correction is included in that compatibility counterfactual. Broken-seed counts must be
posted before paired/full gating; any broken seed stops that plan for Claude's hotfix decision.

Shortcut-topic focused proof: OOT variables unset, one generator worker, `pytest -n2` on
`tests/test_r22_goron_flowers.py tests/test_world_remake_adult_goron_city.py
tests/test_tracker_logic_ui.py`: **100 passed in35.32s**. Scoped Ruff format/check passed;
no player processes at stage start. Covers Bow denial, retained Din from each side and existing
stop/age/tracker consumers. No seeds or full gates were run for this topic commit.

## 0.3.1 Zora's Domain hidden hole

Separate topic commit, at Claude's request. Kareem (Longshot3.2.0, report2026-11-29)
says its cover opens with bomb or Hammer, not Song of Storms. cs24d's native evidence:
`E:/OOTRemake/work/r24-rupees/s2-zora/report.md`, lines48-57:
`Land_Zora_HidingHoleCover_A_01` Hash13590128656727522529 inherits
`Land_HidingHoleCover_BrokenBomb_Base`, LifeRef WallCrack; CrackStoneObject Bomb/Hammer100,
no ocarina sensor; prefab `HidingHole_Level_Hole_29_Prefab_d055` /
`CorrectSound_TheHiddenHole_CrackedFloor`. The separate River Storms cover has an ocarina
sensor; do not generalize that mechanism to Domain.

Change the existing `[exits."Zoras Domain"."ZD Storms Grotto"]` rule in
`remake/child_zoras_domain.toml` to `can_blast_or_smash`; retain its translated
`was = "can_open_storm_grotto"`, not the already-overridden Storms expression.
No second override, region rename or rupee admission. Correct the old Fairy source's
descriptive "Song of Storms hole" wording; its rule stays false.

Whole-source audit: no adult override duplicates this exit. The shared region/exit applies
to both ages despite the child filename. Tracker route logic rebuilds `patch.logic_world`
and uses the authoritative Search; its only Storms entries are legitimate song inventory
mapping, not this route. No tracker-specific rule or patch is needed.
On base248beae0 the grotto has no locations and Fairy=false, so this changes region access
without necessarily changing current placements; report measured paired-sweep deltas.

ZD-topic focus: OOT variables unset, `CLAWSHOT_WORKERS=1`, pytest `-n2` on
`tests/test_world_remake_zoras_domain.py tests/test_r22_goron_flowers.py
tests/test_world_remake_adult_goron_city.py tests/test_tracker_logic_ui.py`:
**111 passed in20.54s**; scoped Ruff format/check passed. The shared-age cases cover child
bombs, adult bombs/Hammer, unusable child Hammer, bag-only failure, Bombchus and Storms-only failure.
No player processes at stage start.

Pre-FROZEN native pin/production contract: `pytest -n2 -q tests/test_event_registration.py`,
round24 OOT_ROMFS/NUP/DUMP paths, one worker, detached BelowNormal/no deadline:
**15 passed in263.40s**. Existing coverage pins bind; no re-pin.
An earlier over-broad focus command included `test_world_data.py` and hit its240s tool cap
without an assertion failure. Inspection showed that file includes200 generated seeds; this was
an inappropriate outside-lock workload, not accepted sweep evidence. No matching pytest process
remained; the bulk file is deferred unchanged to the ordered full synthetic gate, not removed or
counted as passed. The actual four-module focus above then completed uncapped/detached.

Claude corrected the dependency order: **line4 goron2 GO**, after cs24c's01:27 LOCK RELEASED;
cs24d is not gating and follows goron2. Freeze this code, take the lock atomically and post
LOCK HELD; audit0.3.0 first. Any broken sample stops before paired/full gating. Otherwise retain
the lock for paired350 versus248beae0, then a receipt-only round-file commit/re-FROZEN and
one full gate on that exact final head; no product changes between those stages.

## Released0.3.0 impact audit — before031 gating

Candidate code FROZEN **cdf1ddcade0ae523b74b1636adc1ef844f8a35f7** (Bow topic14884cc196,
ZD topiccdf1ddcade; prior Din-stop1125 retained). Corrected line4 lock acquired and posted
03:12 on2026-11-29 after cs24c's01:27 release; player count0, six workers, detached
windowless BelowNormal, no deadline. No paired or full gate ran before this result.

Source is exact released **v0.3.0 /132a10c3**, production preparation captured separately
for each preset. Generate each old seed normally, retain all placements, rebuild its old
world changing **only** the GC-side shortcut event to remove Bow, replay from the original
starting inventory. Compare the complete original collected-location closure, not just the
goal; require goal/return safety too. This counterfactual includes neither the ZD loosening
nor the separate Din-stop change. No re-fill or regenerated replacement placements.

| Preset | Old seeds | Broken | Lost-location seeds | Unsafe goal/return | Sphere changes |
| --- | ---: | ---: | ---: | ---: | ---: |
| Broad | 200 | 0 | 0 | 0 | 1 |
| Defaults | 50 | 0 | 0 | 0 | 0 |
| Recommended | 50 | 0 | 0 | 0 | 0 |

All300 cases unique and completed; audit errors0, retries0, exhausted0.
Every location the original seed collected remains collectible. Broad private seed24011045
changes spheres but retains every collected location and a safe win/return; other299 have
identical sphere hashes. **No sampled0.3.0 seed breaks**; this is not a proof over every seed.
Whether to hotfix remains the maintainers' release decision. Main agent reviewed and posted
the counts before authorizing paired350; own lock retained.

Audit587.0s. Private evidence (no game data copied into this repo):
`E:/OOTRemake/work/r24-goron/followup-031/impact-v030/report.json` and
`E:/OOTRemake/work/r24-goron/followup-031/audit-cdf1ddcade0ae523b74b1636adc1ef844f8a35f7/`.

## Paired350 —031 candidate versus248beae0

Under the same corrected-line4 lock, after reviewing/posting the0.3.0 result, compare
exact baseline **248beae0** with code **cdf1ddcade**. Both use the existing production
preparation harness and identical private seeds/settings. Broad200, Defaults50,
Recommended50, BowEarly50 (Broad with explicit Bow kit). Player count0 before both arms;
six workers, detached/windowless BelowNormal, no deadline. Baseline622.0s, candidate609.0s.

| Preset | Seeds per arm | Exhausted baseline/candidate | Retried baseline/candidate | Placements changed | Spheres changed |
| --- | ---: | --- | --- | ---: | ---: |
| Broad | 200 | 0 / 0 | 0 / 0 | 0 | 1 |
| Defaults | 50 | 0 / 0 | 0 / 0 | 0 | 0 |
| Recommended | 50 | 0 / 0 | 0 / 0 | 0 | 0 |
| BowEarly | 50 | 0 / 0 | 0 / 0 | 0 | 5 |

All700 generated seeds pass goal/return checks. **Measured placement movers are0 for
every preset**, not an assumed nonzero effect from ZD's looser exit: the current grotto
has no admitted locations and Fairy=false. Sphere timing changes in1 Broad and5 BowEarly
cases; unchanged placements are not the same claim as unchanged access timing.
Evidence: `E:/OOTRemake/work/r24-goron/followup-031/paired-counts.json`,
`paired/sweep-main/report.json`, `paired/sweep-head/report.json`, and
`paired-cdf1ddcade0ae523b74b1636adc1ef844f8a35f7/result.json` under that same private root.

This receipt-only commit makes no product/test/pin changes after the paired sweep.
Re-FROZEN exact head and the single full gate's receipts are published to cs-r24;
the owned lock spans these stages and is released only after that gate succeeds.
