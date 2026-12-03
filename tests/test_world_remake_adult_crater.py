"""Crater heat, played adult Hover crossings, void-out survival and the independent Fairy rock."""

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
        pytest.param(ADULT, ["Hover Boots"], True, id="adult-played-hover-without-hammer"),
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
def test_local_lower_crater_ascent_accepts_usable_hammer_or_adult_hover_without_gating_gc(age, items, summit):
    world = build_world(_local_crater_spec("DMC Lower Local"), {"free_bombchu_drops": True})
    search = Search(world, items)
    assert search.can_reach("GC Darunias Chamber", age)
    assert search.can_reach("DMC Upper Nearby", age) is summit
    assert search.can_reach("Death Mountain Summit", age) is summit
    assert search.can_reach("DMC Great Fairy Fountain", age) is (age == ADULT and "Megaton Hammer" in items)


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
@pytest.mark.parametrize("hover", [False, True])
def test_crater_cut_accepts_hammer_or_adult_hover_but_fairy_still_needs_hammer(start, hammer, hover):
    world = build_world(_local_crater_spec(start), {"plant_beans": True, "free_bombchu_drops": True})
    items = ["Goron Tunic", "Progressive Hookshot", "Progressive Hookshot", "Bomb Bag", "Bombchus"]
    if hover:
        items.append("Hover Boots")
    if hammer:
        items.append("Megaton Hammer")
    search = Search(world, items)
    lower = {"DMC Lower Local", "DMC Lower Nearby", "DMC Central Local", "DMC Central Nearby", "GC Darunias Chamber"}
    upper = {"DMC Upper Nearby", "Death Mountain Summit"}
    own_side, other_side = (lower, upper) if start in lower else (upper, lower)
    for target in own_side:
        assert search.can_reach(target, ADULT), (start, hammer, target)
    for target in other_side:
        assert search.can_reach(target, ADULT) is (hammer or hover), (start, hammer, hover, target)
    assert search.can_reach("DMC Great Fairy Fountain", ADULT) is hammer, (start, hammer)


@pytest.mark.parametrize("start", ["Death Mountain Summit", "DMC Ladder Area Nearby", "DMC Great Fairy Fountain"])
def test_reverse_crater_descent_accepts_usable_hammer_with_damage_survival(start):
    # Claude accepts the jumping break/void-out; ordinary no-Hover walk-down was not stated.
    search = Search(build_world(_local_crater_spec(start)), ["Goron Tunic", "Megaton Hammer"])
    assert search.can_reach("GC Darunias Chamber", ADULT)
    assert not search.can_reach("GC Darunias Chamber", CHILD)
    assert not search.can_reach("DMC Central Local", ADULT)
    search.collect("Hover Boots")
    assert search.can_reach("DMC Central Local", ADULT)


@pytest.mark.parametrize("age", [ADULT, CHILD])
def test_fairy_needs_usable_hammer_even_after_hover_crosses_the_summit_cut(age):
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


@pytest.mark.parametrize(
    "damage,items,descends",
    [
        pytest.param("normal", ["Megaton Hammer", "Goron Tunic"], True, id="hammer-normal"),
        pytest.param("quadruple", ["Megaton Hammer", "Goron Tunic"], True, id="hammer-existing-non-ohko-helper"),
        # Kareem, 2026-12-03, in his own seed: without the tunic the break, void-out and run down race the heat.
        pytest.param("normal", ["Megaton Hammer"], False, id="hammer-without-tunic-is-not-counted"),
        pytest.param("ohko", ["Megaton Hammer", "Nayrus Love"], False, id="protection-does-not-replace-the-tunic"),
        pytest.param("ohko", ["Megaton Hammer", "Goron Tunic"], False, id="hammer-ohko-unprotected"),
        pytest.param("ohko", ["Megaton Hammer", "Goron Tunic", "Bottle"], False, id="empty-bottle-is-not-protection"),
        # Fairy is a reachable refill event; this supplies the upper gossip source and a bottle.
        pytest.param(
            "ohko",
            ["Megaton Hammer", "Goron Tunic", "Bottle", "Ocarina of Time", "Zeldas Lullaby"],
            True,
            id="hammer-ohko-helper-fairy",
        ),
        pytest.param("ohko", ["Megaton Hammer", "Goron Tunic", "Nayrus Love"], True, id="hammer-ohko-helper-nayru"),
        pytest.param("ohko", ["Hover Boots"], True, id="hover-ohko-needs-no-damage"),
        pytest.param("ohko", ["Megaton Hammer", "Hover Boots"], True, id="hover-is-independent-of-hammer"),
        pytest.param("ohko", ["Hookshot"], False, id="hookshot-does-not-cross-local-rock"),
    ],
)
def test_summit_hammer_void_out_needs_tunic_and_damage_survival_without_gating_hover(damage, items, descends):
    world = build_world(_local_crater_spec("DMC Ladder Area Nearby"), {"damage_multiplier": damage})
    search = Search(world, items)
    assert search.can_reach("GC Darunias Chamber", ADULT) is descends
    assert not search.can_reach("GC Darunias Chamber", CHILD)


@pytest.mark.parametrize("start", ["Death Mountain Summit", "DMC Ladder Area Nearby"])
def test_summit_hammer_route_to_the_lower_crater_waits_for_the_goron_tunic(start):
    world = build_world(_local_crater_spec(start))
    search = Search(world, ["Megaton Hammer"])
    grotto = world.locations["Death Mountain Crater Chest (TBox_Rupee_Purple)"]
    for target in ("DMC Lower Nearby", "DMC Hammer Grotto", "DMC Great Fairy Fountain", "GC Darunias Chamber"):
        assert not search.can_reach(target, ADULT), target
    assert not search.can_access(grotto, ADULT)
    search.collect("Goron Tunic")
    for target in ("DMC Lower Nearby", "DMC Hammer Grotto", "DMC Great Fairy Fountain", "GC Darunias Chamber"):
        assert search.can_reach(target, ADULT), target
    assert search.can_access(grotto, ADULT)
    assert not search.can_reach("DMC Lower Nearby", CHILD)


def test_ohko_does_not_add_a_damage_requirement_to_the_existing_fairy_return():
    world = build_world(_local_crater_spec("DMC Great Fairy Fountain"), {"damage_multiplier": "ohko"})
    search = Search(world, ["Goron Tunic", "Megaton Hammer"])
    assert search.can_reach("GC Darunias Chamber", ADULT)
