"""Private Boomerang floors must not leak into public/kind admission or lose source identity."""

from dataclasses import replace

import pytest
from test_floor_ocarinas_songs import boss_heart, boss_setup, floor_heart, floor_tree, world

from clawshot.census.definitions import Definition
from clawshot.formats import byml
from clawshot.generate import FillError, Settings, from_placements, prepare
from clawshot.patch import drops, freestanding, world_pickups
from clawshot.patch import items as item_actors
from clawshot.patch.plan import PatchError

PICKUP = world_pickups.PICKUPS["Item_Boomerang"]


def floor_setup(*, private=False, palette=None):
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
    effective, step = freestanding.seed_setup(
        prepared, settings, [floor_heart()], definitions, {}, private_world_pickups=private
    )
    return spec, effective, step


def test_public_floor_ceiling_and_external_assignments_still_refuse_boomerang():
    spec, settings, step = floor_setup()
    with pytest.raises(FillError, match="may not hold"):
        from_placements(spec, 1, settings, {"Heart A": "Boomerang", "Chest": "Piece of Heart"})
    with pytest.raises(PatchError, match="no floor pickup"):
        step({"Heart A": "Boomerang"})
    for kind in ("Freestanding", "BossHeart", "Rupee"):
        assert "Boomerang" not in drops.floor_items(world("Boomerang"), settings, item_actors.load(), kind=kind)


def test_private_floor_receipt_is_admitted_without_gift_and_uses_the_world_body():
    spec, settings, step = floor_setup(private=True)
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
def test_private_opt_in_does_not_bypass_explicit_palette_or_fairy_hold(item):
    for palette in (None, ("Piece of Heart",)) if item == "Fairy Ocarina" else (("Piece of Heart",),):
        _, _, step = floor_setup(private=True, palette=palette)
        with pytest.raises(PatchError, match="no floor pickup"):
            step({"Heart A": item})


def test_private_body_preserves_every_saved_copy_and_rejects_other_sources():
    loc = replace(floor_heart(), files=("Banc/Test/Child.bcett.byml.zs", "Banc/Test/Adult.bcett.byml.zs"))
    before = floor_tree()
    before["Actors"][0]["Presence"] = {"FlagName": "Source44", "IsNegation": False}
    with pytest.raises(PatchError, match="not a supported floor pickup"):
        freestanding.changes({44: PICKUP}, [loc])
    changes = freestanding.changes({44: PICKUP}, [loc], private_world_pickups=True)
    assert set(changes) == set(loc.files)
    for transform in changes.values():
        after = byml.read(transform(byml.write(before)))
        actor = after["Actors"][0]
        assert actor["Gyaml"] == PICKUP
        assert float(actor["Translate"][1]) == pytest.approx(111.8)
        actor["Gyaml"], actor["Translate"] = before["Actors"][0]["Gyaml"], before["Actors"][0]["Translate"]
        assert byml.same(after, before)
    with pytest.raises(PatchError, match="not a supported boss-heart pickup"):
        drops.changes({42: PICKUP}, [boss_heart()])
    with pytest.raises(PatchError, match="not a saved freestanding heart piece"):
        freestanding.changes({42: PICKUP}, [boss_heart()], private_world_pickups=True)


@pytest.mark.parametrize("pickup", ["Obj_Arrow_Fire", "Item_Boomerang", "Obj_Clawshot_Item_Hammer"])
def test_private_opt_in_never_enables_bare_or_unapproved_majors(pickup):
    with pytest.raises(PatchError, match="not a supported floor pickup"):
        freestanding.changes({44: pickup}, [floor_heart()], private_world_pickups=True)
