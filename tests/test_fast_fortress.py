"""``gerudo_fortress = fast``: one actual rescue (carpenter 016, key 04) and three cells the game pre-rescues.

World contracts read the repository's logic data; flow contracts build synthetic flows here. Tests marked ``dump``
read the supported romfs (``OOT_ROMFS``) and never write it."""

import copy
import re
from collections import Counter

import pytest

from clawshot.census.scan import read_romfs_byml
from clawshot.formats import evfl, zsdic
from clawshot.generate import FillError, Settings, generate, prepare, spoiler_json
from clawshot.generate import key_families as families
from clawshot.generate.fill import shuffled_locations
from clawshot.patch import fortress, make_seed
from clawshot.patch.darunia import SYSTEM_ACTOR_PARAMS
from clawshot.patch.gamedata import GAME_DATA_LIST
from clawshot.patch.keys import SETTINGS as EVENT_SETTINGS
from clawshot.patch.logic_world import logic_world
from clawshot.patch.plan import PatchError
from clawshot.save import key
from clawshot.world.load import load_spec
from clawshot.world.rules import ADULT, DAY

FAST = Settings(gerudo_fortress="fast")
KEPT = families.FAST_RETAINED_SOURCE
SKIPPED = set(families.FAST_SKIPPED_SOURCES)
ONE_TORCH_GUARD = "Hideout 1 Torch Jail Gerudo"
ONE_TORCH_RESCUE = "Hideout 1 Torch Jail Carpenter"
GUARDS = {ONE_TORCH_GUARD, *(f"Hideout {n} Torches Jail Gerudo" for n in (2, 3, 4))}
CALLS = (evfl.SubFlowEvent, evfl.SubFlowSwitchEvent)
WRITES = (fortress.SET_BOOL, fortress.SET_INT)


@pytest.fixture(scope="module")
def spec():
    return load_spec()


# World: sources, pool, hints, spoiler and tracker.


def _event(world, name: str):
    return next(event for event in world.events if event.name == name)


def test_normal_world_keeps_four_sources_and_their_conservative_rule(spec):
    _, world = prepare(spec, Settings())
    assert set(families.HIDEOUT_SOURCES) <= world.locations.keys()
    assert world.locations[KEPT].rule.reads == GUARDS
    one_key = Counter({ONE_TORCH_GUARD: 1, families.HIDEOUT_KEY: 1})
    assert not _event(world, ONE_TORCH_RESCUE).rule(one_key, ADULT, DAY)


def test_fast_world_drops_exactly_the_three_skipped_sources_and_keeps_the_one_torch_rule(spec):
    _, normal = prepare(spec, Settings())
    _, world = prepare(spec, FAST)
    assert set(normal.locations) - set(world.locations) == SKIPPED
    assert set(world.locations) <= set(normal.locations)
    kept = world.locations[KEPT]
    assert (kept.rule.reads, kept.vanilla, kept.type) == ({ONE_TORCH_GUARD}, families.HIDEOUT_KEY, "Collectable")
    keys = [loc.name for loc in world.locations.values() if loc.vanilla == families.HIDEOUT_KEY and not loc.n64_only]
    assert keys == [KEPT]
    one_key = Counter({ONE_TORCH_GUARD: 1, families.HIDEOUT_KEY: 1})
    assert _event(world, ONE_TORCH_RESCUE).rule(one_key, ADULT, DAY)
    card = world.locations["Hideout Gerudo Membership Card"]
    assert card.rule(Counter({ONE_TORCH_RESCUE: 1}), ADULT, DAY)
    assert card.keep_vanilla


@pytest.mark.parametrize("mode,jails", [("normal", set(families.HIDEOUT_SOURCES)), ("fast", {KEPT})])
def test_shuffled_jail_keys_release_one_source_and_one_key_when_fast(spec, mode, jails):
    settings, world = prepare(spec, Settings(shuffle=("Chest",), shuffle_hideout_keys=True, gerudo_fortress=mode))
    shuffled = shuffled_locations(world, settings)
    assert set(shuffled) & set(families.HIDEOUT_SOURCES) == jails
    assert {name for name, loc in world.locations.items() if loc.type == families.HIDEOUT_KEY_SOURCE} == jails
    assert Counter(world.locations[name].vanilla for name in shuffled)[families.HIDEOUT_KEY] == len(jails)


def test_the_spec_step_leaves_normal_alone_and_refuses_a_moved_source(spec):
    assert families.prepare_spec(spec, Settings()) is spec
    moved = copy.deepcopy(spec)
    moved["locations"][families.FAST_SKIPPED_SOURCES[0]]["vanilla"] = "Bow"
    with pytest.raises(FillError, match="pre-rescues its cell"):
        families.prepare_spec(moved, FAST)
    synthetic = {"regions": [{"name": "R", "locations": {"Elsewhere": "True"}}], "locations": {"Elsewhere": {}}}
    assert families.prepare_spec(synthetic, FAST) == synthetic


def test_the_tracker_world_drops_the_skipped_sources(spec):
    _, normal = logic_world(Settings(), spec)
    _, fast = logic_world(FAST, spec)
    assert normal.locations.keys() >= SKIPPED
    assert not SKIPPED & fast.locations.keys()
    assert KEPT in fast.locations


def test_a_fast_seed_places_hints_and_spoils_no_skipped_source(spec):
    seed = generate(spec, 25, Settings(shuffle=("Chest",), shuffle_hideout_keys=True, gerudo_fortress="fast"))
    assert not SKIPPED & seed.placements.keys()
    assert KEPT in seed.shuffled
    assert Counter(seed.placements.values())[families.HIDEOUT_KEY] == 1
    assert not SKIPPED & {hint.location for hint in seed.hints}
    assert not SKIPPED & {name for sphere in seed.spheres for name in sphere}
    text = spoiler_json(seed)
    assert all(name not in text for name in SKIPPED)


# Flow writer: synthetic arrival and first-visit flows.


def arrival_flow(queries: tuple[str, ...] = ("EventQueryIsGameDataBool",)) -> evfl.EventFlowFile:
    actors = [
        evfl.Actor("Player_Event", actions=["EventTriggerParticipateEvent"], queries=["EventQueryCheckPlayerState"]),
        evfl.Actor("EventSystemActor", actions=["EventWait"]),
        evfl.Actor(
            fortress.GAME_DATA_ACTOR,
            actions=[fortress.SET_BOOL],
            queries=list(queries),
            params=dict(SYSTEM_ACTOR_PARAMS),
        ),
    ]
    events = [
        evfl.ActionEvent("Event326", 0, 0, 1),
        evfl.ActionEvent("Event252", 1, 0),
        evfl.SubFlowEvent("Event373", "", "SubFlow_CustomMoveCamera"),
        evfl.SwitchEvent("Event179", 0, 0, [(0, 4), (1, 5)], {"State": 1}),
        evfl.SubFlowEvent("Event374", "", "SubFlow_CustomMoveCamera"),
        evfl.SubFlowEvent("Event172", "", "SubFlow_CustomMoveCamera"),
        evfl.ActionEvent("Event9", 1, 0),
        evfl.ActionEvent("Event81", 0, 0, 1),
    ]
    entries = [
        evfl.EntryPoint("FromTrainingGround_ArriveFortress", 0),
        evfl.EntryPoint("Dm_SY_BancChangeArrive_GerudoFortress_02", 2, [2]),
        evfl.EntryPoint("Dm_SY_BancChangeArrive_GerudoFortress_03", 3, [4, 5]),
        evfl.EntryPoint("SubFlow_CustomMoveCamera", 6),
        evfl.EntryPoint("FromGerudoFortress_ArriveWateland", 7),
    ]
    chart = evfl.Flowchart("Dm_SY_BancChangeArrive", actors, events, entries)
    return evfl.read(evfl.write(evfl.EventFlowFile("Dm_SY_BancChangeArrive", chart)))


def first_visit_flow() -> evfl.EventFlowFile:
    actors = [
        evfl.Actor("Player_Event", actions=["EventPlayerWait"]),
        evfl.Actor("SoundSystemActor", actions=["EventSoundRequestDucking"]),
    ]
    events = [evfl.ActionEvent("Event25", 1, 0, 1), evfl.ActionEvent("Event15", 0, 0)]
    chart = evfl.Flowchart("Dm_Gerudo_0000", actors, events, [evfl.EntryPoint("EntryPoint0", 0)])
    return evfl.read(evfl.write(evfl.EventFlowFile("Dm_Gerudo_0000", chart)))


def new_game() -> dict:
    """The written fields as a New Game (or the natural zero-rescue Fortress save, r20) has them."""
    state = {name: not value for name, value in fortress.RESCUED}
    return state | {name: before for name, before, _ in fortress.COUNTS}


def rescued() -> dict:
    state = dict(fortress.RESCUED)
    return state | {name: after for name, _, after in fortress.COUNTS}


def targets(event: evfl.Event) -> list[int]:
    out = [getattr(event, "next", evfl.NONE), *(target for _, target in getattr(event, "cases", ()))]
    if isinstance(event, evfl.ForkEvent):
        out += [*event.forks, event.join]
    return [target for target in out if target != evfl.NONE]


def unregistered(fc: evfl.Flowchart) -> set[tuple[str, str]]:
    """(entry, call) for each call an entry reaches without listing it in its ``sub_flow_events``."""
    gaps = set()
    for entry in fc.entry_points:
        seen, stack = set(), [entry.main_event]
        while stack:
            at = stack.pop()
            if at == evfl.NONE or at in seen:
                continue
            seen.add(at)
            stack += targets(fc.events[at])
        gaps |= {
            (entry.name, fc.events[at].name)
            for at in seen
            if isinstance(fc.events[at], CALLS) and at not in entry.sub_flow_events
        }
    return gaps


def run(fc: evfl.Flowchart, entry: str, state: dict) -> list[str]:
    """Play ``entry`` against ``state`` (GameData writes, Int and player-state queries, local calls); the names."""
    visited = []

    def play(at: int) -> None:
        while at != evfl.NONE:
            event = fc.events[at]
            visited.append(event.name)
            if isinstance(event, evfl.SubFlowEvent):
                assert event.flowchart == "", event
                play(fc.entry_point(event.entry_point).main_event)
                at = event.next
            elif isinstance(event, evfl.SwitchEvent):
                op = fc.actors[event.actor].queries[event.query]
                if op == fortress.READ_INT:
                    value, reference = state[event.params["GameDataName"]], event.params["Value"]
                    case = 0 if value < reference else 1 if value == reference else 2
                else:
                    assert op == "EventQueryCheckPlayerState", op
                    case = 0
                at = dict(event.cases).get(case, evfl.NONE)
            else:
                assert isinstance(event, evfl.ActionEvent), event
                if fc.actors[event.actor].actions[event.action] in WRITES:
                    name, value = event.params["GameDataName"], event.params["Value"]
                    assert name in state and type(value) is type(state[name]), (name, value)
                    state[name] = value
                at = event.next

    play(fc.entry_point(entry).main_event)
    return visited


def undo(after: evfl.EventFlowFile, before: evfl.EventFlowFile) -> evfl.EventFlowFile:
    """``after`` without the writer's calls, entry, events and operations, checking it added only those."""
    restored = copy.deepcopy(after)
    fc, native = restored.flowchart, before.flowchart
    calls = {
        at: event
        for at, event in enumerate(fc.events)
        if isinstance(event, evfl.SubFlowEvent) and (event.flowchart, event.entry_point) == ("", fortress.ENTRY)
    }
    for entry in fc.entry_points:
        if entry.main_event in calls:
            assert entry.sub_flow_events[-1] == entry.main_event, entry
            entry.sub_flow_events.pop()
            entry.main_event = calls[entry.main_event].next
    fc.entry_points = [entry for entry in fc.entry_points if entry.name != fortress.ENTRY]
    first = min(at for at, event in enumerate(fc.events) if event.name.startswith(fortress.PREFIX))
    assert first == len(native.events)
    assert all(event.name.startswith(fortress.PREFIX) for event in fc.events[first:])
    del fc.events[first:]
    if len(fc.actors) == len(native.actors) + 1:
        added = fc.actors.pop()
        assert (added.name, added.params) == (fortress.GAME_DATA_ACTOR, SYSTEM_ACTOR_PARAMS), added
    for actor, original in zip(fc.actors, native.actors, strict=True):
        for kind in ("actions", "queries"):
            names, kept = getattr(actor, kind), getattr(original, kind)
            assert names[: len(kept)] == kept, (actor.name, kind)
            del names[len(kept) :]
    return restored


def test_normal_changes_nothing_and_unknown_modes_are_refused(tmp_path):
    assert fortress.changes(tmp_path / "absent", mode="normal") == {}
    with pytest.raises(PatchError, match="gerudo_fortress"):
        fortress.changes(tmp_path / "absent", mode="open")


def test_every_arrival_calls_the_writer_first_and_keeps_its_native_continuation():
    native = arrival_flow()
    after = evfl.read(fortress.arrival_transform(evfl.write(native)))
    fc = after.flowchart
    for name, (first, _) in fortress.ARRIVALS.items():
        entry = fc.entry_point(name)
        call = fc.events[entry.main_event]
        assert isinstance(call, evfl.SubFlowEvent)
        assert (call.flowchart, call.entry_point) == ("", fortress.ENTRY)
        assert fc.events[call.next].name == first
        assert entry.main_event in entry.sub_flow_events
    assert fc.entry_point(fortress.ENTRY).sub_flow_events == []
    assert unregistered(fc) == set()
    for name in ("SubFlow_CustomMoveCamera", "FromGerudoFortress_ArriveWateland"):
        assert fc.entry_point(name) == native.flowchart.entry_point(name)
    assert undo(after, native) == native


@pytest.mark.parametrize("arrival", list(fortress.ARRIVALS))
def test_a_zero_rescue_arrival_writes_the_three_rescues_once_then_plays_natively(arrival):
    fc = evfl.read(fortress.arrival_transform(evfl.write(arrival_flow()))).flowchart
    state = new_game()
    visited = run(fc, arrival, state)
    assert state == rescued()
    # Native controller fields, independent of the writer's RESCUED list: both are necessary.
    for shutter in (3863558049542520938, 12201947902126135747, 13654920463841843247):
        assert state[f"IsChainLockDoorOpen.{shutter}"] is True
        assert state[f"IsDoorKeepOpen.{shutter}"] is True
    last_write = max(at for at, name in enumerate(visited) if name.startswith(f"{fortress.PREFIX}Write"))
    assert visited[last_write + 1] == fortress.ARRIVALS[arrival][0]
    again = run(fc, arrival, state)
    assert state == rescued()
    assert not any(name.startswith(f"{fortress.PREFIX}Write") for name in again)
    assert fortress.ARRIVALS[arrival][0] in again
    # The kept rescue's native Event184/191 then take helped above the ladder's 3 with nobody remaining.
    state[fortress.HELPED] += 1
    state[fortress.REMAINING] -= 1
    assert (state[fortress.HELPED], state[fortress.REMAINING], state[fortress.FOUND]) == (4, 0, 3)


@pytest.mark.parametrize("helped", [1, 2, 3, 4])
def test_a_save_with_any_rescue_done_is_never_converted(helped):
    fc = evfl.read(fortress.arrival_transform(evfl.write(arrival_flow()))).flowchart
    for arrival in fortress.ARRIVALS:
        state = new_game() | {fortress.HELPED: helped, fortress.REMAINING: 4 - helped}
        before = dict(state)
        run(fc, arrival, state)
        assert state == before


def test_the_first_visit_cutscene_gets_a_native_shaped_game_data_actor_and_the_same_writer():
    native = first_visit_flow()
    after = evfl.read(fortress.first_visit_transform(evfl.write(native)))
    fc = after.flowchart
    added = fc.actors[-1]
    assert (added.name, added.params, added.actions, added.queries) == (
        fortress.GAME_DATA_ACTOR,
        SYSTEM_ACTOR_PARAMS,
        [fortress.SET_BOOL, fortress.SET_INT],
        [fortress.READ_INT],
    )
    state = new_game()
    visited = run(fc, "EntryPoint0", state)
    assert state == rescued()
    assert visited[-2:] == ["Event25", "Event15"]
    assert unregistered(fc) == set()
    assert undo(after, native) == native


def test_a_second_run_or_a_moved_arrival_is_refused():
    once = fortress.arrival_transform(evfl.write(arrival_flow()))
    with pytest.raises(PatchError, match="already patched"):
        fortress.arrival_transform(once)
    moved = arrival_flow()
    fc = moved.flowchart
    fc.events.append(evfl.ActionEvent("Other", 1, 0, 3))
    fc.entry_point("Dm_SY_BancChangeArrive_GerudoFortress_03").main_event = len(fc.events) - 1
    with pytest.raises(PatchError, match="not the native"):
        fortress.arrival_transform(evfl.write(moved))
    with pytest.raises(PatchError, match="Dm_Gerudo_0000"):
        fortress.first_visit_transform(evfl.write(arrival_flow()))


def _rows(changed: dict | None = None) -> dict:
    rows = {"Bool": [], "Int": []}
    for name, value in fortress.RESCUED:
        rows["Bool"].append({"Hash": key(name), "DefaultValue": not value, "ResetTypeValue": 8, "SaveFileIndex": 0})
    for name, before, _ in fortress.COUNTS:
        rows["Int"].append({"Hash": key(name), "DefaultValue": before, "ResetTypeValue": 8, "SaveFileIndex": 0})
    for row in [*rows["Bool"], *rows["Int"]]:
        row.update((changed or {}).get(row["Hash"], {}))
    return {"Data": rows}


def test_the_game_data_check_refuses_unsaved_or_already_rescued_fields():
    fortress.check_game_data(_rows())
    first = key(fortress.RESCUED[0][0])
    for change in ({"SaveFileIndex": -1}, {"ResetTypeValue": 0}, {"DefaultValue": True}):
        with pytest.raises(PatchError, match="saved New Game"):
            fortress.check_game_data(_rows({first: change}))
    with pytest.raises(PatchError, match="NumOfCarpenterHelped_02"):
        fortress.check_game_data(_rows({key(fortress.REMAINING): {"DefaultValue": 1}}))


# Dump.

BANC = "Banc/GerudoFortress/GerudoFortress_Adult_Static.bcett.byml.zs"
RESCUE = "Event/EventFlow/SageOfSpirit_RescueCarpenter.bfevfl.zs"
TRANSFORMS = {
    fortress.ARRIVE_FLOW: fortress.arrival_transform,
    fortress.FIRST_VISIT_FLOW: fortress.first_visit_transform,
}
ENTRIES = {fortress.ARRIVE_FLOW: fortress.ARRIVALS, fortress.FIRST_VISIT_FLOW: fortress.FIRST_VISIT}


@pytest.fixture(scope="module")
def dump(romfs):
    dictionaries = zsdic.Dictionaries.from_romfs(romfs)
    return dictionaries, lambda path: dictionaries.decompress(path, (romfs / path).read_bytes())


@pytest.mark.dump
def test_dump_each_cell_is_one_carpenter_guard_and_key_and_only_016_calls_from_the_yard(romfs, dump):
    dictionaries, _ = dump
    actors = read_romfs_byml(romfs, dictionaries, BANC)["Actors"]
    fortress.check_banc({"Actors": actors})
    for suffix, carpenter in fortress.CELLS.items():
        defeated = f"GerudoFortress_DestroyGerudoThief_Npc_Hylia_{carpenter}_Adult"
        event_copy = [a for a in actors if a.get("Name") == f"SmallKeyForEvent_{suffix}"]
        assert [a["Gyaml"] for a in event_copy] == [f"Obj_Dungeon_SmallKey_GerudoFortress_{suffix}"]
        assert event_copy[0]["Presence"]["FlagName"] == defeated
        guards = [a for a in actors if (a.get("Dynamic") or {}).get("BoolGameDataRecordingDeath") == defeated]
        # Guard 03 records nothing itself: the rescue flow records it and binds SmallKeyForEvent_03.
        assert [a["Dynamic"]["Drop__DropActor"] for a in guards] == ([] if suffix == "03" else [event_copy[0]["Gyaml"]])
    callers = set()
    for actor in actors:
        request = (actor.get("Dynamic") or {}).get("RequestEventName", "")
        if match := re.fullmatch(r"GerudoFortress_Npc_Hylia_(\d{3})_Adult_CallingHelp_Near", str(request)):
            callers.add(match.group(1))
    assert callers == {fortress.CELLS[families.HIDEOUT_SOURCES[KEPT][-2:]]} == {"016"}


@pytest.mark.dump
def test_dump_every_written_field_is_a_saved_new_game_field_at_its_unrescued_value(romfs, dump):
    dictionaries, _ = dump
    fortress.check_game_data(read_romfs_byml(romfs, dictionaries, GAME_DATA_LIST))
    assert set(fortress.changes(romfs, mode="fast")) == set(TRANSFORMS)


@pytest.mark.dump
def test_dump_the_kept_rescue_after_the_writer_reaches_the_native_clear(dump):
    _, read = dump
    fc = evfl.read(read(RESCUE)).flowchart
    named = {event.name: event for event in fc.events}
    assert (named["Event184"].params["GameDataName"], named["Event184"].params["Value"]) == (fortress.HELPED, 1)
    assert (named["Event191"].params["GameDataName"], named["Event191"].params["Value"]) == (fortress.REMAINING, -1)
    names = [event.name for event in fc.events]

    def ladder(helped: int) -> evfl.Event:
        at = names.index("Event148")
        while isinstance(fc.events[at], evfl.SwitchEvent):
            event = fc.events[at]
            assert event.params["GameDataName"] == fortress.HELPED
            reference = event.params["Value"]
            at = dict(event.cases)[0 if helped < reference else 1 if helped == reference else 2]
        return fc.events[at]

    clear = ladder(rescued()[fortress.HELPED] + 1)
    assert (clear.name, clear.params["EventName"]) == ("Event145", "Meet_FourCarpenter_ClearEvent")
    assert ladder(new_game()[fortress.HELPED] + 1).name != "Event145"


def _reachable(fc: evfl.Flowchart, start: int) -> set[int]:
    """Events ``start`` reaches, through local calls too."""
    seen, stack = set(), [start]
    while stack:
        at = stack.pop()
        if at == evfl.NONE or at in seen:
            continue
        seen.add(at)
        event = fc.events[at]
        stack += targets(event)
        if isinstance(event, CALLS) and event.flowchart == "":
            stack.append(fc.entry_point(event.entry_point).main_event)
    return seen


@pytest.mark.dump
def test_dump_nothing_after_the_writer_or_outside_the_cells_writes_its_fields(romfs, dump):
    """The whole native continuation of each patched entry (Dm_Gerudo_0000's first visit included) writes none of the
    fields, and every native flow naming one (as a write or a call argument) is a cell's own rescue machinery, which
    a pre-rescued cell no longer starts."""
    _, read = dump
    fields = {name for name, _ in fortress.RESCUED} | {name for name, _, _ in fortress.COUNTS}
    kept = fortress.CELLS[families.HIDEOUT_SOURCES[KEPT][-2:]]
    fields |= {name.replace("013", kept).replace("SmallKey01", f"SmallKey{KEPT[-2:]}") for name in fields}
    for path, entries in ENTRIES.items():
        fc = evfl.read(read(path)).flowchart
        for name in entries:
            for at in _reachable(fc, fc.entry_point(name).main_event):
                event = fc.events[at]
                assert not (isinstance(event, CALLS) and event.flowchart), (path, name, event)
                if isinstance(event, evfl.ActionEvent) and "GameData" in fc.actors[event.actor].actions[event.action]:
                    assert (event.params or {}).get("GameDataName") not in fields, (path, name, event)
    naming = set()
    for flow in sorted((romfs / "Event/EventFlow").glob("*.bfevfl.zs")):
        fc = evfl.read(read(flow.relative_to(romfs).as_posix())).flowchart
        for event in fc.events if fc else ():
            data = isinstance(event, evfl.ActionEvent) and "GameData" in fc.actors[event.actor].actions[event.action]
            if data and (event.params or {}).get("GameDataName") in fields:
                naming.add(fc.name)
            if isinstance(event, CALLS) and set(map(str, (getattr(event, "params", None) or {}).values())) & fields:
                naming.add(fc.name)
    assert naming == {"SageOfSpirit_RescueCarpenter", "SageOfSpirit", "Common_Dungeon_OpenDoorChainLockMove"}


@pytest.mark.dump
def test_dump_arrival_rows_and_entrances_are_the_written_entries(romfs, dump):
    dictionaries, _ = dump
    rows = {row["__RowId"]: row for row in read_romfs_byml(romfs, dictionaries, EVENT_SETTINGS)}
    for n, entry in enumerate(fortress.ARRIVALS, start=1):
        row = rows[f"Dm_SY_BancChangeArrive_GerudoFortress_0{n}"]
        assert row["FlowchartFileName"].endswith("/Dm_SY_BancChangeArrive.evfc")
        assert row["EntryPointName"] == entry
    assert rows["Dm_Gerudo_0000"]["FlowchartFileName"].endswith("/Dm_Gerudo_0000.evfc")
    entrances = {}
    for path in (
        "Banc/GerudoValley/GerudoValley_Adult_Static.bcett.byml.zs",
        "Banc/HountedWasteland/HountedWasteland_Adult_Static.bcett.byml.zs",
        "Banc/GerudoTrainingGround/GerudoTrainingGround_Static.bcett.byml.zs",
    ):
        for actor in read_romfs_byml(romfs, dictionaries, path)["Actors"]:
            dynamic = actor.get("Dynamic") or {}
            if dynamic.get("NextBancParamNameAdult") == "GerudoFortress_Adult":
                entrances[dynamic["NextEventName"]] = dynamic.get("InitEventName")
    assert entrances == {
        "Dm_SY_BancChangeArrive_GerudoFortress_01": None,
        "Dm_SY_BancChangeArrive_GerudoFortress_02": None,
        "Dm_SY_BancChangeArrive_GerudoFortress_03": "Dm_Gerudo_0000",
    }


@pytest.mark.dump
@pytest.mark.parametrize("path", list(TRANSFORMS))
def test_dump_the_writer_is_additive_and_registered_on_the_native_flows(dump, path):
    _, read = dump
    data = read(path)
    native = evfl.read(data)
    after = evfl.read(TRANSFORMS[path](data))
    fc = after.flowchart
    assert unregistered(fc) == unregistered(native.flowchart)
    assert undo(after, native) == native
    for name in ENTRIES[path]:
        assert fc.events[fc.entry_point(name).main_event].next == native.flowchart.entry_point(name).main_event
    state = new_game()
    run(fc, fortress.ENTRY, state)
    assert state == rescued()


FOCUSED = Settings(
    shuffle=("Chest",),
    gerudo_fortress="fast",
    door_of_time="open",
    forest="open",
    fast_start=("intro", "saria", "deku_tree", "kaepora"),
    shuffle_master_sword=True,
    logic={"free_time_travel": True},
)
"""One production recipe running the other writers of both flows (Master Sword, scene handoffs, Door story, every
fast start) beside the fast Fortress; the candidate row can be staged from this recipe and seed."""


@pytest.mark.dump
def test_dump_focused_seed_composes_the_writer_after_every_other_writer_of_its_flows(romfs, dump):
    _, read = dump
    output = make_seed(romfs, 25, FOCUSED)
    for path, transform in TRANSFORMS.items():
        positions = [i for i, changes in enumerate(output.extra_changes) if path in changes]
        mine = [i for i in positions if output.extra_changes[i][path] is transform]
        assert len(mine) == 1 and positions[-1] == mine[0], (path, positions, mine)
        others = full = read(path)
        for i in positions:
            full = output.extra_changes[i][path](full)
            if i != mine[0]:
                others = output.extra_changes[i][path](others)
        before, after = evfl.read(others), evfl.read(full)
        assert undo(after, before) == before
        assert unregistered(after.flowchart) == unregistered(before.flowchart)
    assert not SKIPPED & output.seed.placements.keys()
