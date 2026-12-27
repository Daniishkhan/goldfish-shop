"""Answers to chapter 44's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 44 tries them all."""

# ---- Exercise 1
A1 = "HEDGE_AFTER = 2.7"
for x in (0, 1, 1.9, 2.5, 2.9, 3, 4, 60):
    wrong(1, f"after {x}", (A1, f"HEDGE_AFTER = {x}"))
for x in (2.6, 2.75, 2.8):
    right(1, f"after {x}", (A1, f"HEDGE_AFTER = {x}"))

# ---- Exercise 2
BAD = '    if isinstance(error, BadRequest):\n        provider["failed"] = 0\n        return "give up"\n'
BUSY = '    if isinstance(error, Busy):\n        provider["rest_until"] = now + error.wait\n        return "next route"\n'
wrong(2, "a bad request keeps the count", ('        provider["failed"] = 0\n', ''))
wrong(2, "a bad request goes to the next route", ('return "give up"', 'return "next route"'))
wrong(2, "a bad request ends the rest", ('provider["failed"] = 0', 'provider["failed"] = provider["rest_until"] = 0'))
wrong(2, "no way out for a bad request", (BAD, ''))
wrong(2, "no way out for busy", (BUSY, ''))
wrong(2, "busy waits from 0", ('now + error.wait', 'error.wait'))
wrong(2, "busy always waits 30", ('error.wait', '30'))
wrong(2, "busy always waits 12", ('error.wait', '12'))
wrong(2, "busy sets the count to 0", (BUSY, BUSY.replace('        return', '        provider["failed"] = 0\n        return')))
wrong(2, "counts first", ('    if isinstance(error, BadRequest):', '    provider["failed"] += 1\n    if isinstance(error, BadRequest):'))
wrong(2, "only 5xx count, so a timeout doesn't", ('    provider["failed"] += 1', '    if isinstance(error, TimeoutError):\n        return "next route"\n    provider["failed"] += 1'))
wrong(2, "busy gives up", (BUSY, BUSY.replace("next route", "give up")))
right(2, "by what it has", ('isinstance(error, Busy)', 'hasattr(error, "wait")'))
right(2, "a match", whole='''class BadRequest(Exception):
    pass


class Busy(Exception):
    def __init__(self, wait):
        self.wait = wait


def after_error(error, provider, now):
    match error:
        case BadRequest():
            provider.update(failed=0)
            return "give up"
        case Busy(wait=wait):
            provider.update(rest_until=now + wait)
        case _:
            provider["failed"] += 1
            if provider["failed"] >= 5:
                provider["rest_until"] = now + 30
    return "next route"
''')

# ---- Exercise 3
wrong(3, "opens after four", ("self.failed >= 5", "self.failed >= 4"))
wrong(3, "opens after six", ("self.failed >= 5", "self.failed > 5"))
wrong(3, "a success doesn't reset the count", ('self.state, self.failed = "closed", 0', 'self.state = "closed"'))
wrong(3, "everybody back in after the rest", ('self.state, self.until = "half-open", now + 30\n        return True', 'self.state, self.failed = "closed", 0\n        return True'))
wrong(3, "the chapter's own version: a lost look sticks", ('        if now < self.until:\n            return False\n        self.state, self.until = "half-open", now + 30\n        return True', '        if self.state == "open" and now >= self.until:\n            self.state = "half-open"\n            return True\n        return False'))
wrong(3, "half-open lets all of them through", ('        if now < self.until:', '        if now < self.until and self.state == "open":'))
wrong(3, "a failed look doesn't open it again", (' or self.state == "half-open"', ' and self.state != "half-open"'))
wrong(3, "late failures make it longer", ('        if self.state == "open":\n            return\n', ''))
wrong(3, "late failures ignored, a late success closes it", ('if self.state == "open":', 'if self.state == "open" and not ok:'))
wrong(3, "one second late", ("now < self.until", "now <= self.until"))
wrong(3, "rests for 60", ('"open", now + 30', '"open", now + 60'))
wrong(3, "the look has 10 seconds", ('"half-open", now + 30', '"half-open", now + 10'))
wrong(3, "the look has as long as is left", ('"half-open", now + 30', '"half-open", self.until + 30'))
wrong(3, "shared between all breakers", whole=answer(3).replace("        self.failed, self.until = 0, 0\n", "").replace("class Breaker:\n", "class Breaker:\n    failed, until = 0, 0\n").replace("self.failed", "Breaker.failed").replace("self.until", "Breaker.until"))
right(3, "counts down, and keeps two times", whole='''class Breaker:
    def __init__(self):
        self.left, self.opened, self.looked = 5, None, None

    def allow(self, now):
        if self.opened is None:
            return True
        if now - self.opened < 30:
            return False
        if self.looked is not None and now - self.looked < 30:
            return False
        self.looked = now
        return True

    def report(self, now, ok):
        if self.opened is not None and self.looked is None:
            return
        if ok:
            self.left, self.opened, self.looked = 5, None, None
        else:
            self.left -= 1
            if self.left <= 0 or self.looked is not None:
                self.opened, self.looked = now, None
''')
right(3, "a list of failures", whole=answer(3).replace("self.failed, self.until = 0, 0", "self.bad, self.until = [], 0").replace('self.state, self.failed = "closed", 0', 'self.state, self.bad = "closed", []').replace("self.failed += 1", "self.bad.append(now)").replace("self.failed >= 5", "len(self.bad) >= 5"))

# ---- Exercise 4
wrong(4, "back: one prompt for both", ('route["prompt"], text', 'PROMPTS[job], text'))
wrong(4, "back: temperature 0 for all", ('**route["settings"]', 'temperature=0'))
wrong(4, "no settings at all", (',\n                **route["settings"]', ''))
wrong(4, "back: no time limit", ("timeout=10,", ""))
wrong(4, "a limit of 30", ("timeout=10,", "timeout=30,"))
wrong(4, "back: never looks at stop", ('        if reply["stop"] != "finished":\n            raise CutOff(reply["stop"])\n', ''))
wrong(4, "only looks for cut off", ('reply["stop"] != "finished"', 'reply["stop"] == "cut off"'))
wrong(4, "cut off goes to the next route", ('raise CutOff(reply["stop"])', 'continue'))
wrong(4, "cut off counts as a failure", ('            raise CutOff(reply["stop"])', '            provider.breaker.report(clock.now(), ok=False)\n            raise CutOff(reply["stop"])'))
wrong(4, "back: every error counts", ("(Down, TimeoutError)", "Exception"))
wrong(4, "a timeout isn't caught", ("(Down, TimeoutError)", "Down"))
wrong(4, "a bad request is raised, and not reported", ("            provider.breaker.report(clock.now(), ok=True)\n            raise\n", "            raise\n"))
wrong(4, "a bad request counts, and is raised", ("            provider.breaker.report(clock.now(), ok=True)\n            raise\n", "            provider.breaker.report(clock.now(), ok=False)\n            raise\n"))
wrong(4, "a bad request goes to the next route", ("            provider.breaker.report(clock.now(), ok=True)\n            raise\n", "            provider.breaker.report(clock.now(), ok=True)\n            continue\n"))
wrong(4, "ignores passed", ('        if not route["passed"]:\n            continue\n', ''))
wrong(4, "no breaker", ('        if not provider.breaker.allow(clock.now()):\n            continue\n', ''))
wrong(4, "never reports a failure", ("            provider.breaker.report(clock.now(), ok=False)\n", ""))
wrong(4, "never reports a success", ("            continue\n        except BadRequest:\n            provider.breaker.report(clock.now(), ok=True)\n            raise\n        provider.breaker.report(clock.now(), ok=True)\n", "            continue\n        except BadRequest:\n            provider.breaker.report(clock.now(), ok=True)\n            raise\n"))
wrong(4, "back: the old log", ('log.append({"job": job,\n                    "provider": route["provider"],\n                    "version": route["version"]})', 'log.append((job, "answered"))'))
wrong(4, "logs before it looks at stop", ('        if reply["stop"] != "finished":', '        log.append({"job": job, "provider": route["provider"], "version": route["version"]})\n        if reply["stop"] != "finished":'))
wrong(4, "always north first", ("in ROUTES[job]", 'in sorted(ROUTES[job], key=lambda r: r["provider"])'))
wrong(4, "only the first route", ("in ROUTES[job]", "in ROUTES[job][:1]"))
wrong(4, "asks before it looks at passed: spends the look", ('        if not route["passed"]:\n            continue\n        if not provider.breaker.allow(clock.now()):\n            continue\n', '        if not provider.breaker.allow(clock.now()) and not route["passed"]:\n            continue\n'))
wrong(4, "three tries", ("    for route in ROUTES[job]:", "    for route in [r for r in ROUTES[job] for _ in range(3)]:"))
wrong(4, "returns None when nothing's left", ('raise Down("no provider answered")', "return None"))
right(4, "one report at the end", whole='''def answer(job, text, providers, clock, log):
    for route in [r for r in ROUTES[job] if r["passed"]]:
        name, well = route["provider"], True
        breaker = providers[name].breaker
        if breaker.allow(clock.now()):
            try:
                reply = providers[name].ask(route["prompt"], text, 10, **route["settings"])
                if reply["stop"] == "finished":
                    log.append(dict(job=job, provider=name, version=route["version"]))
                    return reply["text"]
                raise CutOff
            except (Down, TimeoutError):
                well = False
            finally:
                breaker.report(clock.now(), well)
    raise Down
''')
right(4, "two functions", whole='''def usable(job, providers, now):
    for route in ROUTES[job]:
        if route["passed"] and providers[route["provider"]].breaker.allow(now()):
            yield route


def answer(job, text, providers, clock, log):
    for route in usable(job, providers, clock.now):
        p = providers[route["provider"]]
        try:
            reply = p.ask(route["prompt"], text, timeout=10, **route["settings"])
        except BadRequest:
            p.breaker.report(clock.now(), True)
            raise
        except (TimeoutError, Down):
            p.breaker.report(clock.now(), False)
        else:
            p.breaker.report(clock.now(), True)
            if reply["stop"] != "finished":
                raise CutOff()
            log.append({"job": job, "provider": route["provider"], "version": route["version"]})
            return reply["text"]
    raise Down("nothing left")
''')

# ---- Exercise 5
wrong(5, "all routes in one lot", ('self.lots.setdefault(route, [])', 'self.lots.setdefault("all", [])'), ('self.lots[route] = []', 'self.lots["all"] = []'))
wrong(5, "never starts again", ('        self.lots[route] = []\n', ''))
wrong(5, "slides", ('        self.lots[route] = []\n', '        self.lots[route] = lot[1:]\n'))
wrong(5, "starts all routes again", ('self.lots[route] = []', 'self.lots = {}'))
wrong(5, "6 is fine", ("LOW < people", "LOW <= people"))
wrong(5, "37 is fine", ("people < HIGH", "people <= HIGH"))
wrong(5, "only looks for too few", ("LOW < people < HIGH", "LOW < people"))
wrong(5, "counts what isn't approved", ('lot.count("person")', '100 - lot.count("approve")'))
wrong(5, "says fine all the time", ("            return None\n", '            return "fine"\n'))
wrong(5, "answers at 101", ("len(lot) < 100", "len(lot) <= 100"))
wrong(5, "lots shared between Watches", whole=answer(5).replace("        self.lots = {}\n", "        pass\n").replace("class Watch:\n", "class Watch:\n    lots = {}\n\n"))
wrong(5, "report without all", ('{"all": [decision for _, decision in log]}', '{}'))
wrong(5, "a share of 0 for an empty log", ("if these else None", "if these else 0"))
wrong(5, "a share in percent", ('these.count("person") / len(these)', '100 * these.count("person") / len(these)'))
wrong(5, "all is the average of the routes", whole=answer(5).replace("    return {\n        name", "    result = {\n        name") + '\n    if log:\n        parts = [v["to_a_person"] for k, v in result.items() if k != "all"]\n        result["all"]["to_a_person"] = round(sum(parts) / len(parts), 3)\n    return result\n')
right(5, "counters", whole='''from collections import Counter, defaultdict

LOW, HIGH = 6, 37


class Watch:
    def __init__(self):
        self.seen, self.people = Counter(), Counter()

    def see(self, route, decision):
        self.seen[route] += 1
        self.people[route] += decision == "person"
        if self.seen[route] == 100:
            people = self.people[route]
            del self.seen[route], self.people[route]
            return "ring" if people <= LOW or people >= HIGH else "fine"


def line(decisions):
    n = len(decisions)
    return {"answered": n, "to_a_person": round(sum(d == "person" for d in decisions) / n, 3) if n else None}


def report(log):
    by = defaultdict(list)
    for route, decision in log:
        by[route].append(decision)
    return {"all": line([d for _, d in log]), **{r: line(d) for r, d in by.items()}}
''')
right(5, "counts from the end of one list", ('        lot = self.lots.setdefault(route, [])\n        lot.append(decision)\n        if len(lot) < 100:\n            return None\n        people = lot.count("person")\n        self.lots[route] = []\n', '        every = self.lots.setdefault(route, [])\n        every.append(decision)\n        if len(every) % 100:\n            return None\n        people = every[-100:].count("person")\n'))
