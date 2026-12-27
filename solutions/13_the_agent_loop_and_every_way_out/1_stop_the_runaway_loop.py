# Exercise 13.1: Stop the runaway loop
#
# The good run needs 4 steps to inspect two files and reply. The lost run tries the same
# lookup forever. Change `MAX_STEPS` so that the good run finishes and the lost run stops
# before step 10.

from fake_model import FakeModel, call

MAX_STEPS = 6  # <- change this number


def run(model):
    messages = [{"role": "user", "content": "check config"}]
    for step in range(1, MAX_STEPS + 1):
        reply = model.ask(messages)
        if not reply.tool_calls:
            return ("finished", step)
        messages.append({"role": "assistant", "content": reply.tool_calls[0].name})
        messages.append({"role": "user", "content": "missing"})
    return ("out_of_steps", MAX_STEPS)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


good = FakeModel(
    call("read", path="a.py"),
    call("read", path="b.py"),
    call("read", path="c.py"),
    "All three checked.",
)
lost = FakeModel(*(call("read", path="missing.yml") for _ in range(20)))

check("good job finishes", run(good), ("finished", 4))
status, steps = run(lost)
check("lost job stops", status, "out_of_steps")
check("stops under 10 steps", steps < 10, True)
