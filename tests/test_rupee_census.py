"""Ordinary rupee sources: exclusions, strict copy identity and source-specific position freshness.

Every placement/position fixture here is synthetic. Native checksum metadata is exercised against
real inputs by the dump census oracle, never by committing decoded game positions as fixtures.
"""

import hashlib
import struct

import pytest

from clawshot.census.scan import (
    _RUPEE_POSITION_CONTRACTS,
    RUPEE,
    RUPEE_ACTORS,
    CensusError,
    scan_trees,
)
from clawshot.formats.byml import F32, U64

CHILD = "Banc/Synthetic/Synthetic_Child_Dynamic.bcett.byml.zs"
ADULT = "Banc/Synthetic/Synthetic_Adult_Dynamic.bcett.byml.zs"
ALTERNATIVE = "Banc/Synthetic/Synthetic_Adult_Alternative_Dynamic.bcett.byml.zs"
SOURCE = 2**63 + 31


def actor(actor_hash=SOURCE, gyaml="Obj_Rupee_Green", position=(1.0, 2.0, 3.0)):
    return {"Hash": U64(actor_hash), "Gyaml": gyaml, "Translate": [F32(value) for value in position]}


@pytest.mark.parametrize("gyaml", sorted(RUPEE_ACTORS))
def test_each_native_denomination_keeps_all_copies_and_its_own_identity(gyaml):
    source = actor(gyaml=gyaml)
    other = actor(actor_hash=SOURCE + 1, gyaml=gyaml)
    found = scan_trees(
        {CHILD: {"Actors": [source, other]}, ADULT: {"Actors": [source]}},
        flags=[SOURCE],
    )
    assert {location.id for location in found} == {SOURCE, SOURCE + 1}
    saved = next(location for location in found if location.id == SOURCE)
    assert (saved.kind, saved.actor, saved.vanilla_item, saved.ages, saved.files, saved.has_save_flag) == (
        RUPEE,
        gyaml,
        gyaml,
        "both",
        (ADULT, CHILD),
        True,
    )
    assert next(location for location in found if location.id == SOURCE + 1).has_save_flag is False


def test_ordinary_rupee_census_does_not_include_scrub_rewards_or_other_rupee_families():
    scrub = actor(actor_hash=SOURCE + 1)
    scrub["Presence"] = {"FlagName": "Enemy_Scrub_Deku_ItemDrop_synthetic"}
    found = scan_trees(
        {
            CHILD: {
                "Actors": [
                    actor(),
                    scrub,
                    actor(SOURCE + 2, "Obj_Rupee_Gold"),
                    actor(SOURCE + 3, "Obj_Rupee_Silver"),
                    actor(SOURCE + 4, "TBox_Rupee_Red"),
                ]
            }
        },
        flags=[SOURCE, SOURCE + 1],
    )
    assert [(location.id, location.kind) for location in found] == [(SOURCE, RUPEE)]


@pytest.mark.parametrize(
    "path",
    [
        "Banc/BancBasedResource/Synthetic_Static.bcett.byml.zs",
        "Banc/SageRoom/Synthetic_Static.bcett.byml.zs",
        "Banc/DreamWorld/Synthetic_Static.bcett.byml.zs",
        "Banc/Synthetic/Demo_Synthetic_Static.bcett.byml.zs",
    ],
)
def test_nonworld_rupee_sources_are_excluded_without_losing_ordinary_sources(path):
    found = scan_trees({CHILD: {"Actors": [actor()]}, path: {"Actors": [actor(SOURCE + 1)]}}, flags=[])
    assert [(location.id, location.files) for location in found] == [(SOURCE, (CHILD,))]


def test_a_scrub_gate_on_only_one_copy_cannot_silently_drop_that_copy():
    scrub = actor()
    scrub["Presence"] = {"FlagName": "Enemy_Scrub_Deku_ItemDrop_synthetic"}
    with pytest.raises(CensusError, match="mixes ordinary and excluded"):
        scan_trees({CHILD: {"Actors": [actor()]}, ADULT: {"Actors": [scrub]}}, flags=[])


def test_duplicate_source_in_one_file_is_not_one_ordinary_rupee():
    with pytest.raises(CensusError, match="duplicate rupee copies"):
        scan_trees({CHILD: {"Actors": [actor(), actor()]}}, flags=[])


def synthetic_copy_contract(monkeypatch):
    placed = {ADULT: actor(position=(4.0, 5.0, 6.0)), CHILD: actor()}
    digest = hashlib.sha256()
    for path, source in sorted(placed.items()):
        digest.update(path.encode("utf-8") + b"\0")
        digest.update(struct.pack(">fff", *source["Translate"]))
    monkeypatch.setitem(_RUPEE_POSITION_CONTRACTS, SOURCE, (tuple(sorted(placed)), digest.hexdigest()))
    return {path: {"Actors": [source]} for path, source in placed.items()}


def test_audited_copy_variant_preserves_both_positions_without_changing_identity(monkeypatch):
    banc = synthetic_copy_contract(monkeypatch)
    [found] = scan_trees(banc, flags=[SOURCE])
    assert (found.id, found.files, found.ages, found.position) == (SOURCE, (ADULT, CHILD), "both", (4.0, 5.0, 6.0))
    assert tuple(float(value) for value in banc[CHILD]["Actors"][0]["Translate"]) == (1.0, 2.0, 3.0)


@pytest.mark.parametrize("change", ["missing", "additional", "renamed", "tiny_drift"])
def test_audited_variant_refuses_a_stale_or_incomplete_copy_set(monkeypatch, change):
    banc = synthetic_copy_contract(monkeypatch)
    if change == "missing":
        del banc[CHILD]
    elif change == "additional":
        banc[ALTERNATIVE] = {"Actors": [actor()]}
    elif change == "renamed":
        banc[ALTERNATIVE] = banc.pop(CHILD)
    else:
        banc[CHILD]["Actors"][0]["Translate"][1] = F32(2.0001)
    with pytest.raises(CensusError, match="rupee copy (files|positions) changed"):
        scan_trees(banc, flags=[SOURCE])


def test_source_specific_contract_cannot_relax_position_checks_for_a_chest(monkeypatch):
    banc = synthetic_copy_contract(monkeypatch)
    for tree in banc.values():
        tree["Actors"][0]["Gyaml"] = "Obj_TBox_A_01"
    with pytest.raises(CensusError, match="moves between"):
        scan_trees(banc, flags=[])


def test_unaudited_rupee_copy_cannot_move_beyond_existing_tolerance():
    with pytest.raises(CensusError, match="moves between"):
        scan_trees({ADULT: {"Actors": [actor()]}, CHILD: {"Actors": [actor(position=(1.0, 2.02, 3.0))]}}, flags=[])


def test_same_position_source_cannot_lose_an_age_copy(monkeypatch):
    from clawshot.census.scan import _RUPEE_COPY_FILES

    monkeypatch.setitem(_RUPEE_COPY_FILES, SOURCE, (ADULT, CHILD))
    with pytest.raises(CensusError, match="rupee copy files changed"):
        scan_trees({CHILD: {"Actors": [actor()]}}, flags=[SOURCE])
