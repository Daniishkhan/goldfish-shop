# Exercise 54.3: The filter that keeps count (about 20 minutes)
#
# Write `sift(tickets)`. Each ticket has a `text`, the queue that the big model named
# (`big`), and the queue in which it was closed (`closed`). It returns three things:
#
# - `kept`: a list of `(text, queue)`, for each ticket where the two agree, in the order
#   in which they came
# - `refused`: a dict with the share of tickets that were refused, for each queue that
#   the big model named, rounded to 2 places. Every queue that it named at least once is
#   in there, also with 0.0.
# - `to_read`: the refused tickets that people should read, in the order in which they
#   came. A queue's refused tickets are worth reading when its share is more than twice
#   the share that was refused over all tickets.
#
# Sometimes the big model doesn't name a queue. `big` is then `None`, or some other text.
# Such a ticket is always refused, even if `closed` says the same. Count all of those
# together, as the queue `"no answer"`.

QUEUES = ["delivery", "payments", "returns",
          "account", "product", "fraud"]


def sift(tickets):
    asked, refused, kept = {}, {}, []
    thrown_out = []
    for t in tickets:
        known = t["big"] in QUEUES
        queue = t["big"] if known else "no answer"
        asked[queue] = asked.get(queue, 0) + 1
        refused.setdefault(queue, 0)
        if known and queue == t["closed"]:
            kept.append((t["text"], queue))
        else:
            refused[queue] += 1
            thrown_out.append((queue, t))

    share = {q: refused[q] / asked[q] for q in asked}
    overall = len(thrown_out) / max(1, len(tickets))
    to_read = [t for queue, t in thrown_out
               if share[queue] > 2 * overall]
    rounded = {q: round(share[q], 2) for q in share}
    return kept, rounded, to_read


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def make(big, closed, n, start=0):
    return [{"text": f"{big} {closed} {start + i}", "big": big, "closed": closed} for i in range(n)]


# 200 tickets, and 20 of them are refused: 10%
tickets = (make("delivery", "delivery", 95) + make("delivery", "returns", 5) + make("payments", "payments", 71)
           + make("payments", "delivery", 4) + make("fraud", "fraud", 4) + make("fraud", "payments", 11) + make("returns", "returns", 10))
tickets = tickets[::3] + tickets[1::3] + tickets[2::3]  # not in order
before = [dict(t) for t in tickets]
kept, refused, to_read = sift(tickets)
check("kept", len(kept), 180)
check("and what they look like", kept, [(t["text"], t["big"]) for t in tickets if t["big"] == t["closed"]])
check("the share refused, for each queue", refused, {"delivery": 0.05, "payments": 0.05, "fraud": 0.73, "returns": 0.0})
check("people should read the refused fraud reports, in order", to_read, [t for t in tickets if t["big"] == "fraud" != t["closed"]])
check("your tickets are still as they were", tickets == before, True)

# 100 tickets, 12 refused. Account is at 24%, which is twice as much and not more. Product is at 25%
tickets = make("account", "account", 19) + make("account", "product", 6) + make("product", "product", 3) + make("product", "account", 1) + make("returns", "returns", 66) + make("returns", "fraud", 5)
kept, refused, to_read = sift(tickets)
check("exactly twice isn't more than twice", {t["big"] for t in to_read}, {"product"})

# answers that aren't a queue
tickets = make("payments", "payments", 30) + make(None, None, 2) + make("I can't help with that", "I can't help with that", 1) + make("Fraud?", "fraud", 1) + make("returns", "payments", 1) + make("returns", "returns", 9)
kept, refused, to_read = sift(tickets)
check("an answer that isn't a queue is never kept", sorted({queue for _, queue in kept}), ["payments", "returns"])
check("and they're counted together", refused, {"payments": 0.0, "no answer": 1.0, "returns": 0.1})
check("people read those too", len(to_read), 4)
check("no tickets", sift([]), ([], {}, []))
