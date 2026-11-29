"""The Domain's shared-age cover is bomb-breakable, not an ocarina sensor."""

import pytest

from clawshot.generate import Settings, prepare
from clawshot.world import ADULT, CHILD, Search, load_spec


@pytest.fixture(scope="module")
def world():
    spec = load_spec()
    spec["start"] = "Zoras Domain"
    return prepare(spec, Settings())[1]


@pytest.mark.parametrize(
    ("age", "items", "opened"),
    [
        (CHILD, [], False),
        (ADULT, [], False),
        (CHILD, ["Fairy Ocarina", "Song of Storms"], False),
        (ADULT, ["Ocarina of Time", "Song of Storms"], False),
        (CHILD, ["Megaton Hammer"], False),
        (ADULT, ["Megaton Hammer"], True),
        (CHILD, ["Progressive Bomb Bag", "Goron Bracelet"], True),
        (ADULT, ["Progressive Bomb Bag", "Progressive Strength"], True),
        (ADULT, ["Progressive Bomb Bag"], False),
        (ADULT, ["Progressive Bomb Bag", "Bombchus (20)"], True),
        (ADULT, ["Dins Fire", "Progressive Magic"], False),
    ],
)
def test_domain_hole_uses_a_usable_blast_or_hammer_not_storms(world, age, items, opened):
    search = Search.child_only(world, items) if age == CHILD else Search.adult_after_pull(world, items)
    assert search.can_reach("ZD Storms Grotto", age) is opened
