# Exercise 32.3: Once per key
#
# Write `charge_once(ledger, key, amount, drop_reply=False)`. If `key` is already in
# `ledger`: compare `amount` with the stored amount. If they differ, raise
# `ValueError("amount mismatch")`; otherwise return the stored receipt without charging
# again. If `key` is new: create a receipt `f"rcpt_{len(ledger) + 1}"`, store `(amount,
# receipt)` in `ledger[key]`, and then if `drop_reply` is true raise
# `RuntimeError("dropped reply")`; otherwise return `receipt`.


def charge_once(ledger: dict, key: str, amount: int, drop_reply: bool = False) -> str:
    if key in ledger:
        saved_amount, receipt = ledger[key]
        if saved_amount != amount:
            raise ValueError("amount mismatch")
        return receipt
    receipt = f"rcpt_{len(ledger) + 1}"
    ledger[key] = (amount, receipt)
    if drop_reply:
        raise RuntimeError("dropped reply")
    return receipt


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


ledger = {}
try:
    charge_once(ledger, "pay-1", 40, drop_reply=True)
except RuntimeError:
    pass

check("recorded even though reply dropped", len(ledger), 1)
check("retry returns original receipt", charge_once(ledger, "pay-1", 40), "rcpt_1")
check("still only one charge", len(ledger), 1)
check("second distinct key charges again", charge_once(ledger, "pay-2", 25), "rcpt_2")

try:
    charge_once(ledger, "pay-1", 99)
    check("mismatched amount raises ValueError", "returned", "ValueError")
except ValueError:
    check("mismatched amount raises ValueError", True, True)
