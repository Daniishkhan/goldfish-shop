# Exercise 51.5: What the signals don't show (about 30 minutes)
#
# Write the weekly number. People have read some conversations from each pile, and the
# piles have very different sizes, so you can't add up what they found.
#
# `piles` has one entry for each pile, such as `"solar": {"size": 20, "read": 20, "wrong":
# 19, "flagged": True}`. The pile of conversations that no signal flagged has `"flagged":
# False`.
#
# `week(piles)` returns a dict with these keys:
#
# - `unread`: the names of the piles that have conversations in them of which none were
#   read, in the order they're given
# - `wrong`: how many conversations were wrong in the whole week, estimated and rounded
#   to a whole number. If 11 of 20 were wrong in a pile of 140, that pile counts for 77.
# - `share`: what share of all the conversations that is, to 3 places
# - `noticed`: of the wrong ones, the share that's in flagged piles, to 3 places. If
#   nothing was wrong, it's `None`.
# - `margin`: how far `share` could be off, to 3 places. For each pile, take (its size ÷
#   all conversations)² × p × (1 − p) ÷ read, where p is the share that was wrong. Add
#   those up, take the square root, and multiply by 1.96, which makes it wide enough to
#   hold the truth about 95 times in 100.
#
# Round only at the end. If any pile is unread, the last four are all `None`, because you
# don't know. A pile of size 0 changes nothing.


def week(piles: dict[str, dict]) -> dict:
    piles = {k: p for k, p in piles.items() if p["size"]}
    unread = [k for k, p in piles.items() if not p["read"]]
    if unread:
        return {"unread": unread, "wrong": None, "share": None,
                "noticed": None, "margin": None}
    total = sum(p["size"] for p in piles.values())
    wrong = noticed = spread = 0.0
    for p in piles.values():
        share = p["wrong"] / p["read"]
        wrong += p["size"] * share
        if p["flagged"]:
            noticed += p["size"] * share
        weight = p["size"] / total
        spread += weight**2 * share * (1 - share) / p["read"]
    return {
        "unread": [],
        "wrong": round(wrong),
        "share": round(wrong / total, 3),
        "noticed": round(noticed / wrong, 3) if wrong else None,
        "margin": round(1.96 * spread**0.5, 3),
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def pile(size, read, wrong, flagged=True):
    return {"size": size, "read": read, "wrong": wrong, "flagged": flagged}


def look(got, *keys):
    return {key: got.get(key, "missing") for key in keys}


ten_weeks = {"bills": pile(560, 20, 9), "outages": pile(140, 20, 11), "moving": pile(80, 20, 13), "solar": pile(20, 20, 19), "not flagged": pile(9200, 400, 20, False)}
got = week(ten_weeks)
check("how many were wrong", look(got, "wrong", "share"), {"wrong": 860, "share": 0.086})
check("how many of those the signals showed", look(got, "noticed"), {"noticed": 0.465})
check("the margin", look(got, "margin"), {"margin": 0.023})
check("every pile was read", look(got, "unread"), {"unread": []})

got = week({**ten_weeks, "not flagged": pile(9200, 0, 0, False), "solar": pile(20, 0, 0)})
check("two piles weren't read, so you don't know", got, {"unread": ["solar", "not flagged"], "wrong": None, "share": None, "noticed": None, "margin": None})
got = week({"bills": pile(300, 30, 0), "not flagged": pile(700, 70, 0, False)})
check("nothing was wrong", got, {"unread": [], "wrong": 0, "share": 0.0, "noticed": None, "margin": 0.0})
got = week({"bills": pile(300, 30, 3), "empty": pile(0, 0, 0), "not flagged": pile(700, 7, 1, False)})
check("a pile with nothing in it changes nothing", got, {"unread": [], "wrong": 130, "share": 0.13, "noticed": 0.231, "margin": 0.184})
got = week({"a": pile(10, 3, 1), "b": pile(10, 3, 1), "c": pile(10, 3, 1, False)})
check("round at the end, and not for each pile", look(got, "wrong", "share"), {"wrong": 10, "share": 0.333})
