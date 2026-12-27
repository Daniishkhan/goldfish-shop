# Exercise 51.3: Promote a trace
#
# Write `promote(trace)`. Given a production trace dict with `"id"`, `"customer"`,
# `"prompt"`, and `"expected"`, return a new regression task dict with keys `"id"`
# (`"reg-" + trace["id"]`), `"prompt"`, `"expected"`, and `"source": "production"`. Before
# storing `"prompt"`, replace all email addresses with `"[EMAIL]"`, all phone numbers
# matching `r"\+?\d[\d\s-]{7,}\d"` with `"[PHONE]"`, and occurrences of
# `trace["customer"]` (if non-empty) with `"[CUSTOMER]"`.

import re


def promote(trace: dict) -> dict:
    prompt = trace["prompt"]
    prompt = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]", prompt)
    prompt = re.sub(r"\+?\d[\d\s-]{7,}\d", "[PHONE]", prompt)
    if trace.get("customer"):
        prompt = prompt.replace(trace["customer"], "[CUSTOMER]")
    return {
        "id": f"reg-{trace['id']}",
        "prompt": prompt,
        "expected": trace["expected"],
        "source": "production",
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


raw = {
    "id": "tr_108",
    "customer": "Tariq Mansour",
    "prompt": "Tariq Mansour here (tariq@acme.ae, +971 50 123 4567). Cancel order 901.",
    "expected": "Cancel order 901",
}
task = promote(raw)
check("task keys", sorted(task), ["expected", "id", "prompt", "source"])
check("id prefixed", task["id"], "reg-tr_108")
check("source tagged", task["source"], "production")
check("customer name scrubbed", "Tariq Mansour" in task["prompt"], False)
check("email scrubbed", "tariq@acme.ae" in task["prompt"], False)
check("phone scrubbed", "4567" in task["prompt"], False)
check("core request kept", "Cancel order 901" in task["prompt"], True)
check("placeholders used", task["prompt"], "[CUSTOMER] here ([EMAIL], [PHONE]). Cancel order 901.")
