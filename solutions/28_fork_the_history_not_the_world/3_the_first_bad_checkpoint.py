# Exercise 28.3: The first bad checkpoint (about 15 minutes)
#
# Write `first_bad(history, is_wrong)`. `history` is a list of states, oldest first, and
# it has at least one in it. `is_wrong(state)` says whether a state is wrong. Once a state
# is wrong, all the later ones are too.
#
# Return the position of the first wrong one in the list, or `None` if none of them is
# wrong. It may be the very first.
#
# A person has to look each time that you call `is_wrong`, so call it as few times as you
# can: at most 8 times for 100 states.


def first_bad(history, is_wrong):
    low, high = 0, len(history)  # the answer is in low..high
    while low < high:
        middle = (low + high) // 2
        if is_wrong(history[middle]):
            high = middle
        else:
            low = middle + 1
    return low if low < len(history) else None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def search(size, bad_from):
    """Makes a history that goes wrong at one place. Returns the answer, and how many looks it took."""
    looks = []

    def is_wrong(state):
        looks.append(state["step"])
        return state["note"] == "480 pumps"

    history = [{"step": 1000 + n, "note": "480 pumps" if n >= bad_from else ""} for n in range(size)]
    return first_bad(history, is_wrong), len(looks)


check("July, with 51 states", search(51, 31)[0], 31)
check("it went wrong at the last one", search(51, 50)[0], 50)
check("it was wrong from the start", search(51, 0)[0], 0)
check("it never went wrong", search(51, 51)[0], None)
check("one state, and it's wrong", search(1, 0)[0], 0)
check("one state, and it's fine", search(1, 1)[0], None)
wrong = [(size, bad) for size in range(1, 40) for bad in range(size + 1) if search(size, bad)[0] != (bad if bad < size else None)]
check("every place in every short history: these came out wrong", wrong[:3], [])
most = max(search(100, bad)[1] for bad in range(101))
check(f"the most looks for 100 states was {most}, and 8 is plenty", most <= 8, True)
