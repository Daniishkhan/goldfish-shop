# Exercise 37.3: Write the part that remembers (about 25 minutes)
#
# Here's the engine, with one part missing. It keeps a job's history as a list of `(name,
# result)`, and `at` is the place in it that comes next.
#
# When a workflow yields `("patched", "some-name")`, `run` has to answer `True` for the
# new way or `False` for the old one:
#
# - The first time that this run of the function asks for a name, look at place `at`. If
#   the history has ended there, add `("patched", name)` to it, and the answer is `True`.
#   If that very entry is there already, the answer is `True`. If anything else is there,
#   it's `False`, and nothing is written.
# - A note in the history takes up a place, so go one further after a `True`. After a
#   `False`, stay where you are.
# - If the workflow asks for the same name again, give it the same answer, and write
#   nothing.


class Mismatch(Exception):
    """The code and the history don't agree."""


def run(history, job, workflow, activities):
    steps, result, at = workflow(job), None, 0
    told = {}  # what it was told, for each name
    while True:
        try:
            name, *args = steps.send(result)
        except StopIteration as end:
            return end.value
        if name == "patched":
            patch = args[0]
            if patch not in told:
                note = ("patched", patch)
                if at == len(history):
                    history.append(note)
                told[patch] = history[at] == note
                at += told[patch]
            result = told[patch]
            continue
        if at < len(history):
            was, result = history[at]
            if was != name:
                raise Mismatch(f"it was {was}, not {name}")
        else:
            result = activities[name](*args)
            history.append((name, result))
        at += 1


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Asleep(Exception):
    pass


done = []


def sleep(job):
    if awake:
        awake.pop()
        return None
    raise Asleep


def step(name):
    def activity(job):
        done.append(name)
        return f"{name} for {job}"
    return activity


awake = []
activities = {name: step(name) for name in ("read", "ask", "write", "log", "sign")} | {"sleep": sleep}


def go(history, workflow, wakes=0):
    """Runs it from the top until it sleeps or ends, and says what was really done."""
    done.clear()
    awake[:] = [1] * wakes
    try:
        run(history, "812", workflow, activities)
    except Asleep:
        pass
    except Mismatch as error:
        return f"Mismatch: {error}"
    return list(done)


def old(job):
    while True:
        yield "read", job
        yield "sleep", job


def one_name(job):
    while True:
        if (yield "patched", "ask"):
            yield "ask", job
        yield "read", job
        yield "sleep", job


def by_week(job):
    week = 0
    while True:
        week += 1
        if (yield "patched", f"ask-{week}"):
            yield "ask", job
        yield "read", job
        yield "sleep", job


new = []
check("a new job takes the new way", go(new, one_name), ["ask", "read"])
check("and it's in the history, before the step", [name for name, _ in new], ["patched", "ask", "read"])
check("with the patch's name", new[0], ("patched", "ask"))
check("run again from the top, it does nothing twice", go(new, one_name), [])
check("a week later it's still on the new way", go(new, one_name, wakes=1), ["ask", "read"])
check("and there's only one note", [name for name, _ in new].count("patched"), 1)

history = []
go(history, old)
go(history, old, wakes=1)
before = list(history)
check("an old job goes on, the old way", go(history, one_name), [])
check("and nothing was written for that", history, before)
check("a week later it's still on the old way", go(history, one_name, wakes=1), ["read"])
check("and it still has no note", [name for name, _ in history], ["read", "sleep", "read", "sleep", "read"])

history = list(before)
check("with a new name each week, an old job gets the new way", go(history, by_week, wakes=1), ["ask", "read"])
check("and the note is in the right place", [name for name, _ in history], ["read", "sleep", "read", "sleep", "patched", "ask", "read"])
check("with its week", history[4], ("patched", "ask-3"))
check("run again, it does nothing twice", go(history, by_week), [])
check("the week after that", go(history, by_week, wakes=1), ["ask", "read"])


def first(job):
    if (yield "patched", "a"):
        yield "log", job
    yield "read", job
    yield "sleep", job


def then_another(job):
    if (yield "patched", "b"):
        yield "sign", job
    elif (yield "patched", "a"):
        yield "log", job
    yield "read", job
    yield "sleep", job
    if (yield "patched", "b"):
        yield "write", job


history = []
go(history, first)
check("two changes: a job from between them keeps the first one", go(history, then_another, wakes=1), [])
check("a new job gets the second one, both times", go([], then_another, wakes=1), ["sign", "read", "write"])


def unguarded(job):
    yield "ask", job
    yield "read", job


check("a change without a patch still stops an old job", go(list(before), unguarded), "Mismatch: it was read, not ask")
