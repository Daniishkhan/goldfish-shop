# Exercise 1.1: How many decisions can it have? (about 5 minutes)
#
# The shop wants 95% of its jobs to come out right. The model gets 99% of its decisions
# right, and nothing catches the others. Every step that you take away from the model is
# done by ordinary code, which doesn't make mistakes.
#
# Set `MODEL_STEPS` to the most steps that the model can still decide.

MODEL_STEPS = 30  # <- change this number

ALL_STEPS = 30


def share_right(model_steps: int) -> float:
    return 0.99**model_steps


print(f"The model decides {MODEL_STEPS} of {ALL_STEPS} steps,",
      f"and {share_right(MODEL_STEPS):.1%} of jobs are right")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the model decides at least one step, and at most all of them", MODEL_STEPS in range(1, ALL_STEPS + 1), True)
check("at least 95% of the jobs are right", share_right(MODEL_STEPS) >= 0.95, True)
check("and with one more step for the model, they wouldn't be", share_right(MODEL_STEPS + 1) < 0.95, True)
