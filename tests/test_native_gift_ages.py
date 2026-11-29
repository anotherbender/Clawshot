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
