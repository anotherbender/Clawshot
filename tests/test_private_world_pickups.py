"""Private world-pickup floors (Boomerang, Megaton Hammer) must not leak into public/kind admission, cross their
grants or lose source identity."""

import copy
from dataclasses import replace

import pytest
from test_floor_ocarinas_songs import boss_heart, boss_setup, floor_heart, floor_tree, world

from clawshot.census.definitions import Definition
from clawshot.formats import byml
from clawshot.formats.byml import U64
from clawshot.generate import FillError, Settings, from_placements, prepare
from clawshot.patch import drops, freestanding, world_pickups
from clawshot.patch import items as item_actors
from clawshot.patch.plan import PatchError

ITEMS = ("Boomerang", "Megaton Hammer")
OTHER = {"Boomerang": "Megaton Hammer", "Megaton Hammer": "Boomerang"}


def floor_setup(*, private=False, palette=None, items=ITEMS):
    spec, _, _ = boss_setup(*items, "Fairy Ocarina")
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
    effective, step = freestanding.seed_setup(
        prepared, settings, [floor_heart()], definitions, {}, private_world_pickups=private
    )
    return spec, effective, step


def written(step, item: str) -> str:
    (transform,) = step({"Heart A": item}).values()
    return byml.read(transform(byml.write(floor_tree())))["Actors"][0]["Gyaml"]


def test_each_logical_item_maps_to_the_pickup_of_its_own_canonical_grant():
    actors = item_actors.load().actors
    assert set(world_pickups.LOGICAL_ITEMS) == set(ITEMS)
    for item, pickup in world_pickups.LOGICAL_ITEMS.items():
        assert world_pickups.PICKUPS[actors[item]] == pickup  # Megaton Hammer: Item_Hammer's pickup
    assert len(set(world_pickups.PICKUPS.values())) == len(world_pickups.PICKUPS)


@pytest.mark.parametrize("item", ITEMS)
def test_public_floor_ceiling_and_external_assignments_still_refuse_world_items(item):
    spec, settings, step = floor_setup()
    assert item not in settings.location_type_items["Freestanding"]
    with pytest.raises(FillError, match="may not hold"):
        from_placements(spec, 1, settings, {"Heart A": item, "Chest": "Piece of Heart"})
    with pytest.raises(PatchError, match="no floor pickup"):
        step({"Heart A": item})
    for kind in ("Freestanding", "BossHeart", "Rupee"):
        assert item not in drops.floor_items(world(item), settings, item_actors.load(), kind=kind)


@pytest.mark.parametrize("pickup", sorted({*world_pickups.PICKUPS, *world_pickups.PICKUPS.values()}))
def test_public_raw_writers_refuse_canonical_and_generated_world_items(pickup):
    with pytest.raises(PatchError, match="not a supported floor pickup"):
        freestanding.changes({44: pickup}, [floor_heart()])
    with pytest.raises(PatchError, match="not a supported boss-heart pickup"):
        drops.changes({42: pickup}, [boss_heart()])


@pytest.mark.parametrize("item", ITEMS)
def test_private_floor_receipt_is_admitted_without_gift_and_uses_its_own_world_body(item):
    spec, settings, step = floor_setup(private=True)
    assert set(ITEMS) <= set(settings.location_type_items["Freestanding"])
    seed = from_placements(spec, 1, settings, {"Heart A": item, "Chest": "Piece of Heart"})
    (transform,) = step(seed.placements).values()
    before = floor_tree()
    after = byml.read(transform(byml.write(before)))
    actor = after["Actors"][0]
    assert actor["Gyaml"] == world_pickups.LOGICAL_ITEMS[item] != world_pickups.LOGICAL_ITEMS[OTHER[item]]
    assert actor["Hash"] == actor["Phive"]["Placement"]["ID"] == 44
    assert float(actor["Translate"][1]) == pytest.approx(float(before["Actors"][0]["Translate"][1]) + 0.3)
    actor["Gyaml"], actor["Translate"] = before["Actors"][0]["Gyaml"], before["Actors"][0]["Translate"]
    assert byml.same(after, before)


@pytest.mark.parametrize("item", ITEMS)
def test_private_opt_in_admits_only_the_world_items_the_world_holds(item):
    absent = OTHER[item]
    spec, settings, step = floor_setup(private=True, items=(item,))
    palette = settings.location_type_items["Freestanding"]
    assert item in palette and absent not in palette
    with pytest.raises(FillError, match="unknown item"):
        from_placements(spec, 1, settings, {"Heart A": absent, "Chest": "Piece of Heart"})
    with pytest.raises(PatchError, match="no floor pickup"):
        step({"Heart A": absent})
    assert written(step, item) == world_pickups.LOGICAL_ITEMS[item]


@pytest.mark.parametrize("item", [*ITEMS, "Fairy Ocarina"])
def test_private_opt_in_does_not_bypass_explicit_palette_or_fairy_hold(item):
    if item == "Fairy Ocarina":
        palettes = [None, ("Piece of Heart",)]
    else:
        palettes = [("Piece of Heart",), ("Piece of Heart", OTHER[item])]  # naming the other item admits it alone
    for palette in palettes:
        _, settings, step = floor_setup(private=True, palette=palette)
        assert item not in settings.location_type_items["Freestanding"]
        with pytest.raises(PatchError, match="no floor pickup"):
            step({"Heart A": item})


@pytest.mark.parametrize("item", ITEMS)
def test_an_explicit_palette_naming_one_world_item_admits_it_alone(item):
    _, _, step = floor_setup(private=True, palette=("Piece of Heart", item))
    assert written(step, item) == world_pickups.LOGICAL_ITEMS[item]


@pytest.mark.parametrize("pickup", sorted(world_pickups.PICKUPS.values()))
def test_private_body_preserves_every_saved_copy_and_rejects_other_sources(pickup):
    loc = replace(floor_heart(), files=("Banc/Test/Child.bcett.byml.zs", "Banc/Test/Adult.bcett.byml.zs"))
    before = floor_tree()
    before["Actors"][0]["Presence"] = {"FlagName": "Source44", "IsNegation": False}
    with pytest.raises(PatchError, match="not a supported floor pickup"):
        freestanding.changes({44: pickup}, [loc])
    changes = freestanding.changes({44: pickup}, [loc], private_world_pickups=True)
    assert set(changes) == set(loc.files)
    for transform in changes.values():
        after = byml.read(transform(byml.write(before)))
        actor = after["Actors"][0]
        assert actor["Gyaml"] == pickup
        assert float(actor["Translate"][1]) == pytest.approx(111.8)
        actor["Gyaml"], actor["Translate"] = before["Actors"][0]["Gyaml"], before["Actors"][0]["Translate"]
        assert byml.same(after, before)
    with pytest.raises(PatchError, match="not a supported boss-heart pickup"):
        drops.changes({42: pickup}, [boss_heart()])
    with pytest.raises(PatchError, match="not a saved freestanding heart piece"):
        freestanding.changes({42: pickup}, [boss_heart()], private_world_pickups=True)


def test_two_private_floors_in_one_file_each_take_their_own_world_item():
    tree = floor_tree()
    twin = copy.deepcopy(tree["Actors"][0])
    twin["Hash"] = twin["Phive"]["Placement"]["ID"] = U64(45)
    tree["Actors"].append(twin)
    targets = {44: world_pickups.LOGICAL_ITEMS["Boomerang"], 45: world_pickups.LOGICAL_ITEMS["Megaton Hammer"]}
    hearts = [floor_heart(), replace(floor_heart(), id=45)]
    (transform,) = freestanding.changes(targets, hearts, private_world_pickups=True).values()
    after = byml.read(transform(byml.write(tree)))
    assert {int(actor["Hash"]): actor["Gyaml"] for actor in after["Actors"]} == targets


@pytest.mark.parametrize("pickup", ["Obj_Arrow_Fire", "Item_Boomerang", "Item_Hammer", "Obj_Clawshot_Item_HeavyBoot"])
def test_private_opt_in_never_enables_bare_or_unapproved_majors(pickup):
    with pytest.raises(PatchError, match="not a supported floor pickup"):
        freestanding.changes({44: pickup}, [floor_heart()], private_world_pickups=True)
