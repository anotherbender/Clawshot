import struct
import zlib

import pytest

from clawshot.formats import rstb
from clawshot.formats.rstb import ResourceSizeTable, RstbError

PLACEMENT = "Banc/Area/Area_Static.bcett.byml"
COLLIDING = "Actor/Some_Actor.engine__actor__ActorParam.bgyml"


def crc(path):
    return zlib.crc32(path.encode())


def sample():
    return ResourceSizeTable(
        hashes={0xFFFFFFF0: 7, crc(PLACEMENT): 1000, 0x10: 5, crc(COLLIDING): 99},
        names={COLLIDING: 4242, "A/first.bntx": 1},
    )


def test_write_sorts_entries_and_reads_back():
    data = rstb.write(sample())
    magic, version, name_size, n_hash, n_name = struct.unpack_from("<6sIIII", data)
    assert (magic, version, name_size, n_hash, n_name) == (b"RESTBL", 1, 160, 4, 2)
    assert len(data) == 22 + 4 * 8 + 2 * 164
    crcs = [struct.unpack_from("<I", data, 22 + 8 * i)[0] for i in range(4)]
    assert crcs == sorted(crcs)
    first_name = data[22 + 32 : 22 + 32 + 160].rstrip(b"\0")
    assert first_name == b"A/first.bntx"  # "A" sorts before "Actor"
    back = rstb.read(data)
    assert (back.hashes, back.names) == (sample().hashes, sample().names)
    assert rstb.write(back) == data


def test_lookup_uses_the_name_entry_first_then_crc32_without_zs():
    table = sample()
    assert table.get(PLACEMENT + ".zs") == 1000
    assert table.get(PLACEMENT) == 1000
    assert table.get(COLLIDING) == 4242  # not the hash entry of the same CRC32
    assert table.get("Banc/Area/Other.bcett.byml.zs") is None


def test_set_updates_a_name_entry_or_adds_a_hash_entry():
    table = sample()
    table.set(COLLIDING, 5000)
    assert (table.names[COLLIDING], table.hashes[crc(COLLIDING)]) == (5000, 99)
    table.set("Banc/New/New_Static.bcett.byml.zs", 1234)
    assert table.hashes[crc("Banc/New/New_Static.bcett.byml")] == 1234
    with pytest.raises(RstbError, match="32 bits"):
        table.set(PLACEMENT, 1 << 32)


@pytest.mark.parametrize(
    ("path", "size", "entry"),
    [
        ("Banc/A/A_Static.bcett.byml.zs", 510_880, 510_880 + 264),
        ("Banc/A/A_Static.bcett.byml", 510_881, 510_912 + 264),
        ("Event/EventFlow/Flow.bfevfl.zs", 20_160, 20_160 + 272),
        ("Mals/USen.Product.110.sarc.zs", 1, 32 + 312),
        ("Pack/Actor/Obj_X.pack.zs", 0, 312),
        ("Component/PouchContentParam/X.game__component__PouchContentParam.bgyml", 212, 224 + 5216),
        ("RSDB/GameActorInfo.Product.111.rstbl.byml.zs", 574_824, 575_112),
        ("RSDB/PouchActorInfo.Product.111.rstbl.byml.zs", 49_380, 49_672),
        # Song effects (plans/03-game-data.md, section 51): ELinkParam members, effect files, static, ELink tables.
        ("Component/ELink/X.engine__component__ELinkParam.bgyml", 37, 64 + 5064),
        ("Effect/Obj_X.Nin_Ounce_NVN2.vsetb.byml.zs", 289_116, 289_120 + 264),
        ("Effect/static.Nin_Ounce_NVN2.vsetb.byml.zs", 52_401_096, 52_401_120 + 4136),
        ("Effect/static.Nin_Ounce_NVN2.vsetb.byml", 52_746_792, 52_746_816 + 4136),
        ("ELink2/elink2.Product.110.belnk.zs", 2_418_776, 2_418_776 + 272),  # both formulas agree
        ("ELink2/elink2.Product.110.belnk.zs", 2_442_368, 2_442_368 + 272),  # size + 272 is the larger
        ("ELink2/elink2.Product.110.belnk.zs", 2_442_376, 2_442_400 + 264),  # rounded + 264 is the larger
    ],
)
def test_required_size(path, size, entry):
    assert rstb.required_size(path, size) == entry


def test_required_size_refuses_an_unchecked_type():
    with pytest.raises(RstbError, match="no size formula"):
        rstb.required_size("Logic/X.logic.module.ainb", 100)


@pytest.mark.parametrize(("size", "components", "entry"), [(1856, 16, 1856 + 5144 + 768), (1, 0, 32 + 5144)])
def test_an_actor_parameter_entry_counts_its_own_components(size, components, entry):
    assert rstb.required_size("Actor/X.engine__actor__ActorParam.bgyml", size, components) == entry


def test_component_counts_belong_only_to_actor_parameters():
    with pytest.raises(RstbError, match="component count"):
        rstb.required_size("Actor/X.engine__actor__ActorParam.bgyml", 100)
    with pytest.raises(RstbError, match="only applies"):
        rstb.required_size("Pack/Actor/X.pack.zs", 100, 3)


ANIMATION = "Component/AnimationParam/X.engine__component__AnimationParam.bgyml"


@pytest.mark.parametrize(
    ("size", "resources", "entry"), [(100, 2, 128 + 5096 + 176), (20, 0, 32 + 5096), (472, 8, 480 + 5800)]
)
def test_an_animation_parameter_entry_counts_its_own_animation_resources(size, resources, entry):
    assert rstb.required_size(ANIMATION, size, resources=resources) == entry
    assert rstb.required_size(ANIMATION + ".zs", size, resources=resources) == entry


def test_animation_resource_counts_belong_only_to_animation_parameters():
    with pytest.raises(RstbError, match="AnimationResources"):
        rstb.required_size(ANIMATION, 100)
    with pytest.raises(RstbError, match="AnimationResources"):
        rstb.required_size(ANIMATION, 100, resources=-1)
    with pytest.raises(RstbError, match="only applies"):
        rstb.required_size("Pack/Actor/X.pack.zs", 100, resources=2)
    with pytest.raises(RstbError, match="only applies"):
        rstb.required_size("Actor/X.engine__actor__ActorParam.bgyml", 100, 3, resources=2)


def _header(magic=b"RESTBL", version=1, name_size=160, n_hash=0, n_name=0):
    return struct.pack("<6sIIII", magic, version, name_size, n_hash, n_name)


@pytest.mark.parametrize(
    ("data", "message"),
    [
        (b"RESTBL", "too short"),
        (_header(magic=b"RSTB\0\0"), "magic"),
        (_header(version=2), "version 2"),
        (_header(n_hash=1), "not 22"),
        (_header(n_hash=2) + struct.pack("<IIII", 5, 1, 5, 2), "appears twice"),
        (_header(name_size=4, n_name=2) + b"ab\0\0" + b"\1\0\0\0" + b"ab\0\0" + b"\2\0\0\0", "appears twice"),
    ],
)
def test_malformed_tables_are_rejected(data, message):
    with pytest.raises(RstbError, match=message):
        rstb.read(data)


def test_a_name_too_long_for_its_field_is_rejected():
    table = ResourceSizeTable(names={"x" * 160: 1})
    with pytest.raises(RstbError, match="does not fit"):
        rstb.write(table)


def test_game_banc_parameter_counts_own_arrays_and_vector_alignment():
    tree = {
        "$parent": "Work/Banc/GameBancParam/SyntheticParent.gyml",
        "OptimizeChangeBancUnits": [{"BasePos": [{}, {}]}],
        "HeightMapParam": {"MultiLayeredMapHeight": [{}, {}]},
        "FaroreWindExtraGameDataBool": ["SyntheticFlag"],
        "OverwriteWaterFogParam": [{}, {}],
    }
    # 100 raw bytes -> 128; preload 160+24, two heights 24, one string ref 8,
    # two fog records 336. Parent arrays must not be counted again.
    assert rstb.game_banc_param_size(100, tree) == 128 + 6424 + 184 + 24 + 8 + 336
    tree["OptimizeChangeBancUnits"][0]["BasePos"].append({})
    # Three Vector3s need 40, not 36: eight-byte alignment, not raw vector bytes.
    assert rstb.game_banc_param_size(100, tree) == 128 + 6424 + 200 + 24 + 8 + 336


def test_game_banc_parameter_refuses_unmeasured_arrays_instead_of_underallocating():
    with pytest.raises(RstbError, match="unmeasured"):
        rstb.game_banc_param_size(100, {"UnmeasuredArray": [{}]})
    with pytest.raises(RstbError, match="must be an array"):
        rstb.game_banc_param_size(100, {"OptimizeChangeBancUnits": None})
