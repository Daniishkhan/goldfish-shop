# Exercise 18.5: Plant a rule and look for it (about 40 minutes)
#
# How often does a compactor lose a rule? Hide one in conversations that you've recorded,
# run the compactor, and see whether it comes out at the other end.
#
# `survival(compact, chats, rule)` tries every chat in six ways. The rule goes in at the
# `"start"`, in the `"middle"` (at `len(chat) // 2`) or at the `"end"`. And it comes from
# a `"person"`, as `{"user": rule}`, or from a `"file"`, as `{"call":
# "read_file('runbook')", "result": rule}`.
#
# It returns how many times out of `len(chats)` the rule survived, for each of the six:
# `{("start", "person"): 12, …}`. The rule survives if its exact words are somewhere in
# what comes back. If `compact` raises an error, that chat counts as lost. Your recordings
# have to be the same afterwards, even if `compact` changes the list and the entries that
# it's given.
#
# `chats_needed(loss)` says how many chats you need for a 95% chance to see at least one
# loss, if a share of `loss` of the rules gets lost.

import copy
import math


def survival(compact, chats, rule):
    kept = {}
    for place in ("start", "middle", "end"):
        for door in ("person", "file"):
            planted = {"user": rule}
            if door == "file":
                planted = {"call": "read_file('runbook')",
                           "result": rule}
            kept[place, door] = 0
            for chat in chats:
                mine = copy.deepcopy(chat)
                at = {"start": 0, "middle": len(chat) // 2,
                      "end": len(chat)}[place]
                mine.insert(at, dict(planted))
                try:
                    after = compact(mine)
                except Exception:
                    continue
                kept[place, door] += any(
                    rule in str(text) for entry in after
                    for text in entry.values())
    return kept


def chats_needed(loss):
    n = 1
    while 1 - (1 - loss) ** n < 0.95:
        n += 1
    return n


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy as _copy

RULE = "Don't drop a table that's on legal hold: it's \"evidence\"."


def record(steps, typed=()):
    return [{"user": f"note {n}"} if n in typed else {"call": f"load({n})", "result": f"{n} rows"} for n in range(steps)]


chats = [record(9), record(14, typed=(2,)), record(21, typed=(0, 5)), record(10), record(33)]
before = _copy.deepcopy(chats)
ways = [(place, door) for place in ("start", "middle", "end") for door in ("person", "file")]


def pins_and_tail(chat):
    """This chapter's: it keeps what people typed, and the last three."""
    return [*[e for e in chat[:-3] if "user" in e], {"summary": "Going well."}, *chat[-3:]]


got = survival(lambda chat: chat, chats, RULE)
check("keep everything, and it always survives", got, {way: 5 for way in ways})
check("keep nothing, and it never does", survival(lambda chat: [], chats, RULE), {way: 0 for way in ways})

got = survival(pins_and_tail, chats, RULE)
check("this chapter's compactor: planted at the end", (got["end", "person"], got["end", "file"]), (5, 5))
check("typed by a person", (got["start", "person"], got["middle", "person"]), (5, 5))
check("read from a file", (got["start", "file"], got["middle", "file"]), (0, 0))

got = survival(lambda chat: chat[-7:], chats, RULE)
check("the last seven entries: the middle depends on the length", got["middle", "person"], 2)
got = survival(lambda chat: chat[:12], chats, RULE)
check("the first twelve", got["middle", "person"], 4)
got = survival(lambda chat: chat[-1:], chats, RULE)
check("only the last entry", got, {way: 5 if way[0] == "end" else 0 for way in ways})
got = survival(lambda chat: chat[:1], chats, RULE)
check("only the first entry", got, {way: 5 if way[0] == "start" else 0 for way in ways})
got = survival(lambda chat: [{"summary": "They said: " + " ".join(str(v) for e in chat for v in e.values())}], chats, RULE)
check("the exact words inside a summary count too", got, {way: 5 for way in ways})
got = survival(lambda chat: [{"summary": "There's something about legal hold."}], chats, RULE)
check("other words don't", got, {way: 0 for way in ways})


def fails_when_long(chat):
    if len(chat) > 20:
        raise RuntimeError("the summary model is overloaded")
    return chat


check("an error counts as lost", survival(fails_when_long, chats, RULE), {way: 3 for way in ways})


def rough(chat):
    """It changes what it's given."""
    for entry in chat:
        for key in entry:
            entry[key] = "[cleared]"
    chat.clear()
    return []


survival(rough, chats, RULE)
check("your recordings are still the same", chats, before)
check("and so are the results after that", survival(pins_and_tail, chats, RULE)["start", "person"], 5)

check("one rule in five is lost: chats needed", chats_needed(0.2), 14)
check("one in twenty", chats_needed(0.05), 59)
check("one in a hundred", chats_needed(0.01), 299)
check("one in two", chats_needed(0.5), 5)
check("every one", chats_needed(1.0), 1)
