"""Accepted bomb-cover entry does not relax the upper clearing's adult/Time gates."""

import pytest

from clawshot.generate import Settings, prepare
from clawshot.world import ADULT, CHILD, Search, load_spec


@pytest.fixture(scope="module")
def world():
    spec = load_spec()
    spec["start"] = "Sacred Forest Meadow"
    return prepare(spec, Settings())[1]


@pytest.mark.parametrize(
    ("age", "items", "entered", "clearing"),
    [
        (ADULT, ["Ocarina of Time", "Song of Storms", "Song of Time"], False, False),
        (ADULT, ["Megaton Hammer", "Ocarina of Time", "Song of Time"], True, True),
        (CHILD, ["Megaton Hammer", "Ocarina of Time", "Song of Time"], False, False),
        (ADULT, ["Progressive Bomb Bag", "Bombchus (20)", "Ocarina of Time", "Song of Time"], True, True),
        (ADULT, ["Bombchus (20)", "Progressive Strength", "Ocarina of Time", "Song of Time"], False, False),
        (CHILD, ["Progressive Bomb Bag", "Goron Bracelet", "Ocarina of Time", "Song of Time"], True, False),
        (ADULT, ["Progressive Bomb Bag", "Progressive Strength"], True, False),
        (ADULT, ["Progressive Bomb Bag", "Progressive Strength", "Ocarina of Time", "Song of Time"], True, True),
    ],
)
def test_upper_cover_and_its_clearing_keep_separate_accepted_gates(world, age, items, entered, clearing):
    search = Search.child_only(world, items) if age == CHILD else Search.adult_after_pull(world, items)
    assert search.can_reach("SFM Storms Grotto", age) is entered
    assert search.can_access(world.locations["Sacred Forest Meadow Chest (Item_ScrubBusinessSeed)"], age) is clearing
    assert search.can_access(world.hint_stones["SFM Song of Time Clearing Gossip Stone"], age) is clearing
