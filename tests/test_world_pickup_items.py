"""The Boomerang and the Megaton Hammer on the floor are public: admitted by the table at every floor kind, written
with the world body, and still held to the settings palette and to source identity."""

import copy
from dataclasses import replace

import pytest
from test_floor_ocarinas_songs import boss_heart, boss_setup, floor_heart, floor_tree, world

from clawshot.census.definitions import Definition
from clawshot.formats import byml
from clawshot.formats.byml import U64
from clawshot.generate import FillError, Settings, from_placements, prepare
from clawshot.patch import drops, freestanding
from clawshot.patch import items as item_actors
from clawshot.patch.plan import PatchError

PICKUP = "Obj_Clawshot_Item_Boomerang"
HAMMER_PICKUP = "Obj_Clawshot_Item_Hammer"


def floor_setup(*, palette=None):
    spec, _, _ = boss_setup("Boomerang", "Fairy Ocarina")
    spec["locations"]["Heart A"] = {"type": "Collectable", "vanilla": "Piece of Heart"}
    spec["items"]["Piece of Heart"] = {"class": "normal"}
    spec["regions"][0]["area"] = "Test"
    definitions = [Definition(44, "freestanding", "Test", "Heart A", "Obj_Heart_Piece", "Heart A")]
    settings = Settings(
        shuffle=("Chest", "Freestanding"),
        location_type_items={} if palette is None else {"Freestanding": tuple(palette)},
    )
    spec = freestanding.restrict_spec(spec, definitions)
    _, prepared = prepare(spec, settings)
    effective, step = freestanding.seed_setup(prepared, settings, [floor_heart()], definitions, {})
    return spec, effective, step


def test_the_floor_ceiling_and_external_assignments_admit_the_boomerang():
    spec, settings, step = floor_setup()
    seed = from_placements(spec, 1, settings, {"Heart A": "Boomerang", "Chest": "Piece of Heart"})
    assert seed.placements["Heart A"] == "Boomerang"
    assert step(seed.placements)
    for kind in ("Freestanding", "BossHeart", "Rupee"):
        assert "Boomerang" in drops.floor_items(world("Boomerang"), settings, item_actors.load(), kind=kind)


def test_a_palette_without_the_boomerang_still_refuses_it():
    spec, settings, step = floor_setup(palette=("Piece of Heart",))
    with pytest.raises(FillError, match="may not hold"):
        from_placements(spec, 1, settings, {"Heart A": "Boomerang", "Chest": "Piece of Heart"})
    with pytest.raises(PatchError, match="no floor pickup"):
        step({"Heart A": "Boomerang"})


def test_floor_receipt_is_admitted_without_gift_and_uses_the_world_body():
    spec, settings, step = floor_setup()
    seed = from_placements(spec, 1, settings, {"Heart A": "Boomerang", "Chest": "Piece of Heart"})
    (transform,) = step(seed.placements).values()
    before = floor_tree()
    after = byml.read(transform(byml.write(before)))
    actor = after["Actors"][0]
    assert actor["Gyaml"] == PICKUP
    assert actor["Hash"] == actor["Phive"]["Placement"]["ID"] == 44
    assert float(actor["Translate"][1]) == pytest.approx(float(before["Actors"][0]["Translate"][1]) + 0.3)
    actor["Gyaml"], actor["Translate"] = before["Actors"][0]["Gyaml"], before["Actors"][0]["Translate"]
    assert byml.same(after, before)


@pytest.mark.parametrize("item", ["Boomerang", "Fairy Ocarina"])
def test_an_explicit_palette_without_the_item_is_not_bypassed(item):
    _, _, step = floor_setup(palette=("Piece of Heart",))
    with pytest.raises(PatchError, match="no floor pickup"):
        step({"Heart A": item})


def test_world_body_preserves_every_saved_copy_and_rejects_other_sources():
    loc = replace(floor_heart(), files=("Banc/Test/Child.bcett.byml.zs", "Banc/Test/Adult.bcett.byml.zs"))
    before = floor_tree()
    before["Actors"][0]["Presence"] = {"FlagName": "Source44", "IsNegation": False}
    changes = freestanding.changes({44: PICKUP}, [loc])
    assert set(changes) == set(loc.files)
    for transform in changes.values():
        after = byml.read(transform(byml.write(before)))
        actor = after["Actors"][0]
        assert actor["Gyaml"] == PICKUP
        assert float(actor["Translate"][1]) == pytest.approx(111.8)
        actor["Gyaml"], actor["Translate"] = before["Actors"][0]["Gyaml"], before["Actors"][0]["Translate"]
        assert byml.same(after, before)
    assert drops.changes({42: PICKUP}, [boss_heart()])  # the boss-heart writer admits it too
    with pytest.raises(PatchError, match="not a saved freestanding heart piece"):
        freestanding.changes({42: PICKUP}, [boss_heart()])


@pytest.mark.parametrize("pickup", ["Obj_Arrow_Fire", "Item_Boomerang", "Item_Hammer"])
def test_bare_native_majors_are_never_written(pickup):
    with pytest.raises(PatchError, match="not a supported floor pickup"):
        freestanding.changes({44: pickup}, [floor_heart()])


def test_the_hammer_is_written_with_the_world_body():
    (transform,) = freestanding.changes({44: HAMMER_PICKUP}, [floor_heart()]).values()
    after = byml.read(transform(byml.write(floor_tree())))
    assert after["Actors"][0]["Gyaml"] == HAMMER_PICKUP


def test_two_floors_in_one_file_each_take_their_own_world_item():
    tree = floor_tree()
    twin = copy.deepcopy(tree["Actors"][0])
    twin["Hash"] = twin["Phive"]["Placement"]["ID"] = U64(45)
    tree["Actors"].append(twin)
    targets = {44: PICKUP, 45: HAMMER_PICKUP}
    hearts = [floor_heart(), replace(floor_heart(), id=45)]
    (transform,) = freestanding.changes(targets, hearts).values()
    after = byml.read(transform(byml.write(tree)))
    assert {int(actor["Hash"]): actor["Gyaml"] for actor in after["Actors"]} == targets
