"""``gerudo_fortress = fast``: one actual Fortress rescue; the game pre-rescues the other three cells (round 25,
Claude provisional; ``plans/rounds/r25-qol.md`` F). ``normal`` changes nothing.

Native facts (read-only probes ``E:/OOTRemake/work/r25-qol/probe_fortress_*.py``):

- One identity per cell across Banc, flows and logic (:data:`CELLS`): carpenter ``Npc_Hylia_0NN_Adult``, its guard
  (``BoolGameDataRecordingDeath`` ``GerudoFortress_DestroyGerudoThief_<carpenter>``) and the guard's key
  ``Obj_Dungeon_SmallKey_GerudoFortress_0N``, whose ``SmallKeyForEvent_0N`` copy is present on that same flag.
- The kept cell is carpenter 016's (key 04, :data:`clawshot.generate.key_families.FAST_RETAINED_SOURCE`): the yard-level
  room ``Land_Gerudo_FortressRoom_A_04``, the first door left after the prison-window drop, where public guides put
  the N64 first (one-torch) jail and the remake's first carpenter; OoT Randomizer's one rescue is that bottom-left
  cell. Only that cell has a yard ``..._CallingHelp_Near`` trigger, and Kareem's natural first rescue (r18) was it.
- Each cell's consumers are its ``GerudoFortress_Common_Level_CarpenterSet_0N`` logic modules: the jailed carpenter
  while not ``GerudoFortress_Saved_*``; guard and key on ``Found_*``, ``DestroyGerudoThief_*`` and
  ``IsGet_SmallKey_GerudoFortress.SmallKey0N``; the calling-help balloon on ``IsCallingHelp``.
  The cell's lock and open door instead read ``IsChainLockDoorOpen.<shutter Hash>`` and
  ``IsDoorKeepOpen.<shutter Hash>`` (DoorChainLock.root / Obj_SwitchShutter_A_01.root).
- Played r20 rescue saves confirm both door fields false before and true after a rescue. Setting
  ``IsAfterHelpCarpenter`` alone does not open that lock. All written Bools are saved/New-Game-reset.
  ``SageOfSpirit_RescueCarpenter`` Event148/152/154 send a rescue at helped > 3 to ``Meet_FourCarpenter_ClearEvent``.

The writer: every arrival into the adult Fortress plays one of ``Dm_SY_BancChangeArrive``'s entries
:data:`ARRIVALS` (from the Training Ground, the Wasteland, the Valley), except the first Valley entry, whose entrance
plays ``Dm_Gerudo_0000`` instead (``InitEventFlag``; 30 natural saves hold it played and the Valley arrival not). Each
of those entries starts with a local call to :data:`ENTRY`, then its native first event, unchanged. While
``NumOfCarpenterHelped`` is 0 the call writes the three skipped cells' rescued state and found 3, remaining 1,
helped 3; any other value (a rescue done, the writer already run) writes nothing. So a New Game converts on its first
arrival and a natural zero-rescue save on its next one; a save with a rescue done stays a native four-rescue save.

The kept rescue stays native: its guard, key, door, conversation and helped 4 / remaining 0, then the ladder's
``Meet_FourCarpenter_ClearEvent`` (card once, ``Step_SageOfSpirit`` Step02, patrols, Valley bridge). Spirit steps, the
card, quest completion, key counters, enemy tallies and scene histories are never written; the skipped fights, key
drops and spends, conversations and walk-outs simply do not happen.
"""

from collections.abc import Mapping
from pathlib import Path

from clawshot.formats import byml, evfl, zsdic
from clawshot.generate.key_families import FAST_SKIPPED_SOURCES, HIDEOUT_SOURCES
from clawshot.patch.darunia import SYSTEM_ACTOR_PARAMS
from clawshot.patch.gamedata import GAME_DATA_LIST
from clawshot.patch.plan import PatchError
from clawshot.patch.write import FileChanges
from clawshot.save import key

ARRIVE_FLOW = "Event/EventFlow/Dm_SY_BancChangeArrive.bfevfl.zs"
FIRST_VISIT_FLOW = "Event/EventFlow/Dm_Gerudo_0000.bfevfl.zs"
BANC = "Banc/GerudoFortress/GerudoFortress_Adult_Static.bcett.byml.zs"
MODES = ("normal", "fast")
PREFIX = "ClawshotFastFortress"
ENTRY = PREFIX
"""The local entry each Fortress arrival calls first."""

ARRIVALS: Mapping[str, tuple[str, str]] = {
    # entry -> its native first event and operation (RSDB EventSetting Dm_SY_BancChangeArrive_GerudoFortress_01/02/03)
    "FromTrainingGround_ArriveFortress": ("Event326", "Player_Event.EventTriggerParticipateEvent"),
    "Dm_SY_BancChangeArrive_GerudoFortress_02": ("Event373", ":SubFlow_CustomMoveCamera"),
    "Dm_SY_BancChangeArrive_GerudoFortress_03": ("Event179", "Player_Event.EventQueryCheckPlayerState"),
}
FIRST_VISIT: Mapping[str, tuple[str, str]] = {"EntryPoint0": ("Event25", "SoundSystemActor.EventSoundRequestDucking")}

CELLS: Mapping[str, str] = {"01": "013", "02": "014", "03": "015", "04": "016"}
"""Native key suffix -> its cell's carpenter."""
SHUTTERS: Mapping[str, int] = {
    "01": 3863558049542520938,  # OpenChainEvent ...Npc_Hylia_013
    "02": 12201947902126135747,  # ...Npc_Hylia_014 (not numerical placement order)
    "03": 13654920463841843247,  # ...Npc_Hylia_015
    "04": 13796324535605592497,  # ...Npc_Hylia_016, retained and never pre-opened
}
HELPED = "GerudoFortress_Meet_FourCarpenter_NumOfCarpenterHelped"
REMAINING = "GerudoFortress_Meet_FourCarpenter_NumOfCarpenterHelped_02"
FOUND = "GerudoFortress_Meet_FourCarpenter_NumOfCarpenterFound"

GAME_DATA_ACTOR = "GameDataActor"
SET_BOOL = "EventTriggerSetGameDataBool"
SET_INT = "EventTriggerSetGameDataInt"
READ_INT = "EventQueryIsGameDataInt"
EQUAL = 1  # EventQueryIsGameDataInt cases: 0 below Value, 1 equal, 2 above (Event148/152/154)


def _skipped() -> tuple[tuple[str, str], ...]:
    """(key suffix, carpenter) of each cell ``fast`` pre-rescues, from the world's skipped sources."""
    suffixes = [HIDEOUT_SOURCES[name][-2:] for name in FAST_SKIPPED_SOURCES]
    return tuple((suffix, CELLS[suffix]) for suffix in suffixes)


def _rescued(suffix: str, carpenter: str) -> tuple[tuple[str, bool], ...]:
    npc = f"Npc_Hylia_{carpenter}_Adult"
    return (
        # Prevent a defeated guard's restored key from appearing during the transition.
        (f"IsGet_SmallKey_GerudoFortress.SmallKey{suffix}", True),
        (f"GerudoFortress_DestroyGerudoThief_{npc}", True),
        (f"Found_{npc}", True),
        (f"InsideTheRoom_{npc}", True),
        (f"GerudoFortress_{npc}_IsCallingHelp", False),
        (f"GerudoFortress_IsAfterHelpCarpenter_{npc}", True),
        (f"GerudoFortress_Saved_{npc}", True),
        (f"IsChainLockDoorOpen.{SHUTTERS[suffix]}", True),
        (f"IsDoorKeepOpen.{SHUTTERS[suffix]}", True),
    )


RESCUED: tuple[tuple[str, bool], ...] = tuple(pair for cell in _skipped() for pair in _rescued(*cell))
"""Each pre-rescued cell's saved Bools, as a played rescue leaves them."""
COUNTS: tuple[tuple[str, int, int], ...] = ((FOUND, 0, 3), (REMAINING, 4, 1), (HELPED, 0, 3))
"""(Int, New Game value, value after the three rescues); helped last, so the guard closes only once all are written."""


def native_inputs() -> tuple[str, ...]:
    return (ARRIVE_FLOW, FIRST_VISIT_FLOW, GAME_DATA_LIST, BANC)


def check_banc(tree: Mapping) -> None:
    """Each pre-opened controller must still be its named carpenter's native cell door."""
    actors = {int(actor["Hash"]): actor for actor in tree["Actors"]}
    for suffix, carpenter in _skipped():
        actor = actors.get(SHUTTERS[suffix], {})
        expected = f"GerudoFortress_OpenDoorChainLock_Npc_Hylia_{carpenter}"
        if (
            actor.get("Gyaml") != "Obj_Gerudo_SwitchShutter_A_03"
            or actor.get("Dynamic", {}).get("OpenChainEvent") != expected
        ):
            raise PatchError(f"fast Fortress: cell {suffix} door changed: {actor!r}")


def check_game_data(tree: Mapping) -> None:
    """Every written field is a saved, New-Game-reset Bool or Int whose New Game value is the unrescued one."""
    rows = {kind: {int(row["Hash"]): row for row in tree["Data"][kind]} for kind in ("Bool", "Int")}
    expected = [("Bool", name, not value) for name, value in RESCUED]
    expected += [("Int", name, before) for name, before, _ in COUNTS]
    for kind, name, before in expected:
        row = rows[kind].get(key(name))
        if (
            row is None
            or int(row.get("SaveFileIndex", -1)) < 0
            or not int(row.get("ResetTypeValue", 0)) & 8
            or (bool(row["DefaultValue"]) if kind == "Bool" else int(row["DefaultValue"])) != before
        ):
            raise PatchError(f"{GAME_DATA_LIST}: {name} is not a saved New Game {kind} starting {before!r}: {row!r}")


def _op(fc: evfl.Flowchart, event: evfl.Event) -> str:
    if isinstance(event, evfl.ActionEvent):
        actor = fc.actors[event.actor]
        return f"{actor.name}.{actor.actions[event.action]}"
    if isinstance(event, evfl.SwitchEvent):
        actor = fc.actors[event.actor]
        return f"{actor.name}.{actor.queries[event.query]}"
    if isinstance(event, evfl.SubFlowEvent):
        return f"{event.flowchart}:{event.entry_point}"
    return type(event).__name__


def _slot(names: list[str], name: str) -> int:
    if name not in names:
        names.append(name)
    return names.index(name)


def _game_data_actor(fc: evfl.Flowchart) -> int:
    found = [i for i, actor in enumerate(fc.actors) if actor.name == GAME_DATA_ACTOR and not actor.secondary_name]
    if len(found) > 1 or any(fc.actors[i].entry_point != evfl.NONE for i in found):
        raise PatchError(f"fast Fortress: {fc.name} has unexpected {GAME_DATA_ACTOR} actors: {found}")
    if found:
        return found[0]
    # Dm_Gerudo_0000 has none: add one shaped like the native Dm_ flows' (Dm_SY_BancChangeArrive's own).
    fc.actors.append(evfl.Actor(GAME_DATA_ACTOR, params=dict(SYSTEM_ACTOR_PARAMS)))
    return len(fc.actors) - 1


def _add_writer(fc: evfl.Flowchart) -> None:
    """Append :data:`ENTRY`: the zero-helped guard, then each write; the last returns to the caller."""
    actor = _game_data_actor(fc)
    performer = fc.actors[actor]
    set_bool, set_int = _slot(performer.actions, SET_BOOL), _slot(performer.actions, SET_INT)
    read_int = _slot(performer.queries, READ_INT)
    writes = [(set_bool, name, value) for name, value in RESCUED]
    writes += [(set_int, name, after) for name, _, after in COUNTS]
    guard = len(fc.events)
    fc.events.append(
        evfl.SwitchEvent(
            f"{PREFIX}Guard", actor, read_int, [(EQUAL, guard + 1)], {"GameDataName": HELPED, "Value": 0, "Index": -1}
        )
    )
    for i, (action, name, value) in enumerate(writes):
        onward = guard + 2 + i if i + 1 < len(writes) else evfl.NONE
        fc.events.append(
            evfl.ActionEvent(
                f"{PREFIX}Write{i:02}", actor, action, onward, {"GameDataName": name, "Index": -1, "Value": value}
            )
        )
    fc.entry_points.append(evfl.EntryPoint(ENTRY, guard))


def bootstrap(data: bytes, flow: str, entries: Mapping[str, tuple[str, str]]) -> bytes:
    """``flow`` with :data:`ENTRY` added and called first by each of ``entries``, registered in its
    ``sub_flow_events``; every native event, entry and continuation is kept. Composes after other writers that leave
    those entries' first events alone; a changed first event or a second run is refused."""
    document = evfl.read(data)
    fc = document.flowchart
    if fc is None or fc.name != flow:
        raise PatchError(f"fast Fortress: expected the {flow} flowchart, got {fc and fc.name!r}")
    if any(entry.name == ENTRY for entry in fc.entry_points) or any(e.name.startswith(PREFIX) for e in fc.events):
        raise PatchError(f"fast Fortress: {flow} is already patched")
    starts = {}
    for name, (event, op) in entries.items():
        try:
            entry = fc.entry_point(name)
        except KeyError:
            raise PatchError(f"fast Fortress: {flow} lacks the arrival entry {name}") from None
        first = fc.events[entry.main_event] if entry.main_event != evfl.NONE else None
        if first is None or first.name != event or _op(fc, first) != op:
            found = None if first is None else (first.name, _op(fc, first))
            raise PatchError(f"fast Fortress: {flow}/{name} starts at {found!r}, not the native ({event!r}, {op!r})")
        starts[name] = entry
    _add_writer(fc)
    for n, entry in enumerate(starts.values()):
        call = len(fc.events)
        fc.events.append(evfl.SubFlowEvent(f"{PREFIX}Call{n}", "", ENTRY, entry.main_event))
        entry.main_event = call
        entry.sub_flow_events.append(call)
    result = evfl.write(document)
    if evfl.read(result) != document:
        raise PatchError(f"fast Fortress: {flow} does not read back as the edited flow")
    return result


def arrival_transform(data: bytes) -> bytes:
    return bootstrap(data, "Dm_SY_BancChangeArrive", ARRIVALS)


def first_visit_transform(data: bytes) -> bytes:
    return bootstrap(data, "Dm_Gerudo_0000", FIRST_VISIT)


def changes(romfs: str | Path, mode: str) -> FileChanges:
    """The flow edits ``gerudo_fortress = mode`` needs: none for ``normal``; for ``fast`` the arrival writer in both
    flows, after checking the dump's GameDataList against :func:`check_game_data`."""
    if mode not in MODES:
        raise PatchError(f"gerudo_fortress must be one of {MODES}, not {mode!r}")
    if mode == "normal":
        return {}
    root = Path(romfs)
    dictionaries = zsdic.Dictionaries.from_romfs(root)
    check_game_data(byml.read(dictionaries.decompress(GAME_DATA_LIST, (root / GAME_DATA_LIST).read_bytes())))
    check_banc(byml.read(dictionaries.decompress(BANC, (root / BANC).read_bytes())))
    return {ARRIVE_FLOW: arrival_transform, FIRST_VISIT_FLOW: first_visit_transform}
