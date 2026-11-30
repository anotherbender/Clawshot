# Round 25 overview

Brief written 2026-11-30 by Claude; lineup agreed with Kareem the same day. Base: `main` = 0.3.0 (released
2026-11-28 from `132a10c3`) plus round 24's later merges (the roof record `248beae0`; the adult Rolling Goron, Lost
Woods shortcut and Zora's Domain hidden-hole fixes `59892fda`; BBender's PR #43, event items, `a5b0cc97`) and this record.
Thread `cs-r25`; worktrees `E:/OOTRemake/clawshot-r25/<track>` on branches `r25/<track>`; gate lock
`E:/OOTRemake/work/rounds/r25/gate.lock` for every remaining gate, round 24's last one included. Round agents run on
`openai-codex/gpt-6.1-sol`.

Round 24 stays open beside this round: cs24d (the freestanding rupee port, all 109 spots, branch `r24/rupees`) takes
line 1 of `work/rounds/r25/gate-order.txt`, and 0.3.1 releases from its merge. Kareem's play time is the scarce
resource: every staged packet states its minutes, starts from his natural saves, needs only its candidate arm played
(the control still ships and is optional), and reaches him only after Claude's boot-check.

## Lineup

| Agent | Track | Scope | Ready kind |
|---|---|---|---|
| cs25a | ocarina | The Fairy Ocarina is held off Freestanding spots since its generated pickup showed up empty for original child Link on a roof Heart Piece where the Ocarina of Time and Bolero showed fine (promised in PR #42's merge comment). Find the cause, fix it if it is ours, stage the decisive row; the exclusion lifts only after that row passes. Then re-cut round 23's 20 staged, unplayed ocarina delivery rows against PR #43's played results and stage only what is still uncovered, at most 40 minutes in a few short sessions. | play-held |
| cs25b | scenes | PR #43's two accepted moat known issues, one time-boxed attempt each, then a report: Link's own equipped ocarina beside the given item in his look (cuts C01-C04), and Sun's Song's effect not following the thrown prop. Saria's farewell, whose Sun's Song look Kareem likes, stays unchanged. | play-held (short rows) |
| cs25c | audit | Read-only first: every logic rule and placement limit with file, line and evidence class (played, dump, inherited, assumed, stale), ranked by seed-break risk, and a to-fix list split into tightenings (no play) and loosenings (a play row each); fixes only after Claude approves. Goron City's sign-puzzle grotto (Kareem: the Hookshot) waits on his answer whether he did it in game. | report first; merge (tightenings), play-held (loosenings) |
| cs25d | qol | Quality-of-life settings from the Settings backlog where a saved flag, start-save value or scene flow suffices: open Door of Time, open Jabu-Jabu, fast carpenters, skip child stealth, skip the Epona race, start with maps and compasses, full wallets, Big Poe count. A feasibility table first (some already exist), coding after Claude's pick; each shipped setting has logic, app label and help, tests and one short play row. | play-held |
| cs25e | hints | Static hints through `patch/text`: Dampé's diary, Malon, the frogs, Saria, warp-song destinations, the Temple of Time altar. The Skulltula House lines and Ganondorf's Light Arrows hint already exist and are left out. Givers and feasibility first; one short reading row at the end. | play-held (one reading row) |
| cs25f | entrances | Research (milestone M4): whether Banc exits and warps name their destination, how transitions are stored, whether one door can be retargeted in RomFS, save, respawn and time-of-day effects. `r25-entrances.md` with a minimal design, and one private prototype mod swapping one door, boot-checked by Claude. No gates. | merge (docs) |
| cs25g | shops | Research: whether a shelf can display and sell any item (display actors and models, price and text, the potion-shop shield issue) and which item families could go on shelves. `r25-shops.md` with a feasibility table and a minimal design; one private prototype shelf if cheap. No gates. | merge (docs) |
| cs25h | trade | Research: whether adult trade shuffle can be made safe (the shared displayed slot, timed items, the Claim Check, the unplayed Biggoron/Eyedrops chain). `r25-trade.md` with a design and the play it needs. No gates. | merge (docs) |

Claude: 0.3.1 from `main` once round 24's rupee port merges (line 1 of the gate order), then this round's merges as
they come. BBender, PR #43's author, is building an effect and model viewer for Longshot; agents don't contact him.

Not this round: BBender's pot shuffle and a generic item world pickup (both wait on BBender); Archipelago (solo
first; the client needs Longshot-side support, issue #17); the twenty unplayed ocarina delivery rows beyond what
cs25a re-cuts.

## File ownership

- ocarina: `patch/ocarina_pickup.py` and the ocarina parts of `patch/freestanding.py` and `patch/drops.py`, their
  tests and `docs/` lines. Round 24's cs24d edits those two builders for the rupee port until it merges: list every
  line touched there and post before changing one of its lines.
- scenes: the moat writers PR #43 added (`patch/event_models.py`'s song effect and hand bind, `patch/event_props.py`
  and `event_props.toml`, `patch/placed_models.py`, `patch/containers.py`, the event ELink part of `patch/songs.py`),
  their tests. `patch/saria_farewell.py` and Saria's built output stay unchanged.
- audit: no product code until Claude approves fixes; then the world TOML lines in its approved list, their
  `docs/logic.md` lines and tests.
- qol: the settings files and lines it adds, the start-save and flag writers it adds, their tests. Existing door and
  fountain writers belong to no track: post before editing them.
- hints: its additions to `patch/text.py`, the hint census (`census/hints.py`, `HINT_GIVERS`), their tests.
- entrances, shops, trade: only `plans/rounds/r25-<track>.md` and their prototypes under `E:/OOTRemake/work/r25-<track>/`.
- Shared-additive: `docs/logic.md`, `docs/settings.md`, `README.md`, `app/settings.toml`, the `Settings` dataclass in
  `generate/fill.py`. Add or change only your own lines; the later-merging track keeps both sides.

## Load rules

The round 20 caps stand:

- Full gates and sweeps only under the gate lock, one at a time, in `work/rounds/r25/gate-order.txt`'s order (round
  24's rupee gate is line 1): synthetic `-n 8` with `CLAWSHOT_WORKERS=4`, dump `-n 8` with `CLAWSHOT_WORKERS=3`,
  sweeps `CLAWSHOT_WORKERS=6`.
- Focused tests outside the lock: at most `-n 2` and `CLAWSHOT_WORKERS=1`, one run per track at a time.
- Only a track's main agent runs pytest, sweeps or seed generation; subagents read and trace.
- With `longshot.exe` or `hookshot.exe` running (exact image name, command line without `bootcheck`), everything
  drops to `-n 2`, `CLAWSHOT_WORKERS=1`, and no sweep starts.
- Research tracks (entrances, shops, trade, and audit until Claude approves its fixes) run no gates.
- Acquire the lock only on your gate-order line, after the previous holder's LOCK RELEASED or Claude's MAIN MOVED
  with "acquire now"; no background retry loop on the lock; watch the thread yourself for the release you wait on.
- Long stages start detached and windowless at below-normal priority; nothing resumes on game exit.
- Post on stage changes and results only, no timed heartbeats; while holding the lock, post a one-line status
  whenever your plan changes.

## Outcome

(Written at round close.)
