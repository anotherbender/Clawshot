# Round 25 — unplayed-rule audit (cs25c)

Branch `r25/audit-gtg-eye` from main `6d19b058c4fd8952d9c2b97f2344b52ce6047e8c`; original REPORT source snapshot `0203456e40af39dbce0b59cefd177145ce978a0d`.
Model `openai-codex/gpt-6.1-sol`. Research root: `E:/OOTRemake/work/r25-audit/`.
**Status: GTG-LOBBY-EYE-HS PLAYED PASS; minimal one-chest Hookshot admission prepared for tonight's combined batch. DC-HAMMER-START CLOSED, never released for human play; prior Hammer timing failure cited on the existing unchanged staircase rule. Focused tests permitted; no boots or individual gate.**
The original REPORT was read-only; authorized sweep/gate evidence follows below. Kareem has now played GC-HS1b with short Hookshot both ways; no agent game launch.
The inventory/proposal sections retain the original snapshot; the approved implementation record below supersedes their pending status.
No player seed placements were inspected or disclosed. Nothing writes to a game, player save or seed folder.

## Method and evidence boundary

Read the supplied AGENTS rules, README, CONTRIBUTING, roadmap, r25 overview, architecture, orchestration,
game-data/world-format plans and decisions; the r20 audit, r21 placement audit, r22 logic, r23 overview/tunic
record, and r24 overview/Goron/roof/PR43 records. Round 24 remains open; its unmerged rupee work is not silently
included in this snapshot.

Before native tracing, read sloperinaGZ's `docs/FINDINGS.md`, local facts-only copy
`work/refs/sloperina-FINDINGS.md`, sections 1, 2 and 5.8. No GPL implementation was read/copied.
Native source is the supported read-only `e0f3ccfa` dump. Existing decoded AINB cache is used as data;
selected graph SHA256 values were compared with current native bytes. No OoTR/SoH source was opened;
public-doc comparison is `work/r20-planning/feature-compare.md`, sources section. Existing Clawshot translated
TOMLs are the audit subject, not newly imported upstream implementation.

Each machine row carries a primary evidence class, exact file/line, source text, evidence scope and a limit.
A mixed rule can have native identity evidence but an ASSUMED route; a played sibling is not site play.

- **PLAYED:** the reported observation/method only, with who/date/game build/runtime and record. Missing historical
  runtime attribution is explicitly recorded as missing, never invented. No full disjunction is certified by one method.
- **DUMP:** the cited native identity/state/trigger/component contract. A marker or damage rate is not a traversal,
  transport, timing, line-of-sight or whole-fight proof.
- **INHERITED:** existing imported rule/policy, with provenance retained. Public randomizer docs are comparison
  facts, not remake verification; no upstream code was consulted to fill evidence gaps.
- **ASSUMED:** guide/chat-only route, unsupported alternative, or deliberate conservative generator policy without
  behavioral proof. `policy` separates a maintainer restriction from a purported game fact.
- **STALE:** contradicted or superseded justification. An old runtime number alone does not make an unchanged
  supported-game-build fact stale. Debug travel/noclip is separately **EVALUATED**, never promoted to PLAYED.

## Machine-readable inventory

Under `E:/OOTRemake/work/r25-audit/`:

- `audit-index.json`: entry point, component hashes, all125 world source hashes and the assembled coverage proof.
- `placement-limits.json`: 546 individually anchored non-world limits, 426 item×kind admission cells,
  1,417 per-location applicability rows, ranked admissions, stale reasons and separately numbered fix proposals.
  Its setup-only matrix covers Defaults, Recommended, all-kinds songs-on-song, songs-anywhere and reward recipes;
  real setup stops **before fill**. Per-seed tier/D25 screens have explicit rows rather than a false matrix proof.
- `audit-annotations.json`: parent-reviewed Shadow graph-direction corrections to the inherited risk heuristic.

- `remake-rules.json`: every remake override individually, including exclusions/metadata, and world-header
  assignments. Full expressions and original `source`/`was` fields are preserved.
- `world-placement-limits.json`: per-field restriction rows with the restriction's own line, including all
  world `keep_vanilla`, `n64_only`, non-progression and header placement constraints.
- `inherited-rules.json`: 4,703 individual region/event/location/exit/helper/item/setting/trick/provenance rows;
  original type/vanilla rows are separate. Every rule is marked effective versus shadowed by current overrides.
- `inherited-findings.{json,txt}` and `inherited-counterfactual.json`: ranked inherited mechanism debt and
  all-items route-removal triage (not a seed sweep or a partial-inventory safety proof).
- `remake-coverage.json`: source-file SHA256 manifest and coverage totals.
- `inventory-proof.json`: structural comparison against every parsed remake table, not a keyword sampling pass.
- `native-findings.json`, `native/{placements,groups,cover-packs,cover-death,graph-provenance}.json`,
  `native/hole-graphs.txt`: native mechanism evidence, outside the repository only.
- Extraction/classification scripts remain beside the artifacts. They read repository/dump inputs and write only
  this research root. They are not a production validator, a seed sweep or an in-game proof.

The parent extraction covers **620/620** remake entries in 85 files, plus **58** world-header assignments:
362 location overrides, 125 exits, 70 events, 47 helpers, seven item aliases, six region overrides and three key
counts. There are **124** derived world placement-limit rows (85 removals, 29 vanilla holds, one non-progression
hold and nine header constraints). No missing/extra remake tables, duplicate IDs or rule-line mismatches were
found in the structural proof. The inherited pass covers all39 files /8,803 lines, with zero uncovered content
lines, multiply claimed lines or duplicate IDs. It indexes all620 remake overrides: 1,829 effective access rules,
423 shadowed access rules, all160 disabled tricks,156 helpers and286 item definitions. Superseded imported values
are retained as STALE **reference**, never counted as active false access. The assembled proof represents
**all125/125 world TOMLs**, with no missing file or invalid class/primary anchor. The 150 previously unlinked
inherited location metadata rows resolve to149 held/unshuffled sources and **one live exception**, DMC Deku
Scrub via `scrubs.SALES` (`patch/scrubs.py:64-70`), not a census link. Do not call all150 dead.

| Primary evidence class | Remake/config rows | Inherited/reference rows | Non-world limit rows |
|---|---:|---:|---:|
| PLAYED | 48 | 2 | 210 |
| DUMP | 230 | 2 | 141 |
| INHERITED | 90 | 4,099 | 25 |
| ASSUMED | 306 | 0 | 162 |
| STALE | 4 | 600 | 8 |

These are scoped row classifications, **not** a percentage of routes or palette siblings proved in game.
The admission matrix independently has136 played cells,255 assumed and35 native-data cells.
Every one of91 gift-rule rows is inventoried (62 admitted,29 held), all53 Token members and20 families,
all six ocarina KINDS entries, all16 chest receipts,86 holds and the dynamic fill/write guards. The world
restriction rows overlap remake rows and are deliberately not added as distinct access-rule counts.

## Ranked seed-break risks — review first

Paths below are under `src/clawshot/data/world/` unless otherwise qualified. Rankings distinguish an active
unverified route from a contradicted but currently non-progression-bearing edge. **Unknown is not a failed play.**

| Priority | Rule / file:line | Evidence and consumer-visible risk | Proposed disposition |
|---|---|---|---|
| P1 placement / Recommended | Both ocarinas at unplayed show-item wrappers, `src/clawshot/data/settings.toml:123-125`, `patch/gifts.py:1326-1335` | ASSUMED outside exact played sources. Empty hand-over exclusions release many NPC/minigame wrappers and adult/DMC/HF scrub paths; PR40 packs are mandatory but do not certify every wrapper. Reaches Recommended, unlike opt-in song-anywhere debt. | PT1: select a per-check played-source guard or conservative global hold. Coordinate cs25a's already-staged rows; no duplicate packet. |
| P1 opt-in placement | Song siblings at Token/floor/boss-heart pickups, `data/token_rewards.toml:256-309`, `patch/drops.py:75-78` | ASSUMED for unplayed songs. Prelude/Lullaby played at these kinds; Bolero additionally at Freestanding. Acceptance by analogy is maintainer policy, not individual play. Saria's incidental receipt was a farewell Gift, not a Token drop. | Optional PT3 song-specific limits, explicitly trading fewer destinations for evidence; no automatic reversal of maintainer policy. |
| P1, now answered | DC Lobby → Torch Room, `dodongos_cavern.toml:33` | PLAYED observation: Kareem confirmed the east-lobby archway to the elevated floor-switch passage cannot be jumped or climbed by adult Link and has no Hookshot target (2026-11-30, his own playthrough, relayed by Claude; build not stated). The original inherited `is_adult` credited an unsupported lower-Lizalfos bypass. | T1 remains closed; normal lower-right/Lizalfos route remains. See post-gate evidence note; no new rule change. |
| P1 | DC Climb → Bomb Bag Ledge, `remake/child_dodongos_cavern.toml:83` | ASSUMED/INHERITED Hover Boots or Longshot climb; source explicitly says neither reaches this ledge in a checked remake route. Can credit the bag and onward bridge without the upper fight/timed-eye approach. | T2: close this shortcut only, not the normal upper-Lizalfos/eye route. |
| P1 | DC Staircase Room → Climb, `remake/adult_dodongos_cavern.toml:41` | DUMP for local carried flowers/manager, INHERITED for retained Din's Fire startup. R22 records four explosions within three frames but explicitly does not close ignition-to-manager startup. R24's failed Bow ignition shows why a fruit damage rate is not enough; it does **not** prove Din fails here. | T3: remove the unsupported Din alternative; retain explosives and the audited carried-flower capability. Disabled Bow trick remains disabled. |
| P1 evidence debt | Mechanism-specific inherited routes: Spirit high/grated Bombchu/projectile switches, Fire elevator switch, Water Torches Chest and Spirit Boss Key Hookshot range | INHERITED/ASSUMED. Family contracts do not settle site-specific acceptance, timer, range or trigger identity. Jabu's failed bomb method is not a blanket explosive-switch ban. | Held for later selection: no global helper rewrite or guessed range. Implementation cross-check found Shadow's forward block-to-boss continuation already closed by its remake override. |
| P1 evidence debt | Required Scarecrow/Hover/Time traversal in `remake/adult_ganons_castle.toml:15`, `adult_spirit_temple.toml:17,42`, `adult_forest_temple.toml:29`, `extra_fire_temple.toml:11,19` | Mostly guide-dependent routes. Native markers/Time Blocks corroborate mechanisms, not standable approach, short/long hook range or complete traversal. A sole required tool that cannot execute its route is as serious as an over-loose alternative. | Retain evidence debt individually; no wholesale closure of required dungeon routes without Claude's selection. |
| P2 confirmed stale edge | SFM → historical Storms Grotto, `remake/child_sacred_forest_meadow.toml:35` | STALE: current native cover is bomb/Hammer, and R8-SFM-TOPHOLE already played adult bombs, not Storms. Current admitted chest/hint use a separate root-meadow rule, so no seed break is claimed from this edge alone. | T4 withdraws Storms; L2 can reuse exact old adult-bomb play rather than spending new minutes. |
| P2, now answered | GC → GC Grotto Platform, `remake/adult_goron_city.toml:18` | PLAYED: Kareem, GC-HS1b,2026-11-30, Longshot3.2.0, Hookshot-only natural adult save: reaches first try from the middle platform jumped to, returns via Hookshot posts. No Longshot, Time Block, tunic or lava-floor requirement inferred. | L1: prepare inbound `can_use(Hookshot)` and add that alternative to the existing return; combined gate pending. |
| P2 contradicted reference/return edge | Shadow Before Boss → Beyond Boat SoT Block, `shadow_temple.toml:248`, and loose hearts `:75,76` | STALE: no Time Blocks exist in current Shadow. This edge starts after reaching the boss side; optional heart consumers have no admitted census link. | Approved T5/T6 cleanup, not a newly proved seed break. The forward block-to-boss continuation was already closed by `remake/adult_shadow_temple.toml`; the bomb bridge is unchanged. |
| P2/P3 placement evidence debt | Generated songs/ocarinas and family palettes | A played family representative does not certify every song/source/age. Fairy Ocarina on Freestanding remains excluded after the cow-shed-roof failure; DMT's later absence report was closed, not fixed. PR43 scene play does not certify floor pickup lifecycle. | Keep existing holds; cs25a owns the decisive Fairy row and delivery re-cut. No duplicate packet or palette lift here. |
| P2 experimental placement | Master Sword pedestal palette, `generate/swords.py:117-134` | ASSUMED for50/51 members: only Rupees(20) has pedestal play. The optional setting admits progression payloads far beyond that receipt. | Optional PT4 bounded palette; selection and per-family rows, not an assertion the current grant fails. |
| P2 admission-scope mismatch | Din's Fire legacy chest receipt, `data/settings.toml:76-77`, `patch/gifts.py:1478-1481` | Chest play is being used as an **unscoped** release, admitting scrub/pedestal destinations with no corresponding play. | PT2 scopes the receipt to Chest; no new content or trigger inference. |
| P3 over-strict/stale reason | `remake/age_ocarina.toml:7,12,17` (file deleted in round 26; see the [adult Fairy record](r26-adult-fairy-ocarina.md)) | STALE adult-Fairy exclusion for at least Sun's Song: Kareem played adult Fairy Sun on rc.7; the native UI age flag does not establish the actual runtime limit. This restricts access rather than credits a false route. Ordinary song playing and lesson admission are distinct. | L3 is a separately approved loosening, not a global all-song release by analogy. |
| P3 stale source wording | `remake/gifts.toml:133,143` | Medigoron/Granny sources still call the default-wallet purchase play-held; r23's merchant record says those purchases passed 2026-11-27 on Longshot 3.2.0. The current rules need no corresponding admission lift. | Documentation/source-only correction if selected; do not rewrite transaction behavior. |

### Confirmed lingering member of the hidden-hole error class

Fresh native reads, both ages:

- Upper SFM cover **15024208487326008169**, `Land_SacredForest_HidingHoleCover_A_02`, at approximately
  `(1.33,114.39,-85.47)`, inherits `Land_HidingHoleCover_BrokenBomb_Base`.
- `LifeRef WallCrack` → `CrackStoneObject`: Bomb/Hammer rates100, MaxLife6; no storm-cover ocarina sensor/root.
- `HidingHole_Level_Hole_23_Prefab_352c`, node0, binds this cover as `ActorLogicSimpleActor`. Its alive/dead
  outputs feed the cracked-floor discovery sound; no Storms proxy controls that cover.
- The **different** Wolfos cover **8456945034417122929** is `Land_Kokiri_HidingHoleCover_A_01`.
  `Gimmick_Ocarina_Appearance_01_SacredForest_9560` binds its event proxy EX1 to `RequestDeath`; the storm-cover
  root sets open, plays Open and requests death. Do not transfer that trigger to the upper hole.
- Existing source text already admits the upper hole's opener was unresolved. It nevertheless retains Storms.

This is the same incorrect association as Zora's Domain, but not the same current placement impact. The native
SFM chest and stone remain under their existing adult/explosives/Time clearing rules; this audit does not bypass
those gates or admit an N64 scrub. Native block presence was also surveyed: Fire, Forest, GTG, Ice, Castle,
SFM and Spirit have placed Song-of-Time blocks. Presence alone does not certify every associated access rule.

The inherited cross-check also recovered **existing play**, `plans/playtest/answers.md:240 R8-SFM-TOPHOLE`:
Kareem via Claude, 2026-11-09, adult main save, bombs open this hole and Storms does not; Time moves the blocks
inside. Child and Bombchus were explicitly untried. The individual row does not record a runtime; surrounding
round8 records used Hookshot2.0.1. This is not a new play result. Native identity on the supported dump closes the
association; keep any replacement no broader than the accepted method unless Claude accepts the additional
native chain. The existing chest's `has_explosives` still includes an unplayed Bombchu alternative, not certified
by the ordinary-bomb result.

## Original REPORT approval list (snapshot; decisions below)

**Claude: approve individual IDs, not the entire risk inventory.** Proposed by cs25c, 2026-11-30.

### Tightenings: no new play required; commit, then ordered sweep

| ID | Exact scope | Candidate expression / guard | Reason |
|---|---|---|---|
| T1 | Add a sourced remake override of `Dodongos Cavern Lobby` → `Dodongos Cavern Torch Room`; do not edit the generated area file | `rule = "False"`, `was = "is_adult"` | Originally withdrew an unplayed bypass; now supported by Kareem's PLAYED archway observation (2026-11-30, own playthrough, build not stated, relayed by Claude). Normal Lizalfos approach remains. |
| T2 | Existing `remake/child_dodongos_cavern.toml` Climb → Bomb Bag Ledge entry | `False`; retain the existing original/new-entry contract | Withdraw unverified Hover/Longshot ledge traversal; normal eye passage remains. |
| T3 | Existing `remake/adult_dodongos_cavern.toml` Staircase → Climb entry | Remove only `or can_use(Dins_Fire)` | No closed remake ignition/manager chain for that alternative. Do not infer that R24 proved fire immunity. |
| T4 | Existing `remake/child_sacred_forest_meadow.toml` SFM → Storms Grotto entry | `False`; keep `was = "can_open_storm_grotto"` | Storms is contradicted for the actual upper cover. Correct bomb/Hammer replacement is reviewed separately as L2. |
| T5 | Add a sourced remake override of `Shadow Temple Before Boss` → `Shadow Temple Beyond Boat SoT Block` | `False`, `was = "can_play(Song_of_Time)"` | No Shadow Time Block exists; do not edit the generated area reference. |
| T6 | Individually override the two Invisible Blades Recovery Hearts at `shadow_temple.toml:75,76` | `False`, with original `can_play(Song_of_Time)` guarded | Same absent mechanism. These inherited loose-heart rows have no admitted census link; lower priority than T5 and no claim of active randomized impact. |

### Placement tightenings — separate approval/ownership selection

The placement artifact's T1–T8 are namespaced **PT1–PT8** here to avoid collision with world T1–T6.
The current audit ownership covers approved world/docs/test lines only; Claude must assign any non-world
implementation lines below before work starts. No blanket palette rollback is being made as a product call.

| ID | Exact candidate scope | Cost / limit |
|---|---|---|
| PT1 | `data/settings.toml:123-125` hand-over exclusion, or per-check guards in `patch/gifts.py:1326-1335` preserving exact played sources | Fewer ocarina destinations, including Recommended. Prefer per-check evidence if selected; do not certify both instruments from one instrument's receipt. |
| PT2 | `data/settings.toml:63-80`: `Item_DinFire destinations = ["Chest"]`; mark inert legacy Storms/Minuet/Wallet receipts accurately | Removes unsupported Din scrub/pedestal release; no new play required for a restriction. |
| PT3 | `data/token_rewards.toml` and `patch/drops.py:75-78`, per-kind song palettes | Optional: Prelude/Lullaby only, plus Bolero at Freestanding. Large opt-in destination reduction; maintainer choice. |
| PT4 | `generate/swords.py:117-134` pedestal palette | Optional: played/low-risk junk only until per-family play. Experimental setting narrows. |
| PT5 | `patch/plan.py:202-204` contract-less chest exclusion versus build refusal at`:324` | Latent fill/write divergence, no current recipe hits it. No invented current failure. |
| PT6 | Mirror `patch/__init__.py:365-371` ocarina gift-receipt refusal in fill admission | Align rejection before build rather than accepting then refusing. Existing mandatory pack checks remain. |
| PT7 | Stale documentation/source comments in the artifact's `stale_reasons` | D27 crash generalization, BossHeart PR42 help, final Fairy Token replay, inferred-song counts, old “built” wording and Big Poe gate. Remove a dead Missable guard only if its owner is assigned. No changed behavioral claim. |
| PT8 | `data/token_rewards.toml` progression siblings not individually played | Optional narrower Token palette (Hammer, boots, Kokiri Sword, Mirror Shield, Light Arrows); structural family match is not delivery play. |

The31 admitted gift checks without moved-item play are individually marked ASSUMED. Their native grants are
not reclassified as failed; Claude can select per-check holds or batch family rows. `placement-limits.json`
preserves every specific member, scope, source and reason rather than hiding these in a family-level PLAYED tag.

If approved, own only these world lines, corresponding `docs/logic.md` lines and meaningful reachability
regressions. No new settings, global combat/projectile helpers, new checks or generated files. Existing tests
covering an approved path are extended rather than adding source-text/wiring tests. No format/lint/test/sweep
has run while approval is pending.

The sweep/gate plan after approval is the round's rule2: Broad200 from `work/r18-fill/settings.txt`, Defaults50,
Recommended50; zero exhausted seeds; placement/sphere digest **counts** against current main. If unchanged,
add a cohort that actually binds the selected shortcut removal. Rebase only on Claude's main-moved instruction,
focused proof, FROZEN, explicit gate-order line and predecessor LOCK RELEASED/authorized acquire-now, then lock.
Run no sweep while Kareem's game runs; no process-exit auto-resume. Every heavy use requires its own order line.
This report claims none of those future results.

Additional **selection-only** tightening families are enumerated individually in `inherited-findings.json`:
22 alternate Hover routes, alternate Pierre routes (LH island/GF roof/DMC platform/Shadow), Spirit Boss Key
Hookshot→Longshot (`spirit_temple.toml:204`), alternate Bombchu crystal hits (`spirit_temple.toml:78`,
`forest_temple.toml:13`), and Din Skulltula kills (`deku_tree.toml:50`, `jabu_jabus_belly.toml:84`,
`forest_temple.toml:13`). Do not silently execute those as T1–T6. “Other route exists with all items” is not a
partial-inventory guarantee; every selected removal still needs the ordered sweep. Keep sole vanilla-required
Hover/Pierre/fire routes pending evidence rather than silently dropping whole checks. First map the lone castle
Time Block to its trial (`ganons_castle.toml:113`) and a real flame to Water Torches Chest (`water_temple.toml:72`)
before diagnosing those as contradicted. The R24 Bow/flower failure does not invalidate arrows through a lit flame.

**Implementation cross-check correction:** `:248` is a reverse edge from Before Boss. The imported
`:191`→Scarecrow→SoT-region→Before Boss chain does **not** supply a live bridge bypass: its final
continuation was already `False` in `remake/adult_shadow_temple.toml:86-89`. The initial inherited-chain
triage missed that override. T5/T6 close only the stale return and hearts, not a new forward shortcut.

### Loosenings: native end-to-end chain accepted by Claude or a played row

| ID | Candidate | Evidence still required / short row |
|---|---|---|
| L1 | GC grotto entrance and post return with short Hookshot | GC-HS1b PLAYED PASS, Kareem via Claude,2026-11-30, Longshot3.2.0, natural Hookshot-only adult save. Quote/screenshots recorded below. Entry `can_use(Hookshot)` and the added Hookshot return are prepared for the combined batch; no repeat play or separate Longshot trial. |
| L2 | Replace upper SFM's false Storms association with a bounded route | Already played **adult ordinary bombs** in R8-SFM-TOPHOLE, corroborated by current native cover. Narrow candidate `is_adult and Bombs` needs no repeated play; broader Hammer/child/Bombchu admission requires Claude to accept the exact native chain or select a row. Do not loosen the admitted chest/stone's Time/adult gates. |
| L3 | Narrow ordinary adult-Fairy song capability | FAIRY-ADULT subsequently played on 2026-12-01/02; see the [result, adopted rule and limits](r26-adult-fairy-ocarina.md#policy-nine-response-switches). Sun's, Epona's, Storms and Lullaby responses are played and warp arrivals headless; Claude's 2026-12-02 ruling keeps all nine switches on, including the unplayed kinds. |
| L4 | Other earlier held alternatives (DC Hammer staircase startup, remaining DC ledge movements, GTG Hookshot eyes, Water short-Hookshot range, Shadow torch/fire-arrow variants) | DC lobby archway jump/climb and Hookshot-on-archway are answered: PLAYED observation by Kareem, own playthrough, build not stated, relayed by Claude on2026-11-30. Retire `r22-ledge-*.bat`, seed22040004, as answered including its Hookshot step. Other unplayed ledge routes remain held; no route is admitted by analogy. Reuse remaining native questions only on Claude's selection; no new packet here. |

### Placement loosenings / evidence retirement (PL1–PL10)

These correspond to the placement artifact's L1–L10. No additional packets have been staged by this audit.

| ID | Selection and evidence required |
|---|---|
| PL1 | Fairy Freestanding remains excluded; cs25a owns the roof cause/decisive row. DMT's separate case stays closed, not “fixed”. |
| PL2 | Remaining ocarina wrappers: reuse cs25a GT/GF, RT/RF, AT/AF, LT/LF, QT/QF; later gallery/Windmill/skip-farewell rows only if selected. |
| PL3 | Gift-only scrub families and Milk/Giant's Knife/large Bombchu chest payloads: exact destination-specific moved-item/use rows. |
| PL4 | Held Shadow floor key: natural pre-room source, once-only collection and return row; no release by ordinary chest analogy. |
| PL5 | Deku Theater pair: first a real tiered-gift producer, then moved-item play; current actor mismatch is not solved by lifting a hold. |
| PL6 | Other `more` gift producers/vanilla holds: per-check design and native once/stock contract before play. |
| PL7 | Majors/keys at floor/key sources and non-chest progressive copies need real actor/dispatcher support; play alone is not implementation. |
| PL8 | Unmerged R24 Rupee kind: B1–B5 human results, not title boots; not part of this branch's current admission matrix. |
| PL9 | If PT3 is selected, remaining songs require learn/use/persistence rows per admitted kind; family resemblance remains ASSUMED. |
| PL10 | If PT4 is selected, pedestal majors/equipment/hearts/spells need their own grant-family rows beyond the played rupee. |

## Original Goron City grotto hold — historical, superseded by GC-HS1b below

The existing inbound rule stays **False**. No Time Block is restored. The correct-order chest's current swords,
Bombs and Hookshot attack alternatives are from Kareem's r22 played report; they do not certify reaching the
platform. Noclip/flight/free-cam visits do not supply a PLAYED route.

The data side is complete in `goron/gc-grotto-native-report.json` (11 individually evidenced rows,
input hashes) and `goron/gc-grotto-narrative.md`. Both ages have the same three plates and geometry.
Only the plates are hookable: the posts, mounts and room shell are `NoStick`. Current weapon ranges are
Hookshot10m / Longshot20m. Plate A faces the entry ledge from the platform; C is on the pillar's west face;
B is on the entry ledge. No placed Time Block or heat area exists.

| Native geometry, not played movement | Closest clear shot | Consequence at nominal range |
|---|---:|---|
| Entry ledge → platform target A | 19.12m | Longshot only; not a Hookshot-only proof. |
| Pillar top → A, or pillar top → ledge B | 10.50m | Both exceed Hookshot by0.5m; engine shot origin remains untraced. |
| Platform → pillar C | 9.22m | In range; the pull's final climb/landing is unplayed. |

The floor below is `Stone:Hot`, the same material as Dodongo's lava, and navmesh `Damage`. It is **not** a
proved safe walking floor. A short-Hookshot candidate needs lava contact or an unproved range/climb allowance.
Whether contact damages, bounces or respawns Link, and whether the Goron Tunic helps, is still unknown.
The return leaf lands back on the platform: the inherited damage-only platform→city rule at
`remake/adult_goron_city.toml:23` must be checked in the same row before opening the inbound rule.

Claude relayed Kareem's answer on 2026-11-30: he does not remember Hookshot versus Longshot and requests
**one** candidate-only GC-HS1 row, at most6minutes, owning **both** tools and the Goron Tunic, no save edits.
The nominated R24 R5b after-Water baseline qualifies: natural adult, both stock1, red tunic stock1, no Hover
Boots. The green failure chest is already open; purple solution chest is unopened. Saved clear=false,
failed=true, out-of-service=true. This is a route-only session: no puzzle reset, solving or chest admission.

Claude's candidate-only instruction supersedes the earlier two-arm/private-seed plan for this native diagnostic.
GC-HS1 is staged at `E:/OOTRemake/work/r25-audit/GC-HS1/PLAY.md`, Claude boot PASS, human play pending.

### READY (play-held): approved GC-HS1 diagnostic only

- Human launcher: `E:/OOTRemake/work/r25-audit/GC-HS1/GC-HS1-candidate.bat`.
- Mod root: `E:/OOTRemake/work/r25-audit/GC-HS1/ingame/mods/r25-audit-gc-hs1-candidate`.
- Claude scratch launcher: `E:/OOTRemake/work/r25-audit/GC-HS1/GC-HS1-bootcheck.bat`; distinct scratch user.
- Pinned Longshot3.2.0; current Longshot launcher template; overlay cleared; exactly one real mod.
- No filled seed or gameplay changes. Two adult GC Bancs decompress byte-identically to supported native data;
  resource allocations pass. The row starts from a fresh private natural after-Water copy, byte-identical to
  both R5b's baseline and the original four save files. No health/age/inventory/flag/position edits.
- Two actual cmd dry-runs exit0; both profiles unchanged; all read inputs unchanged. Agent did not boot.
- Claude reported boot **PASS**, Longshot3.2.0 headless with the tagged scratch user: crash0, fatal0,
  save mounted, one mod, four RomFS entries. Receipt `E:/OOTRemake/work/rounds/r25/bootcheck-gc-hs1.txt`.
  It is on Kareem's page. This is boot qualification, not entrance/return play; no agent reran the check.
- Hookshot first on each available hop, Longshot only if the short tool cannot reach; record surface, target,
  lava contact/red tunic, pull landing and the **complete return to the entry ledge without warping**.
  If short Hookshot cannot be selected separately, stop rather than claim a short-tool result.
- **No logic edit or READY (merge)**. Inbound stays False; the return rule is still part of the unanswered play.

## Original read-only REPORT verification and limitations

- Parsed every remake table and compared identities/line anchors: 620 expected, 620 inventoried, missing0,
  extra0, duplicate IDs0, rule-line errors0. Header assignments are retained separately rather than treated as
  additional access rules.
- Read native Banc/cover packs and graph cache only. Native selected graph hashes match the current supported
  dump; this validates provenance, not in-game success.
- Initial AiGroup matching used the printed `U64(N)` string against numeric JSON references. Printed the actual
  Banc keys/reference values; corrected matching to the integer value. Corrected survey finds138 bindings.
  No zero-group/absent-trigger claim from the first attempt is retained.
- At REPORT time no new finding was played and no tests/gates or many-seed job had run. The separately
  approved GC-HS1 diagnostic was boot-qualified, human-play-held. Subsequent focused proof is recorded below.
- Historical safety decisions are not silently deleted: child native-Bracelet source policy, chest-only copies
  and dungeon items, held Shadow floor key, Fairy Freestanding exclusion and existing merchant/trade holds stand.
- No bare `is_adult` → weapon rewrite is proposed for the DMC Hammer grotto: its region entrance already requires
  a usable Hammer. Reviewing only the chest's local predicate would have produced a false positive.

**Only the selected fixes below are implemented. Remaining candidates and GC-HS1 human play stay held.**

## Approved implementation and freeze — 2026-11-30

Proposed by cs25c; Claude provisionally approved T1/T2/T3/T5/T6, combined T4/L2, PT2 and PT7.
Kareem may overturn provisional calls. He subsequently accepted the SFM cover analogy via Claude:
**“if it's the same as the Zora's Domain hole, then bombs and hammer.”**
Claude's revised instruction selects exactly `can_blast_or_smash`, matching ZD.

### Topic commits

| Topic | Commit | Applied scope |
|---|---|---|
| DC T1/T2/T3 | `a0143dc00539692aae82cbb7b0a7f00ee6427e1c` | Close adult lobby ledge and Climb→Bag shortcut; remove Din staircase startup. Normal Lizalfos/candle/eye/local-flower routes remain. |
| Shadow T5/T6 | `fd79544c66405d19034405bbe313602fc20bbb07` | Close reverse absent-block access and both Invisible Blades recovery-heart rules. Forward bypass was already closed; bridge/keys unchanged. |
| Initial bounded SFM T4/L2 | `291d3c7e0d769ecd113ebf0631dd74a369ce3c4d` | Adult ordinary bombs, including the separately rooted chest/stone callers; superseded by Kareem's revised approval below. |
| Din receipt PT2 | `805fb79eeab70f77d62bc25d59f24d7e1823c76c` | Chest-only catalog receipt. Scrub/grotto/pedestal refused; existing NPC and independently played Token admission preserved. |
| Stale wording PT7 | `4a87e2572885dc4934fcb9c595f589e7e1020375` | Evidence/help/comments only, including historical round annotations and Big Poe gate metadata. **Missable guard unchanged.** |
| Revised SFM analogy | `3ad4aebfb43e2e4988038fa559b1595b3c5fd1ae` | Upper entrance exactly `can_blast_or_smash`; chest/stone use it with their existing adult + Time gates. No child clearing or N64 scrub admitted. |

The SFM source distinguishes **adult ordinary bombs PLAYED** (R8-SFM-TOPHOLE) from
**Hammer/child-bomb entry accepted by Kareem's native-cover analogy**, not new site play.
The explicitly selected helper also contains the existing **unplayed Bombchu branch**; it has no separate
site receipt and is not relabelled as played or included in the Hammer/child-bomb play evidence.
The bag/lift predicate and adult-only Hammer capability are unchanged. No helper was broadened globally.

`E:/OOTRemake/work/r25-audit/approved-changes.json` records the twelve affected rule/limit entries (including BW1),
their final expressions/anchors, scoped evidence and topic heads as a delta over the original
`audit-index.json` snapshot. The original machine inventory is not falsely presented as a fresh post-fix sweep.

### Focused verification (no gate lock)

All pytest uses: dump variables unset, `CLAWSHOT_WORKERS=1`, xdist `-n 2`, BelowNormal priority.
The first launcher failed **before pytest**: ctypes' default32-bit handle signature rejected the priority call.
Printed pointer width/default return, declared HANDLE/DWORD/BOOL signatures, then observed
handle`0xffffffffffffffff`, SetPriorityClass1, last_error0. No unchanged launcher retry.

| Run | Passed | Failed | Seconds | Evidence under research root |
|---|---:|---:|---:|---|
| Initial focused10-file set | 209 | 7 | 43.49 | `focused-approved-typed.log` |
| Cause-directed failed-case rerun | 7 | 0 | 4.73 | `focused-approved-corrected.log` |
| Revised SFM + ZD consumer cases | 19 | 0 | 3.91 | `focused-sfm-analogy.log` |

The seven failures were fixture causes: three omitted required `free_time_travel` with sword shuffle;
four began at Torch Room even though the tested staircase transition belongs to the inaccessible Lobby.
Printed the actual nodes and reachability (Lobby=false, Torch=true), then used the normal Lobby approach
with Bracelet and the existing paired sword-shuffle setting. **No production rule was relaxed to pass a test.**
The rerun selected only the seven failed cases. Revised SFM cases then passed on the new approved contract,
including child entry without child clearing, adult Hammer, the helper's Bombchu branch and no-Storms entry.
Five changed test files passed a targeted formatting diff check; no full format/lint/test gate is claimed.

PT7's real UI was opened in managed Chromium with a real local server and in-memory preferences:
the corrected BossHeart help was visibly rendered; screenshots and limits are in `ui-wording-proof.json`.
The Song select exposes generic field help, not per-choice text (empty rendered option titles), so no
per-choice visual proof or out-of-scope UI wiring repair is claimed. Browser errors were empty.
The owned tab/server were stopped and the throwaway UI launcher deleted. No persistent user config changed.
Historical D27 decisions remain untouched; current format documentation and round annotations delimit
the actor-specific crash reason. Old valid receipts and the dead Missable guard were not deleted.

### Held / later candidates

- **PT1:** unchanged, decide after cs25a's ocarina rows are played; no global hand-over hold applied.
- **PT3, PT4, PT5, PT6, PT8:** unchanged, later candidates only; no palette rollback or latent-path refactor.
- **L3, L4 and selection-only families:** rules unchanged in this round. L4's lobby archway is now answered by PLAYED observation and the old ledge packet is retired; other unplayed ledge routes remain held. No adult-Fairy global helper or other dungeon route relaxed. Round 26 later replaced L3's rule with per-kind adult-Fairy switches kept on by Claude's 2026-12-02 ruling ([adult Fairy record](r26-adult-fairy-ocarina.md#policy-nine-response-switches)).
- **GC-HS1 / GC-HS1b:** the first packet could equip only Longshot because the hooks share a slot; retained as an optional return check. GC-HS1b used a natural Hookshot-only adult save and is now PLAYED both ways. The source cutover and pending combined-gate status are recorded below.
- **Fairy Freestanding, Shadow floor key, trade/merchant stock holds and other source limits:** unchanged.

### FROZEN / next authorized gate

Initial approved freeze: `91f6cf804139106c9a89843676e5d16c68f72de0`. The sourced BW1 addendum below
supersedes that freeze; the main-integration record below supersedes BW1's head. **Not READY (merge). Line2 assigned; no GO or lock acquisition.**
No sweep/full gate, native tier, full synthetic tier or seed-output build has run for these fixes.

Claude assigned gate line2 and requested current-main integration; that merge and focused proof are recorded below.
Still wait for Claude's explicit GO after Kareem's game closes before acquiring
`E:/OOTRemake/work/rounds/r25/gate.lock`, on the assigned line and after the predecessor's release/acquire-now.

Under that authorization only: Broad200 (`work/r18-fill/settings.txt`) + Defaults50 + Recommended50,
zero exhausted seeds; compare placement **and sphere digest counts only** with current main.
If Broad shows no movement, add a supported cohort that actually binds the DC shortcut removals and
show its frontier/digest effect rather than claiming unchanged seeds prove the restriction.
Then one full gate at the round's caps. No sweep while Kareem's game runs, no unqueued heavy stage,
no player placements disclosed, and no READY claim until the ordered results exist.

## BW1 — Forest blue-warp native landing

**Additional approval:** Claude,2026-11-30, conditional on independent native verification of
cs25f's `r25/dungeon-entrances` finding (`3402f342`, `r25-entrances.md` Graph/fill section,
lines466-483). Proposed/rechecked by cs25c. The landing is unambiguous; this addendum is its own
code/test/source commit, not a change to the native warp or entrance-shuffle feature.

### Native source (DUMP, not new play)

- `Banc/ForestTemple/ForestTemple_Static.bcett.byml.zs`: EventRequestActor
  **673842516961034075** requests `ForestTemple_SageOfForest_EscapeFromTemple`.
- `RSDB/EventSetting.Product.111.rstbl.byml.zs`: that exact row resolves to
  `Dm_SY_BancChange_EscapeDungeon`, entry `ForestTemple_SageOfForest_EscapeFromTemple`.
- Repeat: **Event209**, `EventReserveBancChange`, `NextBanc=KokiriForest_Adult`,
  `NextStartPos=WarpFromForestTemple`, boot `Dm_Kokiri_0175`.
- First clear: **Event210** reserves `SageRoom`, boot `ForestTemple_SageOfForest_SageRoom`;
  that entry reaches **Event212**, `NextBanc=KokiriForest_Adult`,
  `NextStartPos=WarpFromForestTemple`, boot `ForestTemple_SageOfForest_EscapeFromTempleOutSide`.
  The outside entry has no further Banc-reserve action.
- Independently read native flow SHA256:
  `eb9a0881658949de794719f2296e8588a68ff37f02d4eff6e1d261443ba7171b`.
  Full input hashes, request/setting rows and traversed event records remain outside the repository:
  `E:/OOTRemake/work/r25-audit/forest-blue-warp-native.json` and `.log`.

Both branches land in Kokiri, not Sacred Forest Meadow. The unplayed precedence of the named start
versus the explicit position does not change the reserved Banc; exact landing coordinates are not
claimed. The model's existing era/day approximation is deliberately unchanged, not newly certified.

### Applied correction and focused proof

In `remake/adult_forest_temple.toml`, close inherited
`Phantom Ganon Blue Warp → Sacred Forest Meadow` (`was=at_day`) and add
`Phantom Ganon Blue Warp → Kokiri Forest` with the same `at_day` predicate.
Translated files remain untouched; the boss-defeat gate, native resources and all other exits stay intact.
This no longer credits Meadow access beyond the ordinary Lost Woods/Mido approach just for clearing Forest.

Focused Forest selection: **12 passed in6.64s**, `-n2`, `CLAWSHOT_WORKERS=1`, BelowNormal,
dump variables unset. New consumer regressions prove Kokiri is reachable but adult Meadow is not
without its approach, and the boss-room route reaches Kokiri only after the existing defeat condition.
Targeted Ruff format/check on the changed Forest test file both pass.
Receipt: `E:/OOTRemake/work/r25-audit/focused-forest-blue-warp.log`.
No new human play, sweep, full gate, seed output or lock acquisition.

### Seed impact required in the queued sweep

Report **placements changed and spheres changed separately for each preset**:
Broad200 (`work/r18-fill/settings.txt`), Defaults50 and Recommended50, with the same seed IDs.
Keep the approved-set-vs-current-main comparison already required above, and isolate **BW1 alone**
with a paired no-BW1 control: the prior approved freeze is
`91f6cf804139106c9a89843676e5d16c68f72de0`. If main integration changes prerequisites, the control
must share those same changes and differ only in these two landing overrides; record both identities.
Count digest differences only; disclose no seed placements. Keep exhaustion counts per preset.

These counts are **not measured yet**: no gate-order authorization was supplied with this addition.
Do not substitute the combined audit's delta for BW1's isolated delta or infer zero impact from a
reachable final goal. The DC-binding cohort requirement remains independent and unchanged.
The commit containing BW1 is the new focused-verified FROZEN candidate, awaiting Claude's ordered sweep/full gate.

## Main integration / release target0.3.2 — 2026-11-30

Claude reported main `89490a72 → be731122`, published **0.3.1 / v0.3.1**, and directed this work to
**0.3.2**. This track was already FROZEN at `9fe7c9880fee097c05ff9c0f3cb75271d29cd9a9`;
it therefore merged current local `main` **`--no-ff` before its gate**, not during implementation.
The merge completed without conflicts; Git auto-merged logic/settings documentation and app metadata.
No version bump or unrelated product change was added by the audit track.

Reran the full audit-focused set, including Forest BW1 and the ZD/SFM cover consumers:
**237 passed in50.08s**, xdist`-n2`, `CLAWSHOT_WORKERS=1`, BelowNormal, all dump variables unset.
Receipt: `E:/OOTRemake/work/r25-audit/focused-main-be731122.log`.
No fixture or production changes were needed. This is focused proof, not the one full gate.

The published main adds all109 Rupee sources and their route data. The original inventory remains
an explicitly labelled pre-integration snapshot; this merge is not falsely presented as a fresh census/audit.
For BW1's eventual isolated comparison, candidate and no-BW1 control must **both include this main**
and identical other approved fixes. Historical pre-BW1 `91f6cf8041` alone is no longer a matching
baseline; restore only its old Forest landing on the common integrated graph for that comparison.

Claude assigned **line2**, start **only on his GO**, with no sweep while Kareem's game runs.
The free lock does not authorize acquisition. No sweep, full gate or lock acquisition occurred.
The commit containing this record is the new FROZEN head; post it on `cs-r25` and continue waiting.

## Authorized line2 sweep and stored-map analysis — 2026-11-30

Claude's explicit **GO/acquire-now**,14:38, authorized this exact frozen head against current main
`b5cbce15` (same product source as `be731122`). Atomic lock acquired and LOCK HELD posted.
Only this evidence journal changes during the gate; product code and Git HEAD remain frozen.
Sweeps are windowless BelowNormal,6 workers; every stage checks exact player runtime names afresh.
Claude's reported brief viewer run14:52–14:54 sets **no sticky cap** and caused no restart/rerun.

### Paired results: full records, not digests alone

Main and head each completed Broad200 + Defaults50 + Recommended50, **zero exhausted**.
Private receipts retain every placement map, shuffled-location list, full sphere membership and
per-sphere location counts in `gate-2d6dd54a/sweep-{main,head}/rows.jsonl`.
Full map/membership equality agrees with digest comparisons. Seed IDs25003800 onward are private
audit-generated seeds, not Kareem's player seeds. No placement contents are disclosed here.

| Preset | Seeds | Placement maps changed | Sphere memberships changed | Median signed Δ#spheres | Max signed Δ#spheres | Median absolute Δ#spheres | Max absolute Δ#spheres |
|---|---:|---:|---:|---:|---:|---:|---:|
| Broad | 200 | 197 | 200 | 0 | 14 | 2 | 14 |
| Defaults | 50 | 47 | 50 | 0 | 3 | 0 | 5 |
| Recommended | 50 | 50 | 50 | 1 | 18 | 2.5 | 18 |

Δ#spheres means **number of head spheres minus number of main spheres**, not the number of
locations in them. Signed minima: Broad−14, Defaults−5, Recommended−8. Separately, the difference
in total collected locations (sum of the saved per-sphere counts) is **exactly−2 for every pair**
in all three presets. The JSON receipt retains both measures explicitly.
Broad placement movement means the conditional DC-binding cohort was not required and was not run.

### (a) Main-ever / head-never location sets and closing rules

For **each preset independently** (Broad200, Defaults50, Recommended50), the entire set is exactly:

- **Shadow Temple Invisible Blades Recovery Heart 1** —
  `src/clawshot/data/world/remake/adult_shadow_temple.toml:96-99`, `rule = "False"` at97;
  previous rule `can_play(Song_of_Time)`. Deliberate approved T6: no native Time Block.
- **Shadow Temple Invisible Blades Recovery Heart 2** —
  the same file`:101-104`, `rule = "False"` at102; same previous rule and deliberate T6 reason.

**No other location** is in a main sphere in any seed while absent from every head sphere of
its preset. Union sizes main→head: Broad1430→1428, Defaults1431→1429, Recommended1430→1428.
These are unions of actual saved sphere memberships, not guesses from the placement map.

### (b) Head-ever / main-never location sets

**Empty for all three presets.** No newly reachable location in these unions.
BW1 corrects a region exit to Kokiri Forest; that region is not a location name in sphere membership.
This location-set result does not purport to test an in-game arrival or to leave BW1's target unchanged.

### (c) Sphere-count analysis provenance / (d) BW1 isolation boundary

Analysis is read-only over the two stored300-row arms; it generates **no new seeds**.
Private count/list receipts: `gate-2d6dd54a/audit-main-comparison.json` and
`gate-2d6dd54a/reachability-analysis.json`. Claimed unions and signed/absolute statistics are per preset.
The BW1-only300-row arm remains a separate comparison, not attribution of the combined audit delta.
Its first private-harness attempt stopped **before seed generation**: actual parsed exits are
`{rule, source}` records, not strings. The printed payload was retained; only the private harness
was corrected to edit the `rule` field. Main/head arms are not rerun. Corrected BW1 evidence uses
`sweep-no-bw1-attempt2.{log,json}`; the original failed receipt is preserved. No frozen product edit.

### (d) Completed BW1-only comparison

Corrected control completed all300 seeds, **zero exhausted**, without rerunning either accepted arm.
The candidate and control share all other fixes and the same production setup, settings and seed IDs.
The only logical difference is restored Meadow access and removed Kokiri access at the Forest blue warp.

| Preset | Seeds | BW1-only placement maps changed | BW1-only sphere memberships changed | BW1-only sphere-count vectors changed |
|---|---:|---:|---:|---:|
| Broad | 200 | 0 | 0 | 0 |
| Defaults | 50 | 0 | 0 | 0 |
| Recommended | 50 | 0 | 0 | 0 |

Placement/sphere digests independently agree with those full-record comparisons.
All three arms total **900 successful fills, zero exhausted**; ordinary deterministic fill retries
remain recorded per arm/preset rather than hidden. Main extra attempts: Broad0/Defaults1/Recommended4;
head:0/1/2; no-BW1 control:0/1/2.
`gate-2d6dd54a/comparison.json` retains the paired and BW1-only counts and source/recipe identities.
This is zero observed BW1 seed impact in these unshuffled-entrance presets, **not** an in-game warp
qualification or permission to retain the wrong landing in the graph. Full gate proceeds on the frozen head.

## Immutable gate results and authorized test-only recovery

On original frozen `2d6dd54a5e340f955745bf5ccd7fe07cc3af9b22`:

- Format: **677 files already formatted**; lint: **all checks passed**.
- Full synthetic at`-n8`/workers4: **5494 passed,974 skipped,2 failed** in718.47s.
- Full dump at`-n8`/workers3: **970 passed,1 skipped** in5907.69s. No product/test edits
  occurred before that immutable dump completed. The one skip and existing24 warnings remain in its log.

The two synthetic failures were stale **tracker test expectations**, not a reason to reopen T1:

1. `test_an_adult_bracelet_without_a_bag_uses_the_cavern_flowers[bracelet]`:
   the copied inventory has `Progressive Strength=1`, no sword/Bow/Bombs. Adult Lobby and
   Lower Right Side are reachable, but Torch Room is not. `remake/adult_dodongos_cavern.toml:31`
   closes Lobby→Torch with `False` (T1). The surviving Lower Right Side→Torch rule at`:56` is
   `adult_weapon or can_use(Bow) or (is_child and (Sticks or Slingshot or Kokiri_Sword)) or Bombs`;
   all adult alternatives are false. The Side Room scrub is in **Torch Room**
   (`dodongos_cavern.toml:63-69`); its local flower wall rule is satisfied, not its approach.
2. `test_child_cavern_lift_comes_from_darunias_gift_not_a_bracelet_copy`:
   the copied-Bracelet branch additionally records the Kakariko gate, but still lacks adult fight gear;
   the same T1 closure and false normal-fight rule close adult access to the scrub. Native Darunia-gift
   child access remains true and must stay asserted. The lower-side hidden heart remains adult-open.

The **Bow case passes**: `Progressive Quiver=1` enables `can_use(Bow)`, reaches adult Torch Room
and the scrub through the normal route. No non-T1 cause was found. The post-dump diagnostics retain
all four exact states in `gate-2d6dd54a/tracker-case-causes.json`; no unchanged pytest rerun was used
to re-confirm the failures.

Claude explicitly approved **one test-only correction commit**, then an expanded focus and a new
all-green full synthetic run under the same lock. `800be1461c3130180eea8545d37ca7f7f7b0a52e`
changes only `tests/test_r22_tracker_reports.py`: the one Torch Room scrub moves into a fight group,
the hidden heart stays flower-only, native child-gift access stays checked, and the generator-versus-tracker
agreement loop is unchanged. No assertion was dropped to hide the changed adult approach.

### Why the237-test focused set missed this file

It was a handpicked **12-file** CLI list: world/flower, sword, pickup, settings and hint coverage,
plus Forest and ZD/SFM cases. `test_r22_tracker_reports.py` was outside that list; the focus did not
exercise its `SeedLogic` annotation/report grouping. I omitted an endpoint/location-reference scan:
**my focus-selection gap**, not a timing issue or a production regression.

Recovery uses literal`rg` over **all15 approved exit/location names**, with dependent checks and
metadata names included (**23 patterns**). It found **33 test files**, including the missed tracker file.
Manifest and complete pattern coverage: `gate-2d6dd54a/reference-pattern-proof.json`,
`reference-test-files.{txt,json}`, `approved-rule-names.txt`.
The33-file replay was **skipped by Claude** as redundant with the completed original full synthetic
and the required full rerun. Its running owned process tree was stopped; no completed focus pass is claimed.
The rg receipt remains intact (`reference-focus-scope.json` records Claude's decision and termination).

Requested proof `git diff --quiet 2d6dd54a HEAD -- src pyproject.toml uv.lock` returned **exit0**
on test-only head`800be1461c3130180eea8545d37ca7f7f7b0a52e` (`equality-proof.json`).
That corrected head was posted **FROZEN before rerun** under the same lock hold.
Its format and lint stages pass; the explicitly authorized **full synthetic** rerun follows, then
only the one changed tracker file with the dump environment. No additional stages or sweeps are added.

## Completed recovery gate — LOCK RELEASED

**Tested/FROZEN code head:** `800be1461c3130180eea8545d37ca7f7f7b0a52e`.
Same line2 lock hold as the original gate; fresh runtime checks found no player runtime at the recovery stages.
Windowless BelowNormal execution throughout. No extra stages after Claude canceled reference-focus.

| Required stage | Observed result |
|---|---|
| Format on corrected head | PASS,677 files already formatted |
| Lint on corrected head | PASS, all checks passed |
| Full synthetic on corrected head, `-n8`/workers4 | **5496 passed,974 skipped,24 warnings**,691.56s |
| Changed tracker file with dump environment, `-n2`/workers1 | **20 passed**,21.48s |
| Carried full dump on original head | **970 passed,1 skipped**; authorized after src/pyproject/uv equality exit0 |
| Carried sweep | **900 successful fills,zero exhausted**; placements/sphere comparisons retained above |

Logs and machine receipts: `gate-2d6dd54a/{format-attempt2,lint-attempt2,synthetic-attempt2,changed-with-dump}.{log,json}`.
The existing24 pytest deprecation warnings were not modified. The test-only correction has its own
all-green full synthetic run; no original failure is relabeled as a pass.

**LOCK RELEASED** was posted to `cs-r25` after the changed-file stage passed; this agent's owner file
and gate-lock directory were removed. Kareem's PC gate hold is over.
At completion of that gate, implemented fixes were **READY (merge)** and the original GC-HS1 diagnostic
was still play-held. The later GC-HS1b played result and new source cutover below supersede that
diagnostic status; the original gate does not qualify the new source change.

## Post-gate T1/L4 evidence — Kareem's confirmed archway observation

Recorded **after gate completion and lock release**, on Claude's explicit request; docs only.
**PLAYED observation, not ASSUMED:** Kareem, his own playthrough,2026-11-30, relayed by Claude.
**Build not stated by Kareem.** No diagnostic session or new packet was staged for this observation.

- Initial observation: “If it's the middle passage on the east of F1, it's no longer jumpable by adult Link.”
- Identity confirmation: “Yeah that's the archway, no Hookshot target either.”
- Claude matched this to r22's lobby east-side archway to the elevated floor-switch passage south of
  the Gossip Stone alcove: room9 ledge to the reverse side of the room8 door. The checklist's ledge
  top y103/floor y100 and adult climb parameter2.81m are prior native geography, not a build identification
  or measurements newly reported by Kareem.

The confirmed observation answers T1: adult Link cannot jump or climb that archway; there is no
Hookshot target on it. **T1 remains False**, with the normal Lizalfos approach unchanged.
The Hookshot-on-archway alternative stays out of logic, now answered rather than waiting for another play.

**Retired as answered:** `r22-ledge-*.bat`, seed **22040004**, including its Hookshot-on-archway step.
This is documentation retirement, not a claim that those launchers were run; no packet files were edited
or deleted. Other unplayed DC ledge routes remain held, including T2's Hover/Longshot bag-ledge alternative.

No TOML source string, `src` file, rule or test changed for this evidence update; **no rerun**.
As Claude directed, the TOML citation can pick up the confirmed observation in the next src-changing commit.

## GC-HS1b PLAYED — source cutover for combined batch, 2026-11-30

**Player:** Kareem, relayed by Claude. **Runtime:** Longshot3.2.0.
Natural adult Hookshot-only save, Longshot not owned, Goron Tunic owned; no save edits.
The original two GC scene mods were unchanged native files, independent of this save.

Verbatim:

> Hookshot reaches first try from the middle platform that you jump to. Leave the same way via Hookshot posts.

Claude reports two screenshots: the post target lit green in Hookshot range from the platform, and Link
latched on a post over the lava. These are the relayed descriptions, not images independently opened here.
**Short Hookshot is enough both ways.** The observed approach is a jump to the middle platform; it does not
prove a shot from the original doorway, lava-floor travel, damage tolerance or a tunic requirement.
No unreported puzzle, leaf, elapsed-time or Save/Continue observation is added.

Packet row and staging proof: `E:/OOTRemake/work/r25-audit/GC-HS1/PLAY.md:49-69`,
`GC-HS1/GC-HS1b/manifest.json`. The prior both-hooks packet failed as a test fixture because only
Longshot could be equipped. I treated separate stock entries as separately equippable tools without
checking their shared slot. Its profile stays preserved and optional; no new run is requested.

### Exact main comparison and one-commit scope

`r25/audit` fast-forwarded from`b176474292` to requested main`fdf03079` before editing.
On that main, `src/clawshot/data/world/remake/adult_goron_city.toml:18` is **False**;
`:23` allows only the existing damage/defense return, not the played Hookshot posts.
This requires **src**, not docs only:

- `:18`: **`can_use(Hookshot)`**. Existing helper requires adult usability and includes the Longshot upgrade;
  no Time Block, tunic, spell, damage multiplier or default-off trick is needed for the played post route.
- `:23`: **`can_use(Hookshot) or (damage_multiplier != 'ohko' and (damage_multiplier != 'quadruple' or can_use(Goron_Tunic))) or can_use(Nayrus_Love)`**.
  Add the played return without removing existing damage/defense alternatives.
- Both generated-base `was` guards remain unchanged; both source citations record this exact played result.
- Solution chest's local attack rule is unchanged. Failure chest stays keep-vanilla/False. No destination,
  puzzle/reset, generated game file, setting or runtime patch is added.
- Existing approach tests retain itemless/tunic/Hover/Time-Block negatives and child exclusion, replacing
  the now-stale Hookshot/Longshot closures. A consumer regression covers both directions, short/long hooks
  and normal/quadruple/OHKO damage without lava-defense gear.
- The same reference scan caught `test_world_data.py`'s explicit held-solution-chest exception:
  remove that exception so its all-vanilla-chest oracle now requires no extra unreachable chest.

### BATCH receipt and execution hold

Literal grep covers both exit endpoints, the destination region, admitted solution chest, keep-vanilla failure
chest and the inherited three scrub/beehive names behind it. **8 matching test files**; complete pattern list,
line receipt and file list are retained in `GC-HS1/GC-HS1b/batch-rule-names.txt`,
`batch-test-reference-grep-final.txt` and `batch-test-files.txt` under the external research root.
Direct crossing/behind-check consumers: `tests/test_world_remake_adult_goron_city.py` and
`tests/test_world_data.py`; the broader endpoint receipt also includes the tracker seam.

**No tests, format/lint, fill, sweep, boot or game launch run for this change.**
Claude's **LOADCHECK DONE on cs-r25** is required before any testing; execution belongs to the combined gate,
not an individual gate started by this agent.

**Sweep expectation, not an observed result:** the standard Broad200 + Defaults50 + Recommended50 batch
must have zero exhausted/oracle failures. Newly reachable adult-Hookshot access to the admitted GC solution
chest can move placements and spheres; the failure chest must remain excluded. Compare stored maps and sphere
digests against the combined baseline. If the standard cohort does not bind, include a Hookshot-before-GC-check
binding cohort under the same combined gate rather than claiming an unchanged sweep proves the new route.

## GTG-LOBBY-EYE-HS PLAYED PASS and DC CLOSED — 2026-12-01

Claude relayed Kareem's two observations verbatim and authorized the source scope below.
The earlier proposal/load-check history remains on preserved branch `r25/audit` through `fdb4f0272e`;
this small source branch starts directly from main `6d19b058`, not that docs-only chain.

### GTG — played PASS

> GTGEYE: Hookshot on eye works, spawns the chest with blue Rupee.

The approved GTG packet used Longshot3.2.0 and a natural adult checkpoint with short Hookshot owned,
Longshot absent, exact lobby-eye and chest flags false. Claude load-checked it in23.8s and put the
about-three-minute double-click row on Kareem's page. This is the reported eye/chest result, not a
pass of every eye or a shuffled-reward combination.

Stable native chest **2436665354602612279**, `TBox_Rupee_Blue`, is already bound to
**Gerudo Training Ground Lobby Left Chest** in `locations.toml`; its physical east/right-hand position
does not rename the world key. Only that location gains `can_use(Hookshot)` alongside Bow/Slingshot.
Keep `can_use(Lens_of_Truth)`, the Right Chest rule, generated `was` guard and all other eyes unchanged.
No global helper or native resource changes. Usable Hookshot includes its existing Longshot upgrade;
no new child usability follows.

### DC — earlier play closes the question; no new play row

> Dodongo: I actually tried to proc the stairs with the Hammer a few days ago, there is a space in between the two bomb chains at the base of the stairs, intended to place a bomb/bombflower there, Megaton in the center does not set off the flowers, hitting one flower chain then the other offsets the explosions and the final explosion of each chain needs to overlap within a certain tolerance that I wasn't able to get with hammer quickly enough. Ended up using bombs, hammer should not be in logic for the stairs

**Claude's ruling: DC-HAMMER-START CLOSED; never stage it for play. Hammer stays OUT.**
The earlier attempt's runtime/build was not supplied; do not attribute the new packet's runtime or
walked/debug-Bow history to it. Existing load-check artifacts are archival only, never a human-play release.
This is a failed timing attempt plus an explicit admission ruling, not a proof of physical impossibility.

Main already agrees: staircase→Climb remains
`has_explosives or dc_bomb_flower or (logic_dc_staircase and can_use(Bow))`.
**Only its source note changes** to credit this observation. No Hammer branch, flower/helper edit,
new test packet, save edit, boot or rebuild. The existing Hammer-negative consumer test is retained.

### Focus and combined-gate handoff

Focused tests cover GTG lobby/other-eye guards, DC Hammer-negative/ordinary routes and ranged consumers,
at `-n2`, `CLAWSHOT_WORKERS=1`, BelowNormal, windowless. New GTG cases exercise adult short/long hook,
child refusal, retained Lens/eye-tool gates and no Hookshot admission for the other lobby chest.
Full gates and sweeps belong to Claude tonight; no individual gate, generation batch or boot.
The logic loosening may change new seeds' placements/spheres; never rebuild an already staged/played row.
Maintainers handle the combined public generator-version cutover.

Focused proof: **40 passed in8.97s**, no skips/failures, using
`uv run --frozen --with pytest-xdist pytest -n 2 tests/test_world_remake_adult_gerudo_training_ground.py tests/test_r22_dodongo_flowers.py tests/test_ranged_pickups.py`.
`CLAWSHOT_WORKERS=1`, BelowNormal, windowless; `OOT_ROMFS` unset for this synthetic focus.
Targeted `uv run --frozen ruff format --check tests/test_world_remake_adult_gerudo_training_ground.py`
and `uv run --frozen ruff check tests/test_world_remake_adult_gerudo_training_ground.py` both passed.
No full gate, sweep, seed build or boot ran. The exact committed head, merge-tree result against main
and READY line are posted to `cs-r25` and retained externally in the GTG batch handoff.
