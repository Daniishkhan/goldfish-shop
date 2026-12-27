# Exercise 9.3: Build the repair loop
#
# Write `ask_with_repair(model, messages, validate, max_repairs)`, which asks
# `model.ask(msgs)` up to `1 + max_repairs` times on a copy of `messages`. Each time, run
# `ok, value_or_err = validate(reply.text)`. If `ok` is true, return `("ok",
# value_or_err)`. Otherwise append `{"role": "assistant", "content": reply.text}` and
# `{"role": "user", "content": f"Error: {value_or_err}"}` and try again. If all repairs
# fail, return `("failed", value_or_err)`.


def ask_with_repair(model, messages: list[dict], validate, max_repairs: int = 2) -> tuple[str, object]:
    return ("failed", "not implemented")  # <- write this part


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json
from fake_model import FakeModel


def check_positive_amount(raw: str):
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as err:
        return False, f"bad json: {err.msg}"
    if data.get("amount", 0) <= 0:
        return False, "amount must be positive"
    return True, data


m1 = FakeModel('{"amount": -5}', '{"amount": 40}')
orig = [{"role": "user", "content": "Refund $40"}]
check("succeeds on repair", ask_with_repair(m1, orig, check_positive_amount, 2), ("ok", {"amount": 40}))
check("does not mutate caller list", len(orig), 1)
check("sent error back", "amount must be positive" in m1.asked[1][-1]["content"], True)

m2 = FakeModel("not json", '{"amount": 0}')
check("stops at max_repairs", ask_with_repair(m2, orig, check_positive_amount, 1), ("failed", "amount must be positive"))
