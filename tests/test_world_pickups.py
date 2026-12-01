"""The generated world pickups (``patch/world_pickups.py``, plans/rounds/r25-world-pickups.md) on synthetic packs and
tables built in code (hard rule 1): the Boomerang on ``Obj_Arrow_Fire``'s pickup body, its canonical grant and Large
get in both representations, native rows unchanged, its copied closure, and what the factory refuses."""

import pytest
from synthetic_effects import HEART_USERS, build_table
from test_songs import actor_info as song_actor_info
from test_songs import arrow_pack, native_files, users_snapshot, write_romfs
from test_tokens import actor_rows as token_actor_rows
from test_tokens import boomerang_pack, pouch_rows

from clawshot.formats import byml, elink, rstb, sarc, vfx, zsdic
from clawshot.formats.byml import F32, I32, U32
from clawshot.patch import actor_packs, getitem, ocarina_pickup, songs, tokens, world_pickups
from clawshot.patch.plan import PatchError, Plan
from clawshot.patch.write import write
from clawshot.save import murmur3_32

ITEM = world_pickups.ITEM
PICKUP = world_pickups.PICKUPS[ITEM]
PICKUP_PACK = getitem.pack_path(PICKUP)
ARROW_PARAM = actor_packs.actor_member(songs.PICKUP_DONOR)
ITEM_PARAM = actor_packs.actor_member(ITEM)
PARAM = actor_packs.actor_member(PICKUP)
POUCH = songs.pouch_member(PICKUP)
LINK = songs.elink_member(PICKUP)
NATIVE = byml.read(boomerang_pack()[ITEM_PARAM])["Components"]
MODEL, ANIMATION, NATIVE_POUCH = (
    actor_packs.reference(NATIVE[key]) for key in ("ModelInfoRef", "AnimationRef", "PouchContentRef")
)
LARGE = U32(murmur3_32(b"Large"))
SHARED = "Component/Shared/Item_Boomerang.engine__component__Shared.bgyml"  # a synthetic model dependency


def rows_by_id(data: bytes) -> dict[str, dict]:
    return {row["__RowId"]: row for row in byml.read(data)}


def by_id(rows: list[dict]) -> list[dict]:
    return sorted(rows, key=lambda row: row["__RowId"].encode())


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


def built(item: dict[str, bytes] | None = None, arrow: dict[str, bytes] | None = None):
    file = world_pickups.pickup_pack(
        ITEM,
        arrow=sarc.write(arrow_members() if arrow is None else arrow),
        item_pack=sarc.write(boomerang_pack() if item is None else item),
    )
    return sarc.read(file.data), dict(file.copied)


def boomerang_actor_row() -> dict:
    return next(row for row in token_actor_rows() if row["__RowId"] == ITEM)


def actor_info() -> list[dict]:
    """The songs' rows, the arrow's with a radius the Boomerang's differs from, and the Boomerang's."""
    rows = song_actor_info()
    for row in rows:
        if row["__RowId"] == songs.PICKUP_DONOR:
            row.update(CalcRadius=F32(45.0), ClassName="GameActor")
    return by_id([*rows, boomerang_actor_row()])


# ---------------------------------------------------------------------------------------------------------------
# The pack


def test_pickup_is_the_arrow_body_pointing_at_the_native_boomerang():
    members, copied = built()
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
    assert byml.read(members[LINK]) == {"UserName": world_pickups.USERS[ITEM]}
    native = boomerang_pack()
    for member in (MODEL, ANIMATION, NATIVE_POUCH):  # the item's own model, animations and pouch, unchanged
        assert members[member] == native[member] and copied[member] == getitem.pack_path(ITEM)
    for name, data in arrow_members().items():
        if name != ARROW_PARAM:
            assert members[name] == data and copied[name] == getitem.pack_path(songs.PICKUP_DONOR)
    assert set(members) - set(copied) == {PARAM, POUCH, LINK}
    # Nothing else of the inventory actor: neither its weapon table, get-pose ASInfo and physics base, nor its param.
    assert not (set(native) - {MODEL, ANIMATION, NATIVE_POUCH}) & set(members)


def test_the_get_is_large_and_the_grant_canonical_in_the_pack_and_the_registry():
    members, _ = built()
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
    components = actor_packs.closure([members], PICKUP).components
    assert tokens.pouch_grant(resolved, components) == actor_packs.work_path(ITEM_PARAM)
    assert tokens.canonical(components) == ITEM

    rows = by_id(pouch_rows())
    out = rows_by_id(world_pickups.patch_pouch_actor_info(byml.write(rows)))
    item = next(row for row in rows if row["__RowId"] == ITEM)
    assert byml.same(out[PICKUP], {**item, "PouchGetType": world_pickups.LARGE, "__RowId": PICKUP})
    for native_row in rows:
        assert byml.write(out[native_row["__RowId"]]) == byml.write(native_row)


def arrow_param_pouch() -> str:
    return byml.read(arrow_members()[ARROW_PARAM])["Components"]["PouchContentRef"]


def test_members_the_item_side_reaches_are_copied_with_their_provenance():
    item = edit(boomerang_pack(), MODEL, MaterialRef="?" + SHARED)
    item[SHARED] = byml.write({"Material": "Item_Boomerang"})
    members, copied = built(item)
    assert members[SHARED] == item[SHARED] and copied[SHARED] == getitem.pack_path(ITEM)
    # One the arrow's pack holds with the same bytes stays the arrow's copy.
    arrow = {**arrow_members(), SHARED: item[SHARED]}
    members, copied = built(item, arrow)
    assert members[SHARED] == item[SHARED] and copied[SHARED] == getitem.pack_path(songs.PICKUP_DONOR)
    # One it holds with other bytes is refused rather than silently replaced.
    with pytest.raises(PatchError, match="differs from Obj_Arrow_Fire"):
        built(item, {**arrow_members(), SHARED: byml.write({"Material": "Item_Arrow_Fire"})})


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
        built(change(boomerang_pack()))


def test_an_item_without_a_world_pickup_or_a_broken_arrow_is_refused():
    with pytest.raises(PatchError, match="no world pickup"):
        world_pickups.pickup_pack("Item_Hammer", arrow=sarc.write(arrow_members()), item_pack=sarc.write({}))
    arrow = {k: v for k, v in arrow_members().items() if k != ARROW_PARAM}
    with pytest.raises(PatchError, match="Obj_Arrow_Fire"):
        built(arrow=arrow)


# ---------------------------------------------------------------------------------------------------------------
# The rows


def test_actor_info_row_reserves_both_heaps_and_shows_the_native_item():
    rows = actor_info()
    out = rows_by_id(world_pickups.patch_actor_info(byml.write(rows), {ITEM: built()[0]}))
    before = {row["__RowId"]: row for row in rows}
    arrow, native, new = before[songs.PICKUP_DONOR], before[ITEM], out[PICKUP]
    for field in (*getitem.MODEL_FIELDS, "AnimationResources"):
        assert byml.same(new[field], native[field])
    assert new["ActorName"] == ITEM and new["ELinkUserName"] == world_pickups.USERS[ITEM]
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
    rows = actor_info()
    for row in rows:
        if row["__RowId"] == ITEM:
            row["AnimationResources"] = [{"ModelProjectName": "Item_Arrow_Fire_Animation"}]
    with pytest.raises(PatchError, match="disagrees"):
        world_pickups.patch_actor_info(byml.write(rows), {ITEM: built()[0]})


def test_game_actor_info_row_is_the_arrows_and_native_rows_stay():
    rows = by_id([{"IsRespawn": True, "MainRigidBodyLayer": "Object", "__RowId": "Obj_Arrow_Fire"}, {"__RowId": ITEM}])
    out = rows_by_id(world_pickups.patch_game_actor_info(byml.write(rows)))
    assert out[PICKUP] == {"IsRespawn": True, "MainRigidBodyLayer": "Object", "__RowId": PICKUP}
    for row in rows:
        assert byml.write(out[row["__RowId"]]) == byml.write(row)


def test_a_native_item_whose_registry_get_is_not_large_is_refused():
    rows = by_id(pouch_rows())
    for row in rows:
        if row["__RowId"] == ITEM:
            row["PouchGetType"] = "Small"
    with pytest.raises(PatchError, match="PouchGetType 'Small'"):
        world_pickups.patch_pouch_actor_info(byml.write(rows))


@pytest.mark.parametrize(
    "patch",
    [
        lambda data: world_pickups.patch_actor_info(data, {ITEM: built()[0]}),
        world_pickups.patch_game_actor_info,
        world_pickups.patch_pouch_actor_info,
    ],
)
def test_a_table_already_holding_the_pickup_is_refused(patch):
    item = {**boomerang_actor_row(), **next(row for row in pouch_rows() if row["__RowId"] == ITEM)}
    rows = by_id([*(row for row in actor_info() if row["__RowId"] != ITEM), item, {"__RowId": PICKUP}])
    with pytest.raises(PatchError, match=PICKUP):
        patch(byml.write(rows))


def test_the_glow_is_the_ocarina_pickups_own():
    effects = songs.load_effects()
    native = build_table(HEART_USERS)
    table = elink.decode(
        world_pickups.patch_elink(ocarina_pickup.patch_elink(native, effects=effects), effects=effects)
    )
    user, time = world_pickups.USERS[ITEM], ocarina_pickup.USERS[getitem.TIME]
    assert sorted(table.user_names()) == sorted(
        [*elink.decode(native).user_names(), *ocarina_pickup.USERS.values(), user]
    )
    assert users_snapshot(table, [user])[user] == users_snapshot(table, [time])[time]
    with pytest.raises(PatchError, match="already has the user"):
        world_pickups.patch_elink(world_pickups.patch_elink(native, effects=effects), effects=effects)


# ---------------------------------------------------------------------------------------------------------------
# The step


def romfs_files() -> dict[str, bytes]:
    """The songs' synthetic romfs with the Boomerang's pack and rows."""
    files = native_files()
    files[getitem.pack_path(songs.PICKUP_DONOR)] = sarc.write(arrow_members())
    files[getitem.pack_path(ITEM)] = sarc.write(boomerang_pack())
    files[songs.ACTOR_INFO] = byml.write(by_id([*byml.read(files[songs.ACTOR_INFO]), boomerang_actor_row()]))
    item_row = next(row for row in pouch_rows() if row["__RowId"] == ITEM)
    files[songs.POUCH_ACTOR_INFO] = byml.write(by_id([*byml.read(files[songs.POUCH_ACTOR_INFO]), item_row]))
    return files


def test_build_composes_with_the_song_step_and_leaves_static_to_it(tmp_path, zsdic_pack):
    files = romfs_files()
    write_romfs(tmp_path, zsdic_pack, files)
    song = songs.build(tmp_path, pickups=True)
    world = world_pickups.build(tmp_path, with_static=False)
    tables = (world_pickups.ACTOR_INFO, world_pickups.GAME_ACTOR_INFO, world_pickups.POUCH_ACTOR_INFO)
    members, copied = built()
    assert sarc.read(world.new_files[PICKUP_PACK].data) == members
    assert dict(world.new_files[PICKUP_PACK].copied) == copied
    for path in (*tables, songs.ELINK):
        data = files[path]
        for step in (song.changes, world.changes):
            data = step[path](data)
        if path == songs.ELINK:
            users = set(elink.decode(data).user_names())
            assert {world_pickups.USERS[ITEM], *map(songs.user_name, getitem.SONG_MODELS)} <= users
            continue
        ids = list(rows_by_id(data))
        assert ids == sorted(ids, key=str.encode) and PICKUP in ids
        assert {songs.pickup_name(song) for song in getitem.SONG_MODELS} <= set(ids)
    # Alone, the step grows static with the light its glow plays; after the song step it would clone it twice.
    alone = world_pickups.build(tmp_path)
    grown = alone.changes[songs.STATIC](files[songs.STATIC])
    assert songs.LIGHT in vfx.effect_names(byml.read(grown)["PtclBin"].data)
    with pytest.raises(PatchError, match="already exists"):
        alone.changes[songs.STATIC](song.changes[songs.STATIC](files[songs.STATIC]))


def test_build_reads_exactly_its_native_inputs_and_refuses_an_existing_pack(tmp_path, zsdic_pack):
    inputs = world_pickups.native_inputs()
    keep = {path.removesuffix(".zs") for path in inputs}
    write_romfs(tmp_path, zsdic_pack, {k: v for k, v in romfs_files().items() if k.removesuffix(".zs") in keep})
    file = world_pickups.build(tmp_path).new_files[PICKUP_PACK]
    members = sarc.read(file.data)
    components = actor_packs.closure([members], PICKUP).components
    pouch = actor_packs.resolve_node(
        [members], actor_packs.reference(components["PouchContentRef"]), builtin=tokens.POUCH_DEFAULT
    )
    assert tokens.pouch_grant(pouch, components) == actor_packs.work_path(ITEM_PARAM)
    assert byml.same(pouch["GetType"], LARGE)
    write_romfs(tmp_path, zsdic_pack, {PICKUP_PACK: sarc.write({})})
    with pytest.raises(PatchError, match="already has"):
        world_pickups.build(tmp_path)


@pytest.mark.dump
def test_dump_boomerang_pickup_writes_with_the_ocarina_pickups(romfs, tmp_path):
    ocarinas = ocarina_pickup.build(romfs, ocarina_pickup.PICKUPS)
    world = world_pickups.build(romfs, with_static=False)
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

    pack = sarc.read(read(PICKUP_PACK))
    assert pack == sarc.read(world.new_files[PICKUP_PACK].data)
    components = actor_packs.closure([pack], PICKUP).components
    arrow = actor_packs.closure([sarc.read(dump(getitem.pack_path(songs.PICKUP_DONOR)))], songs.PICKUP_DONOR)
    for key in ("ASRef", "ASInfoRef", "PhysicsRef", "AIInfoRef"):  # the arrow's body and floor spin
        assert components[key] == arrow.components[key]
    native = sarc.read(dump(getitem.pack_path(ITEM)))
    model = byml.read(pack[actor_packs.reference(components["ModelInfoRef"])])
    animations = byml.read(pack[actor_packs.reference(components["AnimationRef"])])["AnimationResources"]
    for name in (
        f"Model/{model['ModelProjectName']}.{model['FmdbName']}.bfres.zs",
        *(f"Model/{entry['ModelProjectName']}.anim.bfres.zs" for entry in animations),
        getitem.ANIMATION_SET + ".zs",
    ):
        assert (romfs / name).is_file(), name
    table = rstb.read(read(rstb.TABLE_PATH))
    for name, source in world.new_files[PICKUP_PACK].copied.items():
        assert table.get(name) is not None and pack[name] == sarc.read(dump(source))[name]
        if source == getitem.pack_path(ITEM):
            assert pack[name] == native[name]
    assert table.get(PICKUP_PACK) == rstb.required_size(PICKUP_PACK, len(read(PICKUP_PACK)))
    for registry in tokens.REGISTRIES:
        rows, originals = rows_by_id(read(registry)), rows_by_id(dump(registry))
        assert list(rows) == sorted(rows, key=str.encode) and PICKUP in rows
        for name, row in originals.items():
            assert byml.write(rows[name]) == byml.write(row)
    actor, original = rows_by_id(read(world_pickups.ACTOR_INFO)), rows_by_id(dump(world_pickups.ACTOR_INFO))
    heaps = {
        field: (int(original[songs.PICKUP_DONOR][field]), int(original[ITEM][field]), int(actor[PICKUP][field]))
        for field in ("InstanceHeapSize", "PreActorRenderInfoHeapSize")
    }
    print("arrow, Boomerang, pickup heaps:", heaps)
    assert heaps["InstanceHeapSize"][2] == heaps["InstanceHeapSize"][0] + heaps["InstanceHeapSize"][1]
    assert heaps["PreActorRenderInfoHeapSize"][2] == max(heaps["PreActorRenderInfoHeapSize"][:2])
    assert rows_by_id(read(world_pickups.POUCH_ACTOR_INFO))[PICKUP]["PouchGetType"] == world_pickups.LARGE
    users = set(elink.decode(read(songs.ELINK)).user_names())
    assert {world_pickups.USERS[ITEM], *ocarina_pickup.USERS.values()} <= users
