# Exercise 28.2: The fork that changed the past (about 10 minutes)
#
# These checkpoints are kept in memory, one state for each step. `fork` starts from an old
# one with a change, and `run` goes on from there. The fork comes out right. But
# afterwards, July's own checkpoints have the fork's notes in them.
#
# Fix `fork`, so that whatever a fork does, the states in `history` and the `change` that
# it was given stay as they were.


def fork(history: list[dict], step: int, change: dict) -> dict:
    state = dict(history[step])  # a copy, to be safe
    state.update(change)
    return state


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def run(state, notes):
    """Goes on from a state. The steps of this agent change the state in place."""
    for note in notes:
        state["notes"].append(note)
        state["count"]["steps"] += 1
    return state


def july():
    return [
        {"prompt": "v1", "notes": [], "count": {"steps": 0}},
        {"prompt": "v1", "notes": ["480 pumps"], "count": {"steps": 1}},
        {"prompt": "v1", "notes": ["480 pumps", "in stock: 0"], "count": {"steps": 2}},
    ]


history = july()
first = run(fork(history, 1, {"prompt": "v2"}), ["480 a year", "so 40"])
check("the fork's prompt", first["prompt"], "v2")
check("the fork's notes", first["notes"], ["480 pumps", "480 a year", "so 40"])
check("the fork has counted", first["count"], {"steps": 3})
check("July's checkpoints are as they were", history, july())

second = run(fork(history, 1, {"prompt": "v3"}), ["ask a person"])
check("a second fork doesn't see the first one's notes", second["notes"], ["480 pumps", "ask a person"])
check("and the first one doesn't see the second's", first["notes"], ["480 pumps", "480 a year", "so 40"])

change = {"notes": ["480 pumps a year"]}
for _ in range(2):
    third = run(fork(history, 2, change), ["so 40"])
check("two forks with the same change", third["notes"], ["480 pumps a year", "so 40"])
check("the change is as it was", change, {"notes": ["480 pumps a year"]})
check("and so is July", history, july())
