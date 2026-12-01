"""Synthetic native files: paired routes and front-only preloads are changed atomically."""

from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace

import pytest
from test_dungeon_entrances import swapped as swapped

from clawshot.formats import byml, zsdic
from clawshot.patch import entrances
from clawshot.patch.plan import PatchError


def point(x):
    return {"X": float(x), "Y": 2.0, "Z": -3.0}


def unit(banc, *, reverse=False, boss=False, side=False, x=1):
    positions = [point(x)] if reverse else [point(x), point(x)]
    result = {
        "BancParamName": banc,
        "BancResourcePath": f"synthetic/scene/{banc}.json",
        "HasMQ": not reverse,
        "BasePos": positions,
        "LoadRadius": float(25 + x),
        "Priority": byml.I32(x),
    }
    if reverse and not side:
        result["IsUseFailSafe"] = True
    if boss:
        result["EnableGameDataHash"] = byml.U32(1234)
        result.pop("IsUseFailSafe", None)
    return result


@pytest.fixture
def native(tmp_path, monkeypatch, swapped):
    _, _, world = swapped
    monkeypatch.setattr(
        zsdic.Dictionaries,
        "from_romfs",
        lambda root: SimpleNamespace(decompress=lambda path, data: data),
    )
    trees = {}
    starts = {}
    for index, mouth in enumerate(entrances.mouths(), 1):
        if mouth.fixed_reason:
            continue
        outside = [Path(ref.file).name.removesuffix("_Static.bcett.byml.zs") for ref in mouth.outer]
        refs = (*mouth.outer, mouth.inner)
        for reference in refs:
            inner = reference == mouth.inner
            route = {
                "FirstEventName": "Dm_SY_BancChangeGo",
                "NextBancParamNameChild": outside[0] if inner else mouth.banc,
                "NextBancParamNameAdult": outside[1] if inner else mouth.banc,
                "NextStartPosName": "front" if inner else "start",
                "NextEventName": f"synthetic_{'return' if inner else 'arrive'}_{mouth.id}",
            }
            if not inner:
                route.update(InitEventFlag=f"synthetic_seen_{mouth.id}", InitEventName=f"synthetic_intro_{mouth.id}")
            trees[reference.file] = {
                "Actors": [
                    {
                        "Hash": byml.U64(reference.hash),
                        "Gyaml": entrances.ACTOR,
                        "Dynamic": route,
                        "Translate": [1.0, 2.0, -3.0],
                        "Links": [{"Dst": byml.U64(42)}],
                    },
                    {"Hash": byml.U64(42), "Gyaml": "SyntheticSourceBlocker", "Dynamic": {"Locked": True}},
                ],
                "AiGroups": [{"Name": "synthetic_source_trigger"}],
            }
        starts[mouth.banc] = {"start": {}}
        for age, banc in zip(("Child", "Adult"), outside, strict=True):
            starts[banc] = {"front": {}}
            param = {
                "OptimizeChangeBancUnits": [unit(mouth.banc, x=index), unit("SyntheticNeighbor", x=100)],
                "IsChildWhenChangeBanc": age == "Child",
            }
            if age == "Child":
                param["IsForceSwitchChildOrAdult"] = True
            else:
                param["$parent"] = f"Work/{entrances.PARAM_DIR}/{outside[0]}.game__banc__GameBancParam.gyml"
            trees[f"{entrances.PARAM_DIR}/{banc}{entrances.PARAM_SUFFIX}"] = param
        trees[f"{entrances.PARAM_DIR}/{mouth.banc}{entrances.PARAM_SUFFIX}"] = {
            "IsForceSwitchChildOrAdult": False,
            "OptimizeChangeBancUnits": [
                row
                for banc in outside
                for row in (
                    unit(banc, reverse=True, x=index),
                    unit(banc, reverse=True, boss=True, x=90),
                    unit(banc, reverse=True, side=True, x=50),
                )
            ],
        }
    trees[entrances.STARTS] = starts
    trees[entrances.BANC_INFO] = [{"__RowId": name} for name in sorted(starts)]
    for relative, tree in trees.items():
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(byml.write(tree))
    originals = {relative: byml.read((tmp_path / relative).read_bytes()) for relative in trees}
    return tmp_path, world, originals


def test_routes_and_both_era_preloads_move_without_source_or_boss_changes(native):
    root, world, original = native
    changes = entrances.changes(root, world)
    changed = {path: byml.read(transform((root / path).read_bytes())) for path, transform in changes.items()}
    definitions = {mouth.id: mouth for mouth in entrances.mouths()}
    expected = deepcopy(original)
    for source, target in world.entrances:
        if source == target:
            continue
        outer, inner = definitions[source], definitions[target]
        for reference, donor in zip(outer.outer, inner.outer, strict=True):
            expected[reference.file]["Actors"][0]["Dynamic"] = original[donor.file]["Actors"][0]["Dynamic"]
            banc = Path(reference.file).name.removesuffix("_Static.bcett.byml.zs")
            donor_banc = Path(donor.file).name.removesuffix("_Static.bcett.byml.zs")
            path = f"{entrances.PARAM_DIR}/{banc}{entrances.PARAM_SUFFIX}"
            donor_path = f"{entrances.PARAM_DIR}/{donor_banc}{entrances.PARAM_SUFFIX}"
            source_unit = expected[path]["OptimizeChangeBancUnits"][0]
            donor_unit = original[donor_path]["OptimizeChangeBancUnits"][0]
            source_unit.update({key: donor_unit[key] for key in entrances.RESOURCE_FIELDS})
            inside_path = f"{entrances.PARAM_DIR}/{inner.banc}{entrances.PARAM_SUFFIX}"
            donor_path = f"{entrances.PARAM_DIR}/{outer.banc}{entrances.PARAM_SUFFIX}"
            source_unit = entrances._front_unit(expected[inside_path], donor_banc, reverse=True)
            donor_unit = entrances._front_unit(original[donor_path], banc, reverse=True)
            source_unit.update({key: donor_unit[key] for key in entrances.RESOURCE_FIELDS})
        expected[inner.inner.file]["Actors"][0]["Dynamic"] = original[outer.inner.file]["Actors"][0]["Dynamic"]
    assert set(changed) == {path for path in expected if not byml.same(expected[path], original[path])}
    for path, tree in changed.items():
        assert byml.same(tree, expected[path]), (path, byml.difference(tree, expected[path]))


def test_writer_refuses_an_already_changed_route(native):
    root, world, original = native
    changes = entrances.changes(root, world)
    path = next(path for path in changes if "_Static.bcett" in path)
    altered = deepcopy(original[path])
    altered["Actors"][0]["Dynamic"]["NextEventName"] = "synthetic_unrelated_prior_route"
    with pytest.raises(PatchError, match="changed before retargeting"):
        changes[path](byml.write(altered))


def test_duplicate_front_preload_fails_instead_of_touching_a_boss_or_side_unit(native):
    root, world, original = native
    mouth = next(mouth for mouth in entrances.mouths() if mouth.id == "forest")
    path = f"{entrances.PARAM_DIR}/{mouth.banc}{entrances.PARAM_SUFFIX}"
    altered = deepcopy(original[path])
    altered["OptimizeChangeBancUnits"].append(deepcopy(altered["OptimizeChangeBancUnits"][0]))
    (root / path).write_bytes(byml.write(altered))
    with pytest.raises(PatchError, match="expected one native return preload"):
        entrances.changes(root, world)


def test_forced_era_dungeon_is_refused_before_any_output(native):
    root, world, original = native
    path = f"{entrances.PARAM_DIR}/FireTemple{entrances.PARAM_SUFFIX}"
    altered = deepcopy(original[path])
    altered["IsForceSwitchChildOrAdult"] = True
    (root / path).write_bytes(byml.write(altered))
    with pytest.raises(PatchError, match="may not force an era"):
        entrances.changes(root, world)
