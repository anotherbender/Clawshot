"""Native collector point targets and moved reward names compose in every supported language."""

import pytest

from clawshot.formats import msbt, sarc, zsdic
from clawshot.patch import big_poes, event_lines, text

pytestmark = pytest.mark.dump
GIVEN = "Item_Boomerang"  # A moved, non-bottle reward.
CHECK = "Market 10 Big Poes"
LABEL = "Talk_63"


@pytest.mark.parametrize("count", [1, 4, 5, 6, 9])
def test_collector_count_and_non_bottle_reward_name_compose_in_every_language(romfs, count):
    (collector,) = [line for line in event_lines.load() if line.check == CHECK]
    moved = event_lines.moved_lines([collector], {CHECK: "Boomerang"}, {CHECK: "Bottle"}, lambda _: GIVEN)
    dictionaries = zsdic.Dictionaries.from_romfs(romfs)
    key = text.read_text_key(romfs, GIVEN, dictionaries)
    names = event_lines.changes(romfs, moved, big_poe_count=count)
    points = big_poes.changes(romfs, count=count)
    languages = text.languages(romfs)
    assert set(languages) == set(collector.marks)
    assert set(names) == {text.archive_path(language) for language in languages}
    assert collector.item != GIVEN
    for language in languages:
        path = text.archive_path(language)
        native = dictionaries.decompress(path, (romfs / path).read_bytes())
        counted = points[path](native) if path in points else native
        result = names[path](counted)  # Production order: count first, then the marked reward name.
        before, after = sarc.read(native), sarc.read(result)
        assert before.keys() == after.keys()
        assert {name: data for name, data in after.items() if name != big_poes.MESSAGES} == {
            name: data for name, data in before.items() if name != big_poes.MESSAGES
        }
        original = msbt.read(before[big_poes.MESSAGES])
        written = msbt.read(after[big_poes.MESSAGES])
        marks = collector.marks[language]
        assert event_lines.fingerprint(original.messages[LABEL]) == marks.fingerprint
        reward = text.item_name(msbt.read(before[text.POUCH_TEXT]), key)
        reward_name = event_lines.raw_text(reward)
        assert reward_name.strip()
        for label in big_poes._LABELS:
            old_parts = original.messages[label]
            expected_parts = [
                part.replace("500", str(100 * count)) if isinstance(part, str) else part for part in old_parts
            ]
            if label == LABEL:
                # Compute the expected raw line from native offsets, independently of the marked-line editor.
                expected = event_lines.raw_text(expected_parts)
                for start, length in reversed(marks.spans):
                    expected = expected[:start] + reward_name + expected[start + length :]
                actual = event_lines.raw_text(written.messages[label])
                assert actual == expected, (language, count, label)
                for index, (start, _) in enumerate(marks.spans):
                    shift = sum(len(reward_name) - length for _, length in marks.spans[:index])
                    assert actual[start + shift : start + shift + len(reward_name)] == reward_name
            else:
                assert written.messages[label] == msbt.normalized(expected_parts), (language, count, label)
            written.messages[label] = original.messages[label]
        assert msbt.write(written) == before[big_poes.MESSAGES]
        if count == 5:
            # Before this fix the native-default path only applied the original name transform.
            legacy = event_lines.archive_transform(language, {(collector.file, collector.label): [(collector, key)]})(
                native
            )
            assert counted == native
            assert result == legacy, language
