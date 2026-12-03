"""Native adult Goron City token and grotto approaches."""

import pytest

from clawshot.generate import Settings, prepare
from clawshot.world import ADULT, CHILD, Search, build_world, load_spec
from clawshot.world.load import WorldError


def test_goron_city_ceiling_token_needs_hookshot():
    spec = load_spec()
    spec["start"] = "Goron City"
    world = build_world(spec)
    search = Search(world, ["Bow"])
    token = world.locations["GC GS Center Platform"]
    assert not search.can_access(token, ADULT)
    search.collect("Hookshot")
    assert search.can_access(token, ADULT)


@pytest.mark.parametrize("damage", ["normal", "quadruple", "ohko"])
def test_goron_grotto_cannot_use_the_missing_time_block(damage):
    spec = load_spec()
    spec["start"] = "Goron City"
    world = build_world(spec, {"damage_multiplier": damage})
    search = Search.adult_after_pull(world, ["Ocarina of Time", "Song of Time", "Goron Tunic"])
    assert not search.can_reach("GC Grotto Platform", ADULT)


@pytest.mark.parametrize(
    "items",
    [
        [],
        ["Goron Tunic"],
        ["Hover Boots", "Goron Tunic"],
        ["Hover Boots", "Goron Tunic", "Ocarina of Time", "Song of Time"],
    ],
)
def test_unproved_goron_grotto_approaches_stay_out_of_progression_logic(items):
    spec = load_spec()
    spec["start"] = "Goron City"
    world = build_world(spec)
    search = Search.adult_after_pull(world, items)
    assert not search.can_reach("GC Grotto Platform", ADULT)
    assert not search.can_reach("GC Grotto", ADULT)
    assert not search.can_access(world.locations["Goron City Chest (TBox_Rupee_Purple) #2"], ADULT)


@pytest.mark.parametrize(
    ("start", "destination"),
    [("Goron City", "GC Grotto"), ("GC Grotto", "Goron City")],
)
@pytest.mark.parametrize("hook", ["Hookshot", "Longshot"])
@pytest.mark.parametrize("damage", ["normal", "quadruple", "ohko"])
def test_played_goron_grotto_hookshot_crossing_and_return_need_no_lava_defense(start, destination, hook, damage):
    # GC-HS1b: jump to the middle platform, use the posts both ways; no lava-floor approach.
    spec = load_spec()
    spec["start"] = start
    world = build_world(spec, {"damage_multiplier": damage, "shuffle_master_sword": True})
    search = Search.adult_after_pull(world, [hook])
    assert search.can_reach(destination, ADULT)
    if start == "Goron City":
        assert search.can_access(world.locations["Goron City Chest (TBox_Rupee_Purple) #2"], ADULT)


def test_child_cannot_use_the_adult_goron_grotto_approach():
    spec = load_spec()
    spec["start"] = "Goron City"
    world = build_world(spec)
    search = Search.child_only(world, ["Hookshot", "Goron Tunic", "Ocarina of Time", "Song of Time"])
    assert not search.can_reach("GC Grotto Platform", CHILD)


@pytest.mark.parametrize(
    ("age", "items"),
    [
        (CHILD, ["Kokiri Sword"]),
        (ADULT, ["Master Sword"]),
        (ADULT, ["Biggoron Sword"]),
        (ADULT, ["Giants Knife"]),
        (ADULT, ["Hookshot"]),
        (ADULT, ["Longshot"]),
        (CHILD, ["Bomb Bag", "Goron Bracelet"]),
        (ADULT, ["Bomb Bag", "Progressive Strength"]),
    ],
)
def test_sign_solution_accepts_only_proven_usable_attack_methods(age, items):
    spec = load_spec()
    spec["start"] = "GC Grotto"
    world = build_world(spec, {"shuffle_master_sword": True})
    search = Search.child_only(world, items) if age == CHILD else Search.adult_after_pull(world, items)
    assert search.can_access(world.locations["Goron City Chest (TBox_Rupee_Purple) #2"], age)


@pytest.mark.parametrize(
    ("age", "items"),
    [
        (ADULT, []),
        (ADULT, ["Megaton Hammer"]),
        (ADULT, ["Bombchus (10)", "Progressive Strength"]),
        (ADULT, ["Bow"]),
        (ADULT, ["Slingshot"]),
        (ADULT, ["Boomerang"]),
        (ADULT, ["Dins Fire", "Magic Meter"]),
        (ADULT, ["Kokiri Sword"]),
        (CHILD, ["Master Sword"]),
        (CHILD, ["Hookshot"]),
        (ADULT, ["Bomb Bag"]),
    ],
)
def test_sign_solution_rejects_unplayed_or_unusable_attacks(age, items):
    spec = load_spec()
    spec["start"] = "GC Grotto"
    world = build_world(spec, {"shuffle_master_sword": True})
    search = Search.child_only(world, items) if age == CHILD else Search.adult_after_pull(world, items)
    assert not search.can_access(world.locations["Goron City Chest (TBox_Rupee_Purple) #2"], age)


@pytest.mark.parametrize(
    ("age", "items", "available"),
    [
        (ADULT, ["Progressive Wallet", "Progressive Strength"], False),
        (ADULT, ["Progressive Wallet", "Goron Bracelet"], False),
        (ADULT, ["Progressive Wallet", "Megaton Hammer"], True),
        (ADULT, ["Progressive Wallet", "Bomb Bag", "Progressive Strength"], True),
        (ADULT, ["Megaton Hammer"], True),
        (ADULT, ["Bomb Bag", "Progressive Strength"], True),
        (CHILD, ["Progressive Wallet", "Bomb Bag", "Progressive Strength"], False),
    ],
)
def test_medigoron_requires_adult_and_verified_room_access_not_a_wallet_upgrade(age, items, available):
    spec = load_spec()
    spec["start"] = "Goron City"
    world = build_world(spec)
    search = Search.child_only(world, items) if age == CHILD else Search.adult_after_pull(world, items)
    assert search.can_access(world.locations["GC Medigoron"], age) is available


@pytest.mark.parametrize(
    ("items", "crater_backdoor"),
    [
        (["Progressive Quiver"], False),
        (["Progressive Quiver", "Progressive Bomb Bag"], False),
        # The summit-side Hammer break/void-out is counted only with the Goron Tunic (Kareem's seed, 2026-12-03).
        (["Progressive Quiver", "Progressive Bomb Bag", "Megaton Hammer"], False),
        (["Progressive Quiver", "Progressive Bomb Bag", "Megaton Hammer", "Goron Tunic"], True),
    ],
)
def test_arrows_do_not_stop_the_adult_goron_or_open_his_doors(items, crater_backdoor):
    spec = load_spec()
    spec["start"] = "Goron City"
    _, world = prepare(spec, Settings())
    search = Search.adult_after_pull(world, items)
    assert not search.can_access(world.locations["GC Rolling Goron as Adult"], ADULT)
    assert not search.holds("Stop GC Rolling Goron as Adult")
    assert not search.can_reach("GC Shop", ADULT)
    # The city door stays shut; only the Hammer with the Goron Tunic reaches the chamber from the crater side.
    assert search.can_reach("DMC Lower Nearby", ADULT) is crater_backdoor
    assert search.can_reach("GC Darunias Chamber", ADULT) is crater_backdoor


def test_adult_stop_event_does_not_give_the_child_the_tunic_gift():
    spec = load_spec()
    spec["start"] = "Goron City"
    world = build_world(spec, {"free_time_travel": True})
    search = Search(world, ["Goron Bracelet"])
    gift = world.locations["GC Rolling Goron as Adult"]
    assert search.can_access(gift, ADULT)
    assert search.holds("Stop GC Rolling Goron as Adult")
    assert search.can_reach("Goron City", CHILD)
    assert not search.can_access(gift, CHILD)
    assert search.can_reach("GC Shop", ADULT)
    assert search.can_reach("GC Darunias Chamber", ADULT)


@pytest.mark.parametrize("trick", [False, True])
def test_dins_fire_cannot_unlock_the_adult_stop_with_a_retired_trick_input(trick):
    spec = load_spec()
    spec["start"] = "Goron City"
    if trick:
        with pytest.raises(WorldError, match="logic_link_goron_dins stays off until it is verified"):
            build_world(spec, {"logic_link_goron_dins": True})
        return
    world = build_world(spec, {"logic_link_goron_dins": False})
    search = Search.adult_after_pull(world, ["Dins Fire", "Magic Meter"])
    assert not search.holds("Stop GC Rolling Goron as Adult")
    assert not search.can_access(world.locations["GC Rolling Goron as Adult"], ADULT)
    assert not search.can_reach("GC Shop", ADULT)
    assert not search.can_reach("GC Darunias Chamber", ADULT)


@pytest.mark.parametrize(
    ("items", "stopped"),
    [
        (["Bombchus (20)"], False),
        (["Progressive Bomb Bag"], False),
        (["Progressive Bomb Bag", "Bombchus (20)"], True),
    ],
)
def test_bombchus_with_the_bag_stop_the_adult_goron_without_strength(items, stopped):
    spec = load_spec()
    spec["start"] = "Goron City"
    _, world = prepare(spec, Settings())
    search = Search.adult_after_pull(world, items)
    assert search.holds("Stop GC Rolling Goron as Adult") is stopped
    assert search.can_access(world.locations["GC Rolling Goron as Adult"], ADULT) is stopped
    assert search.can_reach("GC Shop", ADULT) is stopped
    assert search.can_reach("GC Darunias Chamber", ADULT) is stopped
