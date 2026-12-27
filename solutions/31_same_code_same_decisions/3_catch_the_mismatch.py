# Exercise 31.3: Catch the mismatch
#
# Write `replay_step(history, index, asked, outside)`. Each item in `history` is
# `(recorded_what, recorded_result)`. If `index < len(history)`: check that `recorded_what
# == asked`. If they differ, raise `DeterminismError(f"history has {recorded_what!r} here,
# and the code asked for {asked!r}")`. Otherwise return `recorded_result`. If `index >=
# len(history)`: call `outside(asked)`, append `(asked, result)` to `history`, and return
# `result`.


class DeterminismError(Exception):
    pass


def replay_step(history: list[tuple[str, str]], index: int, asked: str, outside) -> str:
    if index < len(history):
        recorded_what, recorded_result = history[index]
        if recorded_what != asked:
            raise DeterminismError(
                f"history has {recorded_what!r} here, and the code asked for {asked!r}"
            )
        return recorded_result
    result = outside(asked)
    history.append((asked, result))
    return result


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


calls = []
def outside(what):
    calls.append(what)
    return f"res:{what}"

history = [("refund", "re_1")]
check("matching replay", replay_step(history, 0, "refund", outside), "re_1")
check("no external call on replay", len(calls), 0)

check("new step after history", replay_step(history, 1, "email", outside), "res:email")
check("appended to history", history, [("refund", "re_1"), ("email", "res:email")])

try:
    replay_step([("refund", "re_1")], 0, "email", outside)
    check("mismatch raises DeterminismError", "did not raise", "DeterminismError")
except DeterminismError as err:
    msg = str(err)
    check("error names both", "refund" in msg and "email" in msg, True)
