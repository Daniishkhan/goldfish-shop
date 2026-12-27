"""Answers to chapter 1's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 1 tries them all."""

# ---- Exercise 1
for n in (30, 10, 6, 4, 1, 0, -5):
    wrong(1, f"{n} steps", ("MODEL_STEPS = 5", f"MODEL_STEPS = {n}"))
wrong(1, "changes the accuracy", ("MODEL_STEPS = 5", "MODEL_STEPS = 30"), ("0.99**model_steps", "0.999**model_steps"))
right(1, "works it out", ("MODEL_STEPS = 5", "MODEL_STEPS = max(n for n in range(1, 31) if 0.99**n >= 0.95)"))

# ---- Exercise 2
wrong(2, "all model", whole=answer(2).replace('"harness",', '"model",').replace('"runtime",', '"model",').replace('"eval",', '"model",'))
wrong(2, "4 is the harness, 1 is the model", ('1: "harness"', '1: "model"'), ('4: "model"', '4: "harness"'))
wrong(2, "8 is the eval, 7 is the model", ('7: "eval"', '7: "model"'), ('8: "model"', '8: "eval"'))
wrong(2, "5 is the runtime, 6 the harness", ('5: "harness"', '5: "runtime"'), ('6: "runtime"', '6: "harness"'))
wrong(2, "3 is the runtime, 2 the eval", ('3: "eval"', '3: "runtime"'), ('2: "runtime"', '2: "eval"'))
wrong(2, "one is empty", ('8: "model"', '8: ""'))
wrong(2, "one is missing", ('    8: "model",\n', ''))
wrong(2, "seven are right", ('4: "model"', '4: "harness"'))
right(2, "with dict()", whole=answer(2).split("PIECE = {")[0] + 'PIECE = dict(enumerate("harness runtime eval model harness runtime eval model".split(), 1))\n')

# ---- Exercise 3
DONE = 'if job["state"] == "done" and paid == wanted:'
wrong(3, "ignores the state", (DONE, "if paid == wanted:"))
wrong(3, "divides by the finished ones", ("good / len(jobs)", 'good / len([j for j in jobs if j["state"] == "done"])'))
wrong(3, "at least one payment of the amount", (DONE, 'if job["state"] == "done" and (job["wanted"] in paid or not wanted):'))
wrong(3, "the total is right", (DONE, 'if job["state"] == "done" and sum(paid) == job["wanted"]:'))
wrong(3, "any payment will do", (DONE, 'if job["state"] == "done" and bool(paid) == bool(wanted):'))
wrong(3, "only the last payment", (DONE, 'if job["state"] == "done" and paid[-1:] == wanted:'))
wrong(3, "forgets the ones with nothing to pay", ('[job["wanted"]] if job["wanted"] else []', '[job["wanted"]]'))
wrong(3, "doesn't look at the order", ("paid = [amount for order, amount in payments\n                if order == job[\"order\"]]", "paid = [amount for order, amount in payments]"))
wrong(3, "it has to say something too", (DONE, 'if job["said"] and job["state"] == "done" and paid == wanted:'))
wrong(3, "payments as a set", (DONE, 'if job["state"] == "done" and set(paid) == set(wanted):'))
wrong(3, "a dict of payments", whole='''def share_right(jobs, payments):
    paid = dict(payments)
    good = [j for j in jobs if j["state"] == "done" and paid.get(j["order"], 0) == j["wanted"]]
    return len(good) / len(jobs)
''')
wrong(3, "still only counts the finished", whole='''def share_right(jobs, payments):
    finished = [j for j in jobs if j["state"] == "done"]
    good = [j for j in finished if [a for o, a in payments if o == j["order"]] == ([j["wanted"]] if j["wanted"] else [])]
    return len(good) / len(finished)
''')
right(3, "with count and sum", whole='''def share_right(jobs, payments):
    def ok(job):
        mine = [p for p in payments if p[0] == job["order"]]
        if job["state"] != "done":
            return False
        if job["wanted"] == 0:
            return not mine
        return len(mine) == 1 and mine[0][1] == job["wanted"]
    return sum(map(ok, jobs)) / len(jobs)
''')
right(3, "sum before the state", (DONE, 'if len(paid) == len(wanted) and sum(paid) == job["wanted"] and job["state"] == "done":'))

# ---- Exercise 4: the answer, with each of the pull request's faults put back
wrong(4, "starts from the top", ('job["order"], job["seen"]', 'job["order"], [job["complaint"]]'))
wrong(4, "saves only at the end", ('        job["steps"] += 1\n        save(job)\n', '        job["steps"] += 1\n'))
wrong(4, "no check on the amount", ("            elif not 0 < amount <= shop.price(order):\n                result = f\"refused: it cost {shop.price(order)}\"\n", ""))
wrong(4, "no look at earlier refunds", ("if shop.paid(order):\n                result", "if False:\n                result"))
wrong(4, "sits and waits", ('                job["state"], job["outcome"] = "waiting", None\n                save(job)\n                return\n', "                sleep(60)\n                continue\n"))
wrong(4, "no limit", ('while job["steps"] < 30:', "while True:"))
wrong(4, "the limit starts again after a crash", ('while job["steps"] < 30:', "for _ in range(30):"))
wrong(4, "believes the agent", ('"refunded" if paid else', '"refunded" if "refund" in wants["say"] else'))
# and other mistakes
wrong(4, "31 steps", ('["steps"] < 30', '["steps"] <= 30'))
wrong(4, "negative amounts", ("not 0 < amount <=", "not amount <="))
wrong(4, "zero is fine", ("not 0 < amount <=", "not 0 <= amount <="))
wrong(4, "less than the price", ("amount <= shop.price", "amount < shop.price"))
wrong(4, "$50 needs a manager", ("elif amount <= 50 or", "elif amount < 50 or"))
wrong(4, "asks the manager about everything", ("elif amount <= 50 or shop", "elif shop"))
wrong(4, "a no is treated like no answer", ("elif shop.approved(order, amount) is None:", "elif not shop.approved(order, amount):"))
wrong(4, "waits without saving", ('"waiting", None\n                save(job)\n', '"waiting", None\n'))
wrong(4, "waiting, with an outcome", ('job["state"], job["outcome"] = "waiting", None', 'job["state"] = "waiting"'))
wrong(4, "asks the manager first", ("            if shop.paid(order):\n", "            if amount > 50 and shop.approved(order, amount) is None:\n                job[\"state\"], job[\"outcome\"] = \"waiting\", None\n                save(job)\n                return\n            if shop.paid(order):\n"))
wrong(4, "says nothing about the refusal", ('result = "refused: the manager said no"', "result = None"))
wrong(4, "counts, but doesn't save the count", ('        job["steps"] += 1\n        save(job)\n', '        save(job)\n        job["steps"] += 1\n'))
wrong(4, "gave up isn't done", ('    job["state"] = "done"\n', '    if job["outcome"] != "gave up":\n        job["state"] = "done"\n'))
wrong(4, "forgets the last save", ('    job["state"] = "done"\n    save(job)\n', '    job["state"] = "done"\n'))
right(4, "counts from the list", ('while job["steps"] < 30:', "while len(seen) < 61:"))
right(4, "asks the manager once, and returns early", whole='''def pay(job, amount, shop):
    order = job["order"]
    if shop.paid(order):
        return "no: there's been a refund"
    if amount <= 0 or amount > shop.price(order):
        return "no: look at the price"
    if amount > 50:
        answer = shop.approved(order, amount)
        if answer is None:
            return None
        if answer is False:
            return "no: the manager refused"
    return shop.refund(order, amount)


def work(job, model, shop, save):
    def end(state, outcome):
        job.update(state=state, outcome=outcome)
        save(job)

    while True:
        if job["steps"] == 30:
            return end("done", "gave up")
        wants = model.ask(job["seen"])
        if "say" in wants:
            return end("done", "refunded" if shop.paid(job["order"]) else "no refund")
        result = pay(job, wants["amount"], shop) if wants["tool"] == "refund" else shop.look_up(wants)
        if result is None:
            return end("waiting", None)
        job["seen"] = job["seen"] + [wants, result]
        job["steps"] += 1
        save(job)
''')
right(4, "for, from where it was", ('while job["steps"] < 30:', 'for _ in range(30 - job["steps"]):'))

# ---- Exercise 5
wrong(5, "no check on who", ('    if what in owners and by != job["owner"]:\n        return None\n', ""))
wrong(5, "any worker may report a crash", ('    if what == "crash" and by != "runtime":\n        return None\n', ""))
wrong(5, "answer isn't checked", ('("ask", "answer", "finish")', '("ask", "finish")'))
wrong(5, "ask isn't checked", ('("ask", "answer", "finish")', '("answer", "finish")'))
wrong(5, "changes the one it was given", ("new = {**job, ", "new = job\n    job |= {"))
wrong(5, "answer goes to running", ('("waiting", "answer"): ("queued"', '("waiting", "answer"): ("running"'))
wrong(5, "keeps the owner after a finish", ('("done", None)', '("done", by)'))
wrong(5, "keeps the owner after a crash", ('("running", "crash"): ("queued", None)', '("running", "crash"): ("queued", job["owner"])'))
wrong(5, "no outcome", ('new["outcome"] = event["outcome"]', 'pass'))
wrong(5, "the owner is still the worker while it waits", ('("waiting", event.get("to"))', '("waiting", by)'))
wrong(5, "gives back the old job when it refuses", ("not in moves:\n        return None\n", "not in moves:\n        return job\n"))
wrong(5, "the id is lost", ("new = {**job, ", 'new = {"id": 7203, "outcome": None, '))
wrong(5, "only looks at the event", whole='''def next_job(job, event):
    what, by = event["what"], event["by"]
    if what == "claim":
        return {**job, "state": "running", "owner": by}
    if by != job["owner"] and by != "runtime":
        return None
    if what == "ask":
        return {**job, "state": "waiting", "owner": event["to"]}
    if what in ("answer", "crash"):
        return {**job, "state": "queued", "owner": None}
    if what == "finish":
        return {**job, "state": "done", "owner": None, "outcome": event["outcome"]}
''')
wrong(5, "looks at the owner, and not at the state", whole='''def next_job(job, event):
    what, by = event["what"], event["by"]
    if what == "claim" and job["state"] == "queued":
        return {**job, "state": "running", "owner": by}
    if what == "crash" and by == "runtime" and job["state"] == "running":
        return {**job, "state": "queued", "owner": None}
    if by != job["owner"]:
        return None
    if what == "ask":
        return {**job, "state": "waiting", "owner": event["to"]}
    if what == "answer":
        return {**job, "state": "queued", "owner": None}
    if what == "finish":
        return {**job, "state": "done", "owner": None, "outcome": event["outcome"]}
''')
right(5, "match", whole='''def next_job(job, event):
    who = event["by"]
    match job["state"], event:
        case "queued", {"what": "claim"}:
            return job | {"state": "running", "owner": who}
        case "running", {"what": "ask", "to": person} if who == job["owner"]:
            return job | {"state": "waiting", "owner": person}
        case "waiting", {"what": "answer"} if who == job["owner"]:
            return job | {"state": "queued", "owner": None}
        case "running", {"what": "finish", "outcome": outcome} if who == job["owner"]:
            return job | {"state": "done", "owner": None, "outcome": outcome}
        case "running", {"what": "crash", "by": "runtime"}:
            return job | {"state": "queued", "owner": None}
''')
right(5, "a copy, and ifs", whole='''def next_job(job, event):
    new, state, what = dict(job), job["state"], event["what"]
    own = event["by"] == job["owner"]
    if state == "queued" and what == "claim":
        new["state"], new["owner"] = "running", event["by"]
    elif state == "running" and what == "ask" and own:
        new["state"], new["owner"] = "waiting", event["to"]
    elif state == "waiting" and what == "answer" and own:
        new["state"], new["owner"] = "queued", None
    elif state == "running" and what == "finish" and own:
        new["state"], new["owner"], new["outcome"] = "done", None, event["outcome"]
    elif state == "running" and what == "crash" and event["by"] == "runtime":
        new["state"], new["owner"] = "queued", None
    else:
        return None
    return new
''')
