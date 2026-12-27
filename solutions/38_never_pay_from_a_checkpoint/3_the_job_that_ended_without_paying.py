# Exercise 38.3: The job that ended without paying (about 15 minutes)
#
# A checkpoint says which steps are done and which one is next. After a deploy, the code
# may have other steps. LangGraph 1.3.6 then ended the job without an error, as you saw.
# Yours should stop. It's stricter than a replay, which only compares the steps that are
# done. A checkpoint also says which step is next, so you can check that too.
#
# `plan` is the list of steps in today's code. `saved` is a checkpoint, like `{"done":
# ["read"], "next": "pay"}`. Write `next_step`, which returns the name of the step to do
# now:
#
# - If `next` is `None`, the job is finished. Return `None`, whatever the plan says
#   today.
# - Put the steps that are done and the next one in a row. If today's plan starts with
#   exactly that row, go on.
# - If it doesn't, raise `Changed` for the first place where they differ: what the
#   checkpoint has there, and then what the code has (`None` if the plan is over).
#
# New steps behind the next one are fine. The job hasn't got there yet.


class Changed(Exception):
    def __init__(self, checkpoint, code):
        super().__init__(f"the checkpoint has {checkpoint!r}"
                         f" here, and the code has {code!r}")
        self.checkpoint, self.code = checkpoint, code


def next_step(plan, saved):
    if saved["next"] is None:
        return None
    row = [*saved["done"], saved["next"]]
    for i, name in enumerate(row):
        code = plan[i] if i < len(plan) else None
        if name != code:
            raise Changed(name, code)
    return saved["next"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def carry_on(plan, done, next):
    try:
        return next_step(list(plan), {"done": list(done), "next": next})
    except Changed as stop:
        return ("stopped", stop.checkpoint, stop.code)


plan = ("read", "check", "pay")
check("the same code", carry_on(plan, ["read"], "check"), "check")
check("before the first step", carry_on(plan, [], "read"), "read")
check("the last step", carry_on(plan, ["read", "check"], "pay"), "pay")
check("a new step at the end", carry_on((*plan, "email"), ["read"], "check"), "check")
check("a finished job", carry_on(plan, plan, None), None)
check("a finished job, and a plan that has grown since", carry_on(("read", "fraud", "check", "pay"), plan, None), None)
check("the next step has a new name", carry_on(("read", "check", "send_money"), ["read", "check"], "pay"), ("stopped", "pay", "send_money"))
check("the next step is gone", carry_on(("read", "check"), ["read", "check"], "pay"), ("stopped", "pay", None))
check("a new step in front of it", carry_on(("read", "check", "fraud", "pay"), ["read", "check"], "pay"), ("stopped", "pay", "fraud"))
check("a new step among those that are done", carry_on(("read", "fraud", "check", "pay"), ["read", "check"], "pay"), ("stopped", "check", "fraud"))
check("two steps changed places", carry_on(("check", "read", "pay"), ["read", "check"], "pay"), ("stopped", "read", "check"))
check("a step that's done has been taken out", carry_on(("check", "pay"), ["read", "check"], "pay"), ("stopped", "read", "check"))
check("the plan is shorter than what's done", carry_on(("read",), ["read", "check"], "pay"), ("stopped", "check", None))
check("a step that comes twice", carry_on(("read", "check", "read", "pay"), ["read", "check"], "read"), "read")
