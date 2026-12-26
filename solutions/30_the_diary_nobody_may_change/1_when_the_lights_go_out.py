# Exercise 30.1: When the lights go out
#
# Each step has two moments: it's done, and then it's written down. Six moments in all,
# and the power can fail after any of them. Find the latest one where the job isn't
# finished yet, and nothing has to be done twice.

POWER_FAILS_AFTER = 4  # <- change this number

script = ["pick a town", "buy a ticket", "write a letter"]


def run(done, diary, fails_after=99):
    moment = 0
    for step in script[len(diary) :]:
        for place in (done, diary):  # do it, then write it down
            place.append(step)
            moment += 1
            if moment == fails_after:
                return


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


done, diary = [], []
run(done, diary, POWER_FAILS_AFTER)
before = len(done)
run(done, diary)  # the lights come back
print("done, in the end:", done)
check("things done twice", len(done) - len(set(done)), 0)
check("things done before the power went", before, 2)
