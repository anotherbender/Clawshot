"""Ordinary placed rupees: retain native pickup identity and each source's saved Hash.

This adapter admits native rupee replacements only. It does not infer that a saved
source can deliver an arbitrary floor actor or that a script-bound source is safe.
"""

# SPDX-License-Identifier: Apache-2.0
# Changed from Goggles of Truth by AbyssDragonModding, src/game/world.zig
# (stageKind, scrub_drop_flag, scanStages) and src/generator/patches.zig (patchActor),
# at 523487f37adf5637c28786c752d5124e5865d06e: Zig -> Python, exact saved-source
# qualification, per-copy snapshots and fail-closed script checks for Clawshot's
# writer. See _goggles/LICENSE.txt, _goggles/THIRD_PARTY.md and root NOTICE.

import copy
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from functools import partial
from pathlib import PurePosixPath
from typing import Any

from clawshot.census.scan import Location
from clawshot.formats import byml
from clawshot.patch.plan import PatchError
from clawshot.patch.write import FileChanges

ACTORS = frozenset({"Obj_Rupee_Green", "Obj_Rupee_Blue", "Obj_Rupee_Red", "Obj_Rupee_Purple"})
SCRUB_DROP_FLAG = "Enemy_Scrub_Deku_ItemDrop"
EXCLUDED_AREAS = frozenset({"BancBasedResource", "DreamWorld", "SageRoom"})


@dataclass(frozen=True)
class Source:
    """A qualified location and private native snapshots, never serialized into the catalogue."""

    location: Location
    copies: tuple[tuple[str, dict[str, Any]], ...]


def _references(tree: Mapping, actor_id: int) -> list[Any]:
    refs = [
        ref
        for group in tree.get("AiGroups", [])
        for ref in group.get("References", [])
        if ref.get("Reference") == actor_id
    ]
    for key in ("SimultaneousGroups", "FarDeleteGroups"):
        refs.extend({key: group} for group in tree.get(key, []) if actor_id in group)
    for actor in tree.get("Actors", []):
        refs.extend(link for link in actor.get("Links", []) if link.get("Dst") == actor_id)
    return refs


def _check_actor(path: str, actor: Mapping, location: Location, tree: Mapping) -> None:
    if actor.get("Gyaml") != location.actor or actor.get("Phive", {}).get("Placement", {}).get("ID") != location.id:
        raise PatchError(f"{path}: rupee {location.id} lost its native actor/placement identity: {actor!r}")
    presence = actor.get("Presence") or {}
    if str(presence.get("FlagName", "")).startswith(SCRUB_DROP_FLAG):
        raise PatchError(f"{path}: rupee {location.id} is a scrub-gated drop")
    if presence:
        raise PatchError(f"{path}: rupee {location.id} has an unaudited Presence: {presence!r}")
    dynamic = actor.get("Dynamic") or {}
    expected = {"IsInZoraRiver": True} if location.area == "ZoraRiver" else {}
    if not byml.same(dynamic, expected):
        raise PatchError(f"{path}: rupee {location.id} has unexpected instance parameters: {dynamic!r}")
    refs = _references(tree, location.id)
    if actor.get("Links") or actor.get("Rails") or refs:
        raise PatchError(f"{path}: rupee {location.id} has unaudited script/group/link bindings: {refs!r}")


def qualify(location: Location, banc: Mapping[str, Any], game_data: Mapping[str, Any]) -> Source:
    """Validate every exact copy and permanent saved row before constructing a writer.

    ``banc`` holds decompressed trees for all files in the census location. Neither
    native data nor snapshots are written to the repository or the player's dump.
    """
    if (
        location.kind != "rupee"
        or location.actor not in ACTORS
        or location.vanilla_item != location.actor
        or not location.has_save_flag
        or not location.files
    ):
        raise PatchError(f"{location.id}: not a saved ordinary placed rupee")
    if len(set(location.files)) != len(location.files):
        raise PatchError(f"{location.id}: duplicate rupee source files")
    observed = {
        path
        for path, tree in banc.items()
        if isinstance(tree, Mapping) and any(actor.get("Hash") == location.id for actor in tree.get("Actors", []))
    }
    if observed != set(location.files):
        raise PatchError(f"{location.id}: rupee copy files differ from census: {sorted(observed)!r}")
    rows = [row for row in game_data.get("Data", {}).get("Bool64bitKey", []) if row.get("Hash") == location.id]
    if len(rows) != 1 or rows[0].get("ResetTypeValue") != 24 or rows[0].get("SaveFileIndex") != 0:
        raise PatchError(f"{location.id}: expected one permanent saved rupee row (reset24/file0): {rows!r}")
    copies = []
    for path in location.files:
        parts = PurePosixPath(path).parts
        if (
            len(parts) != 3
            or parts[0] != "Banc"
            or parts[1] != location.area
            or parts[1] in EXCLUDED_AREAS
            or parts[2].startswith("Demo_")
            or not parts[2].endswith(".bcett.byml.zs")
        ):
            raise PatchError(f"{location.id}: not an eligible rupee placement file: {path!r}")
        tree = banc.get(path)
        if not isinstance(tree, Mapping) or not isinstance(tree.get("Actors"), list):
            raise PatchError(f"{path}: missing rupee placement tree")
        found = [actor for actor in tree["Actors"] if actor.get("Hash") == location.id]
        if len(found) != 1:
            raise PatchError(f"{path}: expected one rupee {location.id}, found {len(found)}: {found!r}")
        _check_actor(path, found[0], location, tree)
        copies.append((path, copy.deepcopy(found[0])))
    return Source(location, tuple(copies))


def _transform(data: bytes, *, path: str, targets: Sequence[tuple[Source, dict, str]]) -> bytes:
    document = byml.load(data)
    tree = document.root
    actors = tree.get("Actors") if isinstance(tree, Mapping) else None
    if not isinstance(actors, list):
        raise PatchError(f"{path}: no Actors list for rupee replacements")
    edits = []
    for source, original, pickup in targets:
        location = source.location
        found = [actor for actor in actors if actor.get("Hash") == location.id]
        if len(found) != 1 or not byml.same(found[0], original):
            raise PatchError(f"{path}: stale rupee {location.id}: {found!r}")
        _check_actor(path, found[0], location, tree)
        edits.append((found[0], pickup))
    for actor, pickup in edits:
        actor["Gyaml"] = pickup
    result = byml.dump(document)
    if (difference := byml.difference(tree, byml.read(result))) is not None:
        raise PatchError(f"{path}: changed rupees do not read back: {difference}")
    return result


def changes(placements: Mapping[int, str], sources: Sequence[Source]) -> FileChanges:
    """Swap native rupee colours only; unchanged sources need no file delta.

    Source completion stays independent of the reward actor. A different Hash
    giving the same reward remains an independent check, including across ages.
    """
    by_id = {source.location.id: source for source in sources}
    if len(by_id) != len(sources):
        raise PatchError("duplicate qualified rupee source identities")
    files: dict[str, list[tuple[Source, dict, str]]] = {}
    for actor_id, pickup in placements.items():
        source = by_id.get(actor_id)
        if source is None:
            raise PatchError(f"{actor_id}: no qualified rupee source")
        if pickup not in ACTORS:
            raise PatchError(f"{actor_id}: {pickup!r} is not a qualified native rupee replacement")
        if pickup == source.location.actor:
            continue
        for path, original in source.copies:
            files.setdefault(path, []).append((source, copy.deepcopy(original), pickup))
    return {path: partial(_transform, path=path, targets=tuple(targets)) for path, targets in sorted(files.items())}
