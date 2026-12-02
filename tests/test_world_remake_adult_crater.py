"""Crater heat access and the shared usable-Hammer gate on the local summit ascent."""

import pytest

from clawshot.world import ADULT, CHILD, Search, build_world, load_spec


def test_crater_wall_has_child_heat_route_and_safe_adult_tunic_route():
    spec = load_spec()
    spec["start"] = "DMC Upper Local"
    world = build_world(spec)
    search = Search(world)
    heart = world.locations["DMC Wall Freestanding PoH"]
    assert search.can_access(heart, CHILD)
    assert not search.can_access(heart, ADULT)
    search.collect("Goron Tunic")
    assert search.can_access(heart, ADULT)
    assert search.can_access(heart, CHILD)
    world = build_world(load_spec(), {"damage_multiplier": "ohko"})
    search = Search(world)
    assert not world.locations["DMC Wall Freestanding PoH"].rule(search.counts, CHILD, 1)


@pytest.mark.parametrize(
    "age,items,summit",
    [
        pytest.param(ADULT, [], False, id="adult-no-tools"),
        pytest.param(ADULT, ["Bomb Bag"], False, id="adult-bombs-without-hover-or-hammer"),
        pytest.param(ADULT, ["Bombchus"], False, id="adult-bombchus-without-hammer"),
        pytest.param(ADULT, ["Hover Boots"], False, id="adult-hover-without-hammer"),
        pytest.param(ADULT, ["Progressive Hookshot"], False, id="adult-hookshot-without-hammer"),
        pytest.param(ADULT, ["Megaton Hammer"], True, id="adult-hammer-does-not-need-hover"),
        pytest.param(
            ADULT,
            ["Hover Boots", "Megaton Hammer"],
            True,
            id="adult-hover-and-hammer",
        ),
        pytest.param(
            ADULT,
            ["Progressive Hookshot", "Megaton Hammer"],
            True,
            id="adult-hookshot-and-hammer",
        ),
        pytest.param(CHILD, ["Bomb Bag"], False, id="child-bombs-cannot-supply-adult-ascent"),
        pytest.param(CHILD, ["Megaton Hammer"], False, id="child-owned-hammer-is-not-usable"),
        pytest.param(
            CHILD,
            ["Hover Boots", "Megaton Hammer"],
            False,
            id="child-owned-adult-tools-are-not-usable",
        ),
    ],
)
def test_local_lower_crater_ascent_needs_usable_hammer_without_gating_gc(age, items, summit):
    spec = load_spec()
    spec["start"] = "DMC Lower Local"
    # Isolate this ascent: bombs legitimately open the separate GC -> DMT -> summit route.
    local = {
        "DMC Lower Local",
        "DMC Lower Nearby",
        "DMC Ladder Area Nearby",
        "DMC Upper Nearby",
        "Death Mountain Summit",
        "GC Darunias Chamber",
    }
    for region in spec["regions"]:
        if region["name"] in local:
            region["exits"] = {target: rule for target, rule in region.get("exits", {}).items() if target in local}
    world = build_world(spec, {"free_bombchu_drops": True})
    search = Search(world, items)
    assert search.can_reach("GC Darunias Chamber", age)
    assert search.can_reach("DMC Upper Nearby", age) is summit
    assert search.can_reach("Death Mountain Summit", age) is summit
