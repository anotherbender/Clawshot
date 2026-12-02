"""Crater heat access, the two-sided Hammer cut, and strict Hammer-only Fairy access."""

import pytest

from clawshot.world import ADULT, CHILD, Search, build_world, load_spec


def _local_crater_spec(start):
    spec = load_spec()
    spec["start"] = start
    local = {region["name"] for region in spec["regions"] if region["name"].startswith("DMC ")}
    local.update({"Death Mountain Summit", "GC Darunias Chamber"})
    # Exclude warps and the legitimate external GC -> DMT -> summit route.
    for region in spec["regions"]:
        if region["name"] in local:
            region["exits"] = {target: rule for target, rule in region.get("exits", {}).items() if target in local}
    return spec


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
    world = build_world(_local_crater_spec("DMC Lower Local"), {"free_bombchu_drops": True})
    search = Search(world, items)
    assert search.can_reach("GC Darunias Chamber", age)
    assert search.can_reach("DMC Upper Nearby", age) is summit
    assert search.can_reach("Death Mountain Summit", age) is summit
    assert search.can_reach("DMC Great Fairy Fountain", age) is summit


@pytest.mark.parametrize(
    "start",
    [
        "DMC Lower Local",
        "DMC Lower Nearby",
        "DMC Central Local",
        "DMC Upper Local",
        "DMC Upper Nearby",
        "DMC Ladder Area Nearby",
    ],
)
@pytest.mark.parametrize("hammer", [False, True])
def test_crater_cut_blocks_both_directions_even_with_other_movement_tools(start, hammer):
    world = build_world(_local_crater_spec(start), {"plant_beans": True, "free_bombchu_drops": True})
    items = ["Goron Tunic", "Hover Boots", "Progressive Hookshot", "Progressive Hookshot", "Bomb Bag", "Bombchus"]
    if hammer:
        items.append("Megaton Hammer")
    search = Search(world, items)
    lower = {"DMC Lower Local", "DMC Lower Nearby", "DMC Central Local", "DMC Central Nearby", "GC Darunias Chamber"}
    upper = {"DMC Upper Nearby", "Death Mountain Summit"}
    own_side, other_side = (lower, upper) if start in lower else (upper, lower)
    for target in own_side:
        assert search.can_reach(target, ADULT), (start, hammer, target)
    for target in other_side:
        assert search.can_reach(target, ADULT) is hammer, (start, hammer, target)
    assert search.can_reach("DMC Great Fairy Fountain", ADULT) is hammer, (start, hammer)


@pytest.mark.parametrize(
    "start,without_hover",
    [
        ("Death Mountain Summit", False),
        ("DMC Ladder Area Nearby", False),
        ("DMC Great Fairy Fountain", True),
    ],
)
def test_reverse_crater_descent_retains_main_approach_requirements(start, without_hover):
    search = Search(build_world(_local_crater_spec(start)), ["Goron Tunic", "Megaton Hammer"])
    assert search.can_reach("GC Darunias Chamber", ADULT) is without_hover
    assert not search.can_reach("DMC Central Local", ADULT)
    search.collect("Hover Boots")
    assert search.can_reach("GC Darunias Chamber", ADULT)
    assert search.can_reach("DMC Central Local", ADULT)


@pytest.mark.parametrize("age", [ADULT, CHILD])
def test_strict_head_needs_usable_hammer_for_fairy_even_with_the_reward_prerequisites(age):
    world = build_world(_local_crater_spec("Death Mountain Summit"), {"plant_beans": True})
    items = [
        "Goron Tunic",
        "Hover Boots",
        "Progressive Hookshot",
        "Progressive Hookshot",
        "Bombchus",
        "Ocarina of Time",
        "Zeldas Lullaby",
        "Dins Fire",
    ]
    search = Search(world, items)
    reward = world.locations["DMC Great Fairy Reward"]
    assert not search.can_reach("DMC Great Fairy Fountain", age)
    assert not search.can_access(reward, age)
    search.collect("Megaton Hammer")
    assert search.can_reach("DMC Great Fairy Fountain", age) is (age == ADULT)
    assert search.can_access(reward, age) is (age == ADULT)
