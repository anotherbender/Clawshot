"""World pickups for logical items: generated Arrow-body floor actors (plans/rounds/r25-world-pickups.md).

Approved slices: ``Obj_Clawshot_Item_Boomerang`` (Claude, 2026-11-30) and ``Obj_Clawshot_Item_Hammer`` (Claude GO,
2026-12-01), built only for the private Freestanding experiment (``make_seed(..., private_world_pickups=True)``); no
public kind admits them. Three identities stay distinct: the source (the placement's own Hash and completion
contract), this world representation, and the grant (the canonical native ``Item_Boomerang`` or ``Item_Hammer``).
Each item has its own pack, rows and glow user; nothing one item's pickup writes names the other.

- the pack (:func:`pickup_pack`): ``songs.arrow_pickup_pack`` on ``Obj_Arrow_Fire``, the native free-standing item
  pickup the song and ocarina floor actors use. Its item-base AI, physics and pickup body stay; its GameParameterTable,
  SLink and Capture references are dropped. It points at the item: its ActorName, its native ModelInfo and
  AnimationParam members (copied, with their provenance), a PouchContentParam ``{$parent: the item's,
  GetDemoOffsetPos: the arrow's, PouchActor: the item, GetType: Large}`` and an ELinkParam naming its glow user. The
  arrow body's animation set and ASInfo stay: the item's native set must be the same (``AS/Item_Common``), so the
  floor spin the DropItem AI starts plays the item's own animations. The pack's closure must resolve to its members
  plus only the residents the arrow body and the item's own pack already use, and the only actor it names is the grant.
  The item's weapon side (its GameParameterTable: Boomerang's weapon parameters, Hammer's equipment type) is not copied.
- the glow (``ocarina_pickup.patch_glow``): the ocarina pickups' warm-white ``Wait`` floor light and none in the get
  pose, without the arrow's sparks or aura; ``static`` gets the light clone unless the seed's song or ocarina step
  adds it (``with_static``).
- the rows: ``ActorInfo`` is the arrow's without its SLink user, with the item's model fields, ``ActorName`` and
  animations and the glow user; its instance heap is both natives' summed and its render-info heap the larger
  (``tokens``' upper reservation: Boomerang's native render-info budget exceeds the arrow's, so the arrow's alone is
  short; Hammer's is below it, so its pickup keeps the arrow's). ``GameActorInfo`` is the arrow's,
  ``PouchActorInfo`` the item's with ``PouchGetType: Large``.

Both Large values, the pouch component's ``GetType`` and the registry's ``PouchGetType``, are separate contracts that
must agree (rounds/r22-pr42-integration.md); each is written explicitly and must equal the native item's own. An item
whose native get is not Large, a bundle, or a pouch granting another actor is refused. A native pouch naming no
``PouchActor`` (Hammer's) grants its canonical ``ActorName``; the pickup's pouch names that grant explicitly, as the
Boomerang's native pouch names itself. Native rows are unchanged.
"""

import copy
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from functools import partial
from pathlib import Path

from clawshot.formats import byml, sarc, zsdic
from clawshot.patch import actor_packs, getitem, ocarina_pickup, songs, tokens
from clawshot.patch.actor_packs import actor_member, reference
from clawshot.patch.plan import PatchError
from clawshot.patch.shops import actor_path
from clawshot.patch.songs import PICKUP_DONOR, PICKUP_DROPPED, _insert, _need, _rows
from clawshot.patch.write import FileChanges, NewFile

PICKUPS = {"Item_Boomerang": "Obj_Clawshot_Item_Boomerang", "Item_Hammer": "Obj_Clawshot_Item_Hammer"}
"""Native inventory item -> its generated world pickup."""
LOGICAL_ITEMS = {"Boomerang": PICKUPS["Item_Boomerang"], "Megaton Hammer": PICKUPS["Item_Hammer"]}
"""Logical item -> its generated world pickup, for the private Freestanding experiment."""
USERS = {item: pickup.removeprefix("Obj_") for item, pickup in PICKUPS.items()}  # the glows' ELink users
ACTOR_INFO = getitem.ACTOR_INFO
GAME_ACTOR_INFO = songs.GAME_ACTOR_INFO
POUCH_ACTOR_INFO = songs.POUCH_ACTOR_INFO
LARGE = "Large"  # PouchActorInfo's PouchGetType
LARGE_GET_TYPE = byml.U32(1746592023)  # PouchContentParam's GetType: murmur3_32("Large"), as the native item's
ROW_DROPPED = ("SLinkUserName",)
DISPLAY_FIELDS = (*getitem.MODEL_FIELDS, "AnimationResources")
HEAP, RENDER_HEAP = "InstanceHeapSize", "PreActorRenderInfoHeapSize"
ITEM_REFS = ("ActorNameRef", "ModelInfoRef", "AnimationRef", "PouchContentRef", "ASRef")


def _items(items: Iterable[str]) -> list[str]:
    """``items`` in :data:`PICKUPS` order; an item without a world pickup is refused."""
    items = set(items)
    if stray := sorted(items - set(PICKUPS)):
        raise PatchError(f"{stray}: no world pickup")
    return [item for item in PICKUPS if item in items]


def _pouch(sources: actor_packs.Sources, components: Mapping[str, str]) -> dict:
    """The effective pouch component of an actor's ``components``, down to the engine's built-in default."""
    return actor_packs.resolve_node(sources, reference(components["PouchContentRef"]), builtin=tokens.POUCH_DEFAULT)


def _body(donor: Mapping[str, bytes]) -> actor_packs.Closure:
    """The arrow body as every Arrow-body pickup keeps it: its pack with the dropped references left out."""
    param = actor_member(PICKUP_DONOR)
    node = byml.read(donor[param])
    node["Components"] = {k: v for k, v in node["Components"].items() if k not in PICKUP_DROPPED}
    return actor_packs.closure([{**donor, param: byml.write(node)}], PICKUP_DONOR)


def _dependencies(
    item: str, members: Mapping[str, bytes], donor: Mapping[str, bytes], roots: Iterable[str]
) -> list[str]:
    """The members of the item's pack that ``roots`` (its model, animation and pouch members) reach through their
    references and ``$parent`` chains, transitively, and the arrow's pack does not already hold, in walk order. Other
    actors' parameters load from their own packs; a member the arrow's pack holds with other bytes is refused."""
    todo = [root for root in roots if root in members]
    seen, out = set(todo), []
    while todo:
        name = todo.pop(0)
        if not name.endswith(".bgyml"):
            continue
        for ref in map(reference, actor_packs.strings(byml.read(members[name]))):
            if not ref or ref in seen or ref not in members or ref.endswith(".engine__actor__ActorParam.bgyml"):
                continue
            seen.add(ref)
            todo.append(ref)
            if ref not in donor:
                out.append(ref)
            elif donor[ref] != members[ref]:
                raise PatchError(f"{item}: its member {ref} differs from {PICKUP_DONOR}'s")
    return out


def pickup_pack(item: str, *, arrow: bytes, item_pack: bytes) -> NewFile:
    """``PICKUPS[item]``'s pack from ``Obj_Arrow_Fire``'s (``arrow``) and the item's native pack (``item_pack``),
    both decompressed. Raises :class:`PatchError` when the item's ActorParam lacks what the pickup shows or grants,
    its animation set is not the arrow body's, its native pouch is not a single canonical Large grant, or the pack's
    closure names a reference neither pack resolves or another actor than the grant."""
    pickup = PICKUPS[_items([item])[0]]
    donor, members = sarc.read(arrow), sarc.read(item_pack)
    if actor_member(item) not in members:
        raise PatchError(f"{item}: the pack has no {actor_member(item)}")
    native = actor_packs.closure([members], item)
    for key in ITEM_REFS:
        if not reference(native.components.get(key)):
            raise PatchError(f"{item}: its ActorParam has no {key}")
    if (name := tokens.canonical(native.components)) != item:
        raise PatchError(f"{item}: its ActorName is {name!r}, not its own")
    grant = actor_path(item)
    effective = _pouch([members], native.components)
    if effective.get(tokens.BUNDLE_KEY):
        raise PatchError(f"{item}: a bundle, whose grant a world pickup would change")
    if effective.get(tokens.GRANT_KEY, grant) != grant:
        raise PatchError(f"{item}: its pouch grants {effective[tokens.GRANT_KEY]!r}, not the item")
    if not byml.same(effective.get("GetType"), LARGE_GET_TYPE):
        raise PatchError(f"{item}: its pouch GetType is {effective.get('GetType')!r}, not the Large get")
    roots = [reference(native.components[key]) for key in ("ModelInfoRef", "PouchContentRef", "AnimationRef")]
    model, pouch, animation = roots
    file = songs.arrow_pickup_pack(
        arrow,
        pickup=pickup,
        item=item,
        item_members=members,
        item_pack=getitem.pack_path(item),
        model=model,
        pouch_parent=pouch,
        animation=animation,
        animation_data=None,
        user=USERS[item],
        pouch_fields={"GetType": LARGE_GET_TYPE},
        dependencies=_dependencies(item, members, donor, roots),
    )
    built = sarc.read(file.data)
    packed = actor_packs.closure([built], pickup)
    if packed.components.get("ASRef") != native.components["ASRef"]:
        raise PatchError(
            f"{item}: its animation set {native.components['ASRef']!r} is not the arrow body's "
            f"{packed.components.get('ASRef')!r}, whose floor spin plays its animations"
        )
    if missing := sorted(packed.external - _body(donor).external - native.external):
        raise PatchError(f"{pickup}: {missing} resolve in neither its pack nor the residents its sources use")
    if packed.actors != {actor_member(item)}:
        raise PatchError(f"{pickup}: names the actors {sorted(packed.actors)}, not only its grant {item}")
    own = _pouch([built], packed.components)
    if tokens.pouch_grant(own, packed.components) != grant or not byml.same(own.get("GetType"), LARGE_GET_TYPE):
        raise PatchError(f"{pickup}: its pouch does not grant {item} with the Large get: {own!r}")
    return file


def patch_actor_info(data: bytes, packs: Mapping[str, Mapping[str, bytes]]) -> bytes:
    """Insert a row for each item of ``packs`` (item -> the members of its :func:`pickup_pack`), which the row must
    agree with (canonical name, model, animations, effect users): ``Obj_Arrow_Fire``'s without its SLink user, with
    the item's model fields, ``ActorName`` and animations and the glow user, ``InstanceHeapSize`` both natives' summed
    and ``PreActorRenderInfoHeapSize`` the larger (an upper reservation, not a measured minimum). Works on a table
    earlier steps changed; every other row is unchanged."""
    document, rows = _rows(data, ACTOR_INFO)
    items = _items(packs)
    _need(rows, ACTOR_INFO, PICKUP_DONOR, *items)
    arrow = rows[PICKUP_DONOR]
    new = []
    for item in items:
        native = rows[item]
        for name, row, fields in ((PICKUP_DONOR, arrow, ()), (item, native, DISPLAY_FIELDS)):
            if missing := [field for field in (*fields, HEAP, RENDER_HEAP) if field not in row]:
                raise PatchError(f"{ACTOR_INFO}: {name} has no {missing}")
        pickup = {k: copy.deepcopy(v) for k, v in arrow.items() if k not in ROW_DROPPED}
        pickup["__RowId"] = PICKUPS[item]
        for field in DISPLAY_FIELDS:
            pickup[field] = copy.deepcopy(native[field])
        pickup["ActorName"] = item
        pickup["ELinkUserName"] = USERS[item]
        pickup[HEAP] = type(arrow[HEAP])(int(arrow[HEAP]) + int(native[HEAP]))
        pickup[RENDER_HEAP] = type(arrow[RENDER_HEAP])(max(int(arrow[RENDER_HEAP]), int(native[RENDER_HEAP])))
        members = packs[item]
        components = actor_packs.closure([members], PICKUPS[item]).components
        tokens._check_display_row(PICKUPS[item], pickup, [members], components)
        new.append(pickup)
    return _insert(document, ACTOR_INFO, new)


def patch_game_actor_info(data: bytes, items: Iterable[str] = tuple(PICKUPS)) -> bytes:
    """Insert ``Obj_Arrow_Fire``'s row (world behaviour), renamed, for each item's pickup."""
    document, rows = _rows(data, GAME_ACTOR_INFO)
    _need(rows, GAME_ACTOR_INFO, PICKUP_DONOR)
    new = [{**copy.deepcopy(rows[PICKUP_DONOR]), "__RowId": PICKUPS[item]} for item in _items(items)]
    return _insert(document, GAME_ACTOR_INFO, new)


def patch_pouch_actor_info(data: bytes, items: Iterable[str] = tuple(PICKUPS)) -> bytes:
    """Insert each item's row, renamed, with ``PouchGetType: Large``: the native item's own, which it must be (a
    different one would reclassify the item's get). Every other field, and every native row, is unchanged."""
    document, rows = _rows(data, POUCH_ACTOR_INFO)
    items = _items(items)
    _need(rows, POUCH_ACTOR_INFO, *items)
    new = []
    for item in items:
        if (value := rows[item].get("PouchGetType")) != LARGE:
            raise PatchError(f"{POUCH_ACTOR_INFO}: {item} has PouchGetType {value!r}, not {LARGE!r}")
        new.append({**copy.deepcopy(rows[item]), "PouchGetType": LARGE, "__RowId": PICKUPS[item]})
    return _insert(document, POUCH_ACTOR_INFO, new)


def patch_elink(data: bytes, items: Iterable[str] = tuple(PICKUPS), *, effects: songs.SongEffects) -> bytes:
    """The ``.110`` ELink table with each item's glow user (``ocarina_pickup.patch_glow``)."""
    return ocarina_pickup.patch_glow(data, [USERS[item] for item in _items(items)], effects=effects)


@dataclass(frozen=True)
class Delivery:
    """``changes`` (the three tables, the ELink table and maybe ``static``) for the common writer's ``extra_changes``
    and ``new_files`` (the packs)."""

    changes: FileChanges
    new_files: Mapping[str, NewFile]


def native_inputs() -> tuple[str, ...]:
    """Every romfs file :func:`build` and its transforms read, the dictionaries' pack included. The model and
    animation files the copied members name are not read (the game loads them from its own romfs)."""
    return (
        zsdic.PACK_PATH,
        ACTOR_INFO,
        GAME_ACTOR_INFO,
        POUCH_ACTOR_INFO,
        songs.ELINK,
        songs.STATIC,
        getitem.pack_path(PICKUP_DONOR),
        *(getitem.pack_path(item) for item in PICKUPS),
    )


def build(romfs: str | Path, *, with_static: bool = True) -> Delivery:
    """Every :data:`PICKUPS` pack as a new file, the three table changes and the glow (the ELink table, and
    ``static``'s light clone unless ``with_static`` is false because the seed's song or ocarina step adds it).
    Raises :class:`PatchError` when a native input is missing or not as described, or a pack already exists."""
    romfs = Path(romfs)
    for path in native_inputs():
        if not (romfs / path).is_file():
            raise PatchError(f"the dump has no {path}, which the world pickups read")
    for pickup in PICKUPS.values():
        if (romfs / getitem.pack_path(pickup)).exists():
            raise PatchError(f"the dump already has {getitem.pack_path(pickup)}")
    try:
        effects = songs.load_effects()
    except songs.SongEffectsError as error:
        raise PatchError(f"{songs.EFFECTS_TOML.name}: {error}") from error
    dictionaries = zsdic.Dictionaries.from_romfs(romfs)

    def read(path: str) -> bytes:
        return dictionaries.decompress(path, (romfs / path).read_bytes())

    arrow = read(getitem.pack_path(PICKUP_DONOR))
    files = {item: pickup_pack(item, arrow=arrow, item_pack=read(getitem.pack_path(item))) for item in PICKUPS}
    changes = {
        ACTOR_INFO: partial(patch_actor_info, packs={item: sarc.read(file.data) for item, file in files.items()}),
        GAME_ACTOR_INFO: patch_game_actor_info,
        POUCH_ACTOR_INFO: patch_pouch_actor_info,
        songs.ELINK: partial(patch_elink, effects=effects),
    }
    if with_static:
        changes[songs.STATIC] = partial(songs.patch_static, effects=effects)
    return Delivery(changes, {getitem.pack_path(PICKUPS[item]): file for item, file in files.items()})
