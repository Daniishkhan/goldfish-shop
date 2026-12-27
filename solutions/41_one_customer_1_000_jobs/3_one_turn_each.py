# Exercise 41.3: One turn each
#
# Write `fair_order(queues)` which takes a dict mapping `customer_id -> list[job_id]`
# (ordered by customer insertion / arrival) and returns a single list of job IDs in
# round-robin order—one job from each customer with remaining jobs, repeating until every
# queue is empty. Do not mutate the input lists.


def fair_order(queues: dict[str, list[str]]) -> list[str]:
    pending = [(cid, list(jobs)) for cid, jobs in queues.items() if jobs]
    out = []
    while pending:
        next_round = []
        for cid, jobs in pending:
            out.append(jobs.pop(0))
            if jobs:
                next_round.append((cid, jobs))
        pending = next_round
    return out


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


queues = {
    "acme": ["a1", "a2", "a3", "a4"],
    "beta": ["b1"],
    "cedar": ["c1", "c2"],
}
snapshot = {k: list(v) for k, v in queues.items()}
check("round-robin order", fair_order(queues), ["a1", "b1", "c1", "a2", "c2", "a3", "a4"])
check("inputs unchanged", queues, snapshot)
check("empty queues", fair_order({"acme": [], "beta": ["b1"]}), ["b1"])
check("all empty", fair_order({}), [])
