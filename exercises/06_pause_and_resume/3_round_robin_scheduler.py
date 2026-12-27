# Exercise 6.3: Round-robin scheduler
#
# Write `schedule(jobs)`. `jobs` is a list of `(name, generator)` pairs. Each generator
# yields prompt strings and expects an uppercase reply (`prompt.upper()`), then returns a
# final value. Run them in round-robin order until all finish, and return a dict `{name:
# return_value}`.


def schedule(jobs: list[tuple[str, object]]) -> dict[str, str]:
    return {}  # <- write this part


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def worker(tag, steps):
    got = []
    for i in range(steps):
        got.append((yield f"{tag}{i}"))
    return ",".join(got)


out = schedule([("a", worker("a", 2)), ("b", worker("b", 1))])
check("both jobs returned their results", out, {"a": "A0,A1", "b": "B0"})

def empty():
    if False:
        yield "never"
    return "instant"

check("handles a generator that returns immediately", schedule([("z", empty())]), {"z": "instant"})
