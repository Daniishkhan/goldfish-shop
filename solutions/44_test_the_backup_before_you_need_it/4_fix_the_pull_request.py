# Exercise 44.4: Fix the pull request (about 30 minutes)
#
# This is the gateway from "Read this code". The checks below are its bad day.
#
# `ROUTES[job]` is below the line: a list of routes, the best one first. Each has a
# `provider`, a `prompt`, its `version`, its `settings` and `passed`, which says whether
# it has passed the test for this job. Only use one that has. If none is left, raise
# `Down`.
#
# `providers[name]` has two parts:
#
# - `.ask(prompt, text, timeout=10, **settings)` gives you a dict with `text` and
#   `stop`. It raises `Down` or `TimeoutError` when the provider is in trouble, and
#   `BadRequest` when the request is wrong.
# - `.breaker` is a finished `Breaker`: `allow(now)` and `report(now, ok)`. Every call
#   that you make has to be reported. A `BadRequest` is an answer, so the provider is
#   well.
#
# Ask each provider once, and give it 10 seconds for the whole answer. (These answers are
# short. A long one that's streamed would need a limit for the first word instead.) When
# it's in trouble, take the next route. When the request is wrong, let `BadRequest` go
# through to the team that sent it. If `stop` isn't `"finished"`, raise `CutOff`: the
# provider is well, and the answer is no use.
#
# For each answer that you return, add a dict to `log` with `job`, `provider` and
# `version`.


def answer(job, text, providers, clock, log):
    for route in ROUTES[job]:
        provider = providers[route["provider"]]
        if not route["passed"]:
            continue
        if not provider.breaker.allow(clock.now()):
            continue
        try:
            reply = provider.ask(
                route["prompt"], text, timeout=10,
                **route["settings"])
        except (Down, TimeoutError):
            provider.breaker.report(clock.now(), ok=False)
            continue
        except BadRequest:
            provider.breaker.report(clock.now(), ok=True)
            raise
        provider.breaker.report(clock.now(), ok=True)
        if reply["stop"] != "finished":
            raise CutOff(reply["stop"])
        log.append({"job": job,
                    "provider": route["provider"],
                    "version": route["version"]})
        return reply["text"]
    raise Down("no provider answered")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Down(Exception):
    """The provider is in trouble, or there's no route left."""


class BadRequest(Exception):
    """The request is wrong. Trying it again won't help."""


class CutOff(Exception):
    """The model stopped before it had finished."""


PROMPTS = {"chat": "Help the customer.", "refund": "Decide.", "labels": "Spam or not?"}


def route(provider, prompt, version, passed=True, **settings):
    return {"provider": provider, "prompt": prompt, "version": version, "settings": settings, "passed": passed}


ROUTES = {
    "chat": [
        route("north", "Help the customer.", "chat-v31", temperature=0.3),
        route("south", "Help, and ask if you aren't sure.", "chat-b4"),
    ],
    "refund": [
        route("north", "Decide.", "refund-v14", temperature=0),
        route("south", "Decide.", "refund-v14", passed=False),
    ],
    "labels": [
        route("south", "One word: spam or fine.", "labels-b2"),
        route("north", "Spam or not?", "labels-v7", temperature=0),
    ],
}


class Breaker:
    """allow(now): may I ask? report(now, ok): how did it go?"""

    def __init__(self):
        self.state, self.failed, self.until = "closed", 0, 0

    def allow(self, now):
        if self.state == "closed":
            return True
        if now < self.until:
            return False
        self.state, self.until = "half-open", now + 30
        return True

    def report(self, now, ok):
        if self.state == "open":
            return
        if ok:
            self.state, self.failed = "closed", 0
            return
        self.failed += 1
        if self.failed >= 5 or self.state == "half-open":
            self.state, self.until = "open", now + 30


# ---- A bad day ----
class Clock:
    t = 1000

    def now(self):
        return self.t

    def sleep(self, seconds):
        self.t += seconds


class Provider:
    def __init__(self, name, clock):
        self.name, self.clock, self.breaker = name, clock, Breaker()
        self.mode, self.stop, self.seen = "well", "finished", []

    def ask(self, prompt, text, timeout=600, **settings):
        self.seen.append((prompt, settings))
        if self.mode == "down":
            raise Down("529")
        if self.mode == "hangs":
            self.clock.sleep(timeout)
            raise TimeoutError
        if text == "too long" or (self.name == "south" and "temperature" in settings):
            raise BadRequest("400")
        return {"text": f"{self.name} says hello", "stop": self.stop}


def day():
    clock = Clock()
    if "failures" in globals():
        failures.clear()  # the gateway has just been started
    return {name: Provider(name, clock) for name in ("north", "south")}, clock, []


def ask(job, text="hello"):
    """What the team gets: an answer, or the name of the error."""
    try:
        return answer(job, text, providers, clock, log)
    except (Down, BadRequest, CutOff, TimeoutError) as error:
        return type(error).__name__


CHAT_N, CHAT_S = ({"job": "chat", "provider": "north", "version": "chat-v31"}, {"job": "chat", "provider": "south", "version": "chat-b4"})

providers, clock, log = day()
north, south = providers["north"], providers["south"]
check("an ordinary day: the answer", ask("chat"), "north says hello")
check("the prompt and the settings", north.seen, [("Help the customer.", {"temperature": 0.3})])
check("the log says who answered", log, [CHAT_N])
check("a job that has south first", ask("labels"), "south says hello")

providers, clock, log = day()
north, south = providers["north"], providers["south"]
north.mode = "down"
check("north is down: chat gets", ask("chat"), "south says hello")
check("south gets its own prompt, and no temperature", south.seen, [("Help, and ask if you aren't sure.", {})])
check("the log says so", log, [CHAT_S])
check("north was asked once", len(north.seen), 1)
check("refunds have no tested backup, so the team hears", ask("refund"), "Down")
check("and south was never asked for a refund", len(south.seen), 1)
south.mode = "down"
check("both are down", ask("chat"), "Down")
check("nothing went in the log for those", log, [CHAT_S])

providers, clock, log = day()
north, south = providers["north"], providers["south"]
north.mode = "hangs"
start = clock.now()
check("north hangs: chat gets", ask("chat"), "south says hello")
check("after this many seconds", clock.now() - start, 10)
for _ in range(300):
    clock.sleep(1)
    ask("chat")
check(f"it hangs for longer: {len(north.seen)} customers waited, and 25 is plenty", len(north.seen) <= 25, True)
north.mode = "well"
clock.sleep(60)
check("north is back, and it's asked again", [ask("chat"), ask("chat")], ["north says hello"] * 2)

providers, clock, log = day()
north, south = providers["north"], providers["south"]
check("a request that's too long goes back to its team", [ask("chat", "too long") for _ in range(6)], ["BadRequest"] * 6)
check("without asking south", len(south.seen), 0)
check("and another team still gets north", ask("refund"), "north says hello")

providers, clock, log = day()
north, south = providers["north"], providers["south"]
for mode in ("down", "down", "well", "down", "down", "well", "down"):
    north.mode = mode
    ask("chat")
north.mode = "well"
check("five failures, but not in a row: north is still asked", ask("chat"), "north says hello")

providers, clock, log = day()
north, south = providers["north"], providers["south"]
north.mode = "down"
for _ in range(5):
    ask("chat")
north.mode = "well"
clock.sleep(31)
check("the one that goes to look is too long", ask("chat", "too long"), "BadRequest")
check("but north did answer it, so it's back", ask("chat"), "north says hello")

for stop in ("cut off", "refused"):
    providers, clock, log = day()
    north, south = providers["north"], providers["south"]
    north.stop = stop
    check(f"an answer that was {stop}", ask("chat"), "CutOff")
    check("it isn't logged as an answer", log, [])
    check("south isn't asked", len(south.seen), 0)

providers, clock, log = day()
north, south = providers["north"], providers["south"]
for mode in ("down", "down", "down", "down", "cut off", "down", "down", "down", "down"):
    north.mode, north.stop = ("well", "cut off") if mode == "cut off" else (mode, "finished")
    ask("chat")
north.mode, north.stop = "well", "finished"
check("an answer that was cut off shows that north is well", ask("chat"), "north says hello")
