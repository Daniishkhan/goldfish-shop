# Exercise 60.2: Review a stranger's pull request
#
# You're reviewing a teammate's pull request for a refund handler. When the payment API
# raises an error, the `except` block logs it and still marks the job `"done"`, and no
# idempotency key is passed to `charge_api`. Fix `handle_refund` so a `RuntimeError` marks
# the job `"retry"` without losing the error, and every call passes
# `f"refund:{job['order_id']}"` as `key`.


def handle_refund(job: dict, charge_api) -> str:
    try:
        charge_api(job["order_id"], job["amount"], key=f"refund:{job['order_id']}")
        job["status"] = "done"
    except RuntimeError as err:
        job["status"] = "retry"
        job["error"] = str(err)
    return job["status"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


seen_keys = []


def ok_api(order_id, amount, key=None):
    seen_keys.append(key)


def flaky_api(order_id, amount, key=None):
    seen_keys.append(key)
    raise RuntimeError("gateway timeout")


j1 = {"order_id": "ord-9", "amount": 40}
check("happy path returns done", handle_refund(j1, ok_api), "done")
check("passed idempotency key", seen_keys[-1], "refund:ord-9")

j2 = {"order_id": "ord-10", "amount": 25}
check("failure returns retry", handle_refund(j2, flaky_api), "retry")
check("failed key also deterministic", seen_keys[-1], "refund:ord-10")
check("error recorded", j2.get("error"), "gateway timeout")
