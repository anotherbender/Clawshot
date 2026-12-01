"""Count boundaries retain native accepted-sale effects; no game-derived fixtures."""

from copy import deepcopy

import pytest

from clawshot.formats import evfl, msbt, sarc, zsdic
from clawshot.patch import big_poes
from clawshot.patch.plan import PatchError
from clawshot.world import ADULT, CHILD, Search, build_world, load_spec


def invented_flow():
    # Invented graph; identifiers are the guarded native sites, not extracted data.
    events = []
    names = set(big_poes._BRANCHES)
    names.update(target for targets in big_poes._BRANCHES.values() for target in targets)
    names.update(("Event97", "Event20", "Event42", "Event247"))
    for name in sorted(names):
        events.append(evfl.ActionEvent(name, 0, 0))
    named = {event.name: i for i, event in enumerate(events)}
    for name, targets in big_poes._BRANCHES.items():
        events[named[name]] = evfl.SwitchEvent(
            name,
            0,
            0,
            [(value, named[target]) for value, target in enumerate(targets)],
            {"GameDataName": big_poes.COUPONS, "Index": -1, "Value": 400},
        )
    events[named["Event97"]] = evfl.ActionEvent(
        "Event97", 0, 1, named["Event20"], {"GameDataName": big_poes.SALE_HISTORY, "Index": -1, "Value": True}
    )
    events[named["Event42"]] = evfl.ActionEvent("Event42", 1, 0, named["Event247"], {"IsWaitEnd": True})
    return evfl.EventFlowFile(
        "Invented",
        evfl.Flowchart(
            "Npc_Hylia_048_BottleShop",
            [
                evfl.Actor(
                    "GameDataActor",
                    actions=["Invented", "EventTriggerSetGameDataBool"],
                    queries=["EventQueryIsGameDataInt"],
                ),
                evfl.Actor("UISystemActor", actions=["EventCloseRupeeDisplay"]),
            ],
            events,
            [evfl.EntryPoint("Start", named["Event2"])],
        ),
    )


@pytest.mark.parametrize("count", range(1, 10))
def test_bottled_inventory_boundary_is_paired_with_threshold(count):
    spec = load_spec()
    spec["start"] = "Market Guard House"
    world = build_world(spec, {"big_poe_count": count})
    search = Search(world, ["Bottle with Big Poe"] * (count - 1))
    reward = world.locations["Market 10 Big Poes"]
    assert not search.can_access(reward, ADULT)
    search.collect("Bottle with Big Poe")
    assert search.can_access(reward, ADULT)
    assert not search.can_access(reward, CHILD)
    before = invented_flow()
    patched = evfl.read(big_poes.patch(evfl.write(before), count))
    fc = patched.flowchart
    for name in ("Event2", "Event21", "Event258"):
        event = next(e for e in fc.events if e.name == name)
        threshold = event.params["Value"]
        for sold in range(11):
            result = (100 * sold > threshold) - (100 * sold < threshold) + 1
            target = fc.events[dict(event.cases)[result]].name
            assert (target == "Event250") is (sold == count - 1)


def test_unknown_native_comparison_fails_closed_with_payload():
    document = invented_flow()
    event = next(e for e in document.flowchart.events if e.name == "Event21")
    event.params["Value"] = 300
    with pytest.raises(PatchError, match="unexpected Event21 comparison"):
        big_poes.patch(evfl.write(document), 1)


def test_localized_point_target_keeps_tags_other_lines_and_later_milestone():
    messages = {label: [msbt.Tag(0, 3, b"\x00\x00"), "Target 500 points"] for label in big_poes._LABELS}
    messages["Later"] = ["1000 points"]
    source = sarc.write({big_poes.MESSAGES: msbt.write(msbt.Msbt(messages, buckets=7)), "Unrelated": b"keep"})
    changed = sarc.read(big_poes.messages(source, 1))
    result = msbt.read(changed[big_poes.MESSAGES])
    assert changed["Unrelated"] == b"keep"
    assert result.messages["Later"] == ["1000 points"]
    for label in big_poes._LABELS:
        assert result.messages[label] == [msbt.Tag(0, 3, b"\x00\x00"), "Target 100 points"]
    assert big_poes.messages(source, 5) == source


def sell(fc, *, credit, start="Event265", accept=True, overflow=2):
    """Replay local EVFL only: native Int ABI 0/1/2; Bool true=0. No engine timing proof."""
    state = {big_poes.COUPONS: credit}
    effects = []
    bottled = True
    remaining = 1000
    named = {event.name: i for i, event in enumerate(fc.events)}

    def walk(index):
        nonlocal bottled, remaining
        while index != evfl.NONE:
            remaining -= 1
            assert remaining > 0, (state, effects)
            event = fc.events[index]
            params = getattr(event, "params", None) or {}
            if isinstance(event, evfl.SwitchEvent):
                query = fc.actors[event.actor].queries[event.query]
                if query == "EventQueryIsGameDataInt":
                    actual = state.get(params["GameDataName"], 0)
                    value = params["Value"]
                    answer = (actual > value) - (actual < value) + 1
                elif query == "EventQueryIsGameDataBool":
                    answer = 0 if state.get(params["GameDataName"], False) else 1
                elif query == "EventQueryIsGameDataBoolExp":
                    answer = 0 if params["GameDataName"] == "HasAnySellableBottle_Npc_Hylia_048" and bottled else 1
                elif query == "EventQueryIsGhostShopSellByBottleContent":
                    answer = 1
                elif query in ("EventQueryCheckLoseMoneyIfSell", "EventQueryCheckLoseMoneyIfSellSome"):
                    answer = overflow
                elif query == "EventQueryTalkChoice2":
                    answer = 0 if accept else 1
                elif query == "EventQueryAvoidDuplicationRandomChoice2":
                    answer = 0
                else:
                    raise AssertionError((query, event))
                index = dict(event.cases).get(answer, evfl.NONE)
            elif isinstance(event, evfl.ForkEvent):
                for branch in event.forks:
                    walk(branch)
                index = event.join
            elif isinstance(event, evfl.SubFlowEvent):
                if event.flowchart:
                    effects.append((event.flowchart, event.entry_point, params.get("ActorName")))
                    if event.entry_point == "ShowItem_Cancel":
                        return
                else:
                    walk(fc.entry_point(event.entry_point).main_event)
                index = event.next
            elif isinstance(event, evfl.ActionEvent):
                action = fc.actors[event.actor].actions[event.action]
                effects.append(action)
                if action == "EventTriggerAddOrSubGameDataInt":
                    state[params["GameDataName"]] = state.get(params["GameDataName"], 0) + params["Value"]
                elif action == "EventTriggerSetGameDataBool":
                    state[params["GameDataName"]] = params["Value"]
                elif action == "EventTriggerRemoveShopSelectedItemFromBottle":
                    assert bottled
                    bottled = False
                elif action == "EventExecuteProgressChallengeStep":
                    state[params["ChallengeName"]] = params["StepName"]
                index = event.next
            elif isinstance(event, evfl.JoinEvent):
                index = event.next
            else:
                raise AssertionError(event)

    walk(named[start])
    return state, bottled, effects


@pytest.mark.dump
@pytest.mark.parametrize("count", range(1, 10))
def test_native_sale_threshold_decline_once_and_tenth_milestone(romfs, count):
    dictionaries = zsdic.Dictionaries.from_romfs(romfs)
    path = big_poes.FLOW
    raw = dictionaries.decompress(path, (romfs / path).read_bytes())
    original = evfl.read(raw)
    patched = evfl.read(big_poes.patch(raw, count))
    fc = patched.flowchart
    bottle = ("Dm_SY_GetInEvent", "GetInEvent_Poeshop", "Item_Bottle")
    gold = ("Dm_SY_GetInEvent", "GetInEvent_Poeshop", "Obj_Rupee_Gold")
    # Sale menu routing, accepted-sale wallet overflow routes, and after-reward sales.
    for prior in range(10):
        for overflow in (0, 1, 2):
            state, bottled, effects = sell(fc, credit=100 * prior, overflow=overflow)
            assert not bottled
            assert state[big_poes.COUPONS] == 100 * (prior + 1)
            assert effects.count(bottle) == (prior == count - 1)
            assert effects.count(gold) == (prior == 9 and overflow != 0)
            assert state.get("SubEvent_GhostShop") == ("Complete" if prior == 9 else None)
            assert effects.count("EventTriggerRemoveShopSelectedItemFromBottle") == 1
            assert "EventTriggerRequestAutoSave" in effects
            if prior == 0:
                assert state[big_poes.SALE_HISTORY] is True
    for prior in (0, count - 1, 9):
        state, bottled, effects = sell(fc, credit=prior * 100, start="Event61", accept=False)
        assert bottled and state[big_poes.COUPONS] == prior * 100
        assert bottle not in effects and gold not in effects
    # Exact inverse: assert/undo the inherited first-sale write before restoring literals.
    restored = deepcopy(patched)
    if count != 5:
        chart = restored.flowchart
        added = chart.events[-1]
        assert added.name == "ClawshotPoeSaleHistory"
        original_history = next(event for event in original.flowchart.events if event.name == "Event97")
        expected = deepcopy(original_history)
        expected.name, expected.next = (
            added.name,
            next(i for i, event in enumerate(chart.events) if event.name == "Event247"),
        )
        assert added == expected
        close = next(event for event in chart.events if event.name == "Event42")
        assert close.next == len(chart.events) - 1
        close.next = added.next
        chart.events.pop()
    for event in restored.flowchart.events:
        if event.name in big_poes._BRANCHES:
            event.params["Value"] = 400
    assert restored == original
    assert evfl.write(restored) == raw


@pytest.mark.dump
def test_all_native_localizations_change_only_four_point_literals(romfs):
    dictionaries = zsdic.Dictionaries.from_romfs(romfs)
    for path in sorted((romfs / "Mals").glob("*.Product.110.sarc.zs")):
        relative = path.relative_to(romfs).as_posix()
        raw = dictionaries.decompress(relative, path.read_bytes())
        before = sarc.read(raw)
        after = sarc.read(big_poes.messages(raw, 9))
        old = msbt.read(before[big_poes.MESSAGES])
        new = msbt.read(after[big_poes.MESSAGES])
        for label in big_poes._LABELS:
            assert new.messages[label] == [
                p.replace("500", "900") if isinstance(p, str) else p for p in old.messages[label]
            ]
            new.messages[label] = old.messages[label]
        assert msbt.write(new) == before[big_poes.MESSAGES]
        after[big_poes.MESSAGES] = before[big_poes.MESSAGES]
        assert after == before
        assert sarc.write(after) == raw
