# Exercise 31.1: The test that never replays (about 5 minutes)
#
# This test starts three refunds in the morning, waits for the bank's report at 18:00, and
# passes. The bug is in there all the same. The engine keeps up to `KEEP` running jobs in
# memory, and a job that's in memory never has to be replayed. When there's no room, the
# job that has waited longest is thrown out first.
#
# Set `KEEP` so that the test replays all three jobs, and so finds the bug in all three.

KEEP = 1000  # <- change this number


def refund(now):  # the chapter's first one, wrong clock and all
    if now() < 12:
        yield "pay_today"
    else:
        yield "pay_tomorrow"
    yield "bank_report"
    yield "letter"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def healthy(now):
    yield "pay_today"
    yield "bank_report"
    yield "letter"


def test(workflow):
    hour, memory, histories = 9, {}, {}
    for id in (812, 813, 814):  # at 9, 10 and 11
        memory[id] = workflow(lambda: hour)
        histories[id] = [next(memory[id])]
        memory[id].send("ok")  # and now it waits for the bank
        while len(memory) > max(KEEP, 0):
            memory.pop(next(iter(memory)))
        hour += 1
    hour, replayed, caught = 18, 0, 0
    for id, history in histories.items():
        if id not in memory:  # so it's run again from the top
            replayed += 1
            caught += next(workflow(lambda: hour)) != history[0]
    return replayed, caught


replayed, caught = test(refund)
print("replayed:", replayed, "  caught:", caught)
check("KEEP is a number of jobs", KEEP >= 0, True)
check("jobs that were replayed", replayed, 3)
check("jobs in which the test found the bug", caught, 3)
check("and it finds nothing wrong with a healthy workflow", test(healthy), (3, 0))
