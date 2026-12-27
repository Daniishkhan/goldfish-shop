# Exercise 45.2: A different version on every visit (about 15 minutes)
#
# A customer should get the same release each time they write. With this function they
# don't. It passed its tests on a laptop, where only one server was running.
#
# There are two bugs. Python's own `hash()` gives a different number for the same text
# each time that a program starts, so two servers don't agree. And when the share goes up
# from 10 to 50, some of the first group are sent back to the old release.
#
# Fix both. Each release should still pick a group of its own, so that it isn't always the
# same customers who go first. Shares are whole numbers from 0 to 100.

import hashlib


def version_for(customer: str, rollout: dict) -> str:
    key = f"{customer}:{rollout['new']}"
    digest = hashlib.sha256(key.encode()).hexdigest()
    bucket = int(digest, 16) % 100
    if bucket < rollout["share"]:
        return rollout["new"]
    return rollout["old"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


server = 1


def hash(thing):
    """Python's own hash(), on a server that has just started. Its numbers are different each time."""
    text = f"server {server}: {thing!r}"
    number = 0
    for letter in text:
        number = (number * 1_000_003 + ord(letter)) % 2_305_843_009_213_693_951
    return number


people = [f"customer-{n}@example.com" for n in range(5_000)]


def group(share, new="v42"):
    rollout = {"old": "v41", "new": new, "share": share}
    return {person for person in people if version_for(person, rollout) == new}


first = group(10)
server = 2
check("customers who get another release from the second server", len(first ^ group(10)), 0)
check("about one in ten is in the first group", 400 <= len(first) <= 600, True)
check("customers who lose the new release when the share goes to 11", len(first - group(11)), 0)
check("and when it goes to 50", len(first - group(50)), 0)
check("about half are in it then", 2_300 <= len(group(50)) <= 2_700, True)
check("nobody at 0, and everybody at 100", (len(group(0)), len(group(100))), (0, 5_000))
again = len(first & group(10, "v43"))
check("v43 goes to other people first, so few are in both groups", again <= 100, True)
check("anything that isn't new is old", version_for("customer-1@example.com", {"old": "v7", "new": "v8", "share": 0}), "v7")
