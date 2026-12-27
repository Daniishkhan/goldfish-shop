# Exercise 33.1: Four limits for a ten-minute job
#
# A healthy indexing job runs in 10 minutes (600 seconds), needs up to 1 minute in the
# queue, should allow one retry, and should notice a silent hang within 30 seconds. Right
# now `LIMITS` has only a huge `start_to_close` and no useful `heartbeat`. Change that one
# line so all four limits fit.

LIMITS = {"schedule_to_start": 5, "start_to_close": 7200, "schedule_to_close": 7200, "heartbeat": 7200}  # <- change this line

print("limits:", LIMITS)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("queue allowance >= 60s", LIMITS["schedule_to_start"] >= 60, True)
check("single attempt fits 10 min (> 600s, <= 900s)", 600 < LIMITS["start_to_close"] <= 900, True)
check("whole job allows a retry (> 2 * start_to_close)", LIMITS["schedule_to_close"] > 2 * LIMITS["start_to_close"], True)
check("heartbeat catches stalls fast (<= 30s)", 0 < LIMITS["heartbeat"] <= 30, True)
