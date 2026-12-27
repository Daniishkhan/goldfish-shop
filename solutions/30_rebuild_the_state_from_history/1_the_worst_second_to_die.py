# Exercise 30.1: The worst second to die (about 5 minutes)
#
# This job keeps a history. Each step's result is written down in the second in which it
# finishes, and after a crash only the unfinished step is done again.
#
# Its server is going to die once. Set `DIES_AT` to the second at which that costs the
# most work, as a whole number.

DIES_AT = 23  # <- change this number

steps = [("look up the bills", 3), ("choose", 21),
         ("pay", 2), ("book", 4), ("write", 9)]


def done_again(at: float) -> float:
    """Seconds of work that the next server has to repeat."""
    finished = 0
    for name, seconds in steps:
        if at < finished + seconds:
            print(f"at {at}s it's in the middle of: {name}")
            return at - finished
        finished += seconds
    return 0  # the whole job is done


print("done again:", done_again(DIES_AT), "seconds")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the server dies while the job is running", 0 <= DIES_AT < 39, True)
check("no other second costs more", all(done_again(DIES_AT) >= done_again(at) for at in range(39)), True)
