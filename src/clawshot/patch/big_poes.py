"""Poe Collector bottle threshold; retain the native sale and separate tenth-sale milestone.

Native comparisons use pre-sale credit: N Poes means 100*(N-1). Seven
400-point comparisons and four localized 500-point lines change. The bottle
sale also retains the first-sale history normally written by an earlier sale.
No sale, gift, save, ownership or quest action is replaced. Evidence: r25-qol.md P.
"""

from copy import deepcopy
from pathlib import Path

from clawshot.formats import evfl, msbt, sarc
from clawshot.patch import text
from clawshot.patch.plan import PatchError
from clawshot.patch.write import FileChanges

FLOW = "Event/EventFlow/Npc_Hylia_048_BottleShop.bfevfl.zs"
MESSAGES = "EventFlowMsg/Npc_Hylia_048_BottleShop.msbt"
COUPONS = "GhostShop_CouponNum"
SALE_HISTORY = "Npc_Hylia_048_BottleShop_SellTalk"
_BRANCHES = {
    "Event2": ("Event153", "Event250", "Event153"),
    "Event21": ("Event150", "Event250", "Event150"),
    "Event258": ("Event145", "Event250", "Event145"),
    "Event259": ("Event260", "Event260", "Event111"),
    "Event261": ("Event263", "Event263", "Event105"),
    "Event262": ("Event264", "Event264", "Event160"),
    "Event265": ("Event39", "Event266", "Event70"),
}
_LABELS = ("Talk_59", "Talk_62", "Talk_63", "Talk_64")


def _check(count: int) -> None:
    if type(count) is not int or not 1 <= count <= 9:
        raise ValueError("big_poe_count must be an integer from 1 to 9; 0 and 10 are not supported")


def patch(data: bytes, count: int) -> bytes:
    """Guarded thresholds and first-sale history; the native default is byte-identical."""
    _check(count)
    if count == 5:
        return data
    document = evfl.read(data)
    fc = document.flowchart
    if fc is None or fc.name != "Npc_Hylia_048_BottleShop":
        raise PatchError("Big Poes: expected Npc_Hylia_048_BottleShop flowchart")
    named = {event.name: index for index, event in enumerate(fc.events)}
    for name, targets in _BRANCHES.items():
        event = fc.events[named[name]] if name in named else None
        if (
            not isinstance(event, evfl.SwitchEvent)
            or fc.actors[event.actor].name != "GameDataActor"
            or fc.actors[event.actor].queries[event.query] != "EventQueryIsGameDataInt"
            or event.params != {"GameDataName": COUPONS, "Index": -1, "Value": 400}
            or event.cases != [(value, named.get(target, evfl.NONE)) for value, target in enumerate(targets)]
        ):
            raise PatchError(f"Big Poes: unexpected {name} comparison: {event!r}")
        event.params["Value"] = 100 * (count - 1)
    # Count one reaches the bottle scene before the normal first-sale introduction.
    # Keep its actual-sale history without replaying that introduction or adding credit twice.
    history = fc.events[named["Event97"]]
    close = fc.events[named["Event42"]]
    if (
        not isinstance(history, evfl.ActionEvent)
        or fc.actors[history.actor].name != "GameDataActor"
        or fc.actors[history.actor].actions[history.action] != "EventTriggerSetGameDataBool"
        or history.params != {"GameDataName": SALE_HISTORY, "Index": -1, "Value": True}
        or history.next != named["Event20"]
        or not isinstance(close, evfl.ActionEvent)
        or fc.actors[close.actor].name != "UISystemActor"
        or fc.actors[close.actor].actions[close.action] != "EventCloseRupeeDisplay"
        or close.params != {"IsWaitEnd": True}
        or close.next != named["Event247"]
    ):
        raise PatchError(f"Big Poes: unexpected first-sale continuation: {history!r}, {close!r}")
    history = deepcopy(history)
    history.name, history.next = "ClawshotPoeSaleHistory", close.next
    close.next = len(fc.events)
    fc.events.append(history)
    output = evfl.write(document)
    if evfl.read(output) != document:
        raise PatchError("Big Poes: written flow does not read back")
    return output


def messages(data: bytes, count: int) -> bytes:
    """Keep native translations, formatting and runtime tags; replace only the target number."""
    _check(count)
    if count == 5:
        return data
    files = sarc.read(data)
    if MESSAGES not in files:
        raise PatchError(f"Big Poes: missing {MESSAGES}")
    document = msbt.read(files[MESSAGES])
    edits = {}
    for label in _LABELS:
        parts = document.messages.get(label, [])
        if sum(part.count("500") for part in parts if isinstance(part, str)) != 1:
            raise PatchError(f"Big Poes: expected one native 500 in {label}: {parts!r}")
        edits[label] = [part.replace("500", str(100 * count)) if isinstance(part, str) else part for part in parts]
    return text.edit_messages({MESSAGES: edits})(data)


def changes(romfs: str | Path, *, count: int = 5) -> FileChanges:
    """Flow and localized threshold lines; no extra dependencies or saved defaults."""
    _check(count)
    if count == 5:
        return {}
    return {
        FLOW: lambda data: patch(data, count),
        **{text.archive_path(language): lambda data: messages(data, count) for language in text.languages(romfs)},
    }
