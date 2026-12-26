# Exercise 30.1: When the server dies
#
# Each step has two moments: it's done, and then it's recorded. Six moments in all, and
# the server can die after any of them. Find the latest one where the job isn't finished
# yet, and nothing has to be done twice.

DIES_AFTER = 3  # <- change this number

steps = ["look up order", "send refund", "send email"]


def run(done, history, dies_after=99):
    moment = 0
    for step in steps[len(history) :]:
        for place in (done, history):  # do it, then record it
            place.append(step)
            moment += 1
            if moment == dies_after:
                return


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


done, history = [], []
run(done, history, DIES_AFTER)
before = len(done)
run(done, history)  # a new worker picks it up
print("done, in the end:", done)
check("things done twice", len(done) - len(set(done)), 0)
check("things done before it died", before, 2)
