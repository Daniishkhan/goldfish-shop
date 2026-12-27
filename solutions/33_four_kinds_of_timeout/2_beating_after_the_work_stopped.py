# Exercise 33.2: Beating after the work stopped
#
# This runner sends a heartbeat on every tick of the loop—even when `step_done` is `False`
# because the indexer is wedged. Fix the marked line so it only sends a heartbeat when
# work actually moved forward.


def run_ticks(work_ticks):
    beats = []
    for tick, step_done in enumerate(work_ticks, 1):
        if step_done:
            pass  # real work completed
            beats.append(tick)  # <- fixed: only heartbeat when step_done is True
    return beats


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


# 2 ticks of work, then 4 ticks stuck
beats = run_ticks([True, True, False, False, False, False])
print("beats recorded:", beats)
check("heartbeats stop when work stops", beats, [1, 2])
