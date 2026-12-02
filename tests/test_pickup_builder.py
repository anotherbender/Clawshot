"""The shared world-pickup builder (``patch/pickup_builder.py``; plan task 6, spec 2.1-2.7, A6.1, A6.2) on synthetic
packs and tables built in code (hard rule 1), plus one dump test for the Megaton Hammer.

One builder makes every generated pickup (pack, ActorInfo/GameActorInfo/PouchActorInfo rows, glow user) from the
compatibility table's entry, the item's native pack and the ``Obj_Arrow_Fire`` body. What differs per item is a
declared option of ``[builders.<name>]`` in ``data/world_pickups.toml``, each pinned here to the old behaviour."""

import importlib.util
import tomllib
from pathlib import Path

import pytest
from synthetic_effects import HEART_USERS, build_table
from test_ocarina_pickup import arrow_members as ocarina_arrow_members
from test_ocarina_pickup import ocarina_members
from test_songs import actor_info as song_actor_info
from test_songs import (
    arrow_pack,
    heart_pack,
    native_files,
    pouch_actor_info,
    song_pack,
    users_snapshot,
    write_romfs,
)
from test_tokens import actor_rows as token_actor_rows
from test_tokens import boomerang_pack, pouch_rows

from clawshot.formats import byml, elink, rstb, sarc, vfx, zsdic
from clawshot.formats.byml import F32, I32, U32
from clawshot.patch import (
    actor_packs,
    drops,
    getitem,
    ocarina_pickup,
    pickup_builder,
    pickup_table,
    songs,
    tokens,
)
from clawshot.patch.plan import PatchError, Plan
from clawshot.patch.write import write
from clawshot.save import murmur3_32

TABLE = pickup_table.table()
BOOMERANG, HAMMER = "Item_Boomerang", "Item_Hammer"
FAIRY, TIME = getitem.FAIRY, getitem.TIME
SONGS = tuple(getitem.SONG_MODELS)
LARGE = U32(murmur3_32(b"Large"))
SRC = Path(pickup_builder.__file__).resolve().parent
ARROW_PARAM = actor_packs.actor_member(songs.PICKUP_DONOR)


def rows_by_id(data: bytes) -> dict[str, dict]:
    return {row["__RowId"]: row for row in byml.read(data)}


def by_id(rows) -> list[dict]:
    return sorted(rows, key=lambda row: row["__RowId"].encode())


def renamed(value, old: str, new: str):
    """``value`` (a parsed BYML tree) with every string's ``old`` replaced by ``new``."""
    if isinstance(value, str):
        return value.replace(old, new)
    if isinstance(value, dict):
        return {k: renamed(v, old, new) for k, v in value.items()}
    if isinstance(value, list):
        return [renamed(v, old, new) for v in value]
    return value


def arrow_members() -> dict[str, bytes]:
    """The songs' synthetic arrow, with the ``AS/Item_Common`` animation set the native arrow names."""
    members = arrow_pack()
    param = byml.read(members[ARROW_PARAM])
    param["Components"]["ASRef"] = "?" + getitem.ANIMATION_SET
    members[ARROW_PARAM] = byml.write(param)
    return members


def edit(members: dict[str, bytes], name: str, **fields) -> dict[str, bytes]:
    node = byml.read(members[name])
    target = node["Components"] if name.startswith("Actor/") else node
    for key, value in fields.items():
        if value is None:
            target.pop(key)
        else:
            target[key] = value
    return {**members, name: byml.write(node)}


def hammer_pack() -> dict[str, bytes]:
    """A synthetic Hammer: the synthetic Boomerang's pack with every name changed (no game data)."""
    return {
        name.replace("Boomerang", "Hammer"): byml.write(renamed(byml.read(data), "Boomerang", "Hammer"))
        for name, data in boomerang_pack().items()
    }


def hammer_rows() -> tuple[dict, dict]:
    actor = next(row for row in token_actor_rows() if row["__RowId"] == BOOMERANG)
    pouch = next(row for row in pouch_rows() if row["__RowId"] == BOOMERANG)
    return renamed(actor, "Boomerang", "Hammer"), {**renamed(pouch, "Boomerang", "Hammer"), "AssignableItem": "Hammer"}


def build_pack(actor: str, item: dict[str, bytes], arrow: dict[str, bytes] | None = None):
    file = pickup_builder.pickup_pack(
        actor, arrow=sarc.write(arrow_members() if arrow is None else arrow), item_pack=sarc.write(item)
    )
    return sarc.read(file.data), dict(file.copied)


# ---------------------------------------------------------------------------------------------------------------
# 6.1 (spec 2.1): one builder, from the table entry; no per-item builder module remains


def test_every_generated_table_item_is_built_by_the_one_builder_with_its_declared_options():
    generated = [entry for entry in TABLE.items.values() if entry.generated]
    assert {entry.actor for entry in generated} == {*SONGS, FAIRY, TIME, BOOMERANG, HAMMER}
    for entry in generated:
        options = pickup_builder.options(entry.actor)
        assert options == TABLE.builders[entry.builder]
        assert pickup_builder.pickup_name(entry.actor) == entry.world_actor
        assert pickup_builder.glow_user(entry.actor) == entry.glow_user
    assert {pickup_builder.options(song).name for song in SONGS} == {"song"}
    assert {pickup_builder.options(o).name for o in (FAIRY, TIME)} == {"ocarina"}
    assert {pickup_builder.options(i).name for i in (BOOMERANG, HAMMER)} == {"item"}


def test_no_per_item_builder_module_remains():
    assert importlib.util.find_spec("clawshot.patch.world_pickups") is None
    for module, gone in (
        (songs, ("pickup_pack", "arrow_pickup_pack", "patch_game_actor_info", "patch_pouch_actor_info")),
        (ocarina_pickup, ("pickup_pack", "build", "patch_actor_info", "patch_glow", "patch_elink")),
    ):
        assert not [name for name in gone if hasattr(module, name)], module.__name__
    defining = [path.name for path in SRC.glob("*.py") if "def arrow_pickup_pack" in path.read_text("utf-8")]
    assert defining == ["pickup_builder.py"]


# ---------------------------------------------------------------------------------------------------------------
# 6.3 (spec 2.3): the item's own members copied with provenance; closure resolves; refusals before writing


def test_a_new_single_item_is_built_from_data_alone_with_its_members_and_provenance():
    members, copied = build_pack(HAMMER, hammer_pack())
    pickup = pickup_builder.pickup_name(HAMMER)
    assert pickup == "Obj_Clawshot_Item_Hammer"
    native = actor_packs.closure([hammer_pack()], HAMMER).components
    for key in ("ModelInfoRef", "AnimationRef", "PouchContentRef"):
        name = actor_packs.reference(native[key])
        assert members[name] == hammer_pack()[name] and copied[name] == getitem.pack_path(HAMMER)
    for name, data in arrow_members().items():
        if name != actor_packs.actor_member(songs.PICKUP_DONOR):
            assert members[name] == data and copied[name] == getitem.pack_path(songs.PICKUP_DONOR)
    packed = actor_packs.closure([members], pickup)
    assert set(packed.members) <= set(members)
    body = actor_packs.closure([arrow_members()], songs.PICKUP_DONOR).external
    item = actor_packs.closure([hammer_pack()], HAMMER).external
    assert packed.external <= body | item
    assert packed.actors == {actor_packs.actor_member(HAMMER)}


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (lambda m: {k: v for k, v in m.items() if not k.startswith("Component/ModelInfo/")}, "not a member"),
        (lambda m: {k: v for k, v in m.items() if not k.startswith("Component/AnimationParam/")}, "not a member"),
        (lambda m: {k: v for k, v in m.items() if not k.startswith("Actor/Item_Hammer")}, "the pack has no"),
    ],
    ids=["model", "animation", "actor parameter"],
)
def test_a_missing_model_or_animation_is_refused(change, message):
    with pytest.raises(PatchError, match=message):
        build_pack(HAMMER, change(hammer_pack()))


def test_a_missing_row_is_refused():
    actor, pouch = hammer_rows()
    members, _ = build_pack(HAMMER, hammer_pack())
    with pytest.raises(PatchError, match="no row Item_Hammer"):
        pickup_builder.patch_actor_info(byml.write(by_id(song_actor_info())), [HAMMER], packs={HAMMER: members})
    with pytest.raises(PatchError, match="no row Item_Hammer"):
        pickup_builder.patch_pouch_actor_info(byml.write(by_id(pouch_rows())), [HAMMER])
    assert rows_by_id(pickup_builder.patch_pouch_actor_info(byml.write(by_id([*pouch_rows(), pouch])), [HAMMER]))


def test_a_copied_member_without_a_size_is_refused_before_anything_is_written(tmp_path, zsdic_pack):
    romfs, out = tmp_path / "dump", tmp_path / "out"
    item = hammer_pack()
    file = pickup_builder.pickup_pack(HAMMER, arrow=sarc.write(arrow_members()), item_pack=sarc.write(item))
    sizes = rstb.ResourceSizeTable()
    for name, source in file.copied.items():
        if source == getitem.pack_path(songs.PICKUP_DONOR):
            sizes.set(name, 1000)
    files = {
        rstb.TABLE_PATH: rstb.write(sizes),
        getitem.pack_path(songs.PICKUP_DONOR): sarc.write(arrow_members()),
        getitem.pack_path(HAMMER): sarc.write(item),
    }
    write_romfs(romfs, zsdic_pack, files)
    with pytest.raises(PatchError, match="has no native size entry"):
        write(Plan([], [], []), romfs, out, new_files={getitem.pack_path(pickup_builder.pickup_name(HAMMER)): file})
    assert not out.exists() or not any(out.rglob("*.zs"))


# ---------------------------------------------------------------------------------------------------------------
# 6.4 (spec 2.4 with W34): every generated pickup has the Large get, in the pouch chain and in the registry row


def pouch_get(members: dict[str, bytes], actor: str):
    components = actor_packs.closure([members], actor).components
    pouch = actor_packs.resolve_node(
        [members], actor_packs.reference(components["PouchContentRef"]), builtin=tokens.POUCH_DEFAULT
    )
    return pouch.get("GetType"), tokens.pouch_grant(pouch, components)


def get_types_agree(get_type, row: dict) -> bool:
    """W34: every generated pickup is Large; a GetType written in the pouch chain is the registry's
    ``PouchGetType`` (murmur3 of its name), and a chain naming none inherits the engine's built-in default."""
    return get_type is None or byml.same(get_type, U32(murmur3_32(row["PouchGetType"].encode())))


@pytest.mark.parametrize("actor", [BOOMERANG, HAMMER, FAIRY, TIME])
def test_each_pickup_has_the_large_get_in_both_representations_and_grants_the_item(actor):
    item = {BOOMERANG: boomerang_pack, HAMMER: hammer_pack}.get(actor, lambda: ocarina_members(actor))()
    arrow = arrow_members() if actor in (BOOMERANG, HAMMER) else ocarina_arrow_members()
    members, _ = build_pack(actor, item, arrow)
    pickup = pickup_builder.pickup_name(actor)
    get_type, grant = pouch_get(members, pickup)
    assert grant == actor_packs.work_path(actor_packs.actor_member(actor))  # the canonical item, once
    native = actor_packs.resolve_node(
        [item], actor_packs.reference(_pouch_ref(item, actor)), builtin=tokens.POUCH_DEFAULT
    )
    assert byml.same(get_type, LARGE)  # the pouch component's get is Large
    if actor == FAIRY:  # its native chain names none (the engine's Small); only the pickup writes Large
        assert native.get("GetType") is None
    else:  # the item's own get is Large already
        assert byml.same(get_type, native.get("GetType"))
    rows = {
        BOOMERANG: [r for r in pouch_rows() if r["__RowId"] == BOOMERANG],
        HAMMER: [hammer_rows()[1]],
        FAIRY: [{"__RowId": FAIRY, "PouchGetType": "Small", "OcarinaTypeValue": byml.I32(1)}],
        TIME: [{"__RowId": TIME, "PouchGetType": "Large", "OcarinaTypeValue": byml.I32(2)}],
    }[actor]
    out = rows_by_id(pickup_builder.patch_pouch_actor_info(byml.write(rows), [actor], packs={actor: members}))
    assert out[pickup]["PouchGetType"] == "Large"  # the registry's get is Large too
    assert get_types_agree(get_type, out[pickup])
    assert byml.write(out[actor]) == byml.write(rows[0])  # the native row unchanged (the Fairy's stays Small)


def _pouch_ref(members, actor):
    return actor_packs.closure([members], actor).components["PouchContentRef"]


def test_a_song_pickups_pouch_writes_the_large_get_the_native_song_does_not_name():
    """W34 for songs: the native (patched) song chain names no GetType (the engine's Small, its row Small); the
    pickup's own pouch member writes Large and its generated row is Large, the native row unchanged."""
    song = SONGS[0]
    changed = sarc.read(
        songs.patch_song_pack(sarc.write(song_pack(song)), song=song, effect_donor=sarc.write(heart_pack()))
    )
    members, _ = build_pack(song, changed, arrow_pack())
    pickup = songs.pickup_name(song)
    get_type, grant = pouch_get(members, pickup)
    assert pouch_get(changed, song)[0] is None  # the native song names none
    assert byml.same(get_type, LARGE)
    assert byml.same(byml.read(members[songs.pouch_member(pickup)])["GetType"], LARGE)  # written on the pickup alone
    assert grant == actor_packs.work_path(actor_packs.actor_member(song))
    rows = [{**row, "PouchGetType": "Small"} for row in pouch_actor_info()]
    out = rows_by_id(pickup_builder.patch_pouch_actor_info(byml.write(rows), [song], packs={song: members}))
    assert out[pickup]["PouchGetType"] == "Large"
    assert out[song]["PouchGetType"] == "Small"
    assert byml.write(out[song]) == byml.write(next(row for row in rows if row["__RowId"] == song))
    assert get_types_agree(get_type, out[pickup])


def test_a_pouch_get_that_disagrees_with_its_registry_row_is_refused():
    """The row is always Large (W34), so the disagreement is a pickup pouch member writing another get."""
    members, _ = build_pack(TIME, ocarina_members(TIME), ocarina_arrow_members())
    member = songs.pouch_member(pickup_builder.pickup_name(TIME))
    node = byml.read(members[member])
    node["GetType"] = U32(murmur3_32(b"Small"))
    members = {**members, member: byml.write(node)}
    rows = [{"__RowId": TIME, "PouchGetType": "Large"}]
    with pytest.raises(PatchError, match="disagree"):
        pickup_builder.patch_pouch_actor_info(byml.write(rows), [TIME], packs={TIME: members})


def test_a_large_get_item_whose_native_get_is_not_large_is_refused():
    item = hammer_pack()
    pouch = next(name for name in item if name.startswith("Component/PouchContentParam/Item_Hammer"))
    node = byml.read(item[pouch])
    node["GetType"] = U32(murmur3_32(b"Small"))
    with pytest.raises(PatchError, match="not the Large get"):
        build_pack(HAMMER, {**item, pouch: byml.write(node)})
    _, row = hammer_rows()
    with pytest.raises(PatchError, match="PouchGetType 'Small'"):
        pickup_builder.patch_pouch_actor_info(byml.write([{**row, "PouchGetType": "Small"}]), [HAMMER])


# ---------------------------------------------------------------------------------------------------------------
# 6.5 (spec 2.6): native floor actors stay; the builder makes none for them


def test_items_with_a_native_floor_actor_get_no_generated_actor():
    natives = [entry for entry in TABLE.items.values() if not entry.generated]
    assert {e.name for e in natives} >= {"Piece of Heart", "Heart Container", "Deku Shield", "Hylian Shield"}
    built = set(pickup_builder.generated_actors())
    for entry in natives:
        assert entry.actor not in built and not entry.world_actor.startswith(tokens.GENERATED_PREFIX)
        with pytest.raises(PatchError, match="native floor actor"):
            pickup_builder.options(entry.actor)
        with pytest.raises(PatchError, match="native floor actor"):
            pickup_builder.build("unused", [entry.actor])


# ---------------------------------------------------------------------------------------------------------------
# 6.6 (spec 2.7 as changed by W18): packs are chosen by settings, as today; an item no setting places gets none


def test_packs_follow_todays_settings_rules_and_an_unplaceable_item_gets_none():
    every_kind = ("Chest", "Gift", "Token", "BossHeart", "Freestanding", "Rupee")
    assert HAMMER not in ocarina_pickup.pickups_for(every_kind)  # not an ocarina: the single items have their own rule
    assert HAMMER not in getitem.SONG_MODELS
    assert pickup_builder.items_for(every_kind) == [BOOMERANG, HAMMER]
    assert pickup_builder.items_for(("Chest", "Token", "Gift")) == []  # no floor kind shuffled: nothing to build
    for kind in TABLE.location_types:
        assert "Megaton Hammer" in TABLE.palette(kind)
        assert pickup_builder.pickup_name(HAMMER) in TABLE.actors(kind)
    assert pickup_builder.pickup_name(HAMMER) in drops.PICKUPS


# ---------------------------------------------------------------------------------------------------------------
# 6.7 (A6.1): each per-item option keeps the old behaviour


def test_the_declared_options_are_the_old_per_item_behaviour_except_the_large_get_w34():
    item, song, ocarina = (TABLE.builders[name] for name in ("item", "song", "ocarina"))
    assert (item.animation, song.animation, ocarina.animation) == ("native", "ocarina", "ocarina")
    assert (item.pack, song.pack, ocarina.pack) == ("native", "song_get_effects", "native")
    assert (item.heaps, song.heaps, ocarina.heaps) == ("summed", "body", "body")
    assert (item.pouch_get_type, song.pouch_get_type, ocarina.pouch_get_type) == ("explicit", "large", "large")
    assert (item.large_get, song.large_get, ocarina.large_get) == (True, False, False)
    assert (item.pouch_row_dropped, song.pouch_row_dropped, ocarina.pouch_row_dropped) == (
        (),
        (),
        ("OcarinaTypeValue",),
    )
    assert (item.glow, song.glow, ocarina.glow) == ("light", "song", "light")
    assert (item.receipt, song.receipt, ocarina.receipt) == (False, False, True)


def test_ocarina_option_builds_the_animation_param_in_code():
    for ocarina in (FAIRY, TIME):
        members, copied = build_pack(ocarina, ocarina_members(ocarina), ocarina_arrow_members())
        animation = getitem.animation_member(pickup_builder.pickup_name(ocarina))
        assert members[animation] == getitem.animation_param(ocarina) and animation not in copied


def test_song_option_shows_the_ocarina_with_the_songs_own_effect_user_and_leaves_glow_and_static_to_the_song_step(
    tmp_path, zsdic_pack
):
    write_romfs(tmp_path, zsdic_pack, native_files())
    delivery = pickup_builder.build(tmp_path, SONGS)
    assert songs.ELINK not in delivery.changes and songs.STATIC not in delivery.changes and not delivery.receipt
    for song in SONGS:
        pack = sarc.read(delivery.new_files[getitem.pack_path(songs.pickup_name(song))].data)
        assert byml.read(pack[songs.elink_member(songs.pickup_name(song))]) == {"UserName": songs.user_name(song)}
        assert pack[getitem.animation_member(songs.pickup_name(song))] == getitem.animation_param(
            getitem.SONG_MODELS[song]
        )
        assert byml.same(pouch_get(pack, songs.pickup_name(song))[0], LARGE)  # W34: Large on every song pickup
    natives = native_files()[songs.POUCH_ACTOR_INFO]
    rows = rows_by_id(delivery.changes[songs.POUCH_ACTOR_INFO](natives))
    for song in SONGS:
        assert rows[songs.pickup_name(song)]["PouchGetType"] == "Large"
        assert rows[song] == rows_by_id(natives)[song]  # the native row is unchanged
    # The song step itself writes these packs through the builder: the same bytes and provenance.
    step = songs.build(tmp_path, pickups=True)
    assert {path: (f.data, dict(f.copied)) for path, f in step.new_files.items()} == {
        path: (f.data, dict(f.copied)) for path, f in delivery.new_files.items()
    }
    for path in (songs.GAME_ACTOR_INFO, songs.POUCH_ACTOR_INFO):
        native = native_files()[path]
        assert step.changes[path](native) == delivery.changes[path](native)


def test_ocarina_option_adds_the_receipt_and_the_light_glow_the_item_option_only_the_glow(tmp_path, zsdic_pack):
    files = native_files()  # its ActorInfo already holds both ocarinas' rows
    files[getitem.pack_path(songs.PICKUP_DONOR)] = sarc.write(ocarina_arrow_members())
    for ocarina in (FAIRY, TIME):
        files[getitem.pack_path(ocarina)] = sarc.write(ocarina_members(ocarina))
    files[songs.POUCH_ACTOR_INFO] = byml.write(
        by_id(
            [
                *byml.read(files[songs.POUCH_ACTOR_INFO]),
                {"__RowId": FAIRY, "PouchGetType": "Small", "OcarinaTypeValue": byml.I32(1)},
                {"__RowId": TIME, "PouchGetType": "Large", "OcarinaTypeValue": byml.I32(2)},
            ]
        )
    )
    write_romfs(tmp_path, zsdic_pack, files)
    delivery = pickup_builder.build(tmp_path, [TIME, FAIRY])
    assert delivery.receipt and songs.STATIC in delivery.changes
    users = elink.decode(delivery.changes[songs.ELINK](files[songs.ELINK])).user_names()
    glow = [pickup_builder.glow_user(FAIRY), pickup_builder.glow_user(TIME)]
    assert users[-2:] == glow  # in the old fixed order: Fairy, then Time
    pouch = rows_by_id(delivery.changes[songs.POUCH_ACTOR_INFO](files[songs.POUCH_ACTOR_INFO]))
    assert "OcarinaTypeValue" not in pouch[pickup_builder.pickup_name(FAIRY)]
    assert "OcarinaTypeValue" in pouch[FAIRY]
    assert songs.STATIC not in pickup_builder.build(tmp_path, [TIME], with_static=False).changes


def test_heaps_stay_the_bodys_for_songs_and_ocarinas_and_are_summed_for_single_items():
    rows = by_id([*song_actor_info(), hammer_rows()[0]])
    arrow = next(row for row in rows if row["__RowId"] == songs.PICKUP_DONOR)
    hammer = hammer_rows()[0]
    members, _ = build_pack(HAMMER, hammer_pack())
    out = rows_by_id(pickup_builder.patch_actor_info(byml.write(rows), [HAMMER], packs={HAMMER: members}))
    new = out[pickup_builder.pickup_name(HAMMER)]
    assert int(new["InstanceHeapSize"]) == int(arrow["InstanceHeapSize"]) + int(hammer["InstanceHeapSize"])
    assert int(new["PreActorRenderInfoHeapSize"]) == max(
        int(arrow["PreActorRenderInfoHeapSize"]), int(hammer["PreActorRenderInfoHeapSize"])
    )
    out = rows_by_id(pickup_builder.patch_actor_info(byml.write(song_actor_info()), [*SONGS, FAIRY, TIME]))
    for actor in (*SONGS, FAIRY, TIME):
        new = out[pickup_builder.pickup_name(actor)]
        for field in ("InstanceHeapSize", "PreActorRenderInfoHeapSize"):
            assert byml.same(new[field], arrow[field])


def test_every_pickup_writes_or_inherits_the_large_get_in_its_pouch_component():
    members, _ = build_pack(HAMMER, hammer_pack())
    own = byml.read(members[songs.pouch_member(pickup_builder.pickup_name(HAMMER))])
    assert byml.same(own["GetType"], LARGE)  # explicit: the item's own get
    members, _ = build_pack(FAIRY, ocarina_members(FAIRY), ocarina_arrow_members())
    own = byml.read(members[songs.pouch_member(pickup_builder.pickup_name(FAIRY))])
    assert byml.same(own["GetType"], LARGE)  # W34: written, the native chain names none
    members, _ = build_pack(TIME, ocarina_members(TIME), ocarina_arrow_members())
    own = byml.read(members[songs.pouch_member(pickup_builder.pickup_name(TIME))])
    assert "GetType" not in own  # inherited: its native parent is already Large
    assert byml.same(pouch_get(members, pickup_builder.pickup_name(TIME))[0], LARGE)


def test_an_unknown_option_value_is_refused_by_the_table():
    data = {
        "builders": {
            "item": {
                "animation": "guess",
                "pack": "native",
                "heaps": "summed",
                "pouch_get_type": "explicit",
                "large_get": True,
                "pouch_row_dropped": [],
                "glow": "light",
                "receipt": False,
            }
        }
    }
    with pytest.raises(PatchError, match="animation"):
        pickup_table.parse(data, source="<test>")
    data["builders"]["item"]["animation"] = "native"
    del data["builders"]["item"]["receipt"]
    with pytest.raises(PatchError, match="receipt"):
        pickup_table.parse(data, source="<test>")


# ---------------------------------------------------------------------------------------------------------------
# 6.8 (A6.2): Megaton Hammer is a table entry only


def test_megaton_hammer_is_a_generated_single_table_entry_admitted_at_the_floor_kinds():
    entry = TABLE.items["Megaton Hammer"]
    assert (entry.actor, entry.grant, entry.representation) == (HAMMER, "single", "generated")
    assert entry.world_actor == "Obj_Clawshot_Item_Hammer" and entry.builder == "item"
    assert set(entry.admitted) == set(TABLE.location_types) and entry.trial == {}
    assert pickup_builder.glow_user(HAMMER) == "Clawshot_Item_Hammer"


@pytest.mark.dump
def test_dump_megaton_hammer_pack_builds_from_the_dump_with_no_builder_change(romfs, tmp_path):
    delivery = pickup_builder.build(romfs, [HAMMER])
    pickup = pickup_builder.pickup_name(HAMMER)
    path = getitem.pack_path(pickup)
    out = tmp_path / "seed"
    write(Plan([], [], []), romfs, out, extra_changes=(delivery.changes,), new_files=delivery.new_files)
    dictionaries = zsdic.Dictionaries.from_romfs(romfs)

    def read(name):
        return dictionaries.decompress(name, (out / "romfs" / name).read_bytes())

    def dump(name):
        return dictionaries.decompress(name, (romfs / name).read_bytes())

    pack = sarc.read(read(path))
    file = delivery.new_files[path]
    assert pack == sarc.read(file.data)
    native = sarc.read(dump(getitem.pack_path(HAMMER)))
    for name, source in file.copied.items():
        assert pack[name] == sarc.read(dump(source))[name]
    components = actor_packs.closure([pack], pickup).components
    item_components = actor_packs.closure([native], HAMMER).components
    for key in ("ModelInfoRef", "AnimationRef"):
        assert components[key] == item_components[key] and file.copied[actor_packs.reference(components[key])] == (
            getitem.pack_path(HAMMER)
        )
    get_type, grant = pouch_get(pack, pickup)
    assert grant == actor_packs.work_path(actor_packs.actor_member(HAMMER)) and byml.same(get_type, LARGE)
    rows = {registry: rows_by_id(read(registry)) for registry in tokens.REGISTRIES}
    originals = {registry: rows_by_id(dump(registry)) for registry in tokens.REGISTRIES}
    pouch_row = rows[songs.POUCH_ACTOR_INFO][pickup]
    assert pouch_row["PouchGetType"] == "Large" and get_types_agree(get_type, pouch_row)
    for registry in tokens.REGISTRIES:
        for name, row in originals[registry].items():
            assert byml.write(rows[registry][name]) == byml.write(row)
    actor, original = rows[songs.ACTOR_INFO][pickup], originals[songs.ACTOR_INFO]
    heaps = {
        field: (int(original[songs.PICKUP_DONOR][field]), int(original[HAMMER][field]), int(actor[field]))
        for field in ("InstanceHeapSize", "PreActorRenderInfoHeapSize")
    }
    print("arrow, Hammer, pickup heaps:", heaps)
    assert heaps["InstanceHeapSize"][2] == heaps["InstanceHeapSize"][0] + heaps["InstanceHeapSize"][1]
    assert heaps["PreActorRenderInfoHeapSize"][2] == max(heaps["PreActorRenderInfoHeapSize"][:2])
    assert pickup_builder.glow_user(HAMMER) in elink.decode(read(songs.ELINK)).user_names()
    table = rstb.read(read(rstb.TABLE_PATH))
    assert table.get(path) == rstb.required_size(path, len(read(path)))


# ---------------------------------------------------------------------------------------------------------------
# The Boomerang, the first single item (ported from the removed tests/test_world_pickups.py)

BOOMERANG_PICKUP = pickup_builder.pickup_name(BOOMERANG)
BOOMERANG_PACK = getitem.pack_path(BOOMERANG_PICKUP)
ITEM_PARAM = actor_packs.actor_member(BOOMERANG)
PARAM = actor_packs.actor_member(BOOMERANG_PICKUP)
POUCH = songs.pouch_member(BOOMERANG_PICKUP)
LINK = songs.elink_member(BOOMERANG_PICKUP)
NATIVE = byml.read(boomerang_pack()[ITEM_PARAM])["Components"]
MODEL, ANIMATION, NATIVE_POUCH = (
    actor_packs.reference(NATIVE[key]) for key in ("ModelInfoRef", "AnimationRef", "PouchContentRef")
)
SHARED = "Component/Shared/Item_Boomerang.engine__component__Shared.bgyml"  # a synthetic model dependency


def boomerang_built(item: dict[str, bytes] | None = None, arrow: dict[str, bytes] | None = None):
    return build_pack(BOOMERANG, boomerang_pack() if item is None else item, arrow)


def boomerang_actor_row() -> dict:
    return next(row for row in token_actor_rows() if row["__RowId"] == BOOMERANG)


def boomerang_actor_info() -> list[dict]:
    """The songs' rows, the arrow's with a radius the Boomerang's differs from, and the Boomerang's."""
    rows = song_actor_info()
    for row in rows:
        if row["__RowId"] == songs.PICKUP_DONOR:
            row.update(CalcRadius=F32(45.0), ClassName="GameActor")
    return by_id([*rows, boomerang_actor_row()])


def arrow_param_pouch() -> str:
    return byml.read(arrow_members()[ARROW_PARAM])["Components"]["PouchContentRef"]


def test_the_boomerang_names_are_the_literal_ones():
    assert (BOOMERANG_PICKUP, pickup_builder.glow_user(BOOMERANG)) == (
        "Obj_Clawshot_Item_Boomerang",
        "Clawshot_Item_Boomerang",
    )
    assert pickup_builder.items_for(("Chest", "Freestanding")) == [BOOMERANG, HAMMER]


def test_pickup_is_the_arrow_body_pointing_at_the_native_boomerang():
    members, copied = boomerang_built()
    param = byml.read(members[PARAM])
    arrow = byml.read(arrow_members()[ARROW_PARAM])
    assert param["$parent"] == arrow["$parent"]
    expected = {k: v for k, v in arrow["Components"].items() if k not in songs.PICKUP_DROPPED}
    expected |= {
        "ActorNameRef": NATIVE["ActorNameRef"],
        "ModelInfoRef": NATIVE["ModelInfoRef"],
        "AnimationRef": NATIVE["AnimationRef"],
        "PouchContentRef": "?" + POUCH,
        "ELinkRef": "?" + LINK,
    }
    assert param["Components"] == expected  # the arrow body's AS, ASInfo and XLink; no SLink, Capture or GPT
    assert byml.read(members[LINK]) == {"UserName": "Clawshot_Item_Boomerang"}
    native = boomerang_pack()
    for member in (MODEL, ANIMATION, NATIVE_POUCH):  # the item's own model, animations and pouch, unchanged
        assert members[member] == native[member] and copied[member] == getitem.pack_path(BOOMERANG)
    for name, data in arrow_members().items():
        if name != ARROW_PARAM:
            assert members[name] == data and copied[name] == getitem.pack_path(songs.PICKUP_DONOR)
    assert set(members) - set(copied) == {PARAM, POUCH, LINK}
    # Nothing else of the inventory actor: neither its weapon table, get-pose ASInfo and physics base, nor its param.
    assert not (set(native) - {MODEL, ANIMATION, NATIVE_POUCH}) & set(members)


def test_the_boomerangs_get_is_large_and_the_grant_canonical_in_the_pack_and_the_registry():
    members, _ = boomerang_built()
    assert byml.same(
        byml.read(members[POUCH]),
        {
            "$parent": actor_packs.work_path(NATIVE_POUCH),
            "GetDemoOffsetPos": byml.read(arrow_members()[actor_packs.reference(arrow_param_pouch())])[
                "GetDemoOffsetPos"
            ],
            "GetType": LARGE,  # explicit and typed, not only inherited
            "PouchActor": actor_packs.work_path(ITEM_PARAM),
        },
    )
    resolved = actor_packs.resolve_node([members], POUCH, builtin=tokens.POUCH_DEFAULT)
    native = actor_packs.resolve_node([boomerang_pack()], NATIVE_POUCH, builtin=tokens.POUCH_DEFAULT)
    assert byml.same(resolved["GetType"], LARGE) and byml.same(native["GetType"], LARGE)
    assert {k: v for k, v in resolved.items() if k != "GetDemoOffsetPos"} == {
        k: v for k, v in native.items() if k != "GetDemoOffsetPos"
    }  # every other pouch field the item's own, its grant included
    components = actor_packs.closure([members], BOOMERANG_PICKUP).components
    assert tokens.pouch_grant(resolved, components) == actor_packs.work_path(ITEM_PARAM)
    assert tokens.canonical(components) == BOOMERANG

    rows = by_id(pouch_rows())
    out = rows_by_id(pickup_builder.patch_pouch_actor_info(byml.write(rows), [BOOMERANG]))
    item = next(row for row in rows if row["__RowId"] == BOOMERANG)
    assert byml.same(out[BOOMERANG_PICKUP], {**item, "PouchGetType": pickup_builder.LARGE, "__RowId": BOOMERANG_PICKUP})
    for native_row in rows:
        assert byml.write(out[native_row["__RowId"]]) == byml.write(native_row)
    assert pickup_builder.LARGE_GET_TYPE == LARGE


def test_members_the_item_side_reaches_are_copied_with_their_provenance():
    item = edit(boomerang_pack(), MODEL, MaterialRef="?" + SHARED)
    item[SHARED] = byml.write({"Material": "Item_Boomerang"})
    members, copied = boomerang_built(item)
    assert members[SHARED] == item[SHARED] and copied[SHARED] == getitem.pack_path(BOOMERANG)
    # One the arrow's pack holds with the same bytes stays the arrow's copy.
    arrow = {**arrow_members(), SHARED: item[SHARED]}
    members, copied = boomerang_built(item, arrow)
    assert members[SHARED] == item[SHARED] and copied[SHARED] == getitem.pack_path(songs.PICKUP_DONOR)
    # One it holds with other bytes is refused rather than silently replaced.
    with pytest.raises(PatchError, match="differs from Obj_Arrow_Fire"):
        boomerang_built(item, {**arrow_members(), SHARED: byml.write({"Material": "Item_Arrow_Fire"})})


ARROW_ITEM = actor_packs.work_path(actor_packs.actor_member("Item_Arrow_Fire"))
ARROW_NAME = "?ActorSystem/ActorName/Item_Arrow_Fire.engine__actor__ActorName.bgyml"
REFUSALS = [
    (lambda m: edit(m, NATIVE_POUCH, GetType=U32(murmur3_32(b"Small"))), "not the Large get"),
    (lambda m: edit(m, NATIVE_POUCH, IsBundle=True), "bundle"),
    (lambda m: edit(m, NATIVE_POUCH, PouchActor=ARROW_ITEM), "grants"),
    (lambda m: edit(m, ITEM_PARAM, ASRef="?AS/Pouch_Longshot.root.asb"), "animation set"),
    (lambda m: edit(m, ITEM_PARAM, AnimationRef=None), "no AnimationRef"),
    (lambda m: edit(m, ITEM_PARAM, ActorNameRef=ARROW_NAME), "not its own"),
    (lambda m: {k: v for k, v in m.items() if k != MODEL}, "is not a member of its pack"),
    (lambda m: {k: v for k, v in m.items() if k != ITEM_PARAM}, "the pack has no"),
]


@pytest.mark.parametrize(("change", "message"), REFUSALS)
def test_an_item_that_is_not_a_single_canonical_large_grant_on_the_arrow_body_is_refused(change, message):
    with pytest.raises(PatchError, match=message):
        boomerang_built(change(boomerang_pack()))


def test_an_item_without_a_world_pickup_or_a_broken_arrow_is_refused():
    with pytest.raises(PatchError, match="no world pickup"):
        pickup_builder.pickup_pack("Item_Bow", arrow=sarc.write(arrow_members()), item_pack=sarc.write({}))
    arrow = {k: v for k, v in arrow_members().items() if k != ARROW_PARAM}
    with pytest.raises(PatchError, match="Obj_Arrow_Fire"):
        boomerang_built(arrow=arrow)


def test_actor_info_row_reserves_both_heaps_and_shows_the_native_item():
    rows = boomerang_actor_info()
    out = rows_by_id(
        pickup_builder.patch_actor_info(byml.write(rows), [BOOMERANG], packs={BOOMERANG: boomerang_built()[0]})
    )
    before = {row["__RowId"]: row for row in rows}
    arrow, native, new = before[songs.PICKUP_DONOR], before[BOOMERANG], out[BOOMERANG_PICKUP]
    for field in (*getitem.MODEL_FIELDS, "AnimationResources"):
        assert byml.same(new[field], native[field])
    assert new["ActorName"] == BOOMERANG and new["ELinkUserName"] == "Clawshot_Item_Boomerang"
    assert "SLinkUserName" not in new
    assert byml.same(new["InstanceHeapSize"], I32(int(arrow["InstanceHeapSize"]) + int(native["InstanceHeapSize"])))
    assert byml.same(new["PreActorRenderInfoHeapSize"], I32(29192))  # the Boomerang's, above the arrow's 200
    assert byml.same(new["CalcRadius"], F32(45.0))  # the arrow body's, not the Boomerang's 40
    shown = {*getitem.MODEL_FIELDS, "AnimationResources", "ActorName", "ELinkUserName", "SLinkUserName"}
    heaps = {"InstanceHeapSize", "PreActorRenderInfoHeapSize", "__RowId"}
    assert {k: v for k, v in new.items() if k not in shown | heaps} == {
        k: v for k, v in arrow.items() if k not in shown | heaps
    }  # every other field the arrow body's
    for name, row in before.items():
        assert byml.write(out[name]) == byml.write(row)


def test_actor_info_row_must_agree_with_its_pack():
    rows = boomerang_actor_info()
    for row in rows:
        if row["__RowId"] == BOOMERANG:
            row["AnimationResources"] = [{"ModelProjectName": "Item_Arrow_Fire_Animation"}]
    with pytest.raises(PatchError, match="disagrees"):
        pickup_builder.patch_actor_info(byml.write(rows), [BOOMERANG], packs={BOOMERANG: boomerang_built()[0]})


def test_game_actor_info_row_is_the_arrows_and_native_rows_stay():
    rows = by_id(
        [{"IsRespawn": True, "MainRigidBodyLayer": "Object", "__RowId": "Obj_Arrow_Fire"}, {"__RowId": BOOMERANG}]
    )
    out = rows_by_id(pickup_builder.patch_game_actor_info(byml.write(rows), [BOOMERANG]))
    assert out[BOOMERANG_PICKUP] == {"IsRespawn": True, "MainRigidBodyLayer": "Object", "__RowId": BOOMERANG_PICKUP}
    for row in rows:
        assert byml.write(out[row["__RowId"]]) == byml.write(row)


def test_a_native_boomerang_whose_registry_get_is_not_large_is_refused():
    rows = by_id(pouch_rows())
    for row in rows:
        if row["__RowId"] == BOOMERANG:
            row["PouchGetType"] = "Small"
    with pytest.raises(PatchError, match="PouchGetType 'Small'"):
        pickup_builder.patch_pouch_actor_info(byml.write(rows), [BOOMERANG])


@pytest.mark.parametrize(
    "patch",
    [
        lambda data: pickup_builder.patch_actor_info(data, [BOOMERANG], packs={BOOMERANG: boomerang_built()[0]}),
        lambda data: pickup_builder.patch_game_actor_info(data, [BOOMERANG]),
        lambda data: pickup_builder.patch_pouch_actor_info(data, [BOOMERANG]),
    ],
    ids=["actor", "game", "pouch"],
)
def test_a_table_already_holding_the_boomerang_pickup_is_refused(patch):
    item = {**boomerang_actor_row(), **next(row for row in pouch_rows() if row["__RowId"] == BOOMERANG)}
    rows = by_id(
        [*(row for row in boomerang_actor_info() if row["__RowId"] != BOOMERANG), item, {"__RowId": BOOMERANG_PICKUP}]
    )
    with pytest.raises(PatchError, match=BOOMERANG_PICKUP):
        patch(byml.write(rows))


def test_the_boomerangs_glow_is_the_ocarina_pickups_own():
    effects = songs.load_effects()
    native = build_table(HEART_USERS)
    ocarinas = [FAIRY, TIME]
    with_ocarinas = pickup_builder.patch_elink(native, ocarinas, effects=effects)
    table = elink.decode(pickup_builder.patch_elink(with_ocarinas, [BOOMERANG], effects=effects))
    user, time = pickup_builder.glow_user(BOOMERANG), pickup_builder.glow_user(TIME)
    assert sorted(table.user_names()) == sorted(
        [*elink.decode(native).user_names(), *map(pickup_builder.glow_user, ocarinas), user]
    )
    assert users_snapshot(table, [user])[user] == users_snapshot(table, [time])[time]
    with pytest.raises(PatchError, match="already has the user"):
        pickup_builder.patch_elink(
            pickup_builder.patch_elink(native, [BOOMERANG], effects=effects), [BOOMERANG], effects=effects
        )


def boomerang_romfs_files() -> dict[str, bytes]:
    """The songs' synthetic romfs with the Boomerang's pack and rows."""
    files = native_files()
    files[getitem.pack_path(songs.PICKUP_DONOR)] = sarc.write(arrow_members())
    files[getitem.pack_path(BOOMERANG)] = sarc.write(boomerang_pack())
    files[songs.ACTOR_INFO] = byml.write(by_id([*byml.read(files[songs.ACTOR_INFO]), boomerang_actor_row()]))
    item_row = next(row for row in pouch_rows() if row["__RowId"] == BOOMERANG)
    files[songs.POUCH_ACTOR_INFO] = byml.write(by_id([*byml.read(files[songs.POUCH_ACTOR_INFO]), item_row]))
    return files


def test_build_composes_with_the_song_step_and_leaves_static_to_it(tmp_path, zsdic_pack):
    files = boomerang_romfs_files()
    write_romfs(tmp_path, zsdic_pack, files)
    song = songs.build(tmp_path, pickups=True)
    world = pickup_builder.build(tmp_path, [BOOMERANG], with_static=False)
    tables = (pickup_builder.ACTOR_INFO, pickup_builder.GAME_ACTOR_INFO, pickup_builder.POUCH_ACTOR_INFO)
    members, copied = boomerang_built()
    assert sarc.read(world.new_files[BOOMERANG_PACK].data) == members
    assert dict(world.new_files[BOOMERANG_PACK].copied) == copied
    for path in (*tables, songs.ELINK):
        data = files[path]
        for step in (song.changes, world.changes):
            data = step[path](data)
        if path == songs.ELINK:
            users = set(elink.decode(data).user_names())
            assert {pickup_builder.glow_user(BOOMERANG), *map(songs.user_name, getitem.SONG_MODELS)} <= users
            continue
        ids = list(rows_by_id(data))
        assert ids == sorted(ids, key=str.encode) and BOOMERANG_PICKUP in ids
        assert {songs.pickup_name(song) for song in getitem.SONG_MODELS} <= set(ids)
    # Alone, the step grows static with the light its glow plays; after the song step it would clone it twice.
    alone = pickup_builder.build(tmp_path, [BOOMERANG])
    grown = alone.changes[songs.STATIC](files[songs.STATIC])
    assert songs.LIGHT in vfx.effect_names(byml.read(grown)["PtclBin"].data)
    with pytest.raises(PatchError, match="already exists"):
        alone.changes[songs.STATIC](song.changes[songs.STATIC](files[songs.STATIC]))


def test_build_reads_exactly_its_native_inputs_and_refuses_an_existing_pack(tmp_path, zsdic_pack):
    inputs = pickup_builder.native_inputs([BOOMERANG])
    keep = {path.removesuffix(".zs") for path in inputs}
    write_romfs(
        tmp_path, zsdic_pack, {k: v for k, v in boomerang_romfs_files().items() if k.removesuffix(".zs") in keep}
    )
    file = pickup_builder.build(tmp_path, [BOOMERANG]).new_files[BOOMERANG_PACK]
    members = sarc.read(file.data)
    components = actor_packs.closure([members], BOOMERANG_PICKUP).components
    pouch = actor_packs.resolve_node(
        [members], actor_packs.reference(components["PouchContentRef"]), builtin=tokens.POUCH_DEFAULT
    )
    assert tokens.pouch_grant(pouch, components) == actor_packs.work_path(ITEM_PARAM)
    assert byml.same(pouch["GetType"], LARGE)
    write_romfs(tmp_path, zsdic_pack, {BOOMERANG_PACK: sarc.write({})})
    with pytest.raises(PatchError, match="already has"):
        pickup_builder.build(tmp_path, [BOOMERANG])


@pytest.mark.dump
def test_dump_boomerang_pickup_writes_with_the_ocarina_pickups(romfs, tmp_path):
    ocarinas = pickup_builder.build(romfs, ocarina_pickup.PICKUPS, with_static=False)
    world = pickup_builder.build(romfs, [BOOMERANG], with_static=False)
    out = tmp_path / "seed"
    write(
        Plan([], [], []),
        romfs,
        out,
        extra_changes=(ocarinas.changes, world.changes),
        new_files={**ocarinas.new_files, **world.new_files},
    )
    dictionaries = zsdic.Dictionaries.from_romfs(romfs)

    def read(path):
        return dictionaries.decompress(path, (out / "romfs" / path).read_bytes())

    def dump(path):
        return dictionaries.decompress(path, (romfs / path).read_bytes())

    pack = sarc.read(read(BOOMERANG_PACK))
    assert pack == sarc.read(world.new_files[BOOMERANG_PACK].data)
    components = actor_packs.closure([pack], BOOMERANG_PICKUP).components
    arrow = actor_packs.closure([sarc.read(dump(getitem.pack_path(songs.PICKUP_DONOR)))], songs.PICKUP_DONOR)
    for key in ("ASRef", "ASInfoRef", "PhysicsRef", "AIInfoRef"):  # the arrow's body and floor spin
        assert components[key] == arrow.components[key]
    native = sarc.read(dump(getitem.pack_path(BOOMERANG)))
    model = byml.read(pack[actor_packs.reference(components["ModelInfoRef"])])
    animations = byml.read(pack[actor_packs.reference(components["AnimationRef"])])["AnimationResources"]
    for name in (
        f"Model/{model['ModelProjectName']}.{model['FmdbName']}.bfres.zs",
        *(f"Model/{entry['ModelProjectName']}.anim.bfres.zs" for entry in animations),
        getitem.ANIMATION_SET + ".zs",
    ):
        assert (romfs / name).is_file(), name
    table = rstb.read(read(rstb.TABLE_PATH))
    for name, source in world.new_files[BOOMERANG_PACK].copied.items():
        assert table.get(name) is not None and pack[name] == sarc.read(dump(source))[name]
        if source == getitem.pack_path(BOOMERANG):
            assert pack[name] == native[name]
    assert table.get(BOOMERANG_PACK) == rstb.required_size(BOOMERANG_PACK, len(read(BOOMERANG_PACK)))
    for registry in tokens.REGISTRIES:
        rows, originals = rows_by_id(read(registry)), rows_by_id(dump(registry))
        assert list(rows) == sorted(rows, key=str.encode) and BOOMERANG_PICKUP in rows
        for name, row in originals.items():
            assert byml.write(rows[name]) == byml.write(row)
    actor, original = (
        rows_by_id(read(pickup_builder.ACTOR_INFO)),
        rows_by_id(dump(pickup_builder.ACTOR_INFO)),
    )
    heaps = {
        field: (
            int(original[songs.PICKUP_DONOR][field]),
            int(original[BOOMERANG][field]),
            int(actor[BOOMERANG_PICKUP][field]),
        )
        for field in ("InstanceHeapSize", "PreActorRenderInfoHeapSize")
    }
    print("arrow, Boomerang, pickup heaps:", heaps)
    assert heaps["InstanceHeapSize"][2] == heaps["InstanceHeapSize"][0] + heaps["InstanceHeapSize"][1]
    assert heaps["PreActorRenderInfoHeapSize"][2] == max(heaps["PreActorRenderInfoHeapSize"][:2])
    assert rows_by_id(read(pickup_builder.POUCH_ACTOR_INFO))[BOOMERANG_PICKUP]["PouchGetType"] == pickup_builder.LARGE
    users = set(elink.decode(read(songs.ELINK)).user_names())
    assert {pickup_builder.glow_user(BOOMERANG), *map(pickup_builder.glow_user, ocarina_pickup.PICKUPS)} <= users


# ---------------------------------------------------------------------------------------------------------------
# W18 for single items: their packs follow the settings, where the table admits (or trials) them


def test_other_items_are_built_by_settings_where_the_table_admits_or_trials_them(monkeypatch):
    every = tuple(TABLE.location_types)
    assert pickup_builder.items_for(("Chest", "Freestanding")) == [BOOMERANG, HAMMER]
    assert pickup_builder.items_for(("Chest", "Rupee", "BossHeart")) == [BOOMERANG, HAMMER]
    assert pickup_builder.items_for(("Chest", "Token", "Gift")) == []
    assert not {FAIRY, TIME, *getitem.SONG_MODELS} & set(pickup_builder.items_for(every))  # own rules
    # The parser still understands a trial: a synthetic table with the Boomerang on trial at Freestanding only and
    # the Hammer admitted at Rupee only.
    data = tomllib.loads(pickup_table.TABLE_TOML.read_text(encoding="utf-8"))
    boomerang, hammer = data["items"]["Boomerang"], data["items"]["Megaton Hammer"]
    boomerang["trial"] = {"Freestanding": "a trial row (synthetic evidence for a test)"}
    boomerang["admitted"] = {}
    hammer["admitted"] = {"Rupee": "a played row (synthetic evidence for a test)"}
    synthetic = pickup_table.parse(data, source="<test>")
    monkeypatch.setattr(pickup_table, "table", lambda: synthetic)
    assert pickup_builder.items_for(("Chest", "Freestanding")) == []  # a trial is not built for a public seed
    assert pickup_builder.items_for(("Chest", "Freestanding"), trial=True) == [BOOMERANG]
    assert pickup_builder.items_for(("Chest", "Rupee", "BossHeart", "Token", "Gift"), trial=True) == [HAMMER]
    assert pickup_builder.items_for(("Chest", "Rupee")) == [HAMMER]
    assert pickup_builder.items_for(("Chest", "BossHeart")) == []
    assert pickup_builder.items_for(("Chest", "Freestanding", "Rupee"), trial=True) == [BOOMERANG, HAMMER]


def test_the_songs_and_ocarinas_own_rows_get_the_large_get_and_nothing_else_changes():
    """W35: the game reads the granted item's own row (played, WP-B2b), so that row is Large in every seed."""
    assert pickup_builder.large_get_actors() == [
        e.actor for e in TABLE.items.values() if e.actor in {FAIRY, TIME, *SONGS}
    ]
    rows = [
        {"__RowId": BOOMERANG, "PouchGetType": "Large"},
        {"__RowId": "Item_Arrow_Fire", "PouchGetType": "Small"},
        {"__RowId": FAIRY, "PouchGetType": "Small", "OcarinaTypeValue": byml.I32(1)},
        {"__RowId": TIME, "PouchGetType": "Large", "OcarinaTypeValue": byml.I32(2)},
        *({"__RowId": song, "PouchGetType": "Small", "PouchSpecialDeal": "Melody"} for song in SONGS),
    ]
    rows.sort(key=lambda r: r["__RowId"].encode())
    out = rows_by_id(pickup_builder.patch_large_gets(byml.write(rows)))
    assert list(out) == [r["__RowId"] for r in rows]
    for row in rows:
        expected = {**row, "PouchGetType": "Large"} if row["__RowId"] in {FAIRY, TIME, *SONGS} else row
        assert byml.write(out[row["__RowId"]]) == byml.write(expected)
    assert pickup_builder.large_get_changes() == {pickup_builder.POUCH_ACTOR_INFO: pickup_builder.patch_large_gets}
    with pytest.raises(PatchError, match="no row"):
        pickup_builder.patch_large_gets(byml.write([r for r in rows if r["__RowId"] != FAIRY]))
