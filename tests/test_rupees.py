"""Synthetic native-rupee identity and fail-closed qualification contracts."""

import copy
from dataclasses import replace

import pytest

from clawshot.census.scan import Location
from clawshot.formats import byml
from clawshot.formats.byml import U32, U64
from clawshot.patch import rupees
from clawshot.patch.plan import PatchError

CHILD = "Banc/Test/Test_Child_Dynamic.bcett.byml.zs"
ADULT = "Banc/Test/Test_Adult_Dynamic.bcett.byml.zs"


def location(actor_id=42, actor="Obj_Rupee_Blue", files=(CHILD, ADULT)):
    return Location(actor_id, "rupee", "Test", None, files, "both", (1, 2, 3), actor, actor, None, True)


def tree(actor_id=42, actor="Obj_Rupee_Blue"):
    return {
        "Actors": [
            {
                "Hash": U64(actor_id),
                "Gyaml": actor,
                "Phive": {"Placement": {"ID": U64(actor_id)}},
                "Translate": [1.0, 2.0, 3.0],
                "Rotate": [0.0, 0.5, 0.0],
                "SRTHash": U32(123),
                "IsPhysicsStable": True,
            },
            {"Hash": U64(90), "Gyaml": "Unrelated", "Translate": [4.0, 5.0, 6.0]},
        ],
        "AiGroups": [{"References": [{"Reference": U64(90), "Id": "Unrelated"}]}],
        "SimultaneousGroups": [[U64(90), U64(91)]],
        "FarDeleteGroups": [[U64(90), U64(91)]],
    }


def flags(actor_id=42):
    return {"Data": {"Bool64bitKey": [{"Hash": U64(actor_id), "ResetTypeValue": 24, "SaveFileIndex": 0}]}}


def qualify(loc=None, banc=None, game_data=None):
    loc = location() if loc is None else loc
    banc = {path: tree(loc.id, loc.actor) for path in loc.files} if banc is None else banc
    return rupees.qualify(loc, banc, flags(loc.id) if game_data is None else game_data), banc


@pytest.mark.parametrize("original", sorted(rupees.ACTORS))
@pytest.mark.parametrize("pickup", sorted(rupees.ACTORS))
def test_native_colour_swap_keeps_every_copy_and_all_other_tree_fields(original, pickup):
    source, banc = qualify(location(actor=original))
    changes = rupees.changes({42: pickup}, [source])
    if pickup == original:
        assert changes == {}
        return
    assert set(changes) == set(source.location.files)
    for path, transform in changes.items():
        encoded = byml.write(banc[path])
        output = transform(encoded)
        assert transform(encoded) == output
        result = byml.read(output)
        actor = result["Actors"][0]
        assert actor["Gyaml"] == pickup
        actor["Gyaml"] = original
        assert byml.same(result, banc[path])


def test_two_hashes_getting_the_same_reward_keep_independent_native_identities():
    banc = {CHILD: tree()}
    banc[CHILD]["Actors"].insert(1, tree(43)["Actors"][0])
    data = flags()
    data["Data"]["Bool64bitKey"] += flags(43)["Data"]["Bool64bitKey"]
    sources = [rupees.qualify(location(actor_id=i, files=(CHILD,)), banc, data) for i in (42, 43)]
    [transform] = rupees.changes({42: "Obj_Rupee_Red", 43: "Obj_Rupee_Red"}, sources).values()
    result = byml.read(transform(byml.write(banc[CHILD])))
    assert [(a["Hash"], a["Phive"]["Placement"]["ID"], a["Gyaml"]) for a in result["Actors"][:2]] == [
        (42, 42, "Obj_Rupee_Red"),
        (43, 43, "Obj_Rupee_Red"),
    ]


@pytest.mark.parametrize("fault", ["missing", "duplicate", "reset", "file"])
def test_nonpermanent_or_ambiguous_source_flags_are_refused(fault):
    data = flags()
    rows = data["Data"]["Bool64bitKey"]
    if fault == "missing":
        rows.clear()
    elif fault == "duplicate":
        rows.append(copy.deepcopy(rows[0]))
    elif fault == "reset":
        rows[0]["ResetTypeValue"] = 88
    else:
        rows[0]["SaveFileIndex"] = -1
    with pytest.raises(PatchError, match="permanent saved rupee row"):
        qualify(game_data=data)


@pytest.mark.parametrize(
    "loc",
    [
        replace(location(), kind="freestanding"),
        replace(location(), actor="Obj_RupeeToken_Silver"),
        replace(location(), actor="Obj_Rupee_Gold"),
        replace(location(), actor="TBox_Rupee_Red"),
        replace(location(), has_save_flag=False),
        replace(location(), files=()),
        replace(location(), files=(CHILD, CHILD)),
        replace(location(), files=("Banc/Test/Demo_Child_Dynamic.bcett.byml.zs",)),
        replace(location(), area="DreamWorld", files=("Banc/DreamWorld/Test_Child_Dynamic.bcett.byml.zs",)),
    ],
)
def test_noneligible_sources_are_refused(loc):
    with pytest.raises(PatchError):
        qualify(loc)


@pytest.mark.parametrize("fault", ["missing", "duplicate", "actor", "placement", "presence", "scrub", "dynamic"])
def test_every_copy_is_qualified_before_a_writer_is_built(fault):
    banc = {path: tree() for path in (CHILD, ADULT)}
    other = banc[ADULT]["Actors"][0]
    if fault == "missing":
        banc[ADULT]["Actors"].pop(0)
    elif fault == "duplicate":
        banc[ADULT]["Actors"].append(copy.deepcopy(other))
    elif fault == "actor":
        other["Gyaml"] = "Obj_Rupee_Green"
    elif fault == "placement":
        other["Phive"]["Placement"]["ID"] = U64(7)
    elif fault == "presence":
        other["Presence"] = {"FlagName": "UnknownGate"}
    elif fault == "scrub":
        other["Presence"] = {"FlagName": rupees.SCRUB_DROP_FLAG + "_01"}
    else:
        other["Dynamic"] = {"UnknownInstanceParam": True}
    with pytest.raises(PatchError):
        qualify(banc=banc)


@pytest.mark.parametrize("binding", ["AiGroups", "SimultaneousGroups", "FarDeleteGroups", "Links", "Rails"])
def test_source_bindings_remain_held_without_a_specific_contract(binding):
    banc = {CHILD: tree()}
    if binding == "AiGroups":
        banc[CHILD][binding][0]["References"].append({"Reference": U64(42), "Id": "Scripted"})
    elif binding in ("Links", "Rails"):
        banc[CHILD]["Actors"][0][binding] = [{"Dst": U64(90)}]
    else:
        banc[CHILD][binding][0].append(U64(42))
    with pytest.raises(PatchError, match="bindings"):
        qualify(location(files=(CHILD,)), banc)


@pytest.mark.parametrize("field", ["Translate", "Rotate", "Dynamic", "Phive", "SRTHash"])
def test_writer_refuses_changed_source_fields_after_qualification(field):
    source, banc = qualify()
    banc[CHILD]["Actors"][0][field] = {} if field in ("Dynamic", "Phive") else [9, 9, 9]
    transform = rupees.changes({42: "Obj_Rupee_Red"}, [source])[CHILD]
    with pytest.raises(PatchError, match="stale rupee"):
        transform(byml.write(banc[CHILD]))


def test_writer_refuses_a_new_incoming_script_binding_after_qualification():
    source, banc = qualify()
    banc[CHILD]["Actors"][1]["Links"] = [{"Dst": U64(42)}]
    transform = rupees.changes({42: "Obj_Rupee_Red"}, [source])[CHILD]
    with pytest.raises(PatchError, match="bindings"):
        transform(byml.write(banc[CHILD]))


def test_river_parameter_is_preserved_for_the_same_native_rupee_mechanism():
    path = "Banc/ZoraRiver/ZoraRiver_Child_Dynamic.bcett.byml.zs"
    loc = replace(location(files=(path,)), area="ZoraRiver")
    banc = {path: tree()}
    banc[path]["Actors"][0]["Dynamic"] = {"IsInZoraRiver": True}
    source, _ = qualify(loc, banc)
    result = byml.read(rupees.changes({42: "Obj_Rupee_Red"}, [source])[path](byml.write(banc[path])))
    assert result["Actors"][0]["Dynamic"] == {"IsInZoraRiver": True}


@pytest.mark.parametrize("pickup", ["Item_Hookshot", "Obj_Arrow_Fire", "Obj_Heart_Piece", "Obj_Token_Gold", ""])
def test_raw_writer_cannot_widen_the_native_rupee_palette(pickup):
    source, _ = qualify()
    with pytest.raises(PatchError, match="native rupee replacement"):
        rupees.changes({42: pickup}, [source])


def test_unknown_and_duplicate_sources_are_refused():
    source, _ = qualify()
    with pytest.raises(PatchError, match="no qualified rupee source"):
        rupees.changes({43: "Obj_Rupee_Red"}, [source])
    with pytest.raises(PatchError, match="duplicate qualified"):
        rupees.changes({42: "Obj_Rupee_Red"}, [source, source])


def test_an_extra_physical_copy_cannot_be_silently_omitted():
    banc = {path: tree() for path in (CHILD, ADULT)}
    with pytest.raises(PatchError, match="copy files differ"):
        qualify(location(files=(CHILD,)), banc)
