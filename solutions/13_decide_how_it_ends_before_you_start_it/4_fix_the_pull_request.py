# Exercise 13.4: Fix the pull request (about 30 minutes)
#
# This is the loop from "Read this code". It works on a good day, and the checks below are
# a bad night.
#
# What you need is ready, below the line: `reserve`, `settle`, `Watch`, `hand_over` and
# `NAMES`. Read what each one says about itself first. `job` has a `question`, a
# `deadline` (compare it with `clock.now()`), and `cancelled`, which a person can set at
# any moment.
#
# - Return an `Ending(why, text, steps)` for everything but a crash. `why` is one of
#   `"cancelled"`, `"out of time"`, `"out of money"`, `"going in circles"`, `"out of
#   steps"`, or what `NAMES` makes of the stop reason. `steps` is how many times you
#   called the model.
# - Look at `cancelled` and at the time before each call to the model and before each
#   tool. The money comes after those two, and only for the model. The worst price of a
#   call is `MOST` cents, and `reply.cost` is what it cost.
# - Run tools only if `reply.stop_reason` is `"tool_use"`. A reply that was cut off may
#   hold half a call.
# - `tools.run(call, timeout)` waits for `timeout` seconds at most. Give it 60, or
#   what's left until the deadline if that's less.
# - When your code ends the run, the text is what `hand_over` gives you.
# - If the model raises an error, let it out. That's a crash, and the queue should try
#   again.


def investigate(job, model, tools, clock):
    messages = [{"role": "user", "content": job.question}]
    watch, steps, why = Watch(), 0, None

    def stop():
        if job.cancelled:
            return "cancelled"
        if clock.now() >= job.deadline:
            return "out of time"
        return None

    while not why:
        why = stop()
        if not why and steps == 40:
            why = "out of steps"
        if not why and not reserve(job, MOST):
            why = "out of money"
        if why:
            break
        reply = model.ask(messages)
        steps += 1
        settle(job, MOST, reply.cost)
        messages.append({"role": "assistant",
                         "content": reply})
        if reply.stop_reason != "tool_use":
            name = NAMES[reply.stop_reason]
            return Ending(name, reply.text, steps)
        for call in reply.calls:
            why = stop()
            if why:
                break
            timeout = min(60, job.deadline - clock.now())
            result = tools.run(call, timeout)
            messages.append({"role": "tool", "id": call.id,
                             "content": result.text})
            if watch.step(call, result):
                why = "going in circles"
                break
    return Ending(why, hand_over(model, messages, why), steps)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from collections import namedtuple

Call, Result = namedtuple("Call", "name input id"), namedtuple("Result", "text error")
Reply, Ending = namedtuple("Reply", "text calls stop_reason cost"), namedtuple("Ending", "why text steps")

# ---- The chapter's functions ----
MOST = 6  # cents: the worst price of one call to the model
NAMES = {"end_turn": "finished", "max_tokens": "cut off", "refusal": "refused"}


def reserve(job, most):
    """Takes `most` cents from the job's row. False means that there isn't enough, and nothing was taken."""
    if job.left_cents < most:
        return False
    job.left_cents -= most
    return True


def settle(job, most, cost):
    """After the call: gives back what was reserved and not used."""
    job.left_cents += most - cost


class Watch:
    """One for each run. step(call, result) is True after 8 results in a row that brought nothing new."""

    def __init__(self):
        self.seen, self.quiet = set(), 0

    def step(self, call, result):
        this = (call.name, call.input, result.text)
        news = not result.error and this not in self.seen
        self.seen.add(this)
        self.quiet = 0 if news else self.quiet + 1
        return self.quiet >= 8


def hand_over(model, messages, why):
    """One last call, which is already paid for: what was found, what was ruled out, what to try next.

    It answers the open tool calls itself.
    """
    return model.last_words(messages, why)


# ---- A bad night ----
class Job:
    def __init__(self, question="Why did premium-export fail?", left_cents=190, deadline=3600):
        self.question, self.left_cents, self.deadline, self.cancelled = question, left_cents, deadline, False


class Clock:
    t = 0

    def now(self):
        return self.t


class Model:
    """Follows a script, and says its last line for ever. It never sees an open call."""

    def __init__(self, clock, *script, cost=5):
        self.clock, self.script, self.cost, self.asked, self.last = clock, script, cost, 0, 0

    def ask(self, messages):
        open_calls = {c.id for m in messages if m["role"] == "assistant" for c in m["content"].calls} - {m["id"] for m in messages if m["role"] == "tool"}
        if open_calls:
            raise RuntimeError("400: a tool call has no result")
        line = self.script[min(self.asked, len(self.script) - 1)]
        self.asked += 1
        self.clock.t += 4
        if isinstance(line, Exception):
            raise line
        if isinstance(line, str):
            return Reply(line, (), "end_turn", self.cost)
        if callable(line):
            line = line(self.asked)
        if isinstance(line, Reply):
            return line
        return Reply("Let me look in one more place.", tuple(Call(n, i, f"call_{self.asked}_{k}") for k, (n, i) in enumerate(line)), "tool_use", self.cost)

    def last_words(self, messages, why):
        self.last += 1
        return f"handed over: {why}"


class Tools:
    def __init__(self, clock, takes=1, meanwhile=lambda call: None):
        self.clock, self.takes, self.meanwhile, self.ran, self.timeouts = clock, takes, meanwhile, [], []

    def run(self, call, timeout=10**6):
        self.ran.append(call.input)
        self.timeouts.append(timeout)
        self.clock.t += min(self.takes, timeout)
        self.meanwhile(call)
        if self.takes > timeout:
            return Result("timed out", True)
        if "missing" in call.input:
            return Result(f"no such file: {call.input}", True)
        if call.name == "tests":
            return Result(f"{self.clock.t} tests passed", False)
        return Result(f"what {call.input} says", False)


def night(*script, job=None, takes=1, meanwhile=lambda call: None, cost=5):
    clock = Clock()
    model, tools = Model(clock, *script, cost=cost), Tools(clock, takes, meanwhile)
    return job or Job(), model, tools, clock


# A good job
job, model, tools, clock = night([("read_log", "log")], [("read_config", "claims.yaml"), ("host_state", "db7")], "It still points at db7.")
check("a good job", tuple(investigate(job, model, tools, clock)), ("finished", "It still points at db7.", 3))
check("it paid for three calls", job.left_cents, 175)
check("and each tool ran once", tools.ran, ["log", "claims.yaml", "db7"])

# Replies that ask for nothing, and aren't answers
for reason, name in (("max_tokens", "cut off"), ("refusal", "refused")):
    job, model, tools, clock = night(Reply("The export fails because its", (), reason, 5))
    check(f"a reply that stopped with {reason}", investigate(job, model, tools, clock).why, name)
job, model, tools, clock = night(Reply("Now I'll look at", (Call("read_config", "clai", "c1"),), "max_tokens", 5))
check("a reply that was cut off in the middle of a call", (investigate(job, model, tools, clock).why, tools.ran), ("cut off", []))

# Circles
job, model, tools, clock = night([("read_config", "missing.yaml")])
check("the same missing file for ever", tuple(investigate(job, model, tools, clock)), ("going in circles", "handed over: going in circles", 8))
job, model, tools, clock = night(lambda n: [("read_config", f"missing-{n}.yaml")])
check("a new name each time", investigate(job, model, tools, clock).why, "going in circles")
job, model, tools, clock = night([("edit", "a")], [("tests", "all")], [("edit", "b")], [("tests", "all")], [("edit", "c")], [("tests", "all")], "Done.")
check("the same tests after each edit isn't a circle", investigate(job, model, tools, clock).why, "finished")
job, model, tools, clock = night([("read_log", "claims")], [("read_config", "claims")], "Done.")
check("two tools with the same input aren't a circle", investigate(job, model, tools, clock).why, "finished")
job, model, tools, clock = night([("read_config", f"missing-{k}") for k in range(12)])
investigate(job, model, tools, clock)
check("it stops as soon as it knows, in the middle of a step", len(tools.ran), 8)

# Money
job, model, tools, clock = night(lambda n: [("read_log", f"page {n}")])
check("something new at every step, for ever", tuple(investigate(job, model, tools, clock)), ("out of money", "handed over: out of money", 37))
check("the job's money is gone, and not more than that", job.left_cents, 5)
job, model, tools, clock = night(lambda n: [("read_log", f"page {n}")], job=job)
check("the queue tries that job again: calls to the model", (investigate(job, model, tools, clock).why, model.asked), ("out of money", 0))
job, model, tools, clock = night([("read_log", "log")], "Found it.", job=Job(left_cents=11))
check("enough for two calls, if the first one gives its change back", investigate(job, model, tools, clock).why, "finished")
job, model, tools, clock = night(lambda n: [("read_log", f"page {n}")], cost=1)
check("when calls cost next to nothing, there's still a limit", tuple(investigate(job, model, tools, clock)), ("out of steps", "handed over: out of steps", 40))
job, model, tools, clock = night(*[[("read_log", f"page {n}")] for n in range(39)], "Found it.", cost=1)
check("an answer at the very last step is an answer", tuple(investigate(job, model, tools, clock)), ("finished", "Found it.", 40))

# Time
job, model, tools, clock = night([("run_query", "locked table")], "I couldn't read the table.", takes=7200)
ending = investigate(job, model, tools, clock)
check("a tool that would take two hours gets", tools.timeouts, [60])
check("and the run goes on without it", ending.why, "finished")
job, model, tools, clock = night(lambda n: [("run_query", f"table {n}")], job=Job(deadline=100), takes=7200)
ending = investigate(job, model, tools, clock)
check("100 seconds, and slow tools", ending.why, "out of time")
check("the second tool only gets what's left", tools.timeouts, [60, 32])
job, model, tools, clock = night([("run_query", "one"), ("run_query", "two"), ("run_query", "three")], job=Job(deadline=70), takes=7200)
ending = investigate(job, model, tools, clock)
check("time runs out between two tools: the ones that ran", (ending.why, tools.ran), ("out of time", ["one", "two"]))

# A person presses stop
job, model, tools, clock = night([("read_log", "one"), ("read_log", "two"), ("read_log", "three")], "Done.")
tools.meanwhile = lambda call: setattr(job, "cancelled", call.input == "two")
ending = investigate(job, model, tools, clock)
check("cancelled during the second of three tools: the ones that ran", tools.ran, ["one", "two"])
check("and it ends as", tuple(ending), ("cancelled", "handed over: cancelled", 1))
job, model, tools, clock = night([("read_log", "one")], "Done.")
tools.meanwhile = lambda call: setattr(job, "cancelled", True)
check("cancelled during the last tool: calls to the model", (investigate(job, model, tools, clock).why, model.asked), ("cancelled", 1))
job, model, tools, clock = night("Done.")
job.cancelled = True
check("cancelled before it starts", (investigate(job, model, tools, clock).why, model.asked, job.left_cents), ("cancelled", 0, 190))

# A crash isn't an ending
job, model, tools, clock = night([("read_log", "one")], ConnectionError("the provider is down"))
try:
    got = investigate(job, model, tools, clock).why
except ConnectionError:
    got = "an error, so the queue tries again"
check("the provider is down", got, "an error, so the queue tries again")
