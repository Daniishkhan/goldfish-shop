# Exercise 58.3: Will this design freeze? (about 25 minutes)
#
# You've been handed three designs, and each has jobs that take things and give them back.
# A kind of job is written as a list of steps, like this:
#
# `[("take", "sandbox"), ("take", "test box"), ("give", "test box"), ("give", "sandbox")]`
#
# Write `can_freeze(kinds)`. It's given a dictionary, from the name of each kind of job to
# its steps, and returns `True` if a busy day could freeze the design for good.
#
# Draw an arrow from A to B whenever some job asks for B while it's still holding A. If
# you can follow the arrows and come back to where you started, the design can freeze. (A
# lock that every job takes first could still prevent it. Leave that aside, and say
# `True`.) That's also so when A and B are the same thing, or when the arrows belong to
# different kinds of job.


def can_freeze(kinds: dict) -> bool:
    arrows = {}
    for steps in kinds.values():
        held = []
        for what, thing in steps:
            if what == "give":
                held.remove(thing)
                continue
            for one in held:
                arrows.setdefault(one, set()).add(thing)
            held.append(thing)

    def reach(start):
        found, ahead = set(), [start]
        while ahead:
            for thing in arrows.get(ahead.pop(), ()):
                if thing not in found:
                    found.add(thing)
                    ahead.append(thing)
        return found

    return any(start in reach(start) for start in arrows)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def job(text):
    """"+a +b -a" is: take a, take b, give a back."""
    return [("take" if part[0] == "+" else "give", part[1:]) for part in text.split()]


def design(**kinds):
    return {name: job(text) for name, text in kinds.items()}


check("the opening story", can_freeze(design(ticket="+sandbox +sandbox -sandbox -sandbox")), True)
check("let go first", can_freeze(design(ticket="+sandbox -sandbox +sandbox -sandbox")), False)
check("a pool for the tests", can_freeze(design(ticket="+sandbox +testbox -testbox -sandbox")), False)
check("two kinds, in opposite order", can_freeze(design(agent="+sandbox +database -database -sandbox", report="+database +sandbox -sandbox -database")), True)
check("two kinds, in the same order", can_freeze(design(agent="+sandbox +database -database -sandbox", report="+sandbox +database -sandbox -database")), False)
check("three kinds in a ring", can_freeze(design(a="+x +y -y -x", b="+y +z -z -y", c="+z +x -x -z")), True)
check("three kinds in a line", can_freeze(design(a="+x +y -y -x", b="+y +z -z -y", c="+x +z -z -x")), False)
check("the first one is still held when the third is taken", can_freeze(design(a="+x +y -y +z -z -x", b="+z +x -x -z")), True)
check("given back in between", can_freeze(design(a="+x -x +y -y", b="+y +x -x -y")), False)
check("a loop that doesn't go through the first thing", can_freeze(design(a="+w +x -x -w", b="+x +y -y -x", c="+y +x -x -y")), True)
check("three held at once", can_freeze(design(a="+x +y +z -z -y -x", b="+z +y -y -z")), True)
check("two of one thing, and one given back", can_freeze(design(a="+x +x -x +y -y -x")), True)
check("nothing to take", can_freeze({"a": []}), False)
