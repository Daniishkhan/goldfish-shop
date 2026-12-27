# Exercise 31.3: The check that stops (about 20 minutes)
#
# Write `replay(workflow, history)`, the check that this whole chapter leans on.
# `workflow()` gives you a generator that yields the name of each step it wants. `history`
# is a list of `(name, result)`.
#
# Run the workflow from the top and hand it the recorded results, one by one.
#
# - When the history is used up, return the name of the next step that the code asks
#   for. If the code has ended instead, return `None`.
# - If the code asks for another step than the one in the history, raise
#   `NonDeterminism` with this text: `step 1: the history has refund, the code asked for
#   email`. Steps count from 1.
# - If the code ends while there's still a step in the history, raise it with: `step 2:
#   the history has email, the code had finished`.


class NonDeterminism(Exception):
    pass


def replay(workflow, history):
    job, result = workflow(), None
    for at in range(len(history) + 1):
        try:
            name = job.send(result)
        except StopIteration:
            name = None
        if at == len(history):
            return name
        was, result = history[at]
        if name is None:
            raise NonDeterminism(f"step {at + 1}: the history "
                f"has {was}, the code had finished")
        if name != was:
            raise NonDeterminism(f"step {at + 1}: the history "
                f"has {was}, the code asked for {name}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def refund():
    order = yield "look_up"
    paid = yield "refund"
    if paid == "too much":
        yield "manager"
    yield "email"
    return order


def email_first():
    yield "look_up"
    yield "email"
    yield "refund"


def shorter():
    yield "look_up"
    yield "refund"


def empty():
    return
    yield


def attempt(workflow, *history):
    try:
        return replay(workflow, list(history))
    except NonDeterminism as error:
        return str(error)


LOOKED, PAID, MAILED = ("look_up", {"price": 80}), ("refund", "ok"), ("email", None)
check("a new job asks for", attempt(refund), "look_up")
check("after one step it asks for", attempt(refund, LOOKED), "refund")
check("after two", attempt(refund, LOOKED, PAID), "email")
check("the code gets the recorded result, and takes the branch for it", attempt(refund, LOOKED, ("refund", "too much")), "manager")
check("and goes on from there", attempt(refund, LOOKED, ("refund", "too much"), ("manager", "ok")), "email")
check("a job that has ended", attempt(refund, LOOKED, PAID, MAILED), None)
check("a workflow with no steps at all", attempt(empty), None)
check("the code asks for another step", attempt(email_first, LOOKED, PAID), "step 2: the history has refund, the code asked for email")
check("right at the start", attempt(refund, PAID, LOOKED), "step 1: the history has refund, the code asked for look_up")
check("the last step in the history counts too", attempt(shorter, LOOKED, MAILED), "step 2: the history has email, the code asked for refund")
check("the code has fewer steps than the history", attempt(shorter, LOOKED, PAID, MAILED), "step 3: the history has email, the code had finished")
check("and none at all", attempt(empty, LOOKED), "step 1: the history has look_up, the code had finished")
history = [LOOKED, PAID]
replay(refund, history)
check("the history is still as it was", history, [LOOKED, PAID])
