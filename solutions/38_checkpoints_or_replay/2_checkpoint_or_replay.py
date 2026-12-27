# Exercise 38.2: Checkpoint or replay
#
# For each of these eight production jobs, write `"checkpoint"` (best fit for a
# checkpointed graph) or `"replay"` (best fit for an event-history workflow engine).

picks = {
    "30-day customer follow-up with durable timers": "replay",
    "Travel booking with 3-company saga rollback": "replay",
    "Interactive chat graph with time-travel forks": "checkpoint",
    "Multi-month entity workflow per customer account": "replay",
    "5-step coding loop streaming tokens to a UI": "checkpoint",
    "Billing pipeline needing strict step audit log": "replay",
    "Parallel branch research with custom state reducer": "checkpoint",
    "Weekly scheduled report with overlap skip policy": "replay",
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


valid = {"checkpoint", "replay"}
check("every entry is checkpoint or replay", set(picks.values()) <= valid, True)
expected = ["r", "r", "c", "r", "c", "r", "c", "r"]
for (job, choice), tag in zip(picks.items(), expected):
    check(job, choice[0], tag)
