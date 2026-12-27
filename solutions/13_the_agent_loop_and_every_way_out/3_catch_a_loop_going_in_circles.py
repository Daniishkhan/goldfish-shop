# Exercise 13.3: Catch a loop going in circles
#
# Write `is_stuck(history, limit=3)`, which returns `True` if the last `limit` tool calls
# in `history` are all the exact same `(name, arguments)` pair. Ignore differences in
# dictionary key order, and return `False` if fewer than `limit` calls have happened.


def is_stuck(history: list[tuple[str, dict]], limit: int = 3) -> bool:
    if len(history) < limit:
        return False
    tail = [(name, tuple(sorted(args.items()))) for name, args in history[-limit:]]
    return len(set(tail)) == 1


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("too short", is_stuck([("read", {"p": "a"}), ("read", {"p": "a"})]), False)
check("three identical", is_stuck([("read", {"p": "a"})] * 3), True)
check("same args, different key order", is_stuck([
    ("edit", {"a": 1, "b": 2}),
    ("edit", {"b": 2, "a": 1}),
    ("edit", {"a": 1, "b": 2}),
]), True)
check("different args", is_stuck([
    ("read", {"p": "a.py"}),
    ("read", {"p": "b.py"}),
    ("read", {"p": "c.py"}),
]), False)
check("broke the streak", is_stuck([
    ("read", {"p": "a"}),
    ("read", {"p": "a"}),
    ("write", {"p": "b"}),
    ("read", {"p": "a"}),
]), False)
