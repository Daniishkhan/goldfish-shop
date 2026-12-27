# Exercise 11.2: Long doesn't mean hard
#
# The router sends any prompt longer than 80 characters to `"high"` effort. As a result, a
# polite greeting asking for opening hours waits 50 seconds, while a terse deadlock bug
# goes to `"low"` effort. Fix `choose_effort(job)` so it routes by `job["kind"]` instead
# of text length.


def choose_effort(job: dict) -> str:
    if job["kind"] in ("debug", "contract_conflict"):
        return "high"
    return "low"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


easy_long = {
    "kind": "faq",
    "text": "Hello! Could you please tell me what your shop opening hours are on Tuesdays and Wednesdays?",
}
hard_short = {
    "kind": "debug",
    "text": "Deadlock in worker lock A/B?",
}
conflict = {
    "kind": "contract_conflict",
    "text": "Clause 4 vs clause 9",
}

check("polite long FAQ takes low effort", choose_effort(easy_long), "low")
check("short deadlock goes to high effort", choose_effort(hard_short), "high")
check("contract conflict goes to high effort", choose_effort(conflict), "high")
