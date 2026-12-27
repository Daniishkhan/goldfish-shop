# Exercise 10.2: A no that isn't one (about 10 minutes)
#
# When a tool raises an error, `what_to_say` decides what the model hears. It's either
# `"not done"`, or `"don't know"`, which means that it may have worked. Right now it says
# `"not done"` too often, and that's how the three surveyors got booked.
#
# `changes` is `True` if the tool changes something, and `False` if it only looks
# something up. Say `"not done"` only when it's certain that nothing was changed:
#
# - the tool only looks things up
# - the other system said no, which is a `Refused`
# - we never got through to it, which is a `ConnectionRefusedError`
#
# For any other error, the request may have gone out, so the answer is `"don't know"`.
# That includes errors that you've never seen.


class Refused(Exception):
    """The booking system said no. Nothing was changed."""


def what_to_say(error: Exception, changes: bool) -> str:
    if not changes:
        return "not done"
    if isinstance(error, (Refused, ConnectionRefusedError)):
        return "not done"
    return "don't know"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


no, unsure = "not done", "don't know"
check("the booking system says no", what_to_say(Refused("no surveyor on Sunday"), changes=True), no)
check("we ran out of time, with a booking", what_to_say(TimeoutError(), changes=True), unsure)
check("we ran out of time, with a lookup", what_to_say(TimeoutError(), changes=False), no)
check("the connection broke halfway", what_to_say(ConnectionResetError(), changes=True), unsure)
check("the connection broke in some other way", what_to_say(ConnectionError("no reply"), changes=True), unsure)
check("we never got through", what_to_say(ConnectionRefusedError(), changes=True), no)
check("an error that you've never seen", what_to_say(RuntimeError("500"), changes=True), unsure)
check("a missing field in the reply, after it was sent", what_to_say(KeyError("day"), changes=True), unsure)
check("the same, with a lookup", what_to_say(KeyError("day"), changes=False), no)
check("a lookup that's turned down", what_to_say(Refused("no such week"), changes=False), no)
