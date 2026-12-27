# Exercise 13.2: The unreachable exit
#
# The run has a dollar cap of `$0.20` (`max_cost = 0.20`), and each call costs `$0.05`.
# Yet a run that keeps looping hits `out_of_steps` at 6 steps (`$0.30`) instead of
# `out_of_money`. Find and fix the bug so the money exit works.

from fake_model import FakeModel, call


def run_budget(model, max_steps=6, max_cost=0.20):
    messages = [{"role": "user", "content": "investigate"}]
    cost = 0.0
    for step in range(1, max_steps + 1):
        reply = model.ask(messages)
        cost += 0.05
        if not reply.tool_calls:
            return ("finished", round(cost, 2))
        messages.append({"role": "assistant", "content": reply.tool_calls[0].name})
        messages.append({"role": "user", "content": "not found"})
        if cost >= max_cost and step > max_steps:
            return ("out_of_money", round(cost, 2))
    return ("out_of_steps", round(cost, 2))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


looping = FakeModel(*(call("search", q="config") for _ in range(10)))
check("stops on money cap", run_budget(looping), ("out_of_money", 0.20))

quick = FakeModel(call("search", q="config"), "Found it.")
check("quick run still finishes", run_budget(quick), ("finished", 0.10))
