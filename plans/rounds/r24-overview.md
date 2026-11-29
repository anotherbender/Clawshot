# Round 24 overview

Brief written 2026-11-28 by Claude; lineup agreed with Kareem the same evening, after his full seed on `e822541`
(Longshot 3.2.0, everything he could turn on). Base: `main` = round 23's merges plus the round 22 and 23 close and
this record. Thread `cs-r24`; worktrees `E:/OOTRemake/clawshot-r24/<track>`; gate lock
`E:/OOTRemake/work/rounds/r24/gate.lock`. Kareem's report: `E:/OOTRemake/work/rounds/r24/kareem-2026-11-28-seed.md`.

## Lineup

| Agent | Track | Scope | Ready kind |
|---|---|---|---|
| cs24a | goron | GC Rolling Goron as Adult: the Bow comes out of the stop rule (played: arrows and the Hammer never stop him). Bombchus and Din's Fire stay until two staged rows settle them; the same audit for the Goron City side of the Lost Woods shortcut. The check reads as adult-only in the tracker and in logic, with the same fix for every location of that class. Ships in 0.3.0. | merge (Bow, age); play rows for the rest |
| cs24b | roof | The Death Mountain Trail roof ledge's generated pickup was absent for adult Link late in a long session (child Death Mountain Trail visited earlier in it) and visible after a restart. Reproduce child then adult in one session, find the cause, fix it if it is ours. | play-held |

Waiting on Kareem's decisions, launched after them: BBender's PR #43 (event items) adoption with its review's fixes,
and the rupee port from AbyssDragonModding's guides.

Claude: 0.3.0 from `main` once goron merges (one full gate and a 300-seed sweep on the combined `main`, release
notes); Kareem publishes.

Not this round: BBender's pot shuffle (his next PR; no overlap expected); the twenty unplayed ocarina delivery rows
(staged); the Jabu chest row (waits on GrandPooBear's seed); progressive items outside chests.

## File ownership

- goron: the Goron City world lines (`data/world/goron_city.toml`, `data/world/remake/adult_goron_city.toml` and any
  child Goron City override), the Lost Woods side of the shortcut (`data/world/lost_woods.toml` and its remake
  override), the age wording in `tracker/logic.py` and `ui/static/tracker.js` where the fix needs it, its
  `docs/logic.md` lines, tests.
- roof: the generated pickup builders (`patch/freestanding.py`, `patch/drops.py`, the pickup parts of
  `patch/songs.py`), their tests and `docs/` lines.
- Shared-additive: `docs/logic.md`, `docs/settings.md`, `README.md`, the `Settings` dataclass in `generate/fill.py`.

## Load rules

The round 20 caps stand:

- Full gates and sweeps only under the gate lock, one at a time, in `work/rounds/r24/gate-order.txt`'s order:
  synthetic `-n 8` with `CLAWSHOT_WORKERS=4`, dump `-n 8` with `CLAWSHOT_WORKERS=3`, sweeps `CLAWSHOT_WORKERS=6`.
- Focused tests outside the lock: at most `-n 2` and `CLAWSHOT_WORKERS=1`, one run per track at a time.
- Only a track's main agent runs pytest, sweeps or seed generation; subagents read and trace.
- With `longshot.exe` or `hookshot.exe` running (exact image name, command line without `bootcheck`), everything
  drops to `-n 2`, `CLAWSHOT_WORKERS=1`, and no sweep starts.

## Outcome

(Written at round close.)
