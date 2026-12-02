import pytest

from clawshot.census import definitions
from clawshot.census.scan import scan
from clawshot.formats import byml, zsdic
from clawshot.generate import Settings
from clawshot.patch import drops, make_seed, pickup_table, write_seed
from clawshot.patch.write import patch_tree


@pytest.mark.dump
def test_boss_heart_seed_writes_admitted_pickups_without_changing_spawn_or_flags(romfs, tmp_path):
    output = make_seed(romfs, 7, Settings(shuffle=("Chest", "BossHeart")))
    seed = output.seed
    census = {loc.id: loc for loc in scan(romfs) if loc.kind == "heart_container"}
    names = {d.id: d.oot_randomizer_name for d in definitions.load() if d.id in census}
    assert len(names) == 8
    assert all(name in seed.shuffled for name in names.values())
    palette = pickup_table.table().palette(drops.SHUFFLE)  # native floor actors and generated pickups
    write_seed(output, romfs, tmp_path / "seed")
    dicts = zsdic.Dictionaries.from_romfs(romfs)
    for actor_id, name in names.items():
        item = seed.placements[name]
        assert item in palette
        loc = census[actor_id]
        for path in loc.files:
            original_raw = dicts.decompress(path, (romfs / path).read_bytes())
            target = tmp_path / "seed" / "romfs" / path
            raw = dicts.decompress(path, target.read_bytes()) if target.exists() else original_raw
            actual = byml.read(raw)
            heart = next(a for a in actual["Actors"] if a["Hash"] == actor_id)
            assert heart["Gyaml"] == palette[item]
            heart["Gyaml"] = drops.HEART
            expected = byml.read(original_raw)
            if item not in drops.NATIVE_ITEMS:  # a generated pickup floats above the spot
                native = next(a for a in expected["Actors"] if a["Hash"] == actor_id)
                assert float(heart["Translate"][1]) == pytest.approx(float(native["Translate"][1]) + drops.FLOOR_LIFT)
                heart["Translate"] = native["Translate"]
            patch_tree(expected, path, output.plan)
            assert byml.same(actual, expected), (path, actor_id)
