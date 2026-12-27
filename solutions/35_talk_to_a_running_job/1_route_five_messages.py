# Exercise 35.1: Route five messages
#
# Five messages arrive at a long-running report workflow. Four are routed to the right
# door (`"signal"`, `"query"`, or `"update"`). The caller for `"change currency"` wants
# immediate confirmation that the new currency was valid and accepted, yet it's currently
# routed to `"query"`. Change that one marked line.

routes = {
    "webhook: payment settled": "signal",
    "get progress percent": "query",
    "change currency": "update",  # <- change this line
    "cancel when ready": "signal",
    "list steps finished": "query",
}

print(routes)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("webhook is signal", routes["webhook: payment settled"], "signal")
check("progress is query", routes["get progress percent"], "query")
check("currency change is update", routes["change currency"], "update")
check("cancel is signal", routes["cancel when ready"], "signal")
check("steps list is query", routes["list steps finished"], "query")
