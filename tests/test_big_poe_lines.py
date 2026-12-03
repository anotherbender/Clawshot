"""Poe point targets compose with native-fingerprinted reward-name marks; synthetic messages only."""

import pytest

from clawshot.formats import msbt, sarc, zsdic
from clawshot.patch import big_poes, event_lines, text
from clawshot.patch.plan import PatchError

LANGUAGE = "USen"
CHECK = "Market 10 Big Poes"
GIVEN = "Synthetic_Sword"
NAME = "Sword 500"  # A reward name must not be mistaken for the collector's point target.
LABEL = "Talk_63"
COLOUR = msbt.Tag(0, 3, b"\x00\x00")
RESET = msbt.Tag(0, 3, b"\xff\xff")


def source_archive(points_first):
    prefix, suffix = ("Earn 500 points for ", ".") if points_first else ("Take ", " for 500 points.")
    messages = {label: [COLOUR, "Target 500 points", RESET] for label in big_poes._LABELS}
    messages[LABEL] = [prefix, COLOUR, "a bottle", RESET, suffix]
    messages["Later"] = ["The separate 1000-point milestone."]
    native = messages[LABEL]
    raw = event_lines.raw_text(native)
    line = event_lines.Line(
        CHECK,
        "Item_Bottle",
        big_poes.MESSAGES,
        LABEL,
        {LANGUAGE: event_lines.Marks(event_lines.fingerprint(native), ((raw.index("a bottle"), len("a bottle")),))},
    )
    archive = sarc.write(
        {
            big_poes.MESSAGES: msbt.write(msbt.Msbt(messages, buckets=7)),
            text.POUCH_TEXT: msbt.write(msbt.Msbt({GIVEN + "_Name": [NAME]}, buckets=3)),
            "Unrelated": b"unchanged",
        }
    )
    return archive, line


def write_romfs(root, dictionaries, archive):
    (root / "Pack").mkdir()
    (root / "Mals").mkdir()
    (root / zsdic.PACK_PATH).write_bytes(dictionaries)
    path = text.archive_path(LANGUAGE)
    (root / path).write_bytes(zsdic.Dictionaries.from_pack(dictionaries).compress(path, archive))
    return root


def moved(line):
    return event_lines.moved_lines([line], {CHECK: "a different reward"}, {CHECK: "Bottle"}, lambda _: GIVEN)


def compose(romfs, native, line, count):
    path = text.archive_path(LANGUAGE)
    names = event_lines.changes(romfs, moved(line), big_poe_count=count)
    points = big_poes.changes(romfs, count=count)
    counted = points[path](native) if path in points else native
    return names[path](counted)


@pytest.mark.parametrize("count", range(1, 10))
@pytest.mark.parametrize("points_first", [True, False], ids=["points-before-name", "points-after-name"])
def test_point_target_and_moved_reward_name_compose_without_changing_other_text(
    tmp_path, zsdic_pack, count, points_first
):
    native, line = source_archive(points_first)
    romfs = write_romfs(tmp_path, zsdic_pack, native)
    result = compose(romfs, native, line, count)
    before, after = sarc.read(native), sarc.read(result)
    original = msbt.read(before[big_poes.MESSAGES])
    written = msbt.read(after[big_poes.MESSAGES])
    for label in big_poes._LABELS:
        raw = event_lines.raw_text(original.messages[label]).replace("500", str(100 * count))
        if label == LABEL:
            raw = raw.replace("a bottle", NAME)
        assert event_lines.raw_text(written.messages[label]) == raw
        assert [p for p in written.messages[label] if not isinstance(p, str)] == [
            p for p in original.messages[label] if not isinstance(p, str)
        ]
        written.messages[label] = original.messages[label]
    assert msbt.write(written) == before[big_poes.MESSAGES]
    after[big_poes.MESSAGES] = before[big_poes.MESSAGES]
    assert after == before
    assert line.marks[LANGUAGE].fingerprint == event_lines.fingerprint(original.messages[LABEL])
    if count == 5:
        # The old, native-fingerprint name-only transform is the byte oracle for the unchanged default.
        legacy = event_lines.archive_transform(LANGUAGE, {(big_poes.MESSAGES, LABEL): [(line, GIVEN)]})(native)
        assert result == legacy


@pytest.mark.parametrize("count", [1, 5, 9])
@pytest.mark.parametrize("old,new", [("a bottle", "a jar"), ("500", "400"), ("points", "tokens")])
def test_changed_native_collector_line_still_refuses_its_original_marks(tmp_path, zsdic_pack, count, old, new):
    native, line = source_archive(True)
    files = sarc.read(native)
    document = msbt.read(files[big_poes.MESSAGES])
    document.messages[LABEL] = [
        part.replace(old, new) if isinstance(part, str) else part for part in document.messages[LABEL]
    ]
    files[big_poes.MESSAGES] = msbt.write(document)
    changed = sarc.write(files)
    romfs = write_romfs(tmp_path, zsdic_pack, changed)
    with pytest.raises(PatchError, match="Talk_63 USen: the line is not the one marked"):
        compose(romfs, changed, line, count)


@pytest.mark.parametrize("count", range(1, 10))
def test_an_unplanned_preceding_count_edit_is_not_accepted(tmp_path, zsdic_pack, count):
    native, line = source_archive(False)
    romfs = write_romfs(tmp_path, zsdic_pack, native)
    names = event_lines.changes(romfs, moved(line), big_poe_count=count)
    other = count % 9 + 1
    counted = big_poes.messages(native, other)
    with pytest.raises(PatchError, match="Talk_63 USen: the line is not the one marked"):
        names[text.archive_path(LANGUAGE)](counted)
