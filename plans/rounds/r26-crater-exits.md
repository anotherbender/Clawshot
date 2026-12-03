# Round 26 — adult Death Mountain Crater exits (cs25b)

## 3 December follow-up — the summit-side Hammer descent needs the Goron Tunic (Claude)

Not released without this condition: 0.3.3 shipped STRICT2, and the DESCENT loosening below reached main only.

- **Crossing after the break is played.** Kareem, 2026-12-03: "Yeah, I jumped across and could access the
  other side fine".
- **The same leg in a real seed, without the Goron Tunic.** Kareem, 2026-12-03, his own seed on main,
  Longshot 3.2.0, adult with the Hammer, no Tunic, no Hover Boots: "the voidout wasn't a problem, the issue
  was not having Goron Tunic and trying to void-break the rock and run into the grotto before catching fire."
- **Claude, 2026-12-03, Kareem informed:** `DMC Ladder Area Nearby -> DMC Lower Nearby` changes from
  `(can_use(Megaton_Hammer) and can_take_damage) or (is_adult and can_use(Hover_Boots))` to
  `(can_use(Megaton_Hammer) and can_take_damage and can_use(Goron_Tunic)) or (is_adult and can_use(Hover_Boots))`.
  A tightening of one alternative on one edge: main's rule AND the Tunic. The Hover alternative, the ascent,
  the Fairy rock, the bridge, bean and trail rules are unchanged.
- **Still unplayed:** the Hammer descent with the Tunic worn in a seed (the 2 December break was on the
  unmodified game with restored rocks); protection from the void-out under one-hit KO.
- Tests: `tests/test_world_remake_adult_crater.py` (Hammer without the Tunic is not counted; protection does
  not replace the Tunic; the lower grotto, Fairy and Goron City backdoor wait for it) and
  `tests/test_world_remake_adult_goron_city.py` (the crater backdoor case).

## DESCENT — played Hover both ways and jumping Hammer with a void-out

**Branch `r26/crater-descent`; NOT for 0.3.3.** Claude directed this change on
2026-12-02 after Kareem played CRATER-ROCKS. Version0.3.3 shipped STRICT2;
this branch waits for Claude's separate evening gate GO. No version bump,
seed build, game boot or gate is part of this work.

The requested main`a0df47eb009ac27c271408bf9ae87ce27ac0fff1` was merged
into the previously empty descent branch with `git merge --ff-only` (fast-forward
from`800a4598`), not rebased. Frozen`r26/crater-exits` remains unchanged.

After the initial frozen logic head`a065481b09dd7f4f3beb3ff3eda478b539e36a4d`,
Claude reported0.3.3 published and directed another **merge, never rebase**.
Main`d530e8403cb05baa45b2a53125f70912ef3a09f6` was merged normally.
The follow-up documentation commit replaces the new release's stale "Hover not
counted yet" wording in README's recent checks **and known issues**, and in
`docs/logic.md`, with the actual adult-Hover-both-ways and damage-guarded reverse
Hammer rules. It preserves the separate Bolero arrival guard and unplayed bean/
OHKO protection limits. Wording was checked against the existing crater rules;
no logic/test file changed and the56-file proof below was not rerun for prose.

### Played report and explicit policy boundary

Kareem via Claude, **2026-12-02**, **PLAYED on the unmodified game,
Longshot3.2.0, restored rocks**:

> 2. Hover Boots works around the boulder in both directions. Yes, you need to void out but you can jump and hit the boulder, and get respawned where you were, I think it counts. Hammer for Fairy entrance.

**Claude's interpretation, not additional words attributed to Kareem:**

- **(c) PLAYED PASS:** adult Hover, GC side to summit, left rock standing.
- **(b) PLAYED PASS:** adult Hover, summit to GC side, left rock standing.
- **(a) PLAYED PASS WITH A VOID-OUT:** jumping Hammer hit from the summit side
  breaks the left rock; Link falls, voids out and respawns on the summit side.
  **Plain walk-down is not stated and the surviving saves do not establish it.**
- **Fairy:** Hammer breaks the right entrance rock; standing side not stated.
  Its independent Hammer entrance/return and reward rule are unchanged.

**INFERENCE (Claude):** accept (a)'s break and same-side respawn as permitting
the reverse traversal after clearing the rock. This explicitly supersedes the
external proposal's requirement for a separately stated plain walk-down;
it is not a newly invented played walk or an escape by dying/reloading a save.
**INFERENCE (Claude):** guard that Hammer alternative with the existing
`can_take_damage` helper to model surviving one unavoidable hit.
The helper is `damage_multiplier != 'ohko' or Fairy or can_use(Nayrus_Love)`
(`world/helpers.toml:54`, already used by this crater file's wall-heart rule).
Bare Hammer is therefore rejected at one-hit-KO. Fairy or usable Nayru passes
the existing abstraction; neither was played as void-out protection here.
Non-OHKO uses the helper's existing abstraction, not a new current-health counter.
**INFERENCE (Claude):** both new Hover alternatives are adult **usable**
Hover Boots only, no child possession or trick credit, and do not require damage.
Both changed source strings contain the full dated report and label these inferences.

### Read-back — no boot, no save writes

Played run:
`work/r26-crater-exits/rows/CRATER-ROCKS/runs/run-74f70507f4b64ccfb309c5902cfc9b3e`.
Claude's killed`run-144632` was ignored. Only initial`slot_05` and final`slot_00`
survive; `save` and`save-work` progress copies match by SHA256.

| Actor flag | Initial slot05 | Final slot00 |
|---|---|---|
| A_02 Static12575210264974120106 | unset | set |
| A_02 Dynamic8679993994356197333 | unset | set |
| A_01 Dynamic10291266372915035962 | unset | unset |
| A_01 Dynamic2109842002649137583 | unset | unset |

Initial slot05: adult`Market_Adult`, Temple of Time, saved at
`(84.751,104.081,-34.000)`, life36/48 (9/12hearts), unchanged pinned progress
SHA256`e276c5fffb9ccb33003ba1e002b3560d21ea75d3bd91ea61b055a7bddfbe1a8e`.
Final slot00: adult`DeathMountainCrater_Adult`, saved beside the western Fairy
mouth at`(-34.500,120.979,24.738)`, life32/48 (8/12hearts), progress
SHA256`56b2cb4cedbb1b88f606478a0662d55e04c71b80d1e43e1a084e2d04fc38bc32`.
Its published progress mtime is2026-12-02T20:06:21.568552Z.
There is **no intermediate one-rock save**: per-break order and the individual
LEFT/RIGHT A_02 hash assignment are not recoverable. Combined with the two-rock
player report, both pictured rocks are the **A_02 pair**, not the A_01 pair.
The net one-heart loss fits the reported void-out, but immediate pre/post-jump
life and precise damage attribution are not captured. A final Fairy-side position
does not prove a normal no-Hover walk down.

The run log: line1 Longshot3.2.0/source`1f0bf123`; line12 **mods: none**;
line226 mounts this run's isolated save-work; line2802 adult Market;
line3209 prep teleport to`Crater_GoronCitySide`; line3344 adult Crater;
lines7482/7484 publish two/one save files; lines10331/10332 orderly window close.
**No crash event**: line5 is the startup crash-window watcher notice only.
External read-only receipt:
`work/r26-crater-exits/crater-rocks-readback-74f70507f4b6.json`.
No baseline or played save/log was edited.

### Edge ledger — only the local ascent and descent change

Here **H** =`can_use(Megaton_Hammer)`, **V** =`is_adult and can_use(Hover_Boots)`,
**D** =`can_take_damage`, and **R** is the original main approach/trick expression
retained **verbatim** in edge2's`was`.

| Edge | STRICT2 | DESCENT | Evidence / decision |
|---|---|---|---|
| 1 Lower Local → Ladder Area Nearby | H | H OR V | (c), adult Hover with rock standing |
| 2 Ladder Area Nearby → Lower Nearby | H AND R | (H AND D) OR V | (a), jumping Hammer + void-out; Claude's traversal/survival inferences; (b), adult Hover with rock standing |
| 3 Lower Nearby → Fairy | H | H, unchanged | independent right entrance |
| 4 Fairy → Lower Local | H | H, unchanged | independent right return |
| 5 Upper Local → Central Nearby | H AND inherited Tunic/Longshot/damage | unchanged | no new direct Longshot bypass |
| 6 Central Local → Upper Nearby | H AND inherited adult bean clause | unchanged | no played bean bypass |

All`was` strings, Bolero arrival, GC/central bridge legs, heat, trail and warp
rules stay unchanged. No free Upper/Fairy edges or bomb alternative is added.
Edge2 is deliberately looser than the pre-STRICT2 main approach under the accepted
(a) interpretation; the old "never looser than main" claim is historical, not current.
Defaults/Recommended placement can change; no seed was built to measure it.

Only the named Goron City test changes in that file:
`test_arrows_do_not_stop_the_adult_goron_or_open_his_doors`, Hammer inventory
formerly`[items2]` now`[items2-True]`, admits the crater-side chamber backdoor
under normal damage. Its gift/Stop/shop denials and the two non-Hammer chamber
denials are retained. Crater coverage distinguishes Hover from Hammer, child from
adult, OHKO protection from bare Hammer, and the unchanged Fairy return.

### First-proof fixture correction

The first complete requested56-file run returned **1105 passed,12 skipped,
1 failed in382.30s**. The sole failure was the new positive OHKO/Fairy fixture,
not a changed production rule or an existing Goron City assertion.
Printed state: counts contained`Bottle with Fairy:1`, but logical
`Fairy=False` and`Bottle=False`. The existing helper consumes the reachable
Fairy resource event, not that raw starting-item name.
The upper crater gossip event actually requires`can_blast_or_smash`,
`can_summon_gossip_fairy_without_suns` and`has_bottle`.
Only the positive fixture was corrected to give Hammer, Goron Tunic, Bottle,
Ocarina of Time and Zelda's Lullaby, supplying that real reachable source.
No rule/helper or expected protection result was weakened. A single
cause-directed rerun uses the same complete56-file scope and process limits.
Full Ruff format/check passed before that failure; the changed fixture is
format/lint checked separately on the rerun.

### DESCENT requested integration proof

**1106 passed,12 skipped,0 failed in418.12s**, exit0, across the complete
**56 requested files**:
`tests/test_world*.py tests/test_softlock*.py tests/test_tracker*.py
tests/test_age_travel.py tests/test_master_sword_logic.py`.
This is the single cause-directed rerun after the printed fixture diagnosis.

Invocation: `uv run --no-sync --no-build --with pytest-xdist pytest -n 2 -q`
with the complete sorted expanded file list, `CLAWSHOT_WORKERS=1`,
`PYTHONDONTWRITEBYTECODE=1`; `OOT_ROMFS`, `OOT_NUP`, `OOT_DUMP` unset.
Subprocess flags: `CREATE_NO_WINDOW | BELOW_NORMAL_PRIORITY_CLASS`;
stdin was DEVNULL. No dump validation is claimed.
Full Ruff format/check passed (713 files already formatted); after the fixture change,
its scoped format/check passed again. No production helper was changed.
No seed build, boot, game/save write, gate, push or merge into main ran.
Claude retains the gate lock and the evening GO; this branch is excluded
from0.3.3, whose shipped logic remains STRICT2.

**Everything below is retained historical STRICT2/pre-play evidence.** Its
UNPLAYED/denied-Hover statements describe those earlier heads, not DESCENT.

## RELEASED-LOGIC BUG — missing adult Hammer gate on the local crater ascent

**Source fact, both main`800a4598` and tag`v0.3.2`:** the same lower-to-summit
chain admits Hammerless adults, including adults **without Hover Boots**:

| Leg | Released rule |
|---|---|
| `GC Darunias Chamber→DMC Lower Local` | `is_adult` |
| `DMC Lower Nearby→DMC Lower Local` | `can_use(Goron_Tunic)` |
| `DMC Lower Local→DMC Ladder Area Nearby` | `True` |
| `DMC Ladder Area Nearby→DMC Upper Nearby` | `is_adult` |
| `DMC Upper Nearby→Death Mountain Summit` | `True` |

No remake override changes these ascent edges at either ref. From an already
reached lower-local region, an adult needs **neither Hammer, Hover nor bombs**.
The GC chamber entry also bypasses the separate lower-nearby Tunic requirement.
Thus a released search can certify this local path with Bomb Bag and no Hammer;
the error under Claude's Hammer-only ruling is a **missing gate**, not a
`can_blast_or_smash` rule explicitly placed on those boulders.

For a **child**, `Ladder→Upper` is false regardless of bombs; the lower-nearby
Tunic gate is also adult-usable, and the GC chamber→lower entry is adult-only.
There is no child Bomb-based certificate on **this lower-crater ascent**.

Do not conflate it with the separate external
`Death Mountain→Death Mountain Summit` rule at both refs:
`here(can_blast_or_smash) or (is_adult and (here(can_plant_bean and Progressive_Strength_Upgrade) or plant_beans)) or (logic_dmt_climb_hovers and can_use(Hover_Boots))`.
That external DMT route remains unchanged. No failing released seed was built,
and no unavoidable seed softlock is claimed: a Bomb-equipped inventory can also
have a separate DMT approach. The released **local traversal false-positive**
and a demonstrated seed-level failure are different claims.

## STRICT2 — reverse descent must also retain the original approach rule

Claude's gate on batch`65ca334f` stopped at the fast tier: **1 failed of6014**,
`test_arrows_do_not_stop_the_adult_goron_or_open_his_doors[items2]`.
The Quiver / Bomb Bag / Hammer inventory starting in Goron City incorrectly
reached Darunia's chamber. This is an actual loosening introduced by replacing
the reverse edge's original approach conditions with Hammer alone, not a
problem with the Goron City test. That test is unchanged.

**Correction:** Ladder Area Nearby -> Lower Nearby is now
`can_use(Megaton_Hammer) and (`**the original `was` string verbatim**`)`.
The `was` value is unchanged. Hammering the rock **from the summit side is
UNPLAYED**, and remains a question for Kareem; no new from-above capability is
credited. The crater regression now denies Hammer-only descent from summit or
ladder while preserving the inherited Hover-plus-Hammer approach and the
independently gated Fairy return.

Every local rule is no looser than its original main rule:

1. Lower Local -> Ladder: main`True` AND usable Hammer.
2. Ladder -> Lower Nearby: original main approach/trick rule AND usable Hammer.
3. Lower Nearby -> Fairy: main usable Hammer AND`True` (unchanged).
4. Fairy -> Lower Local: main`True` AND usable Hammer.
5. Upper Local -> Central Nearby: main Tunic/Longshot/damage rule AND usable Hammer.
6. Central Local -> Upper Nearby: main adult bean rule AND usable Hammer.

All other cut, bridge, Fairy entrance/reward and trail rules are unchanged.
No free Upper Nearby/Fairy edges or pending follow-up are restored.
Defaults/Recommended can move relative to STRICT1 because the unintended
Hammer-only reverse route is removed; no seed was built.

### STRICT2 requested integration proof

**1081 passed,12 skipped in414.90s**, exit0, across all **56 requested files**:
`tests/test_world*.py tests/test_softlock*.py tests/test_tracker*.py
tests/test_age_travel.py tests/test_master_sword_logic.py`.
The existing Goron City regression is included and was not edited.

Invocation: `uv run --no-sync --no-build --with pytest-xdist pytest -n 2 -q`
with the complete expanded file list. `CLAWSHOT_WORKERS=1`,
`PYTHONDONTWRITEBYTECODE=1`, BelowNormal/windowless, dump inputs unset.
No extra checks, boots, seed builds or gate were run for this fix; Claude
retains the gate lock. This proof supersedes the narrower STRICT1 proof below.


## Final STRICT HEAD — summit cut and independent Fairy entrance rock

**Kareem via Claude, 2026-12-02, final answer about the screenshot:**

> Sorry, the left boulder in the picture blocks the way to the summit from the Goron City/Warp pad, the right boulder is blocking the entrance to the Fairy Fountain. So C I guess

Option C was **the Fairy has its own Hammer rock and needs Hammer from
anywhere**. The left grey rock is the GC/Bolero-to-summit cut; the right grey rock
is the Fairy's independent entrance on the **Goron City side**. This is final,
not a provisional placement of the Fairy. The two free Fairy/Upper Nearby edges
are **dropped permanently**, with no pending follow-up branch or commit.
The TRAIL remains closed as a question: bombable rocks, child summit access,
no trail change. Screenshot:
`work/r26-crater-exits/kareem-shots/20261202-1048-crater-two-grey-boulders.png`.

**`e3d4740b` was not exact.** It gated only Lower Local to Ladder. Reverse
Ladder-to-Lower still admitted Hover, Upper-to-Central admitted Longshot, the
bean shortcut admitted Central-to-Upper, and the Fairy returned to Lower Local
for free. `8917b7e0` closed those cut leaks but also added two unsupported free
Fairy/Upper Nearby edges. This strict commit removes that loosening without
rewriting either earlier head or changing the remaining cut rules.

The correction keeps the translated base untouched and changes only the remake
overlay. Local cut and independent Fairy access ledger:

| Edge | Corrected rule |
|---|---|
| Lower Local -> Ladder Area Nearby | usable Hammer (retained) |
| Ladder Area Nearby -> Lower Nearby | original main approach/trick rule AND usable Hammer (STRICT2) |
| Lower Nearby -> Great Fairy Fountain | usable Hammer (existing independent entrance retained) |
| Great Fairy Fountain -> Lower Local | usable Hammer, not free lower-side return |
| Upper Local -> Central Nearby | usable Hammer **and** inherited Tunic / Longshot / damage conditions |
| Central Local -> Upper Nearby | usable Hammer **and** inherited adult bean clause |

**No free Upper Nearby <-> Great Fairy Fountain edges.** The Fairy keeps its
existing Hammer entrance from Lower Nearby and the Hammer-gated return to Lower
Local. A child cannot use Hammer; neither a child nor a Hammerless adult coming
from the summit can reach the Fairy reward through an invented free connection.
The reward's Lullaby / Din's Fire condition and other heat rules are unchanged.

**Qualified bypasses:** Hover Boots' Bolero-to-GC bridge leg is player-confirmed;
the Hookshot/Longshot central-to-lower return is prior played knowledge. Those
remain on the lower side and unchanged. Neither establishes a bypass of these
grey rocks. The inherited Upper-to-Central Longshot and bean-to-Upper branches
have no qualified rock-bypass proof; they retain their original prerequisites
but now also require Hammer under this ruling. The bean ride/heart route itself
is not removed. Pierre's platform has no outgoing graph exit and supplies no
alternate escape across the cut. External DMT access and held warp songs remain
separate routes, not local walking bypasses.

### Grey pair versus the previously named A_01 ascent rocks

**[INFERENCE: screenshot/spatial match]** the close, same-level grey pair by the
Fairy hallway is the two **A_02** records already inventoried:
Static **12575210264974120106** at `(-35.914,121.112,25.536)` and Dynamic
**8679993994356197333** at `(-30.348,121.397,26.516)`. A screenshot has no actor
Hash telemetry, so this is not claimed as an instrumented identity capture.
The A_01 ascent records **10291266372915035962** and **2109842002649137583**
are distinct, farther-apart placements, not this close pair.

**READ:** native hallway and rock records place the fountain west of the A_02
pair. **DERIVED:** actor origins alone do not prove either a rock-free walkable
path or its absence; no complete collision/path proof deciding the side is held.
The final role/side attribution comes from Kareem's explicit left-path /
right-Fairy answer above, not an invented geometric certificate.

The numeric inherited **Hammer100 / Bomb100** reading is still correct for
A_02 too. What was wrong was promoting that entry to a bomb-clearance claim.
Unlike A_01's SimpleStone chemistry, A_02 overrides ChemicalRef with empty
Dummy. Hit-delivery details are not proved by the rate entry; chemistry is a
mechanistic lead, not a fabricated executable trace. **Kareem's Hammer-only
confirmation is the route oracle.** No bomb alternative is admitted and no
new failed bomb test is invented.

### Historical STRICT1 focused proof — superseded by STRICT2

**63 focused cases passed in18.10s**, including six bidirectional local starts
with and without Hammer, rich movement tools and bean shortcuts, Hammer descent
without Hover/circular witnesses, and child/adult Fairy-reward denial without a
usable Hammer even when reward prerequisites are held. The previous four free
same-side Fairy cases are removed. Private Hover-arrival checks pass unchanged.
Scoped Ruff format and lint pass.

Fresh process query succeeded with zero game processes. Checks used
`uv run --no-sync --no-build`, BelowNormal/windowless, `-n 2`,
`CLAWSHOT_WORKERS=1`, dump inputs unset. No boot, seed build or gate ran.
**Defaults and Recommended can move further versus8917b7e0:** the unsupported
free Fairy route is removed; no seed was built to measure placements. Strict
behavior was selected by Claude and then confirmed final by Kareem. Implemented
by cs25b; prior commits are retained, not rewritten.

## Historical ascent-only correction — superseded by the two-sided cut above

Latest ruling: Kareem calls them Hammer rocks and recalls a blocked child
summit attempt; **he did not say he tried bombs**. Claude selects **usable
Megaton Hammer only** for the local summit ascent. Hover remains the central
crossing tool to GC; it does not become an additional requirement for somebody
already at lower via another approach.

`remake/adult_death_mountain_crater.toml` now guards the shared
`DMC Lower Local→DMC Ladder Area Nearby` edge with`can_use(Megaton_Hammer)`,
preserving inherited`was="True"`. This closes the no-Hover/Hookshot adult hole
as well as the Hover ascent. No GC movement edge, reverse descent, bean path or
external DMT edge was changed. The private overlay's duplicate gate was removed;
it now proposes only the separately owned Bolero arrival change.

Permanent reachability regression cases in`test_world_remake_adult_crater.py`
cover adults with no tools, Bomb Bag, Bombchus, Hover or Hookshot but no Hammer;
adult usable Hammer with or without Hover/Hookshot; and child possession of
unusable adult tools. They isolate the local path to avoid counting the external
DMT detour as a local ascent, and retain the GC escape in every case.

**46 focused cases passed in15.78s**, `-n 2`, `CLAWSHOT_WORKERS=1`,
BelowNormal/windowless. All verification commands used UV`--no-sync --no-build`;
dump inputs were unset and a fresh successful process query found zero players.
The tracked test's Ruff format/check also passed. The initial format check,
before any pytest ran, requested one collapsed comprehension; that exact printed
cause was fixed and checked once. Receipts:
`work/r26-crater-exits/hammer-ascent-qa-20261202.log` (format refusal),
`hammer-ascent-qa-final-20261202.log` (successful proof). Owned scratch was deleted.
No boots, builds, seed generation or gate ran.

## Recalled child summit test — exact December1 run remains unidentified

**Missing evidence, not a rejection of Kareem's recollection:** no matching child
summit-ascent row/run could be identified in the searched r25/r26 play pages,
played-result records and row folders. The Dec1 r26 page records adult crater
rows3/4; its child entrance-swap and ocarina rows do not ask for this ascent.
The separate DC-HAMMER-START packet is an adult staircase proposal, explicitly
closed without human staging, not a child summit run.

The nearest documented **child + summit** instruction is **WP-K**,
`work/r25-world-pickups/PLAY.md:82-85`: teleport to the summit, turn noclip off,
then ride the owl to Impa's roof. Its page records a Nov30 PASS, not a Dec1
blocked climb. The preserved candidate run is
`delivery/rows/WP-K/candidate/runs/20261130-185913-902261/`.

Parent readback of this **candidate only**, not an attribution to the recalled
test:

| WP-K evidence | Observed |
|---|---|
| Pinned baseline `d82bbafc23ea0c0f6a4f2fcfe53799c08116b1959a4374b3de2bdc205e5e248d` | Child, Kokiri Forest, Bomb30, Bombchu5, small Bomb Bag stock1 |
| Surviving saved slots00/01/02 | Child, Kakariko Village, Bomb30, Bombchu5 |
| Slot04 | Unchanged baseline bytes |
| Log11841–11842 | Kokiri Forest, child; initial inventory Bomb30/Bombchu5 |
| Log14153,14451–14452 | Explicit debug teleport directly to Kakariko, then Kakariko map |
| Crater / DMT scenes in that run | None logged |
| Shared ascent / neck flags and child-seal flag | All unset in baseline and surviving saves |

The profile's published`save/` and mounted`save-work/` snapshots have matching
hashes. Candidate log SHA256:
`95e92569b8c7ad388098d4444f646daec4d2c35b5a43963dbf020a28fc8bfd7b`.
**Net ammunition change is zero**, not proof that no bombs were spent and
refilled. This record cannot be silently relabelled as the recalled Dec1 failed
child attempt. Its exact row/run identity is still needed to answer **that
test's** inventory and spending.

For completeness, the independently identified **adult** crater rows3/4 retain
Bomb13/Bombchu7 in the pinned slot05 and both new slots00/01: also net-zero, not
a target-hit history. Their logs do not record individual bomb throws or rock
hits. No new play or inventory edit was performed to manufacture the missing
child evidence.

## Native reconciliation — correct table values, over-broad breakage inference

**DUMP FACT:** child and adult have the same two ascent`Obj_BrokenRock_A_01`
placements, hashes and poses:
`10291266372915035962` at`(-13.5,122.358,26.95)` and
`2109842002649137583` at`(8.5,128.279,38.51)`. There is no age-specific actor or
placement-property substitution on that pair.

**DUMP FACT:** the child map additionally places`Obj_BrokenRock_A_02`
`17444962966713158176` at`(-27.500,119.415,31.416)`, surrounded by five
`FldObj_AirWall_Player` placements absent in the adult map:
`6518886728612942142`, `12438949030886131199`, `4298001071502358553`,
`2609622488684989217`, `3577224295294702642`. None has a placement Presence
flag. The shared A_02`8679993994356197333`, previously inventoried near the
Fairy fork, is also near the lower-side neck. **INFERENCE:** these are a
different child seal / possible shared neck barrier, not the two A_01 ascent
rocks. Exact mandatory path intersection is not established by actor origins or
a sampled terrain heightfield.

The decisive inherited component distinction, read back from the native packs:

| Class | Life / nominal damage | Chemical component |
|---|---|---|
| Ascent A_01 | `WallCrack`, MaxLife6; Hammer100, Bomb100 | Inherited `SimpleStone`, with a stone chemical object |
| Neck / child-seal / Fairy A_02 | Same life and nominal damage table | Overrides `ChemicalRef` with empty`Dummy` (`{}`) |

**DUMP FACT:** the carried Bomb's GameParameterTable actually references the
BombFruit attack with Bomb damage type3237216321, base power2. Its blast is a
chemical element with authored size4.3. The damage table uses a WallCrack-specific
calculator extension; its executable hit-delivery logic is not exposed by the
table. No alternate MaxLife or explicit authored minimum hit-count gate was
found on the shared ascent pair.

**Correction to the earlier claim:** “authored damage table accepts Bomb at 100,
unplayed” is true. **“Bombs therefore break every such rock in this route” is
not established.** A damage-rate entry does not prove that a blast is delivered
to an A_02 with no chemical object. Chemistry/hit delivery is a plausible
mechanism for the class difference, **INFERENCE, not a proved runtime cause**.
The multiplier/percentage interpretation is likewise not a played hit-count
oracle. No bomb strike's range, occlusion, damage or remaining rock life was
observed here.

Therefore: **different child-only authoring is established; a numeric age
variant on the shared A_01 pair is not; a damage-size/hit-count explanation is
unresolved; the prior unconditional breakability inference was too strong.**
Without the recalled child run or an observed strike, it would be fabricated to
select the exact cause of that failure. No fresh bomb clearance is labelled
PLAYED. The Hammer-only rule follows Claude's explicit conservative ruling,
not a fabricated bomb-immunity result.

Read-only trace used the native child/adult Static/Dynamic bancs and A_01/A_02,
WallCrack, Item_Bomb and Player actor components. The parent independently
confirmed the age-matched placements, child seal/walls, empty Dummy chemical
component and life/blast bindings. The native tracer disclosed one temporary
token-list file written and deleted under TEMP despite its no-write
instructions; this was reported as a tool-contract issue. No game, save, ACL,
romfs or game-folder content was written by the research.

## Frozen correction handoff — Hammer only, child-row evidence still blocked

The branch correction and its46-case proof are ready for FROZEN handoff.
The unresolved child-run identity is an evidence limit, not a licence to admit
explosives or invent a failed bombing test. The separate Bolero Hover-arrival
proposal remains private and was not installed into the entrances owner's file.

| Frozen artifact | SHA256 |
|---|---|
| `remake/adult_death_mountain_crater.toml` | `f6265c346982ba05904e0ac5e8a216fe21a33b4c7b1efc2da51eb307168ed412` |
| `tests/test_world_remake_adult_crater.py` | `5ed7338b9507755984c536a47bbc37c266889b35f997f1c7d09e5ab4465d6af4` |
| Private `draft-hover-rules.toml` | `a504a07d04bb71ca50dc55b406aac93d1af2c09c8057b2466c514cf776a72dd2` |
| Private `test_draft_hover_rules.py` | `ea24eb531b3c33bf0c26c2fe6c27229ec8cc7c108931300c08f349ef1d9d003c` |
| Private `hammer-ascent-qa-final-20261202.log` | `6d2442aa94ffe6c18aa42c28d73b144cbbe750634309676421b990ed167db79e` |

## History — earlier private candidate and played-log qualification (superseded above)

Claude relayed Kareem's stock-game results on2026-12-01:

> 3. Reached Goron City just fine. 4. Great Fairy I think is accessible without, but the rest of the path had Hammer boulders blocking the way to the summit. Otherwise reached the summit fine.

Kareem subsequently clarified row4:

> The boulders were already gone, I was recalling that they were Megaton Hammer boulders though, for the logic.

**Evidence labels:** Goron City **PLAYED, row3**; summit **PLAYED with the boulders
already broken, row4**. Hammer-boulder identification is his **recollection plus
native data**, not a breaking action played in this row. The Fairy remark is not
a confirmed fresh-state no-Hammer cave-entry result.

### Claude's provisional ruling and exact player-facing sentences

Claude ruled on2026-12-02: retain Hover-only movement to Goron City; require Hover
plus the Megaton Hammer on the local summit branch. This is the stricter, safe
**private draft**, pending Kareem's yes to both sentences before any merge into
main. Claude will also ask whether Kareem knows bombs work there.

1. From an adult Bolero arrival, Hover Boots alone let you reach Goron City.
2. To reach the summit by the local crater route using Hover Boots, you also need the Megaton Hammer.

The native source qualification is **“authored damage table accepts Bomb at 100,
unplayed”**. It does not admit explosives under this ruling. Future approval can
change only the private summit `rule` line from`can_use(Megaton_Hammer)` to
`can_blast_or_smash`; no parallel rule, setting or fallback was added.

Main `800a4598989571b1f7610915e9f8c83b2358c983` was merged into
`r26/crater-exits` using **git merge**, never rebase; the merge completed without
conflicts. The private candidate was not installed into the active world. After that merge, the explicitly
authorized focused run passed **34 cases in9.85s**, `pytest -n 2`,
`CLAWSHOT_WORKERS=1`, BelowNormal and windowless, following a fresh successful
Win32_Process query returning zero Longshot/Hookshot processes. Four added
reachability cases reject Bomb Bag/Bombchus in place of Hammer on both the Hover
and Hookshot local summit routes while retaining their Goron City escape.
Bombchu drops are explicitly enabled in these checks, so their rejection is not
an explosives-disabled setting.

Private frozen artifacts under`work/r26-crater-exits/`:

| Artifact | SHA256 |
|---|---|
| `draft-hover-rules.toml` | `4d57574849ebe2c653e2e1f6d98a81da1307594764e810a1ad000942e343b478` |
| `test_draft_hover_rules.py` | `685d767f9355ee086131e93404cec0e94bfea1c596c22ed213a5efae737e3823` |
| `draft-rule-qa-hammer-20261202.log` | `725d61748bacf94ebae025c27e5d0766a6b51f8a5df640b91944d3e35259b42e` |

The run compiled only the candidate world through`prepare()`; no seed/output was
built. Its temporary pytest directory was deleted; the proof log is retained.
No seed build, sweep, gate, boot, push or merge into main was performed.

### Played log verification — supplied copies read, limits retained

The original access failure was real: tempfile's owner-only ACLs made the two
elevated played run folders inaccessible. Claude's form answer was a **deferral,
not a waiver**. Kareem subsequently ran Claude's elevated access command; Claude
supplied hash-matching copies in`work/r26-crater-exits/readable-logs/`. This track
read those copies, not the live run folders, and changed no played save or ACL.

Both logs report **Longshot v3.2.0, source1f0bf123** at line1; line12 reports
**mods:none** in the configured`empty-mods` folder. Options line6 and the mounted
save lines identify the intended distinct runs:

| Row / copied log | Played run / mounted-save line | Complete logged map chain (line numbers) |
|---|---|---|
| 3 / `CENTRE-longshot_log.txt` | `run-_25hq_iy`, line212 | `Market_Adult`1858 → `DeathMountainCrater_Adult`2618 → `GoronCity_Adult`4384 |
| 4 / `LADDER-longshot_log.txt` | `run-sg784xg6`, line210 | `Market_Adult`2018 → `DeathMountainCrater_Adult`2730 → `DeathMountainTrail_Adult`6799 |

Copy SHA256s: CENTRE
`4d141fc32e37e726211778a0698e563b7aea5b356d6e0cf97bec904f18c2b212`;
LADDER`640f9ec95c75ac8557105f5a86a40e1e4ca6f2056d6da50cabca5224580658a5`.
The logs corroborate those adult scene changes and the configured mod-loader
state, not the exact route or a ROMFS/exefs byte-level stock audit.

**Important limit:** both line120 entries record`HOS_OOT_CHEATS=1`; their
`cheats:` entries are inventory probes (CENTRE1859–1866, LADDER2019–2026).
This is **not evidence that Kareem used a cheat**, but it prevents a claim that
debug/cheat facilities were off or unused. No logged grant/teleport action was
found; absence is not proof of no use. Generic`[debug]` HID/Vulkan/NVN/codec
diagnostics are not gameplay cheat actions.

Neither log records the movement/item inputs, the precise local path, crossing
the GC statue/shutters, reaching a particular summit position, entering the
same-scene Fairy room, breaking fresh boulders, or independence from owned
Hookshot/Longshot/Hammer/Tunic/strength/story state. The inventory probes show the
late-game gear; they do not isolate its passive effects. Keep Kareem's reported
traversal, the pre-cleared baseline and Claude's provisional Hammer requirement
distinct from what the logs themselves prove.

### Future launcher ACL change — written only, verification held

At Claude's explicit request, private`start_row.py` now creates an exclusive
`run-<uuid>` /`check-<uuid>` directory with ordinary`Path.mkdir()` under the
existing parent, so it inherits that parent's permissions instead of requesting
tempfile's restrictive0o700 mode. Every existing .bat uses this shared script;
no staged save, old check or played run was rewritten.

Both future `--check` and live preparation additionally require a real
non-elevated child to list the new directory tree and read its copied files.
An ordinary launcher spawns an ordinary read-only child. An elevated UAC launcher
uses its linked non-elevated token with
[CreateProcessWithTokenW](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-createprocesswithtokenw);
the child checks its own TokenElevation before reading. No linked token, process
creation failure, read failure or timeout refuses preparation; there is **no
elevated fallback**. Only the newly created read-only probe can be terminated on
timeout. No game process starts in this check, and no ACL-edit command is used.

Successful preparation records `non_elevated_readable=true` and the check method
in its new copy receipt. **This launcher change is unverified.** At write-only
checkpoint`19bc6384e7`, no launcher import, syntax check, probe or actual`--check`
had run. The later authorized rule-only pytest does not exercise the launcher;
earlier copier/launcher passes do not cover its changed code.

After LOCK RELEASED, with Claude's authorization: check fresh preparations from
both ordinary and elevated terminals; confirm the elevated case uses the limited
child and the result is readable ordinarily. Exercise an owner-only **synthetic**
fixture refusal and two distinct fresh preparations. Never use the two played
folders as fixtures or alter their permissions. No live start is needed for QA.

### Private candidate and focused model proof

`work/r26-crater-exits/draft-hover-rules.toml` is a **private post-load test
overlay**, not registered in the product world. Proposed eventual changes:

1. Amend the existing Bolero→central block in
   `src/clawshot/data/world/remake/child_warp_returns.toml:6-9`: add
   `(is_adult and can_use(Hover_Boots))` alongside the existing usable Hookshot
   and four safe-song alternatives. Retain the production block's inherited
   `was="True"`; do not install this private overlay as a duplicate override.
   No bean, death, Requiem-only or destination-reward escape is admitted.
2. Provisionally override
   `DMC Lower Local→DMC Ladder Area Nearby` (`death_mountain_crater.toml:97`)
   from`True` to`can_use(Megaton_Hammer)`. Physical subleg attribution remains
   subject to the native barrier audit. The central Hover route then needs
   Hover+Hammer for this **local summit branch**, not for the Goron City exit.
   Another approach to lower may use Hookshot instead of Hover; the ordinary
   Goron City→DMT→summit overworld route is not globally Hammer-gated.

The inherited central→lower Hover arm already exists at line140; no change is
needed there. Reverse ladder descent(line67), direct bean→upper(line141), and
Great Fairy entry/reward are deliberately unchanged in this candidate.
The Bolero file belongs to the entrances track; this is a proposed edit for its
owner, not an unapproved cross-track mutation.

**Heat qualification remains separate.** The played checklist equips Goron Tunic
and the baseline has9/12 hearts. Native Player ConditionParam enables scorching,
with authored StartDelayFrame240 and DamageInterval60; native Goron armor has
its own ArmorEffect entries. A movement-tool-only success does not prove no-Tunic
survival. The candidate presently admits adult Hover without Tunic; its model
tests are not a played safety certificate for that broader inventory.
Native receipts: `native-heat-followup.json`, `native-route-followup-census.json`.

### Native dependency audit scope

Main read the native adult Static(**245 actors**) and Dynamic(**1310 actors**),
not just the Static landmarks. Every explicit actor Presence in those two files
is in these families: `GossipStoneDisappear.GOSSIP_DEATH_MOUNTAIN_CRATER_{01,02}`,
`Sequence_IsChildhood`, `Appear_SCARECROW_DEATH_MOUNTAIN_CRATER_{01,02}`, or
`FairyFountain_OcarinaEventOff`. No explicit actor Presence there names Hookshot
ownership or Fire-clear state. This **does not exclude AI-controlled bodies,
save-backed destruction or native player-code effects**.

The private native census additionally retains45 Static and418 Dynamic records
in the broad western corridor rectangle, plus all Static AI groups. A centre-point
rectangle is a candidate inventory, not a complete volume/path intersection:
large volumes and terrain origins outside it still require semantic inspection.
Nearby items/interactions to distinguish from route gates include two western
Hookshot targets, the bean plot/leaf, Sheik's song request, pots, lift rocks, and
the western grotto's rock/airwall. The no-enemy observation in that rectangle
does not certify a whole-scene enemy-free route.

Native GC request actor Hash13433325421747661191 has no Presence and names
`DeathMountainCrater_ToGoronCity`, destination`GoronCity_Adult` (child alternative
also authored), arrival`GoronCity_CraterSide`. Native placement/request data and
the read-only AI-cache audit are now recorded below. Actor Presence absence is
not an unrestricted safe-onward-exit certificate; the Goron City statue/shutter
and heat dependencies remain open.

### Island→Goron City: late-game/other-item candidate ledger

This is the authored dependency inventory, **not** proof that every candidate is
mandatory or that untraced native code cannot consult other ownership/state.
All native actor/parameter/flag reads were read-only; AI-cache node/string lists
do not expose complete Boolean wiring.

| Candidate | Evidence | Effect on the proposed escape certificate |
|---|---|---|
| Adult, instrument and Bolero | Adult banc; existing warp dispatch; Hover arm explicitly adult-only | Setup remains required; owning a song is not its native cutscene-history flag |
| Tunic, current/max life, damage mitigation | Native Player scorching parameters; played instructions equip Goron Tunic; baseline9/12 hearts | No-Tunic/low-life survival is unqualified; no claim bottles/Nayru/damage boosting are unnecessary |
| Passive Hookshot/Longshot | Western targets3979833549528558512/9018269636571544593 have no placement gate; native A_01 target ActorParam uses SimpleActor/ConstPassive, no AI members | No authored ownership gate found on those targets; this is narrower than proving every native player-code item dependency absent |
| Lesson/quest history on the island | Request13416397632384752550 + Area8547915031111282055; e63c contains `HavePlayedEvent.Dm_MelodyGet_Fire`/`EnterTemple`; a0e2 on Area17029609943278035348 contains `MeetSheik` | Baseline lesson flag is true. A shuffled/starting Bolero may lack it and activate story content; do not infer inertness merely from owning Bolero |
| Scene-change story branch | `DeathMountainCrater_ToGoronCity` dispatches into `Dm_SY_BancChangeGo`, whose completion query may subcall `SageOfFire_CityInFromCrater` | Entry is not just an empty trigger: completion/clear-talk and `SageOfFire_FromCrater` state must be distinguished from this late-game run |
| Statue between arrival and town | Native statue13522164356793321429 at`(-0.15,98.623,-44)`; arrival around`(-0.15,98.5,-47.35)`; answer anchor11222165340560426074 at Z−39.03 | Potential push/side-clearance confound. Native ActorLogicGoronStatue and numeric grab/movability types remain unqualified; no no-strength/no-reset claim |
| Darunia shutters | Native9505177316986819735 at Z−29.25 and3066135931501246204 at`(-9.75,97.8,-20)`; 118a contains OnOff state nodes, `SageOfFire_Step02_DoorOpen` and `SageOfFire_FromCrater` | Baseline DoorOpen is true. Neither “off-path” nor “closed gate is unavoidable” is proved; arrival-side/controller behavior may matter |
| Other city exit/bed history | Native DMT request7262138330538454915; Lost Woods requests12357059807983303051/6625613146128635810; bed16428737788097010501 | All lack placement Presence, but walking from the crater arrival to them is not certified. Lost Woods broken-wall and bed story/Prelude flags are true on the baseline, not guaranteed by new-seed item ownership |
| City NPC / quest stage | Cache118a/d9d1, adult NPC Presence `SageOfFire_IsCompleted_Exp`, DaruniaJr bomb-hit/arrival-direction fields | Changes actor/story state. Do not count an open late-game city as proof of an uncleared-city route |
| Breakables, lifting, grottos | Native barriers in the next table; lift rocks; grotto rock11477097298279134715, hole prefab, player airwalls/underground enemies | Prior destruction and possible strength/tool use must be separated from ordinary traversal. No mandatory rock-lifting/combat requirement is established; grotto content is not automatically a surface-route gate |
| Fixed terrain, room/ability volumes, lava/restart handling | Native terrain actors, SimpleActor lava; Common4204 room nodes; ability-change strip10847584763636196647; invalid-restart areas | No authored temporary bridge or Hookshot-ownership switch found in this audit. These still affect collision/abilities/hazards; death/reload is not a walking escape |
| Bean/scarecrow/gossip/Fairy state | Whole-file Presence families above and native bean flag trace | Keep separate alternate branches; none becomes a new Hover arrival certificate merely because it exists on the late-game map |

Pinned baseline Bool readback: **true** for
`HavePlayedEvent.Dm_MelodyGet_Fire`, `SageOfFire_Step02_DoorOpen`,
`HavePlayedEvent.Dm_Goron_0000`,
`HavePlayedEvent.HyruleCastle_Goto_HyruleCastle_MeetZelda`,
`Market_Adult_GetLightPrelude`, and`GoronCity_LostWood_WallCrack_Broke`;
`FairyFountain_OcarinaEventOff` is **false**. `SageOfFire_IsCompleted_Exp`
and`SageOfFire_Step01_DaruniaJr_BombHit` return **null** through the saved-Bool
reader: that is **not false**, and no completion state is inferred from it.
Receipt:`baseline-route-story.json`, using the existing pinned census copy, not
an inaccessible played save or a new copy from the player's game.

Primary/native receipts:`native-city-followup.json`, `native-passage-params.json`,
`native-logic-literals-followup.json`. City cache citations:
`Banc/GoronCity/GoronCity_Adult_Static.bcett.byml.yml:216-241,543-600,2602-2680,3239-3276`;
`Banc/BancBasedResource/StartPos.byml.yml:1303-1309`.
AI evidence:`Logic/DeathMountainCrater_Adult_Prefab_e63c.logic.module.ainb.yml:5-95`,
`…a0e2.logic.module.ainb.yml:5-68`,
`Logic/GoronCity_Adult_Prefab_118a.logic.module.ainb.yml:5-228`.
Departure registry/flow evidence:
`RSDB/EventSetting.Product.111.rstbl.byml.yml:3648-3662`;
`Event/EventFlow/Dm_SY_BancChangeGo.bfevfl.yml:285-290,551-569`;
`Event/EventFlow/SageOfFire.bfevfl.yml:510-511,1528-1553`.

**Do not activate the literal no-Hookshot Hover arrival draft yet.** Confirm that
Kareem reached the main city beyond the statue/chamber shutters, not only the
scene's crater-side arrival; distinguish closed/uncleared state from this open-door
baseline, and resolve the Tunic/low-life scope. No new DoorOpen/strength term is
invented from the audit: the native arrival branch could change those conditions.

The model currently exits `GC Darunias Chamber→Goron City` unconditionally
(`world/goron_city.toml:81`), while the forward city→chamber edge at line46
requires the adult Rolling Goron event. The native gift trace in
`remake/gifts.toml:15-18` separately records post-grant DoorOpen/MoveStatue calls.
Thus a graph PASS through that inherited reverse edge does not settle the
closed-door native case. Do not invent a requirement to stop DaruniaJr from
behind the shutters either: the arrival-direction branch may change the state.

### Fairy fork and summit blockers — pre-cleared play, fresh breakage unplayed

The Fairy room is part of the crater map, not a separate cave scene transition.
Native Dynamic hallway pieces `Land_GreatFairyFountain_Base_A_02/A_03` lead to
the north-west room; A_03 is placed around`(-37.243,121.112,25.950)`.
Matching floor-piece origins do **not** prove a gap-free approach or a no-Hover
route. Kareem's “without” is being treated as **without Hammer**, pending his
confirmation, not reinterpreted as proof of another equipment restriction.

Main read these actor records back from native adult Static/Dynamic:

| Candidate | Actor / stable Hash | XYZ, metres | Consequence |
|---|---|---|---|
| Fairy-mouth rock, Static | A_02 /12575210264974120106 | `(-35.914,121.112,25.536)` | At the hallway approach; whether walk-around clearance exists is unqualified |
| Fairy-mouth rock, Dynamic | A_02 /8679993994356197333 | `(-30.348,121.397,26.516)` | Second nearby blocker candidate, not a proven mandatory obstacle |
| Lower ascent rock, Dynamic | A_01 /10291266372915035962 | `(-13.500,122.358,26.950)` | Candidate lower→ladder gate after the Fairy turnoff |
| Higher ascent rock, Dynamic | A_01 /2109842002649137583 | `(8.500,128.279,38.510)` | Candidate ladder→upper gate; exact graph subleg still needs route confirmation |
| East-rim crack, Static | WallCrack /18030667990041421780 | `(42.909,131.693,37.024)` | Side-pocket/possible detour, not established as required on the summit route |
| Western grotto cover, Static | A_02 /11477097298279134715 | `(-50.705,117.230,-0.179)` | Bound to the hiding-hole prefab and shaft airwalls, not the GC doorway |

All six lack an explicit placement Presence. A_02 inherits A_01, which inherits
WallCrack; the native parent names`ActorGameDataSetting/NoRespawn` and
`CrackObjectCommon` death handling. The two ascent actor-Hash Bool64 keys
`10291266372915035962` and`2109842002649137583` are **set** in the actual pinned
ladder baseline`progress.sav`, SHA256
`395f635936f90c5e3f672d19389be74a0bef75831af28789f1cffd46cdf83a42`.
Native GameDataList marks both reset24/save-file0, permanent progress state.
Both Fairy-mouth rock keys are also set. This corroborates the pre-cleared
baseline confound; no played save was read or altered.

Their native`CrackStoneObject` damage table accepts Hammer85358548 at100 and
Bomb3237216321 at100. Native Player attack parameters bind HammerAttack819093340
to the former; carried Item_Bomb's ActorParam→GameParameterTable→BombFruit
AttackParam binds the latter (also used by Item_Bombchu). Thus **“authored damage
table accepts Bomb at 100, unplayed”**, not Hammer-exclusive authored damage.
Claude explicitly selected Hammer-only as the stricter provisional draft until
Kareem answers. A third nonzero damage type3429998625 at1 remains unqualified as
a traversal alternative; no thrown-rock route or hit count is certified.
A_02's native collider names`Wall_NoClamber`/`HitOnly_Player`; no climb/walk-around
bypass is certified from that label or a bounding-box gap.

Consequently the Fairy remark cannot yet remove the inherited Hammer gate
(`death_mountain_crater.toml:85`). The two mouth rocks must be distinguished from
the onward ascent pair. Cave access is also separate from its reward:
native `Obj_TriForcePoint_A_04`, Hash10790201113834074371, is present only while
`FairyFountain_OcarinaEventOff` is false. The existing remake reward additionally
requires Lullaby and Din's Fire, with the native200-rupee fee documented separately.

Evidence: `…Adult_Static.bcett.byml.yml:17-28,1415-1429,2432-2446`;
`…Adult_Dynamic.bcett.byml.yml:14-52,298-313,376-418,1684-1698`;
actor pack native parent/hammer/shape members pinned in
`work/r26-crater-exits/native-barrier-followup.json`. The draft's single line97
gate proves the requested **coarse local branch behavior in the model**, not that
every physical boulder is correctly assigned to that one edge. Physical subleg
attribution remains provisional in the frozen private candidate; row4 did not
demonstrate breaking any particular boulder.

**Historical proof before the clarification:**30 focused private pytest cases passed in7.66s with two xdist workers,
`CLAWSHOT_WORKERS=1`, BelowNormal/windowless, after a successful fresh
Win32_Process query returned zero player processes. Cases exercise native/paired
arrival, adult-only Hover, preserved Hookshot/four songs, rejected Hammer-only/
Requiem/Farore/bean/self-reward bootstraps, and the isolated local GC/summit
branch with and without Hammer. `prepare()` only compiles the candidate world;
no seed/output was built. Receipt `work/r26-crater-exits/draft-rule-qa.log`,
private test `test_draft_hover_rules.py`. No active logic, resource list, seed
build, sweep, boot or FROZEN handoff changed.

**Historical gate hold23:45:** Claude started the batch gate on`r26/batch-1 800a4598`;
the original30 private cases above finished before that hold. Claude later
explicitly authorized the narrow post-merge focused run recorded at the top,
which passed34 cases. That authorization did not request a gate, seed build,
compiled runtime build, sweep, timing run, boot, push or merge into main.

## Contract and status

- Branch `r26/crater-exits`, base `4c4d92dc931541dd3e87bb6f5dd0473cd5ec2bd7`
  (`r25/batch-3`, not yet main). Round25 branch is preserved separately.
- Read `_early.txt` and round25 shared rules. Claude holds the gate lock. Research and
  packet writing only; no logic edit, test suite, generation batch, timing run or boot.
- PLAN posted to `cs-r25`: independent read-only Hover geometry/played-comparator,
  bean soil/rail/landing, and natural-save qualification slices. Main integrates/stages.
- Before staging, budget **at most three CRATER-EXIT rows, five minutes each**
  (two Hover directions and bean). Use the unmodified game, not a new randomized seed.
  Final rows depend on actual route geometry and natural backup prerequisites.
- Save inputs only from `E:/OOTRemake/work/save-backups`; no save edits. Each live start
  must copy a hash-pinned baseline into a new writable run folder (Staging Rule2).
  No one-start lock on the baseline; never reset or reuse a played run.
- Scripts, receipts and decoded research: `E:/OOTRemake/work/r26-crater-exits/`.
  No game-derived files in this repository. Main owns this report and packet staging.

## Kareem's current play knowledge (verbatim)

> No you would be only able to access Fire and the center of the crater, needs Warp Song or Hookshot out. Dying in the remake takes you to the load save menu, so you'd just load an earlier save if you needed to. If the player made 6 manual saves in teh Crater, then it'd be a problem. I don't know if Bean or Hover Boots get you out in the remake.

The Hookshot/warp return is played knowledge; Hover/bean are unresolved. Death is
**not** a modeled escape: it opens the load-save menu, and recovery requires a prior
safe manual save. Never count the reward at the destination as its own escape.

## Existing arrival invariant — preserved

`src/clawshot/data/world/remake/child_warp_returns.toml:6-9` already requires
usable Hookshot or one of Minuet/Serenade/Nocturne/Prelude before Bolero arrival.
This base includes entrances `e2f49c02`. Neither Hover nor bean is an arrival
certificate. No change to that guard is proposed before played proof and maintainer approval.

## Evidence ledger

Read-only subagents: `MeasureHoverCrater` (geometry/comparator), `TraceCraterBean`
(soil/ride/connectivity), `QualifyCraterSaves` (natural provenance). Main executed
native decoding and read-copy save census because the scouts' kit had no Python runner.
Subagent conclusions are checked below; actor-centre distances are never called gaps.

## Fresh-run staging and checked packet

`work/r26-crater-exits/start_row.py` and `stage_packet.py` implement the stock-game
packet path, adapted from the current Longshot template. Each actual live start
validates the pinned baseline manifest and copies into a new `runs/run-*` folder;
it never reuses/reset a previous run. All copied files/directories are writable,
save hashes match, and each save passes an actual write-open without byte changes.
The explicit empty `HOS_MODS` directory isolates the unmodified game; overlay is unset.
Only an explicit `--live` may start Longshot3.2.0; default mode is dry and `--check`
does copying/preflight only. The final two stock rows and pinned baselines are staged below.

One isolated, synthetic-only copier smoke ran BelowNormal/windowless, one worker:
**six actual CLI invocations passed**, including two fresh `--check` copies with
identical pinned hashes, preservation/non-reuse of an earlier marked run, dry mode,
unknown-argument rejection, manifest-hash refusal and read-only-baseline refusal.
Zero game starts. Synthetic fixture folders were deleted after the proof;
receipt `work/r26-crater-exits/copy-qa.json`. No pytest, seed build or boot ran.

## Bean: primary native trace and unresolved exit geometry

Primary inputs read from the current dump:
`Banc/DeathMountainCrater/DeathMountainCrater_{Adult,Child}_Static.bcett.byml.zs`;
native resource hashes and selected records are pinned in
`work/r26-crater-exits/native-bean-verification.json`.

- Soil: `Obj_SmallFarm_A_01`, Hash12044463103654268862 at
  `(3.75,110.942108,-0.75)`, child-only Presence.
- Adult sprout: `Obj_SmallFarm_A_03`, Hash1344034613986367661, same placement,
  adult-only Presence. Native AI references `IsPlantedMagicBean_SmallFarm`,
  `QueryGetCurrentGameBancParam`, `QueryGetGameDataBool` and `LayerHitMask`.
  Its native AI18329-byte SHA256 is
  `0b609fbb89847514a228bfcb53391ac8d9d778ec0ec2a8b02209ac5fac25eda7`;
  the read-only decoded AI supplies the planted-state gate/physics interpretation.
- Native GameData Bool `Gimmick_MagicBeanSoil_DeathMountainCrater`, hash`0x8287759f`,
  defaultfalse, SaveFileIndex0, ResetType9. The save test uses this named Bool,
  **not** soil/skulltula collected-actor hashes or the unrelated grotto flowers.
- Adult rail5993111619076384194: **18 points**, closed. Board at
  `(3.75,110.885788,-0.75)`; long stops at `(-15.131845,127.388351,5.417070)`
  and `(1.330445,116.310631,26.516651)`, each WaitFrame180. These serve the volcano
  and wall Heart Piece anchors respectively. MoveSpeed is authored6.0; frame/time
  conversion is not treated as measured gameplay duration.
- Wall-stop-to-upper-arrival **anchor** height difference is about15.58m
  (`116.31` to `131.89`), not a measured climb wall or jump gap. A wall climb and
  mid-ride dismount onto another connected ledge remain unresolved.

The bean scout initially called lower escape refuted from distance to the lower
door/arrival; **that claim is rejected**. Native west terrain's model envelope
overlaps a westward part of the ride. No stop near the door does not rule out
dismount plus walking. Also keep separate a direct lower route and the composite
bean→upper→ladder→lower route (the last leg has its own rule/gate).
The scout corrected its19-point summary to18 and its “10-pack only source” claim:
native `Item_MagicBean` has capacity10/BundleActorNum1; planting consumes1.
The inherited logic's count10 is not proof that planting requires ten beans.

Decoded-cache citations (research outside repo):
`abyss-oot-dump/Banc/DeathMountainCrater/DeathMountainCrater_Adult_Static.bcett.byml.yml:1495-1665,5324-5610`;
`Banc/BancBasedResource/StartPos.byml.yml:288-333`;
`_summary/game_data_flags.yml:14977-14981`;
`Pack/Actor/Obj_SmallFarm_A_03.pack/AI/Obj_SmallFarm_A_03.root.ainb.yml:1-328`.
Use the primary native verification above for positions/counts/flag metadata;
cache actor agreement alone is not byte-level hash verification of an AI decode.

## Natural backup census

Main read-copied and parsed **2963** `progress.sav` files under the requested
`work/save-backups`, **777 unique hashes**, **zero parse errors**. Thirteen unique
adult states own Hover Boots. **No copied backup has the crater-planted Bool true;
no child backup currently holds a bean.** Thus no ready adult-planted bean row exists
in this source set; it cannot be manufactured by a save edit or substituted from a
different source library. Receipts: `save-census.json`, `census-copies/`.

Native readback distinguishes gear from grant proxies:
`Armor_Adult_HoverBoot` and `Armor_Adult_Goron` stocks are the equipped-family
ownership fields; song ownership is `IsGet.Item_Melody_*` Bool, not StockNum.
The safe Market adult candidate has Hover/tunic, Hookshot/Longshot, Time Ocarina,
all six warp flags,9/12 hearts, zero beans and unplanted crater soil. Source
provenance qualification remains separate from fitting the inventory.

## Described post-play patches — NO logic edits

Exact current inherited dependencies:
`src/clawshot/data/world/death_mountain_crater.toml:67` ladder→lower;
`:98` lower→central; `:99` lower→Fire; `:109` volcano heart;
`:140` central→lower; `:141` central→upper. `helpers.toml:55` defines
`can_plant_bean`; `helpers.toml:85` has a conditional Biggoron-trade escape shortcut.
`settings.toml:40` defaults `plant_beans=false`.
The remake's `adult_death_mountain_crater.toml:2-12` changes wall-heart/fairy rules,
not these walking edges; `child_warp_returns.toml:6-9` is the separate arrival guard.

If a particular escape is played FAIL, describe an override in the crater remake
file, preserving its exact inherited `was` rule and adding the played source:

- **Hover central→lower fails:** remove only `Hover_Boots` from line140's
  alternatives. Keep Hookshot and bean pending the bean outcome. A failed outward
  leg alone does **not** prove failure of reverse line98 or lower→Fire line99.
- **Bean central→lower fails:** remove both `here(can_plant_bean)` and `plant_beans`
  from line140. Keep Hover/Hookshot pending Hover's result. A settings assumption
  cannot bypass a physically failed path.
- **Both fail lower:** line140 becomes `is_adult and Hookshot`.
- **Bean central→upper fails:** line141 becomes `False`, since it contains only
  bean alternatives. Preserve any separately proved indirect route via lower/ladder.
- **Any route passes:** cite its actual direction, equipment and onward safe exit;
  do not extrapolate to the reverse or another ledge. A success reaching only the
  volcano heart does not prove either world exit, and a failed escape does not by
  itself remove the heart's served bean ride in line109.
- Audit `helpers.toml:85`'s crater-specific `at(...)` Hover/bean arms against the
  corresponding full safe route; do not delete unrelated trade-path alternatives.
  Likewise, independently test ladder→lower line67 before changing its Hover arm.
- **Upper composite fails after the central→lower Hover leg passed:** preserve that
  proved leg in line140. Identify the failed onward subleg: line97
  `DMC Lower Local→DMC Ladder Area Nearby` (`True`) or line66
  `DMC Ladder Area Nearby→DMC Upper Nearby` (`is_adult`). Describe tightening the
  actual failed edge to its observed gate, or conservatively `False` if no qualified
  route/gate exists; do not guess Hookshot/Hammer or erase a separately proved leg.

No automatic loosening of Bolero's arrival guard after a PASS: that remains the
maintainer-selected invariant. Any later default-seed change needs post-play approval
under `_early.txt` STOP rule8. There is no logic patch on this branch.

## Hover measurements, surfaces and explicit tooling limits

**The requested exact takeoff/landing collision gaps and calibrated remake Hover
range remain unqualified.** Actor/door spacing is not a gap; N64 timing is not
remake movement. This is a partial static measurement result, not completion of
those two proof requirements.

| Reference | World XYZ, metres (Y up) | Limit |
|---|---|---|
| Adult Bolero arrival | `(0.38,111.69,-8.68)` | Grounded start near pad, not cliff takeoff |
| Goron City-side return start | `(-55.52,120.44,-19.77)` | About8.75m higher; not nearest shelf lip |
| Summit-side return start | `(16.54,131.89,59.39)` | About20.20m higher; not direct-hover target |
| Lower pots | around `(-46,119.64,-18.88)` and `(-51.58,119.93,-8.64)` | Object origins, not measured floor faces |
| Ladder/scrub ledge reference | `(-23,119.14,33)` | Child Scrub origin; no adult Scrub required |

Sources: native adult Static and decoded
`abyss-oot-dump/Banc/BancBasedResource/StartPos.byml.yml:288-333`.
Entrance request actors float at y133/y145; those are not floor heights.
Native surfaces include `MinusObj_EldinHardLavaPlane_A_01`, cliff terrain, grotto
covers and player/hook air walls. Names alone do not prove damage or climbability.

Main decoded actual standalone
`Model/Land_DeathMtCrater_A.Land_DeathMtCrater_Cliff_A_02.bfres.zs`:
FVTX half-float positions and triangle indices read; aggregate vertex min/max
exactly match native ActorInfo AABB
`(-29.40625,0.798828125,-34.46875)`–`(23.28125,18.359375,13.515625)`.
The upper/rim `...Cliff_A_04.bfres.zs` likewise matches its AABB. These are
**render-model checks, not collision or climb-material decodes**.
Western `...Cliff_A_03.bfres.zs` is optimized: its FSHP vertex-buffer reference
points to zeroed standard FVTX metadata; the payload uses a quantized representation.
The bounded reader printed `min() iterable argument is empty`; inspecting its
header/pointers exposed that cause. No guessed layout/gap was substituted.
Overlapping model envelopes prove neither an open gap nor a walkable join.

Actual native collision inputs **exist**:
`Phive/Shape/Dcc/Land_DeathMtCrater_Cliff_A_03__Physical.Nin_Ounce_NVN2.bphsh.zs`
(19024 decompressed bytes), A_02 counterpart (148400 bytes), and
`Phive/StaticCompoundBody/DeathMountainCrater/DeathMountainCrater_Adult_X0_Z0.Nin_Ounce_NVN2.bphsc.zs`.
The scout's “zero Phive shape files / pack-contained BFRES” claim is rejected:
direct listings found Dcc shapes and standalone models.

### Post-freeze static supplement — no new runtime or logic change

Main's private bounded `collision_mesh.py` now decodes **seven** native
Havok20250200 `__Physical` shapes: **181 sections, 29211 triangles**. Every
section's decoded vertices fit its independently quantized native BVH envelope;
all seven aggregate bounds match their actor pack's native
`Phive/ShapeParam/<actor>__Physical.phive__ShapeParam.bgyml` AutoCalc bounds,
maximum coordinate error **4.77e-7m**. This is stronger than a render-model AABB
check, but is **not** a complete scene collision or player traversal oracle.
Only the seven named terrain actors and their Static translations were combined;
other shapes, baked-body composition, terrain holes and runtime enablement are not qualified.

Layout facts, not copied SDK/library code:
[Bphsh](https://epd.zeldamods.org/wiki/Bphsh). The 2023.2 root offsets in that
reference differ from this dump; the reader pins SDK20250200 and checks its
geometry array against the native ITEM table. One section stores290 vertex-buffer
bytes for48 referenced six-byte vertices: the two unreferenced bytes are not
interpreted as another vertex. Receipts: `work/r26-crater-exits/collision-receipt.json`,
`native-collision-binding.json`; decoded geometry stays outside the repository.

Native materials are also read against Bootup's `Phive/Config/PhiveConfig.byml`.
The western A_03 shape has Stone/Undefined and `NoStick`, **not** a Climb/Ladder
tag. This does not itself define every runtime material behavior. Upper A_04
has WireNet material variants and a separate `__AirwallForClimb` polytope whose
body uses `EnableSubLayerHitMask=AirWallForClimb`. Thus neither “ordinary wall
climb” nor “no ladder actor means no climb” is a qualified onward-route proof.

The Physical-only vertical-ray probe finds **no face under Bolero or the bean
boarding point**. This demonstrates incomplete surface coverage, not missing
ground in the game. `TerrainArc/DeathMountainCrater_01.tscb` describes85 tiles;
their `.hght` files wrap a zstd frame in a20-byte TARB header. A private
`terrain_height.py` additionally reads their R32F GPU surfaces. Nearest-sample
height checks use a0.1220703125m finest grid:

| Terrain sample near | Sample Y, metres |
|---|---:|
| Bolero arrival | 111.470 |
| Goron City-side arrival | 120.351 |
| Summit-side arrival | 131.872 |

These are **sampled terrain heights, not exact collision lips or a gap**. Shared
borders, the separate packed section/hole mask, safe materials and agreement with
the runtime collision remain unqualified; nonzero height does not prove solid
ground. The straight centre→door transect is not a walking route. TSCB/TARB
field reference: [TrackStudioWorld format notes](https://raw.githubusercontent.com/cube-one-ber/TrackStudioWorld/main/docs/format.md);
this dump differs from that game's R16 surface format. Receipt:
`sampled-terrain-probes.json`, TSCB SHA256
`621cba1067b0bae72541ba24a39443a3aa68a8e894eae3862317cc2847a43681`.

Native adult pack member
`Player/PlayerGameParam/Player.game__player__PlayerGameParam.bgyml`,
SHA256`24da0f9a042ebc51a5cf6c80545fb317ae0218d369a0969ac8c5887b0156dbc2`,
provides these actual tuning values:

| Field | Native value |
|---|---:|
| HoverBootsFloatingTime | 84 |
| HoverBootsFloatingTimeAfterJump | 42 |
| HoverBootsAccel | 0.10000000149 |
| JumpHeight | 0.6999999881 |

Receipt: `native-player-tuning.json`. Timer units, consumption/reset semantics,
ground/air speed and a played positive calibration are not established. No
seconds, maximum flight distance or automatic height gain is inferred from these
names/values. The prior “no decoded Hover parameter” limit is superseded; the
**requested exact usable gaps and calibrated range remain unresolved**.

### Played comparison: positive Hover calibration missing

No qualified positive Hover crossing was located in the inspected play records.
`plans/playtest/answers.md:74,107,111,126,149` marks the relevant Hover routes
unplayed. `plans/rounds/r22-merchants.md:479-481` says the wasteland approach used
approved noclip and is **not** access proof.
The played negative comparison is
`src/clawshot/data/world/remake/adult_death_mountain_trail.toml:1-5`:
Kareem's DMT-roof check rejected Hover and required the bean. This cautions against
N64 upward-reach assumptions but does not calibrate a flight length.
`plans/rounds/r24-rupees.md:1096` supplies a played crater Longshot return, not Hover.
The requested positive comparator remains an explicit unresolved input, never
replaced with a guide, possession of the boots or an N64 range.

## Predictions (not played facts)

| Mechanism / exit | Prediction | Confidence / deciding unknown |
|---|---|---|
| Hover, centre→lower→Goron City | Unresolved, leaning fail unless west terrain has a reachable low bench | **Low**; lip/bench collision and Hover reach missing; higher landmarks do not refute it |
| Hover, centre→upper/summit | No qualified direct ascent; centre→lower→ladder→upper may work | **Low**; shared Hover leg and onward climb/barriers unproved |
| Bean, centre→lower | Possible mid-ride western dismount plus walking, not demonstrated | **Low**; rail/west terrain envelopes overlap but no qualified landing/path |
| Bean, centre→upper | Plausible ride-assisted dismount/climb, not demonstrated | **Low** for escape; **high** for authored adult plant/ride/heart stops |

Upper has no direct Hover term in line141. The existing indirect route is line140
to lower, line97 lower→ladder, then line66 ladder→upper. Row2 therefore starts
**centre**, not at an upper-side descent; reverse line67 stays separately unplayed.
No inference that “no Ladder actor” means “no climbable wall” is made.

## Qualified baseline, missing bean prep and staged rows

Selected source:
`work/save-backups/2026-11-17_220841-r17-chest-hunt-main-save-3/5a3c9e1f0b7d24680000000000000001/slot_05`.
Progress SHA256 `395f635936f90c5e3f672d19389be74a0bef75831af28789f1cffd46cdf83a42`.
Natural finished-save provenance: `plans/rounds/r18-chests.md:18-19`,
`r17-chests-tokens.md:102`; identical manual-save hashes recur across chest-hunt
snapshots. Qualifier excluded foreign-account, edited-water, staged-sword and
generated-seed run families. No outside-root Bender save was substituted.
Account/options/caption came from the same snapshot, never a mixed account.
Caption thumbnail is unviewed; Claude must confirm the loaded map.

Primary copied-byte readback: adult `Market_Adult`, life36/max48 (9/12 hearts),
213 rupees; Hover/Goron Tunic/Master Sword each1, Hookshot/Longshot/Hammer,
Time Ocarina and six warp IsGet flags; Forest awakening/Time Temple0130 true;
beans0, beans-ever false, crater-planted false. Null song StockNum was corrected
to the native IsGet Bool read, not mistaken for missing songs.

**Bean prerequisite missing:** adult save after child planting at this plot.
No captured backup fits. Ordinary prep from that same Market backup is estimated
**10–15 minutes**, not measured: Prelude→pedestal child-return→walk to Zora River
seller/buy ≥1 bean→child Bolero→plant by pad→Prelude out→adult pedestal return→
save safely at Temple of Time. Adult Bolero then reaches the plot.
The native child warp avoids inventing a child walking crossing; adult planting
does not replace the soil's child-only Presence. Sale quantity/price is unverified;
if213 rupees are insufficient, ordinary collection adds time. No edits or fake bean
row. A new natural prep backup allows one future ≤5min bean escape row, not merely
a ride to a heart ledge.

Stock packet: `E:/OOTRemake/work/r26-crater-exits/{PLAY,BOOT}.md`.
**Two rows, ≤5 minutes each**. No generated seed/mod (stock game explicitly
authorized by the job); empty private HOS_MODS, overlay unset.

1. `CRATER-EXIT-HOVER-CENTRE.bat --live`: central Bolero→Hover→lower path→
   **Goron City scene transition**.
2. `CRATER-EXIT-HOVER-LADDER.bat --live`: same central/shared Hover leg→ordinary
   lower→ladder→upper→**Death Mountain Trail scene transition**. Skip if row1's
   common leg is unproved. Already-cleared story barriers limit generalization.

Baselines: `rows/<ROW>/baseline/`; matrix: `bootcheck/matrix.json`.
Each start gets a new writable run; no one-start lock/reset/reused played profile.
The upper-start-descent draft was corrected **before boot/publication** to the
requested centre-exit contract: only expected-goal metadata/checklist changed,
not stock bytes or executable launcher behavior.

Proof: stage copy/hash/attribute checks passed; **12 real-launcher cmd cases passed**,
six distinct native-save check copies, unchanged baselines, plus six synthetic
copier cases. Initial real-QA harness missed `import os` before any launcher call;
one cause-directed fix/retry passed. No pytest/gates/sweeps, seed builds, boots,
save edits, product or resource-list changes.
Receipts: `staged.json`, `selected-baselines.json`, `launcher-qa.json`, `copy-qa.json`,
per-row `arm.json`/`baseline-manifest.json`, `fitted-save-facts.json`, `save-census.json`.

**BOOT REQUEST for Claude:** Longshot3.2.0 loads adult Market,9/12 hearts,213 rupees,
owned Hover/tunic/Time Ocarina, zero custom mods, no crash. Loading is not an exit
PASS. Exact collision gaps, movement calibration, positive played Hover comparison
and escape outcomes remain unproven. Logic stays untouched until play and approval.

Baseline isolation limit: it already owns Hookshot/Longshot and has late-game story
history. Prohibiting their use isolates visible movement, **not** an untested passive
ownership or cleared-barrier dependency. A PASS is scoped to that inventory/story
state until native dependencies are excluded, not automatically a no-Hookshot arrival
certificate. The source set has no planted-bean baseline to supply a stronger bean test.
