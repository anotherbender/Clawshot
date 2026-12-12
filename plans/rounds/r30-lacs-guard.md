# Round 30 — Light Arrows story order

0.3.12 candidate fix based on `e3781935`. The maintainers approved two always-on forward-only guards, with no setting, placement, logic, or version change. Save recovery is a separate decision and not part of this patch.

## Evidence and scope

- [Native chain](r19-lacs.md#accepted-native-chain-proof-and-merge--2026-11-20): the two awakening histories unlock the last-sage scene and write `AllSage Step02`. The adult Temple walk-in is enabled at exactly `Step02`. The Light Arrows gift is not the story write; the completed story is what advances `Defeat_Ganon` for the vanilla bridge.
- [Peer report](https://github.com/ootrando/ootrr/pull/250) matches the two native writes. EscapeDungeon Event208 targets `Step01_00` after the first Forest exit; AllSage Event34 targets `Step01_01` after the first Prelude lesson. The guards compare the current native quest enum to the target. A later step skips only the write; equality or an earlier step still executes the exact native action. Reward, scene and following UI/exit stay native. The two unsaved expressions use the existing save's quest enum; no new saved value or resource-list entry.
- All combinations of Gift/reward shuffle, free time travel and Master Sword shuffle use the same walk-in gate. Count bridges remove dependence on the Temple story for bridge access, not the LACS gift. On an old generator a count bridge plus Gift shuffle and exclusion of LACS keeps progression out of the stuck gift. With the vanilla bridge the generator cannot guarantee the player's order. For an unaffected chronological route, take the first Prelude lesson before the second of Shadow/Spirit's first boss exits. This is guidance, not a seed guarantee.
- No normal later exit is known to re-arm an already-regressed save. The adult Prelude warp can bypass the exact-step reader if the last-sage scene has played, the Light Arrows introduction has not, and the player can play the warp. No repair is attempted by these guards.

## Private hand row — delayed Prelude, 2–3 minutes

**Inputs:** candidate with vanilla bridge and vanilla rewards/Gifts, normal Ocarina, free travel and sword shuffle off. Use a private copy of the test-library `adult-temple-of-time-entrance-six-medallions`, slot 03. Never overwrite a played seed or the donor. Prepare and audit outside the hand timer: adult outside the Temple, Forest complete, both awakening histories and `Dm_SageRoom_0010` true, `AllSage Step02`, and LACS intro/gift and bridge story absent. If the first Prelude lesson has already played, restore its pre-lesson state on the private copy (lesson-completion Bool, scene history and learned song); record the edits. This is a controlled case, not a natural replay.

**Play:** on Longshot 4.x, record the mod-load line for `AllSage.bfevfl.zs`. Walk into the Temple without a warp. Let Sheik's first lesson finish; cross the Light Arrows trigger on foot. Pass if Zelda's Light Arrows scene follows the lesson, yields Light Arrows once and returns control. Read the private slot afterward: lesson and gift histories set, `AllSage Complete`, `Defeat_Ganon Step01`. If Zelda plays before Sheik, the row did not exercise the order; if the lesson finishes but Zelda never starts, fail. No warp fallback or inventory cheat. Drop the castle/warp control before this row; the row does not itself certify the bridge's physical scene or the first Forest warp.

## Verification

- Scoped Ruff format, lint and standalone F821: all three changed Python files passed.
- Synthetic red: with just the guard transforms removed, both Step02 cases fail with the expected values (`Step01_00` and `Step01_01`). Synthetic green: 179 passed across the focused guard, LACS, bridge, handoff, Master Sword, adult time and event-registration files (two pytest workers, `CLAWSHOT_WORKERS=1`, preflight clear). The 22 guard cases cover every input step for both writers, including exact native effect parity when the write is allowed.
- Native resource parity tests are written but not run: options off and bridge+sword on. They remove just the guard delta and require byte equality with those respective baselines. The always-on fix itself intentionally changes two flows and GameDataList, and the common writer may update resource sizes. No full output or in-game parity claim. No seed, runtime build, packet stage or play.
