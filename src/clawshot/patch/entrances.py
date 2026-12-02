"""Retarget native paired front mouths, preserving physical triggers and native blue warps."""

from collections import defaultdict
from collections.abc import Callable
from copy import deepcopy
from pathlib import Path
from typing import Any

from clawshot.formats import byml, zsdic
from clawshot.generate.entrances import ActorRef, mouths, validate
from clawshot.patch.plan import PatchError
from clawshot.world.model import World

BANC_INFO = "RSDB/GameBancInfo.Product.111.rstbl.byml.zs"
PARAM_DIR = "Banc/GameBancParam"
PARAM_SUFFIX = ".game__banc__GameBancParam.bgyml"
RESOURCE_FIELDS = ("BancParamName", "BancResourcePath", "HasMQ")
STARTS = "Banc/BancBasedResource/StartPos.byml.zs"
ACTOR = "FieldAndDungeonEntranceEventRequestActor"
ROUTE_FIELDS = frozenset(
    {
        "FirstEventName",
        "NextBancParamNameChild",
        "NextBancParamNameAdult",
        "NextStartPosName",
        "NextEventName",
        "InitEventFlag",
        "InitEventName",
    }
)


def _actor(tree: dict, reference: ActorRef) -> dict:
    selected = [actor for actor in tree.get("Actors", ()) if int(actor["Hash"]) == reference.hash]
    if len(selected) != 1 or selected[0].get("Gyaml") != ACTOR:
        raise PatchError(f"{reference.file}: expected one {ACTOR} Hash {reference.hash}, found {selected}")
    actor = selected[0]
    dynamic = actor.get("Dynamic", {})
    if dynamic.get("FirstEventName") != "Dm_SY_BancChangeGo" or set(dynamic) - ROUTE_FIELDS:
        raise PatchError(f"{reference.file}: unsupported departure contract for {reference.hash}: {dynamic}")
    for field in ("NextBancParamNameChild", "NextBancParamNameAdult", "NextStartPosName", "NextEventName"):
        if not isinstance(dynamic.get(field), str) or not dynamic[field]:
            raise PatchError(f"{reference.file}: missing route {field} for {reference.hash}: {dynamic}")
    return actor


def _write_checked(document: byml.Document) -> bytes:
    data = byml.dump(document)
    if difference := byml.difference(document.root, byml.read(data)):
        raise PatchError(f"entrance BYML readback differs: {difference}")
    return data


def _route_transform(edits: tuple[tuple[ActorRef, dict, dict], ...]) -> Callable[[bytes], bytes]:
    def transform(data: bytes) -> bytes:
        document = byml.load(data)
        for reference, expected, replacement in edits:
            actor = _actor(document.root, reference)
            if not byml.same(actor["Dynamic"], expected):
                raise PatchError(
                    f"{reference.file}: entrance {reference.hash} changed before retargeting: "
                    f"{byml.difference(actor['Dynamic'], expected)}"
                )
            actor["Dynamic"] = deepcopy(replacement)
        return _write_checked(document)

    return transform


def _front_unit(tree: dict, banc: str, *, reverse: bool) -> dict:
    selected = []
    for unit in tree.get("OptimizeChangeBancUnits", ()):
        if unit.get("BancParamName") != banc or "EnableGameDataHash" in unit or unit.get("IsReverse"):
            continue
        positions = unit.get("BasePos", ())
        if reverse:
            matches = len(positions) == 1 and unit.get("IsUseFailSafe") is True
        else:
            matches = len(positions) == 2 and byml.same(positions[0], positions[1]) and unit.get("HasMQ") is True
        if matches:
            selected.append(unit)
    if len(selected) != 1 or any(field not in selected[0] for field in RESOURCE_FIELDS):
        raise PatchError(f"expected one native {'return' if reverse else 'entry'} preload for {banc}: {selected}")
    return selected[0]


def _unit_transform(edits: tuple[tuple[dict, dict], ...]) -> Callable[[bytes], bytes]:
    def transform(data: bytes) -> bytes:
        document = byml.load(data)
        for expected, replacement in edits:
            selected = [unit for unit in document.root.get("OptimizeChangeBancUnits", ()) if byml.same(unit, expected)]
            if len(selected) != 1:
                raise PatchError(f"native front preload changed before retargeting: {expected}; found {selected}")
            # BasePos, radius, priority, era gates and fail-safe belong to the source mouth.
            selected[0].update(replacement)
        return _write_checked(document)

    return transform


def changes(romfs: str | Path, world: World) -> dict[str, Callable[[bytes], bytes]]:
    if not world.entrances:
        return {}
    validate(world.entrances)
    moved = tuple((source, target) for source, target in world.entrances if source != target)
    if not moved:
        return {}
    root = Path(romfs)
    dictionaries = zsdic.Dictionaries.from_romfs(root)
    trees: dict[str, Any] = {}

    def read(path: str) -> Any:
        if path not in trees:
            data = (root / path).read_bytes()
            trees[path] = byml.read(dictionaries.decompress(path, data) if path.endswith(".zs") else data)
        return trees[path]

    def effective_param(banc: str, active: tuple[str, ...] = ()) -> dict:
        path = f"{PARAM_DIR}/{banc}{PARAM_SUFFIX}"
        if banc in active:
            raise PatchError(f"cyclic GameBancParam inheritance: {(*active, banc)}")
        tree = read(path)
        parent = tree.get("$parent")
        if parent is None:
            return tree
        prefix, suffix = f"Work/{PARAM_DIR}/", ".game__banc__GameBancParam.gyml"
        if not isinstance(parent, str) or not parent.startswith(prefix) or not parent.endswith(suffix):
            raise PatchError(f"{path}: unsupported GameBancParam parent {parent!r}")
        name = parent.removeprefix(prefix).removesuffix(suffix)
        if "/" in name or "\\" in name or name in (".", ".."):
            raise PatchError(f"{path}: unsupported GameBancParam parent {parent!r}")
        return {**effective_param(name, (*active, banc)), **tree}

    starts = read(STARTS)
    rows = read(BANC_INFO)
    banc_names = {row["__RowId"] for row in rows}
    definitions = {mouth.id: mouth for mouth in mouths()}
    routes: dict[ActorRef, dict] = {}
    selected = {name for pair in moved for name in pair}
    for name in sorted(selected):
        mouth = definitions[name]
        outer_bancs = {
            age: Path(reference.file).name.removesuffix("_Static.bcett.byml.zs")
            for age, reference in zip(("Child", "Adult"), mouth.outer, strict=True)
        }
        if effective_param(mouth.banc).get("IsForceSwitchChildOrAdult", False):
            raise PatchError(f"{mouth.banc}: a shuffled dungeon may not force an era")
        for age, banc in outer_bancs.items():
            param = effective_param(banc)
            if not param.get("IsForceSwitchChildOrAdult", False) or (
                param.get("IsChildWhenChangeBanc", True) is not (age == "Child")
            ):
                raise PatchError(f"{banc}: expected the native {age.lower()}-forced outer layer")
        for reference in (*mouth.outer, mouth.inner):
            dynamic = _actor(read(reference.file), reference)["Dynamic"]
            for age in ("Child", "Adult"):
                banc = dynamic[f"NextBancParamName{age}"]
                start = dynamic["NextStartPosName"]
                if banc not in banc_names or start not in starts.get(banc, {}):
                    raise PatchError(f"{reference.file}: unresolved native {age} destination {banc}/{start}")
                if reference != mouth.inner and banc != mouth.banc:
                    raise PatchError(f"{reference.file}: expected {mouth.banc}, got {banc} for {reference.hash}")
                if reference == mouth.inner and banc != outer_bancs[age]:
                    raise PatchError(f"{reference.file}: wrong-era return {banc}, expected {outer_bancs[age]}")
            routes[reference] = deepcopy(dynamic)
    edits: dict[str, list[tuple[ActorRef, dict, dict]]] = defaultdict(list)
    for source, target in moved:
        outer, inner = definitions[source], definitions[target]
        for reference, donor in zip(outer.outer, inner.outer, strict=True):
            edits[reference.file].append((reference, routes[reference], routes[donor]))
        # Outer source -> inner target implies inner target -> outer source.
        edits[inner.inner.file].append((inner.inner, routes[inner.inner], routes[outer.inner]))
    result = {path: _route_transform(tuple(rows)) for path, rows in sorted(edits.items())}
    unit_edits: dict[str, list[tuple[dict, dict]]] = defaultdict(list)

    def resource(unit: dict) -> dict:
        return {field: deepcopy(unit[field]) for field in RESOURCE_FIELDS}

    for source, target in moved:
        outer, inner = definitions[source], definitions[target]
        for reference, donor in zip(outer.outer, inner.outer, strict=True):
            banc = Path(reference.file).name.removesuffix("_Static.bcett.byml.zs")
            donor_banc = Path(donor.file).name.removesuffix("_Static.bcett.byml.zs")
            path = f"{PARAM_DIR}/{banc}{PARAM_SUFFIX}"
            original = _front_unit(read(path), outer.banc, reverse=False)
            replacement = _front_unit(read(f"{PARAM_DIR}/{donor_banc}{PARAM_SUFFIX}"), inner.banc, reverse=False)
            unit_edits[path].append((deepcopy(original), resource(replacement)))
            inner_path = f"{PARAM_DIR}/{inner.banc}{PARAM_SUFFIX}"
            # Two age-qualified reverse units share a source position, not one overwritten unit.
            original = _front_unit(read(inner_path), donor_banc, reverse=True)
            replacement = _front_unit(read(f"{PARAM_DIR}/{outer.banc}{PARAM_SUFFIX}"), banc, reverse=True)
            unit_edits[inner_path].append((deepcopy(original), resource(replacement)))
    result.update({path: _unit_transform(tuple(rows)) for path, rows in sorted(unit_edits.items())})
    return result
