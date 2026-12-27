# Exercise 43.3: Where did the time go? (about 20 minutes)
#
# "It was slow yesterday." You've opened the trace, and the run took two minutes. But a
# run is only as slow as what's in it. For each span you want its *own time*: how long it
# took, without the time when one of the spans directly inside it was working.
#
# Each span is a dict: `{"id": 2, "inside": 1, "name": "model", "start": 3, "end": 12}`.
# `inside` is the ID of the span around it, or `None`.
#
# Write `own_time(spans, now)`. It returns a dict with the own time of each span, by ID.
#
# - Two spans inside the same one can run at the same moment. Count that time once.
# - A span that hasn't ended has an `end` of `None`. Take `now` for it.
# - The spans can come in any order.


def own_time(spans: list[dict], now: int) -> dict[int, int]:
    def end(span):
        return now if span["end"] is None else span["end"]

    own = {}
    for span in spans:
        inside = [s for s in spans if s["inside"] == span["id"]]
        left, busy_until = end(span) - span["start"], 0
        for s in sorted(inside, key=lambda s: s["start"]):
            begins = max(s["start"], busy_until)
            left -= max(0, end(s) - begins)
            busy_until = max(busy_until, end(s))
        own[span["id"]] = left
    return own


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def spans(*rows):
    return [dict(zip(("id", "inside", "name", "start", "end"), row)) for row in rows]


one = spans((1, None, "run", 0, 30), (2, 1, "read", 0, 3), (3, 1, "model", 3, 24), (4, 1, "send", 25, 30))
check("one after another", own_time(one, now=99), {1: 1, 2: 3, 3: 21, 4: 5})
check("a span with nothing inside", own_time(spans((7, None, "model", 40, 52)), now=99), {7: 12})
check("no spans", own_time([], now=99), {})

deep = spans((1, None, "run", 100, 160), (2, 1, "agent", 110, 155), (3, 2, "model", 112, 150))
check("three deep: only what's directly inside is taken away", own_time(deep, now=999), {1: 15, 2: 7, 3: 38})

both = spans((1, None, "run", 0, 50), (2, 1, "search A", 5, 30), (3, 1, "search B", 10, 40))
check("two that overlap", own_time(both, now=99), {1: 15, 2: 25, 3: 30})
within = spans((1, None, "run", 0, 50), (2, 1, "long", 5, 45), (3, 1, "short", 10, 20), (4, 1, "short", 30, 35))
untouched = [dict(s) for s in within]
check("two short ones during a long one", own_time(within, now=99), {1: 10, 2: 40, 3: 10, 4: 5})
same = spans((1, None, "run", 0, 20), (2, 1, "a", 0, 20), (3, 1, "b", 0, 20))
check("two at exactly the same time", own_time(same, now=99), {1: 0, 2: 20, 3: 20})
check("in another order", own_time(within[::-1], now=99), {1: 10, 2: 40, 3: 10, 4: 5})

going = spans((1, None, "run", 0, None), (2, 1, "read", 0, 4), (3, 1, "model", 6, None))
check("it hasn't ended, and it's 60 now", own_time(going, now=60), {1: 2, 2: 4, 3: 54})
check("and at 90", own_time(going, now=90), {1: 2, 2: 4, 3: 84})

two = spans((1, None, "run", 0, 10), (2, None, "run", 100, 130), (3, 2, "model", 105, 125))
check("two runs in one trace", own_time(two, now=999), {1: 10, 2: 10, 3: 20})
check("the spans are as they were", within, untouched)
