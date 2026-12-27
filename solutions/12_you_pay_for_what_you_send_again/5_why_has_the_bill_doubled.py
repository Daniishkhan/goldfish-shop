# Exercise 12.5: Why has the bill doubled? (about 30 minutes)
#
# Write the report that you'd want on the morning when the bill has doubled. `before` and
# `after` are lists of calls. One looks like this:
#
# `{"job": 812, "input": 40, "read": 58000, "write": 960, "output": 300, "money": 17080}`
#
# `explain(before, after)` returns a dict:
#
# - `bill`: how many times the money has grown, from before to after
# - `jobs`, `calls`, `tokens`, `price`: the four numbers that the bill is made of, and
#   how many times each has grown. They're how many different jobs, calls for each job,
#   tokens in each call (all four kinds), and money for a token.
# - `grew_most`: the name of the one of those four that grew the most
# - `from_cache`: a pair, the share of the input that was read from the cache, before
#   and after. Output isn't input. If there was no input, it's 0.
#
# Round to 2 places, but only in what you return. The four have to multiply to the bill,
# and `grew_most` has to be right when two of them look the same after rounding. Both
# lists have at least one call.


def explain(before: list[dict], after: list[dict]) -> dict:
    kinds = ("input", "read", "write")

    def total(calls, *names):
        return sum(c[name] for c in calls for name in names)

    def four(calls):
        jobs = len({call["job"] for call in calls})
        tokens = total(calls, *kinds, "output")
        return {
            "jobs": jobs,
            "calls": len(calls) / jobs,
            "tokens": tokens / len(calls),
            "price": total(calls, "money") / tokens,
        }

    def share(calls):
        everything = total(calls, *kinds)
        read = total(calls, "read")
        return round(read / everything, 2) if everything else 0

    old, new = four(before), four(after)
    grew = {name: new[name] / old[name] for name in old}
    bill = total(after, "money") / total(before, "money")
    return {
        "bill": round(bill, 2),
        **{name: round(x, 2) for name, x in grew.items()},
        "grew_most": max(grew, key=grew.get),
        "from_cache": (share(before), share(after)),
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


PRICES = {"input": 2, "read": 0.2, "write": 2.5, "output": 10}


def call(job, input=0, read=0, write=0, output=300, dearer=1):
    tokens = {"input": input, "read": read, "write": write, "output": output}
    return {"job": job, **tokens, "money": round(sum(n * PRICES[k] for k, n in tokens.items()) * dearer)}


def look(result, *keys):
    return {key: result.get(key, "missing") for key in keys}


def steps(job, many, late=(), adds=1_000):
    """One claim, step by step. In a late step, the cache is gone."""
    calls = []
    for step in range(many):
        sent = 10_000 + adds * step
        read = 0 if step == 0 or step in late else sent - adds
        calls.append(call(job, read=read, write=sent - read))
    return calls


four = ("jobs", "calls", "tokens", "price")
usual = steps(1, 50) + steps(2, 50)

got = explain(usual, usual)
check("nothing changed", look(got, "bill", *four, "from_cache"), {"bill": 1.0, "jobs": 1.0, "calls": 1.0, "tokens": 1.0, "price": 1.0, "from_cache": (0.97, 0.97)})

got = explain(usual, steps(1, 50, late=range(4, 50, 6)) + steps(2, 50, late=range(4, 50, 6)))
check("a slow tool, eight times in each claim", look(got, "bill", *four), {"bill": 1.99, "jobs": 1.0, "calls": 1.0, "tokens": 1.0, "price": 1.99})
check("so look at", look(got, "grew_most", "from_cache"), {"grew_most": "price", "from_cache": (0.97, 0.81)})

got = explain(usual, steps(7, 50) + steps(8, 50) + steps(9, 50))
check("more traffic", look(got, "bill", "grew_most", *four), {"bill": 1.5, "grew_most": "jobs", "jobs": 1.5, "calls": 1.0, "tokens": 1.0, "price": 1.0})

got = explain([call(1, input=100), call(2, input=100)], [call(1, input=100)] * 5 + [call(2, input=100)])
check("one job goes round in circles", look(got, "bill", "grew_most", *four), {"bill": 3.0, "grew_most": "calls", "jobs": 1.0, "calls": 3.0, "tokens": 1.0, "price": 1.0})

got = explain([call(1, input=1_000, output=0), call(1, read=3_000, output=0)], [call(1, input=9_000, output=0), call(1, read=3_000, output=0)])
check("one prompt got longer", look(got, "bill", "tokens", "price", "from_cache"), {"bill": 7.15, "tokens": 3.0, "price": 2.38, "from_cache": (0.75, 0.25)})
check("so look at", look(got, "grew_most"), {"grew_most": "tokens"})

got = explain([call(1, input=1_000)] * 4, [call(1, input=1_000, dearer=3)] * 2 + [call(2, input=1_000, dearer=3)] * 3)
check("a dearer model, more jobs, and fewer calls for each", look(got, "bill", "grew_most", *four), {"bill": 3.75, "grew_most": "price", "jobs": 2.0, "calls": 0.62, "tokens": 1.0, "price": 3.0})
check("nothing was cached", look(got, "from_cache"), {"from_cache": (0, 0)})

got = explain([call(1, input=1_000)] * 1000, [call(1, input=1_000)] * 1001 + [call(1, input=1_000, dearer=5)])
check("two that look the same after rounding", look(got, "calls", "price", "grew_most"), {"calls": 1.0, "price": 1.0, "grew_most": "price"})

got = explain([call(1, output=50)], [call(1, output=100)])
check("a call without any input", look(got, "bill", "tokens", "from_cache"), {"bill": 2.0, "tokens": 2.0, "from_cache": (0, 0)})
