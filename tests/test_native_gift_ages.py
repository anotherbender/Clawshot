"""Persistent quest events do not make one-age native hand-overs collectable by the other age."""

import pytest

from clawshot.world import ADULT, CHILD, Search, build_world, load_spec


@pytest.mark.parametrize(
    ("name", "event"),
    [
        ("ZD King Zora Thawed", "King Zora Thawed"),
        ("Kak Anju Trade Pocket Cucco", "Cojiro Access"),
        ("Kak Granny Trade Odd Mushroom", "Odd Potion Access"),
        ("LW Trade Cojiro", "Odd Mushroom Access"),
        ("LW Trade Odd Potion", "Poachers Saw Access"),
        ("GV Trade Poachers Saw", "Broken Sword Access"),
        ("DMT Trade Broken Sword", "Prescription Access"),
        ("ZD Trade Prescription", "Eyeball Frog Access"),
        ("LH Trade Eyeball Frog", "Eyedrops Access"),
        ("Kak Granny Buy Blue Potion", "Odd Potion Access"),
    ],
)
def test_completed_adult_event_does_not_allow_a_child_hand_in(name, event):
    spec = load_spec()
    world = build_world(spec, {"free_time_travel": True})
    location = world.locations[name]
    world.start = location.region
    search = Search(world, ["Bottle"])
    assert not search.can_access(location, ADULT)
    search.collect(event)
    assert search.can_access(location, ADULT)
    assert search.can_reach(location.region, CHILD)
    assert not search.can_access(location, CHILD)


def test_sarias_farewell_is_child_only_even_when_the_adult_reaches_the_bridge():
    spec = load_spec()
    spec["start"] = "LW Bridge From Forest"
    world = build_world(spec, {"free_time_travel": True})
    search = Search(world)
    location = world.locations["LW Gift from Saria"]
    assert search.can_access(location, CHILD)
    assert search.can_reach(location.region, ADULT)
    assert not search.can_access(location, ADULT)


@pytest.mark.parametrize("index", range(1, 9))
@pytest.mark.parametrize("completed", [False, True])
def test_mask_shop_keeps_child_quest_requirements_without_adult_access(index, completed):
    world = build_world(load_spec(), {"free_time_travel": True, "complete_mask_quest": completed})
    location = world.locations[f"Market Mask Shop Item {index}"]
    world.start = location.region
    search = Search(world)
    assert search.can_reach(location.region, ADULT)
    assert search.can_access(location, CHILD) is (completed or index == 6)
    search.collect("Mask of Truth Access")
    assert search.can_access(location, CHILD) is (completed or index <= 4 or index == 6)
    assert not search.can_access(location, ADULT)


def test_carpet_merchant_is_adult_only_even_with_a_child_jumpslash_weapon():
    world = build_world(load_spec(), {"free_time_travel": True})
    location = world.locations["Wasteland Bombchu Salesman"]
    world.start = location.region
    search = Search(world, ["Kokiri Sword"])
    assert search.can_reach(location.region, CHILD)
    assert search.can_access(location, ADULT)
    assert not search.can_access(location, CHILD)
