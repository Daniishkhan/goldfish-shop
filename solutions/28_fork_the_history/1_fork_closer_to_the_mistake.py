# Exercise 28.1: Fork closer to the mistake
#
# A 50-step run failed on the last step, and you want to try 8 different fixes. Each fix
# needs steps after the fork point re-run. Right now `FORK_AT = 10`, so 8 fixes plus the
# first run costs `370` steps. Change `FORK_AT` to the step where total steps (including
# the first 50-step run) drops to `90`.

FORK_AT = 45  # <- change this number

TOTAL = 50
ENDINGS = 8
steps_paid = TOTAL + ENDINGS * (TOTAL - FORK_AT)
print(f"fork at {FORK_AT}: {steps_paid} steps total")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("valid step in run", 0 <= FORK_AT <= TOTAL, True)
check("90 steps total", steps_paid, 90)
