"""Floor palettes and writers derived from the compatibility table (plan task 5: spec 1.2, 1.3, 3.1, 3.2, 3.6).

Synthetic sources and placement trees built in code (helpers shared with ``test_floor_ocarinas_songs`` and
``test_rupees``); the expected palettes are ``test_pickup_table``'s literals frozen from the code before the table.
"""

import ast
import inspect

import pytest
from test_floor_ocarinas_songs import boss_heart, boss_setup, boss_tree, floor_heart, floor_tree
from test_pickup_table import BOOMERANG, HAMMER, TODAY_PALETTES, TODAY_RUPEE_ITEMS, every_item_world
from test_rupees import location as rupee_location
from test_rupees import qualify as rupee_source

from clawshot.formats import byml
from clawshot.generate import Settings, prepare
from clawshot.patch import drops, freestanding, getitem, ocarina_pickup, pickup_table, rupees, songs
from clawshot.patch import items as item_actors
from clawshot.patch.plan import PatchError

TABLE = pickup_table.table()
ACTORS = item_actors.load()
KINDS = ("BossHeart", "Freestanding", "Rupee")
OUTSIDERS = (
    "Obj_Arrow_Fire",  # the bare known-crashing body
    "Obj_Ocarina_Time",  # the moat pickup's Box body (F1-c)
    "Item_Ocarina_Fairy",
    "Item_Melody_ZeldaLullaby",
    "Item_Boomerang",
    "Item_Hammer",
    "Obj_Clawshot_Item_Hammer",
    "Obj_Rupee_Gold",
)
CANDIDATES = sorted({entry.world_actor for entry in TABLE.items.values()} | set(OUTSIDERS))
RUPEE_ORIGIN = "Obj_Rupee_Blue"


def write(kind, actor):
    """The kind's raw writer for one placement: (changes, source tree or trees)."""
    if kind == "BossHeart":
        return drops.changes({42: actor}, [boss_heart()]), {path: boss_tree() for path in boss_heart().files}
    if kind == "Freestanding":
        changes = freestanding.changes({44: actor}, [floor_heart()])
        return changes, {path: floor_tree() for path in floor_heart().files}
    source, banc = rupee_source(rupee_location(actor=RUPEE_ORIGIN))
    return rupees.changes({42: actor}, [source]), banc


# 5.1 / spec 1.2: writers and palettes are the table's


@pytest.mark.parametrize("actor", CANDIDATES)
@pytest.mark.parametrize("kind", KINDS)
def test_no_writer_accepts_an_actor_the_table_does_not_admit(kind, actor):
    if actor in TABLE.actors(kind):
        write(kind, actor)
        return
    with pytest.raises(PatchError) as refused:
        write(kind, actor)
    message = str(refused.value)
    assert actor in message and kind in message, message


@pytest.mark.parametrize("kind", KINDS)
def test_the_floor_palette_is_the_tables_before_policy(kind):
    found = drops.floor_items(every_item_world(), Settings(songs="anywhere"), ACTORS, kind=kind)
    assert found == TABLE.palette(kind)


def test_the_module_palettes_are_derived_from_the_table():
    assert TABLE.actors("BossHeart") == drops.PICKUPS
    assert TABLE.actors("Rupee") == rupees.PICKUPS
    assert TABLE.lifted_actors() == drops.LIFTED
    assert {i: a for i, a in TABLE.palette("BossHeart").items() if not TABLE.items[i].generated} == drops.NATIVE_ITEMS
    assert freestanding.NATIVE_ITEMS is drops.NATIVE_ITEMS
    assert {
        i: a for i, a in TABLE.palette("BossHeart").items() if TABLE.items[i].actor in ocarina_pickup.PICKUPS
    } == drops.OCARINA_PICKUPS


def test_ocarina_kinds_and_names_come_from_the_table():
    by_actor = {entry.actor: entry for entry in TABLE.items.values()}
    for ocarina in (ocarina_pickup.FAIRY, ocarina_pickup.TIME):
        assert ocarina_pickup.KINDS[ocarina] == ("Token", *by_actor[ocarina].admitted)  # Token joins the table in P6
        assert ocarina_pickup.PICKUPS[ocarina] == by_actor[ocarina].world_actor
    assert {
        ocarina_pickup.FAIRY: ("Token", *by_actor[ocarina_pickup.FAIRY].admitted),
        ocarina_pickup.TIME: ("Token", *by_actor[ocarina_pickup.TIME].admitted),
    } == ocarina_pickup.KINDS


def test_the_song_pickup_kinds_agree_with_the_table():
    """``songs.PICKUP_KINDS`` selects the song build by settings; it cannot read the table (the table reads
    ``songs``), so this pins it to the kinds the table admits every song at, plus Token (P6)."""
    song_entries = [e for e in TABLE.items.values() if e.actor in getitem.SONG_MODELS]
    assert len(song_entries) == 12
    floors = set.intersection(*(set(e.admitted) for e in song_entries))
    assert set(songs.PICKUP_KINDS) == {"Token", *floors}


# Names of the table (items, world actors) a module may still spell, each for a reason other than a palette.
SOURCE_IDENTITY = {
    drops: {"Obj_Heart_Container"},  # HEART: the boss heart source's own actor (census qualification)
    freestanding: {"Obj_Heart_Piece", "Piece of Heart"},  # the heart-piece sources and their unmoved vanilla item
    rupees: set(),
    ocarina_pickup: set(),
}


@pytest.mark.parametrize("module", list(SOURCE_IDENTITY), ids=lambda m: m.__name__)
def test_no_second_hand_kept_palette_remains(module):
    names = set(TABLE.items) | {e.world_actor for e in TABLE.items.values()} | {e.actor for e in TABLE.items.values()}
    tree = ast.parse(inspect.getsource(module))
    docstrings = {
        id(node.value)
        for node in ast.walk(tree)
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)
    }
    spelled = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and id(node) not in docstrings and node.value in names
    }
    assert spelled <= SOURCE_IDENTITY[module], sorted(spelled - SOURCE_IDENTITY[module])


def test_rupees_no_longer_reads_the_token_reward_table():
    tree = ast.parse(inspect.getsource(rupees))
    imported = {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module is not None}
    assert "clawshot.generate.tokens" not in imported
    assert not hasattr(rupees, "REWARDS")


# 5.2 / spec 1.3: policy narrows only


@pytest.mark.parametrize("kind", KINDS)
@pytest.mark.parametrize("mode", ["song", "anywhere"])
@pytest.mark.parametrize("items", [(), ("Zeldas Lullaby",), ("Fairy Ocarina", "Boomerang"), None])
def test_policy_only_narrows_the_table(kind, mode, items):
    world = every_item_world() if items is None else boss_world(*items)
    found = drops.floor_items(world, Settings(songs=mode), ACTORS, kind=kind)
    assert found.items() <= TABLE.palette(kind).items()


def boss_world(*items):
    spec, _, _ = boss_setup(*items)
    _, world = prepare(spec, Settings(shuffle=("Chest", "BossHeart")))
    return world


def test_a_song_the_table_admits_stays_out_with_songs_on_song():
    assert "Zeldas Lullaby" in TABLE.palette("BossHeart")
    spec, census, definitions = boss_setup("Zeldas Lullaby")
    settings = Settings(shuffle=("Chest", "BossHeart"), songs="song")
    _, prepared = prepare(spec, settings)
    effective, step = drops.seed_setup(prepared, settings, census, definitions, {})
    assert "Zeldas Lullaby" not in effective.location_type_items["BossHeart"]
    with pytest.raises(PatchError):
        step({"Heart A": "Zeldas Lullaby"})


def test_a_given_palette_cannot_widen_the_table():
    spec, census, definitions = boss_setup("Rupee (1)")
    given = {"BossHeart": ("Rupee (1)", "Piece of Heart")}
    settings = Settings(shuffle=("Chest", "BossHeart"), location_type_items=given)
    _, prepared = prepare(spec, settings)
    effective, step = drops.seed_setup(prepared, settings, census, definitions, {})
    assert effective.location_type_items["BossHeart"] == ("Piece of Heart",)
    with pytest.raises(PatchError):
        step({"Heart A": "Rupee (1)"})


# 5.3 / spec 3.1: each adapter writes every representation the table admits, only Gyaml and lift change


@pytest.mark.parametrize(
    ("kind", "item"),
    [(kind, item) for kind in KINDS for item in TABLE.palette(kind)],
)
def test_each_adapter_writes_every_admitted_representation_with_source_identity_intact(kind, item):
    entry = TABLE.items[item]
    changes, trees = write(kind, entry.world_actor)
    if kind == "Rupee" and entry.world_actor == RUPEE_ORIGIN:
        assert changes == {}  # same-actor placement: a no-op
        return
    assert set(changes) == set(trees)
    for path, transform in changes.items():
        before = trees[path]
        after = byml.read(transform(byml.write(before)))
        actor, original = after["Actors"][0], before["Actors"][0]
        assert actor["Gyaml"] == entry.world_actor
        assert actor["Hash"] == original["Hash"]
        y = float(original["Translate"][1]) + (drops.FLOOR_LIFT if entry.lifted else 0.0)
        assert float(actor["Translate"][1]) == pytest.approx(y)
        assert actor["Translate"][0] == original["Translate"][0] and actor["Translate"][2] == original["Translate"][2]
        actor["Gyaml"], actor["Translate"] = original["Gyaml"], original["Translate"]
        assert byml.same(after, before)


# 5.4 / spec 3.2: the rupee ceiling and its order


def test_the_rupee_ceiling_keeps_todays_order():
    world = every_item_world()
    anywhere = rupees.ceiling(world, Settings(songs="anywhere"), ACTORS)
    assert list(anywhere.items()) == TODAY_PALETTES["Rupee"]
    on_songs = rupees.ceiling(world, Settings(songs="song"), ACTORS)
    expected = [(i, a) for i, a in TODAY_PALETTES["Rupee"] if TABLE.items[i].actor not in getitem.SONG_MODELS]
    assert list(on_songs.items()) == expected and len(expected) == 12


def test_rupee_items_are_the_tables_native_rupee_palette_colours_first():
    assert list(rupees.ITEMS.items()) == list(TODAY_RUPEE_ITEMS.items())


def test_the_boomerang_and_the_hammer_are_written_at_every_floor_kind():
    for kind in KINDS:
        for actor in (BOOMERANG["Boomerang"], HAMMER["Megaton Hammer"]):
            write(kind, actor)
