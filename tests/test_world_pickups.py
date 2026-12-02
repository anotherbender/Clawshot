"""The generated world pickups (``patch/world_pickups.py``, plans/rounds/r25-world-pickups.md) on synthetic packs and
tables built in code (hard rule 1): the Boomerang and the Megaton Hammer on ``Obj_Arrow_Fire``'s pickup body, each
with its own canonical grant and Large get in both representations, native rows unchanged, its copied closure, no
member, row or grant of the other item, and what the factory refuses."""

from typing import NamedTuple

import pytest
from synthetic_effects import HEART_USERS, build_table
from test_songs import actor_info as song_actor_info
from test_songs import arrow_pack, native_files, users_snapshot, write_romfs
from test_tokens import actor_rows as token_actor_rows
from test_tokens import boomerang_pack
from test_tokens import pouch_rows as token_pouch_rows

from clawshot.formats import byml, elink, rstb, sarc, vfx, zsdic
from clawshot.formats.byml import F32, I32, U32
from clawshot.patch import actor_packs, getitem, ocarina_pickup, songs, tokens, world_pickups
from clawshot.patch.actor_packs import actor_member, component_ref, reference, work_path
from clawshot.patch.plan import PatchError, Plan
from clawshot.patch.write import write
from clawshot.save import murmur3_32

BOOMERANG, HAMMER = "Item_Boomerang", "Item_Hammer"
ITEMS = (BOOMERANG, HAMMER)
OTHER = {BOOMERANG: HAMMER, HAMMER: BOOMERANG}
ARROW_PARAM = actor_member(songs.PICKUP_DONOR)
LARGE = U32(murmur3_32(b"Large"))
ARROW_RENDER_HEAP = 13136  # Obj_Arrow_Fire's: below the Boomerang's 29192, above the Hammer's 7608
SHARED = "Component/Shared/Item_Boomerang.engine__component__Shared.bgyml"  # a synthetic model dependency
AABB = {"X": F32(0.25), "Y": F32(0.5), "Z": F32(0.75)}
HAMMER_ANIMATIONS = [{"ModelProjectName": "Item_Common_Animation"}, {"ModelProjectName": "Item_Hammer_Animation"}]
HAMMER_COMPONENTS = {
    "ASInfoRef": byml.read(boomerang_pack()[actor_member(BOOMERANG)])["Components"]["ASInfoRef"],  # Item_GetDemo
    "ASRef": "?" + getitem.ANIMATION_SET,
    "ActorNameRef": "?ActorSystem/ActorName/Item_Hammer.engine__actor__ActorName.bgyml",
    "AnimationRef": "?Component/AnimationParam/Item_Hammer.engine__component__AnimationParam.bgyml",
    "GameParameterTableRef": "?GameParameter/GameParameterTable/Item_Hammer.engine__actor__GameParameterTable.bgyml",
    "ModelInfoRef": "?Component/ModelInfo/Item_Hammer.engine__component__ModelInfo.bgyml",
    "PouchContentRef": "?Component/PouchContentParam/Item_Hammer.game__component__PouchContentParam.bgyml",
}


def hammer_pack() -> dict[str, bytes]:
    """``Item_Hammer``'s pack in its native shape: the event-item base, performer and ``Item_GetDemo`` ASInfo the
    Boomerang's pack holds too, a weapon table of its own (equipment type, assignable item) and a pouch naming no
    ``PouchActor``, whose grant is its canonical ``ActorName``."""
    c = HAMMER_COMPONENTS
    base = work_path(actor_member("Item_EventObject_Base"))
    equipment = "GameParameter/XLink/EquipmentTypeParam/Weapon_Hammer.game__xlink__EquipmentTypeParam.bgyml"
    assignable = "GameParameter/AssginableItemParam/Item_Hammer.game__actor__AssginableItemParam.bgyml"
    table = {"AssignableItemParam": component_ref(assignable), "EquipmentTypeParam": component_ref(equipment)}
    return {
        **{name: data for name, data in boomerang_pack().items() if BOOMERANG not in name},
        actor_member(HAMMER): byml.write({"$parent": base, "Components": c}),
        reference(c["AnimationRef"]): byml.write({"AnimationResources": HAMMER_ANIMATIONS}),
        reference(c["GameParameterTableRef"]): byml.write({"Components": table}),
        assignable: byml.write({"AssignableItem": "Hammer"}),
        equipment: byml.write({"Type": "Hammer"}),
        reference(c["ModelInfoRef"]): byml.write({"FmdbName": "Item_Hammer", "ModelProjectName": "Item_Hammer"}),
        reference(c["PouchContentRef"]): byml.write(
            {"$parent": work_path(tokens.POUCH_DEFAULT), "Category": U32(957554845), "GetType": U32(1746592023)}
        ),
    }


def item_pack(item: str) -> dict[str, bytes]:
    return {BOOMERANG: boomerang_pack, HAMMER: hammer_pack}[item]()


class Names(NamedTuple):
    """An item's generated members (``pickup``'s param, pouch and glow link) and its native ones."""

    pickup: str
    param: str
    pouch: str
    link: str
    native_param: str
    model: str
    animation: str
    native_pouch: str


def names(item: str) -> Names:
    pickup = world_pickups.PICKUPS[item]
    native = byml.read(item_pack(item)[actor_member(item)])["Components"]
    model, animation, pouch = (reference(native[key]) for key in ("ModelInfoRef", "AnimationRef", "PouchContentRef"))
    return Names(
        pickup,
        actor_member(pickup),
        songs.pouch_member(pickup),
        songs.elink_member(pickup),
        actor_member(item),
        model,
        animation,
        pouch,
    )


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


def built(item: str, members: dict[str, bytes] | None = None, arrow: dict[str, bytes] | None = None):
    file = world_pickups.pickup_pack(
        item,
        arrow=sarc.write(arrow_members() if arrow is None else arrow),
        item_pack=sarc.write(item_pack(item) if members is None else members),
    )
    return sarc.read(file.data), dict(file.copied)


def packs() -> dict[str, dict[str, bytes]]:
    return {item: built(item)[0] for item in ITEMS}


def item_actor_rows() -> list[dict]:
    """The Boomerang's ActorInfo row and the Hammer's, in the native shape (heaps as the dump's)."""
    boomerang = next(row for row in token_actor_rows() if row["__RowId"] == BOOMERANG)
    hammer = {
        "ActorName": HAMMER,
        "AnimationResources": HAMMER_ANIMATIONS,
        "CalcRadius": F32(70.0),
        "ClassName": "GameActor",
        "DisplayRadius": F32(70.0),
        "FmdbName": HAMMER,
        "InstanceHeapSize": I32(92488),
        "ModelAabbMax": AABB,
        "ModelAabbMin": AABB,
        "ModelProjectName": HAMMER,
        "PreActorRenderInfoHeapSize": I32(7608),
        "__RowId": HAMMER,
    }
    return [boomerang, hammer]


def pouch_rows() -> list[dict]:
    """The tokens' pouch rows and the Hammer's: the Boomerang's grant fields, with its own assignable identity."""
    hammer = {
        "ActionGuideType": "Hammer",
        "AssignableItem": "Hammer",
        "BundleActorNum": I32(1),
        "IsAutoSaveAfterGet": True,
        "PouchCategory": "Material",
        "PouchGetType": "Large",
        "PouchSpecialDeal": "None",
        "PouchTabCategory": "Item",
        "__RowId": HAMMER,
    }
    return by_id([*token_pouch_rows(), hammer])


def actor_info() -> list[dict]:
    """The songs' rows, the arrow's with a radius both items' differ from and its native render-info heap, and the
    items' rows."""
    rows = song_actor_info()
    for row in rows:
        if row["__RowId"] == songs.PICKUP_DONOR:
            row.update(CalcRadius=F32(45.0), ClassName="GameActor", PreActorRenderInfoHeapSize=I32(ARROW_RENDER_HEAP))
    return by_id([*rows, *item_actor_rows()])


def effective_pouch(members: dict[str, bytes], components: dict[str, str]) -> dict:
    return actor_packs.resolve_node([members], reference(components["PouchContentRef"]), builtin=tokens.POUCH_DEFAULT)


# ---------------------------------------------------------------------------------------------------------------
# The pack


@pytest.mark.parametrize("item", ITEMS)
def test_pickup_is_the_arrow_body_pointing_at_the_native_item(item):
    n = names(item)
    members, copied = built(item)
    param = byml.read(members[n.param])
    arrow = byml.read(arrow_members()[ARROW_PARAM])
    native_components = byml.read(item_pack(item)[n.native_param])["Components"]
    assert param["$parent"] == arrow["$parent"]
    expected = {k: v for k, v in arrow["Components"].items() if k not in songs.PICKUP_DROPPED}
    expected |= {
        "ActorNameRef": native_components["ActorNameRef"],
        "ModelInfoRef": native_components["ModelInfoRef"],
        "AnimationRef": native_components["AnimationRef"],
        "PouchContentRef": "?" + n.pouch,
        "ELinkRef": "?" + n.link,
    }
    assert param["Components"] == expected  # the arrow body's AS, ASInfo and XLink; no SLink, Capture or GPT
    assert byml.read(members[n.link]) == {"UserName": world_pickups.USERS[item]}
    native = item_pack(item)
    for member in (n.model, n.animation, n.native_pouch):  # the item's own model, animations and pouch, unchanged
        assert members[member] == native[member] and copied[member] == getitem.pack_path(item)
    for name, data in arrow_members().items():
        if name != ARROW_PARAM:
            assert members[name] == data and copied[name] == getitem.pack_path(songs.PICKUP_DONOR)
    assert set(members) - set(copied) == {n.param, n.pouch, n.link}
    # Nothing else of the inventory actor: neither its weapon table, get-pose ASInfo and physics base, nor its param.
    assert not (set(native) - {n.model, n.animation, n.native_pouch}) & set(members)
    other = OTHER[item]  # and nothing of the other world item: no member, reference or grant
    assert not any(other in name or other.encode() in data for name, data in members.items())


@pytest.mark.parametrize("item", ITEMS)
def test_the_get_is_large_and_the_grant_canonical_in_the_pack_and_the_registry(item):
    n = names(item)
    members, _ = built(item)
    grant = work_path(n.native_param)
    assert byml.same(
        byml.read(members[n.pouch]),
        {
            "$parent": work_path(n.native_pouch),
            "GetDemoOffsetPos": byml.read(arrow_members()[reference(arrow_param_pouch())])["GetDemoOffsetPos"],
            "GetType": LARGE,  # explicit and typed, not only inherited
            "PouchActor": grant,
        },
    )
    resolved = actor_packs.resolve_node([members], n.pouch, builtin=tokens.POUCH_DEFAULT)
    native_pack = item_pack(item)
    native = actor_packs.resolve_node([native_pack], n.native_pouch, builtin=tokens.POUCH_DEFAULT)
    assert byml.same(resolved["GetType"], LARGE) and byml.same(native["GetType"], LARGE)
    # The native grant is the item itself: the Boomerang's pouch names it, the Hammer's names none and grants its
    # canonical ActorName; the pickup's pouch names that grant explicitly either way.
    assert (tokens.GRANT_KEY in native) is (item == BOOMERANG)
    assert tokens.pouch_grant(native, actor_packs.closure([native_pack], item).components) == grant
    unshared = ("GetDemoOffsetPos", tokens.GRANT_KEY)
    assert {k: v for k, v in resolved.items() if k not in unshared} == {
        k: v for k, v in native.items() if k not in unshared
    }  # every other pouch field the item's own
    components = actor_packs.closure([members], n.pickup).components
    assert tokens.pouch_grant(resolved, components) == resolved[tokens.GRANT_KEY] == grant
    assert tokens.canonical(components) == item

    rows = pouch_rows()
    out = rows_by_id(world_pickups.patch_pouch_actor_info(byml.write(rows), [item]))
    native_row = next(row for row in rows if row["__RowId"] == item)
    assert byml.same(out[n.pickup], {**native_row, "PouchGetType": world_pickups.LARGE, "__RowId": n.pickup})
    assert out[n.pickup]["AssignableItem"] == {BOOMERANG: "Boomerang", HAMMER: "Hammer"}[item]
    assert world_pickups.PICKUPS[OTHER[item]] not in out  # only the selected item's row
    for row in rows:
        assert byml.write(out[row["__RowId"]]) == byml.write(row)


def arrow_param_pouch() -> str:
    return byml.read(arrow_members()[ARROW_PARAM])["Components"]["PouchContentRef"]


def test_members_the_item_side_reaches_are_copied_with_their_provenance():
    model = names(BOOMERANG).model
    item = edit(boomerang_pack(), model, MaterialRef="?" + SHARED)
    item[SHARED] = byml.write({"Material": "Item_Boomerang"})
    members, copied = built(BOOMERANG, item)
    assert members[SHARED] == item[SHARED] and copied[SHARED] == getitem.pack_path(BOOMERANG)
    # One the arrow's pack holds with the same bytes stays the arrow's copy.
    arrow = {**arrow_members(), SHARED: item[SHARED]}
    members, copied = built(BOOMERANG, item, arrow)
    assert members[SHARED] == item[SHARED] and copied[SHARED] == getitem.pack_path(songs.PICKUP_DONOR)
    # One it holds with other bytes is refused rather than silently replaced.
    with pytest.raises(PatchError, match="differs from Obj_Arrow_Fire"):
        built(BOOMERANG, item, {**arrow_members(), SHARED: byml.write({"Material": "Item_Arrow_Fire"})})


ARROW_ITEM = work_path(actor_member("Item_Arrow_Fire"))
ARROW_NAME = "?ActorSystem/ActorName/Item_Arrow_Fire.engine__actor__ActorName.bgyml"
REFUSALS = [
    (lambda m, item, n: edit(m, n.native_pouch, GetType=U32(murmur3_32(b"Small"))), "not the Large get"),
    (lambda m, item, n: edit(m, n.native_pouch, IsBundle=True), "bundle"),
    (lambda m, item, n: edit(m, n.native_pouch, PouchActor=ARROW_ITEM), "grants"),
    (lambda m, item, n: edit(m, n.native_pouch, PouchActor=work_path(actor_member(OTHER[item]))), "grants"),
    (lambda m, item, n: edit(m, n.native_param, ASRef="?AS/Pouch_Longshot.root.asb"), "animation set"),
    (lambda m, item, n: edit(m, n.native_param, AnimationRef=None), "no AnimationRef"),
    (lambda m, item, n: edit(m, n.native_param, ActorNameRef=ARROW_NAME), "not its own"),
    (lambda m, item, n: {k: v for k, v in m.items() if k != n.model}, "is not a member of its pack"),
    (lambda m, item, n: {k: v for k, v in m.items() if k != n.native_param}, "the pack has no"),
]


@pytest.mark.parametrize("item", ITEMS)
@pytest.mark.parametrize(("change", "message"), REFUSALS)
def test_an_item_that_is_not_a_single_canonical_large_grant_on_the_arrow_body_is_refused(change, message, item):
    with pytest.raises(PatchError, match=message):
        built(item, change(item_pack(item), item, names(item)))


def test_an_item_without_a_world_pickup_or_a_broken_arrow_is_refused():
    with pytest.raises(PatchError, match="no world pickup"):  # Iron Boots: a proposed family, not an approved one
        world_pickups.pickup_pack("Item_HeavyBoot", arrow=sarc.write(arrow_members()), item_pack=sarc.write({}))
    arrow = {k: v for k, v in arrow_members().items() if k != ARROW_PARAM}
    for item in ITEMS:
        with pytest.raises(PatchError, match="Obj_Arrow_Fire"):
            built(item, arrow=arrow)


# ---------------------------------------------------------------------------------------------------------------
# The rows


def test_actor_info_rows_reserve_both_heaps_and_show_each_native_item():
    rows = actor_info()
    out = rows_by_id(world_pickups.patch_actor_info(byml.write(rows), packs()))
    before = {row["__RowId"]: row for row in rows}
    arrow = before[songs.PICKUP_DONOR]
    # The larger render-info heap: the Boomerang's above the arrow's, the arrow's above the Hammer's.
    render = {BOOMERANG: 29192, HAMMER: ARROW_RENDER_HEAP}
    for item in ITEMS:
        native, new = before[item], out[world_pickups.PICKUPS[item]]
        for field in (*getitem.MODEL_FIELDS, "AnimationResources"):
            assert byml.same(new[field], native[field])
        assert new["ActorName"] == item and new["ELinkUserName"] == world_pickups.USERS[item]
        assert "SLinkUserName" not in new
        assert byml.same(new["InstanceHeapSize"], I32(int(arrow["InstanceHeapSize"]) + int(native["InstanceHeapSize"])))
        assert byml.same(new["PreActorRenderInfoHeapSize"], I32(render[item]))
        assert byml.same(new["CalcRadius"], F32(45.0))  # the arrow body's, not the Boomerang's 40 or Hammer's 70
        shown = {*getitem.MODEL_FIELDS, "AnimationResources", "ActorName", "ELinkUserName", "SLinkUserName"}
        heaps = {"InstanceHeapSize", "PreActorRenderInfoHeapSize", "__RowId"}
        assert {k: v for k, v in new.items() if k not in shown | heaps} == {
            k: v for k, v in arrow.items() if k not in shown | heaps
        }  # every other field the arrow body's
    for name, row in before.items():
        assert byml.write(out[name]) == byml.write(row)
    # One item alone inserts its row only.
    alone = rows_by_id(world_pickups.patch_actor_info(byml.write(rows), {HAMMER: built(HAMMER)[0]}))
    assert set(alone) - set(before) == {world_pickups.PICKUPS[HAMMER]}


@pytest.mark.parametrize("item", ITEMS)
def test_actor_info_row_must_agree_with_its_pack(item):
    rows = actor_info()
    for row in rows:
        if row["__RowId"] == item:
            row["AnimationResources"] = [{"ModelProjectName": "Item_Arrow_Fire_Animation"}]
    with pytest.raises(PatchError, match="disagrees"):
        world_pickups.patch_actor_info(byml.write(rows), {item: built(item)[0]})


def test_game_actor_info_rows_are_the_arrows_and_native_rows_stay():
    arrow = {"IsRespawn": True, "MainRigidBodyLayer": "Object", "__RowId": "Obj_Arrow_Fire"}
    rows = by_id([arrow, *({"__RowId": item} for item in ITEMS)])
    out = rows_by_id(world_pickups.patch_game_actor_info(byml.write(rows)))
    for pickup in world_pickups.PICKUPS.values():
        assert out[pickup] == {**arrow, "__RowId": pickup}
    for row in rows:
        assert byml.write(out[row["__RowId"]]) == byml.write(row)
    alone = rows_by_id(world_pickups.patch_game_actor_info(byml.write(rows), [HAMMER]))
    assert set(alone) - {row["__RowId"] for row in rows} == {world_pickups.PICKUPS[HAMMER]}


@pytest.mark.parametrize("item", ITEMS)
def test_a_native_item_whose_registry_get_is_not_large_is_refused(item):
    rows = pouch_rows()
    for row in rows:
        if row["__RowId"] == item:
            row["PouchGetType"] = "Small"
    with pytest.raises(PatchError, match=f"{item} has PouchGetType 'Small'"):
        world_pickups.patch_pouch_actor_info(byml.write(rows))


@pytest.mark.parametrize("item", ITEMS)
@pytest.mark.parametrize(
    "patch",
    [
        lambda data: world_pickups.patch_actor_info(data, packs()),
        world_pickups.patch_game_actor_info,
        world_pickups.patch_pouch_actor_info,
    ],
)
def test_a_table_already_holding_a_pickup_is_refused(patch, item):
    pouch = {row["__RowId"]: row for row in pouch_rows()}
    natives = [{**row, **pouch[row["__RowId"]]} if row["__RowId"] in ITEMS else row for row in actor_info()]
    pickup = world_pickups.PICKUPS[item]
    with pytest.raises(PatchError, match=pickup):
        patch(byml.write(by_id([*natives, {"__RowId": pickup}])))


def test_the_glow_is_the_ocarina_pickups_own():
    effects = songs.load_effects()
    native = build_table(HEART_USERS)
    table = elink.decode(
        world_pickups.patch_elink(ocarina_pickup.patch_elink(native, effects=effects), effects=effects)
    )
    users, time = list(world_pickups.USERS.values()), ocarina_pickup.USERS[getitem.TIME]
    assert sorted(table.user_names()) == sorted(
        [*elink.decode(native).user_names(), *ocarina_pickup.USERS.values(), *users]
    )
    for user in users:
        assert users_snapshot(table, [user])[user] == users_snapshot(table, [time])[time]
    with pytest.raises(PatchError, match="already has the user"):
        world_pickups.patch_elink(world_pickups.patch_elink(native, effects=effects), effects=effects)


# ---------------------------------------------------------------------------------------------------------------
# The step


def romfs_files() -> dict[str, bytes]:
    """The songs' synthetic romfs with both items' packs and rows."""
    files = native_files()
    files[getitem.pack_path(songs.PICKUP_DONOR)] = sarc.write(arrow_members())
    for item in ITEMS:
        files[getitem.pack_path(item)] = sarc.write(item_pack(item))
    files[songs.ACTOR_INFO] = byml.write(by_id([*byml.read(files[songs.ACTOR_INFO]), *item_actor_rows()]))
    item_rows = [row for row in pouch_rows() if row["__RowId"] in ITEMS]
    files[songs.POUCH_ACTOR_INFO] = byml.write(by_id([*byml.read(files[songs.POUCH_ACTOR_INFO]), *item_rows]))
    return files


def test_build_composes_with_the_song_step_and_leaves_static_to_it(tmp_path, zsdic_pack):
    files = romfs_files()
    write_romfs(tmp_path, zsdic_pack, files)
    song = songs.build(tmp_path, pickups=True)
    world = world_pickups.build(tmp_path, with_static=False)
    tables = (world_pickups.ACTOR_INFO, world_pickups.GAME_ACTOR_INFO, world_pickups.POUCH_ACTOR_INFO)
    assert set(world.new_files) == {getitem.pack_path(pickup) for pickup in world_pickups.PICKUPS.values()}
    for item, pickup in world_pickups.PICKUPS.items():
        members, copied = built(item)
        file = world.new_files[getitem.pack_path(pickup)]
        assert sarc.read(file.data) == members and dict(file.copied) == copied
    for path in (*tables, songs.ELINK):
        data = files[path]
        for step in (song.changes, world.changes):
            data = step[path](data)
        if path == songs.ELINK:
            users = set(elink.decode(data).user_names())
            assert {*world_pickups.USERS.values(), *map(songs.user_name, getitem.SONG_MODELS)} <= users
            continue
        ids = list(rows_by_id(data))
        assert ids == sorted(ids, key=str.encode) and set(world_pickups.PICKUPS.values()) <= set(ids)
        assert {songs.pickup_name(song) for song in getitem.SONG_MODELS} <= set(ids)
    # Alone, the step grows static with the light its glow plays; after the song step it would clone it twice.
    alone = world_pickups.build(tmp_path)
    grown = alone.changes[songs.STATIC](files[songs.STATIC])
    assert songs.LIGHT in vfx.effect_names(byml.read(grown)["PtclBin"].data)
    with pytest.raises(PatchError, match="already exists"):
        alone.changes[songs.STATIC](song.changes[songs.STATIC](files[songs.STATIC]))


def test_build_reads_exactly_its_native_inputs_and_refuses_an_existing_pack(tmp_path, zsdic_pack):
    inputs = world_pickups.native_inputs()
    assert {getitem.pack_path(item) for item in ITEMS} <= set(inputs)
    keep = {path.removesuffix(".zs") for path in inputs}
    kept = {k: v for k, v in romfs_files().items() if k.removesuffix(".zs") in keep}
    write_romfs(tmp_path, zsdic_pack, kept)
    delivery = world_pickups.build(tmp_path)
    for item, pickup in world_pickups.PICKUPS.items():
        members = sarc.read(delivery.new_files[getitem.pack_path(pickup)].data)
        components = actor_packs.closure([members], pickup).components
        pouch = effective_pouch(members, components)
        assert tokens.pouch_grant(pouch, components) == work_path(actor_member(item))
        assert byml.same(pouch["GetType"], LARGE)
    for pickup in world_pickups.PICKUPS.values():
        root = tmp_path / pickup
        write_romfs(root, zsdic_pack, {**kept, getitem.pack_path(pickup): sarc.write({})})
        with pytest.raises(PatchError, match=f"already has .*{pickup}"):
            world_pickups.build(root)


@pytest.mark.dump
def test_dump_world_pickups_write_with_the_ocarina_pickups(romfs, tmp_path):
    ocarinas = ocarina_pickup.build(romfs, ocarina_pickup.PICKUPS)
    world = world_pickups.build(romfs, with_static=False)
    assert set(world.new_files) == {getitem.pack_path(pickup) for pickup in world_pickups.PICKUPS.values()}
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

    arrow = actor_packs.closure([sarc.read(dump(getitem.pack_path(songs.PICKUP_DONOR)))], songs.PICKUP_DONOR)
    table = rstb.read(read(rstb.TABLE_PATH))
    actor, original = rows_by_id(read(world_pickups.ACTOR_INFO)), rows_by_id(dump(world_pickups.ACTOR_INFO))
    pouches = rows_by_id(read(world_pickups.POUCH_ACTOR_INFO))
    original_pouches = rows_by_id(dump(world_pickups.POUCH_ACTOR_INFO))
    for item, pickup in world_pickups.PICKUPS.items():
        path = getitem.pack_path(pickup)
        pack = sarc.read(read(path))
        assert pack == sarc.read(world.new_files[path].data)
        components = actor_packs.closure([pack], pickup).components
        for key in ("ASRef", "ASInfoRef", "PhysicsRef", "AIInfoRef"):  # the arrow's body and floor spin
            assert components[key] == arrow.components[key]
        native = sarc.read(dump(getitem.pack_path(item)))
        native_components = actor_packs.closure([native], item).components
        assert native_components["ASRef"] == components["ASRef"]
        assert reference(native_components["GameParameterTableRef"]) not in pack  # no weapon side
        # The canonical single Large grant, the native pouch's own (named, or the canonical ActorName).
        pouch, native_pouch = effective_pouch(pack, components), effective_pouch(native, native_components)
        assert tokens.canonical(components) == item
        assert tokens.pouch_grant(pouch, components) == tokens.pouch_grant(native_pouch, native_components)
        assert tokens.pouch_grant(pouch, components) == work_path(actor_member(item))
        assert byml.same(pouch["GetType"], world_pickups.LARGE_GET_TYPE) and not pouch.get(tokens.BUNDLE_KEY)
        model = byml.read(pack[reference(components["ModelInfoRef"])])
        animations = byml.read(pack[reference(components["AnimationRef"])])["AnimationResources"]
        for name in (
            f"Model/{model['ModelProjectName']}.{model['FmdbName']}.bfres.zs",
            *(f"Model/{entry['ModelProjectName']}.anim.bfres.zs" for entry in animations),
            getitem.ANIMATION_SET + ".zs",
        ):
            assert (romfs / name).is_file(), name
        for name, source in world.new_files[path].copied.items():
            assert table.get(name) is not None and pack[name] == sarc.read(dump(source))[name]
            if source == getitem.pack_path(item):
                assert pack[name] == native[name]
        assert table.get(path) == rstb.required_size(path, len(read(path)))
        heaps = {
            field: (int(original[songs.PICKUP_DONOR][field]), int(original[item][field]), int(actor[pickup][field]))
            for field in ("InstanceHeapSize", "PreActorRenderInfoHeapSize")
        }
        print(f"arrow, {item}, pickup heaps:", heaps)
        assert heaps["InstanceHeapSize"][2] == heaps["InstanceHeapSize"][0] + heaps["InstanceHeapSize"][1]
        assert heaps["PreActorRenderInfoHeapSize"][2] == max(heaps["PreActorRenderInfoHeapSize"][:2])
        assert actor[pickup]["ActorName"] == item and actor[pickup]["ELinkUserName"] == world_pickups.USERS[item]
        assert byml.same(
            pouches[pickup], {**original_pouches[item], "PouchGetType": world_pickups.LARGE, "__RowId": pickup}
        )
    for registry in tokens.REGISTRIES:
        rows, originals = rows_by_id(read(registry)), rows_by_id(dump(registry))
        assert list(rows) == sorted(rows, key=str.encode) and set(world_pickups.PICKUPS.values()) <= set(rows)
        for name, row in originals.items():
            assert byml.write(rows[name]) == byml.write(row)
    users = set(elink.decode(read(songs.ELINK)).user_names())
    assert {*world_pickups.USERS.values(), *ocarina_pickup.USERS.values()} <= users
