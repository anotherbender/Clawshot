"""Spirit Temple token geometry differs from N64 despite the five-key count matching."""

from clawshot.world import ADULT, CHILD, Search, build_world, load_spec


def spirit_world(start):
    spec = load_spec()
    spec["start"] = start
    return build_world(spec)


def test_statue_corner_token_does_not_require_a_hookshot_or_boomerang():
    world = spirit_world("Spirit Temple Central Chamber")
    search = Search(world, ["Bomb Bag"])
    token = world.locations["Spirit Temple GS Lobby"]
    assert not search.can_access(token, ADULT)
    assert not search.can_access(token, CHILD)
    search.collect("Goron Bracelet")
    assert search.can_access(token, ADULT)
    assert search.can_access(token, CHILD)


def test_statue_hand_token_requires_adult_longshot_and_scarecrow():
    world = spirit_world("Spirit Temple Central Chamber")
    token = world.locations["Spirit Temple GS Sun on Floor Room"]
    search = Search(world, ["Hookshot", "Ocarina of Time", "Scarecrow Song"] + ["Small Key (Spirit Temple)"] * 3)
    assert not search.can_access(token, ADULT)
    search.collect("Longshot")
    assert search.can_access(token, ADULT)
    assert not search.can_access(token, CHILD)


def test_old_child_climb_cannot_collect_the_moved_statue_hand_token():
    world = spirit_world("Child Spirit Temple Climb")
    search = Search(world, ["Longshot", "Ocarina of Time", "Scarecrow Song"] + ["Small Key (Spirit Temple)"] * 3)
    token = world.locations["Spirit Temple GS Sun on Floor Room"]
    assert not search.can_access(token, ADULT)
    search.collect("Bomb Bag")
    assert not search.can_access(token, ADULT)
    search.collect("Goron Bracelet")
    assert search.can_access(token, ADULT)


def test_sun_block_key_uses_window_light_not_fire_or_silver_rupees():
    world = spirit_world("Spirit Temple Central Chamber")
    search = Search(world, ["Bomb Bag"])
    chest = world.locations["Spirit Temple Sun Block Room Chest"]
    assert not search.can_access(chest, CHILD)
    assert not search.can_access(chest, ADULT)
    search.collect("Goron Bracelet")
    assert search.can_access(chest, CHILD)
    assert search.can_access(chest, ADULT)


def test_hand_key_cannot_ignore_the_return_route_to_the_other_hand():
    world = spirit_world("Adult Spirit Temple Climb")
    chest = world.locations["Spirit Temple Statue Room Hand Chest"]
    search = Search(world, ["Ocarina of Time", "Zeldas Lullaby", "Longshot"])
    assert not search.can_access(chest, ADULT)
    search.collect("Scarecrow Song")
    assert search.can_access(chest, ADULT)


def test_five_keys_do_not_clear_the_iron_knuckle_on_the_right_hand_route():
    spec = load_spec()
    spec["start"] = "Spirit Temple Central Chamber"
    world = build_world(spec, {"shuffle_master_sword": True})
    search = Search(world, ["Small Key (Spirit Temple)"] * 5)
    chest = world.locations["Spirit Temple Silver Gauntlets Chest"]
    assert not search.can_access(chest, ADULT)
    assert not search.can_reach("Desert Colossus Hands", ADULT)
    search.collect("Megaton Hammer")
    assert search.can_access(chest, ADULT)
    assert search.can_reach("Desert Colossus Hands", ADULT)


def test_boulder_hall_reward_needs_five_diamonds_and_a_playable_song_of_time():
    world = spirit_world("Spirit Temple Boulder Room")
    chest = world.locations["Spirit Temple Early Adult Right Chest"]
    diamond = "Silver Rupee (Spirit Temple Adult Boulders)"
    search = Search(world, [diamond] * 5 + ["Ocarina of Time"])
    assert not search.can_access(chest, ADULT)
    search.collect("Song of Time")
    assert search.can_access(chest, ADULT)
    short = Search(world, [diamond] * 4 + ["Ocarina of Time", "Song of Time"])
    assert not short.can_access(chest, ADULT)
