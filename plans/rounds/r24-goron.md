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

Comparable-event/native-one-age audit is in progress; findings will be recorded before freeze.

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

### RG-C — Bombchus (private seed 24010071; estimated 6–8 minutes per arm)

1. After Claude's boot check, use `work/r24-goron/RG-C-control.bat --live`, then candidate separately.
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

### RG-D — Din's Fire (private seed 24010072; estimated 6–8 minutes per arm)

1. Independently use `RG-D-control.bat --live`, then candidate, same **Longshot 3.2.0** and natural
   DMT thumbnail. Verify no strength, Bomb Bag/Bow present, Din's Fire owned, full magic; no Bombchus.
2. Follow RG-C's approach. Stand on the rolling route and cast Din's Fire as he passes through the
   expanding fire. No other stopping method, item grant or age change.
3. **Pass:** he stops and the tunic/Fire Temple talk starts. **Fail:** several visibly overlapping
   casts do not stop him or permit that talk. Missed timing/empty magic is inconclusive; report it
   rather than claiming the method failed. The generator's Din trick remains default off.

For both rows, retain the arm's `longshot_log.txt` and its own
`mods: Banc/GoronCity/GoronCity_Adult_Dynamic.bcett.byml.zs <- <arm mod path>` proof.
No new modified native stop flow is claimed: this Banc is an unchanged diagnostic copy in both arms.
No need to collect the tunic or disclose unrelated rewards; the native conversation beginning decides
the stop alternative. Exit Longshot before changing arms. Save/Continue is not needed to establish a
one-hit stopping mechanism. These rows are **staging instructions, not READY until dry-run receipts**.

## 3. Shortcut and 5. Sweep/gates

Native flower reaction/placement trace and Lost Woods-side audit in progress. No shortcut alternative
has changed yet. Sweeps/full gates not yet run; no READY or gameplay certification claimed.
