# Exercise 12.4: Fix the pull request (about 30 minutes)
#
# This is the agent from "Read this code". Below the line there's a provider that keeps a
# cache for five minutes and writes an invoice. An ordinary call takes 10 seconds, and a
# batch takes 10 minutes.
#
# `api.ask(messages)` and `api.batch(messages)` take the same list of texts, and give back
# `text`, `stop`, `tool` and `usage`. Two functions are ready for you:
#
# - `counts(usage)` turns this provider's usage into the four counts.
# - `cost(tokens)` gives an ordinary call's price in whole microdollars.
#
# Fix `work_claim` so that:
#
# - the model sees the whole history, so its decision is right
# - every request says the time at which the claim was started, in the same words as now
# - each call gets a row in the ledger, `(claim, microdollars)`, and the ledger agrees
#   with the invoice
# - it costs what it should: all that can be read from the cache is read from it, at
#   every step


def work_claim(claim, api, clock, ledger):
    history = []
    for _ in range(60):
        messages = [
            f"It is {clock.now()} seconds past midnight.",
            RULES,
            claim,
            *history[-20:],
        ]
        # it's night, so take the half price
        reply = api.batch(messages)
        history.append(reply["text"])
        if reply["stop"] == "tool_use":
            history.append(run_tool(reply["tool"]))
            continue
        used = reply["usage"]
        dollars = (
            used["input_tokens"] * 2.00
            + used["cached_tokens"] * 0.20
            + used["written_tokens"] * 2.50
            + used["output_tokens"] * 10.00
        ) / 1_000_000
        ledger.append((claim, round(dollars, 2)))
        return reply["text"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


# ---- Ready for you ----
PRICES = {"input": 2_000_000, "read": 200_000, "write": 2_500_000, "output": 10_000_000}


def counts(usage):
    """The four counts. Here `input_tokens` is everything, with the cached and the written tokens inside it."""
    read, write = usage["cached_tokens"], usage["written_tokens"]
    return {"input": usage["input_tokens"] - read - write, "read": read, "write": write, "output": usage["output_tokens"]}


def cost(tokens):
    """One ordinary call, in whole microdollars."""
    return (sum(n * PRICES[kind] for kind, n in tokens.items()) + 500_000) // 1_000_000


# ---- The night ----
RULES = "The rules and the tools. " * 320  # 2,000 tokens


class Clock:
    def __init__(self, t):
        self.t = t

    def now(self):
        return self.t


class Api:
    """It remembers the start of each request for 300 seconds. Below, the model needs `steps` calls for a claim."""

    def __init__(self, clock, steps):
        self.clock, self.steps = clock, steps
        self.kept, self.asked, self.invoice = {}, [], []

    def ask(self, messages):
        return self.call(messages, seconds=10, half=False)

    def batch(self, messages):
        return self.call(messages, seconds=600, half=True)

    def call(self, messages, seconds, half):
        messages, now = tuple(messages), self.clock.t
        size = [len(text) // 4 for text in messages]
        found = 0
        for n in range(len(messages), 0, -1):
            if now - self.kept.get(messages[:n], -9999) < 300:
                found = n
                break
        for n in range(1, len(messages) + 1):
            self.kept[messages[:n]] = now
        self.asked.append(messages)
        self.clock.t += seconds
        claim = next(text for text in messages if text.startswith("Claim"))
        step = sum(claim in m for m in self.asked)
        last = step >= self.steps[claim]
        if not last:
            text = f"Step {step}: I need the next letter. ".ljust(1200, ".")
        elif self.steps[claim] == 1 or any("We paid the builder $4,100" in m for m in messages):
            text = "Pay $4,100."
        else:
            text = "Pay $41,000."
        read, everything = sum(size[:found]), sum(size)
        usage = {"input_tokens": everything, "cached_tokens": read, "written_tokens": everything - read, "output_tokens": max(1, len(text) // 4)}
        self.invoice.append(cost(counts(usage)) // (2 if half else 1))
        return {"text": text, "stop": "end_turn" if last else "tool_use", "tool": None if last else step, "usage": usage}


def run_tool(step):
    words = "We paid the builder $4,100 in May. " if step == 2 else "Nothing about money in here. "
    return f"Letter {step}: {words}".ljust(2800, ".")


big, tiny = "Claim 812. ".ljust(32_000, "."), "Claim 813. Is it one of ours?"
clock, ledger = Clock(7200), []
api = Api(clock, {big: 30, tiny: 1})
answer = work_claim(big, api, clock, ledger)
check("the letter with the amount came early, and the decision is", answer, "Pay $4,100.")
check("no step is left out of the history", [sum(t.startswith("Letter") for t in m) for m in api.asked], list(range(30)))
check("30 calls were made, and the ledger has", len(ledger), 30)
check("and each row has the claim and whole microdollars", all(len(row) == 2 and row[0] == big and type(row[1]) is int for row in ledger), True)
check("every request says when the claim was started", all(any("It is 7200 seconds past midnight." in t for t in m) for m in api.asked), True)

check("no step had to wait for a batch", clock.now(), 7500)
full = [i for i, m in enumerate(api.asked) if i and m[: len(api.asked[i - 1])] != api.asked[i - 1]]
check("steps that don't start with all of the request before", full, [])
check("the ledger and the invoice, call by call", [row[1] for row in ledger], api.invoice)
check(f"the claim cost ${sum(api.invoice) / 1e6:.2f}, and it should be under $0.33", sum(api.invoice) < 330_000, True)

clock.t += 1000
check("a claim that takes one call", work_claim(tiny, api, clock, ledger), "Pay $4,100.")
check("is in the ledger as well, though it's less than a cent", (len(ledger), ledger[-1]), (31, (tiny, api.invoice[-1])))
clock.t += 1000
other = "Claim 814. ".ljust(32_000, ".")
api.steps[other] = 14
work_claim(other, api, clock, ledger)
check("the next claim says its own time", all(any("It is 9510 seconds past midnight." in t for t in m) for m in api.asked[31:]), True)
check("and the ledger still agrees with the invoice", [row[1] for row in ledger], api.invoice)
