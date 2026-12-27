# Exercise 18.2: The question that vanished (about 15 minutes)
#
# The agent asks a person whether it may rename a column, and goes on with other work
# while it waits. In the history, a call without an answer yet has `None` as its result.
# Then the conversation is summarised, and the question goes into the summary with
# everything else. On Thursday the answer comes, and there's no question that it belongs
# to.
#
# Fix `compact`. Every call that's still waiting stays in the history exactly as it was,
# after what people typed and before the summary. The summary mustn't cover it as well, or
# the agent reads about it twice.


def compact(chat, summarise, keep=3):
    old, recent = chat[:-keep], chat[-keep:]
    pins = [e for e in old if "user" in e]
    steps = [e for e in old if "user" not in e]
    waiting = [e for e in steps if e.get("result", "") is None]
    rest = [e for e in steps if e not in waiting]
    summary = {"summary": summarise(rest)}
    return [*pins, *waiting, summary, *recent]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def said(text):
    return {"user": text}


def step(call, result):
    return {"call": call, "result": result}


given = []


def summarise(entries):
    """A stand-in. It writes down what it was given, and counts it."""
    given.append([dict(e) for e in entries])
    return f"{len(entries)} steps, all finished."


rule = said("Leave the audit tables alone until Friday.")
rename = step("ask_person('May I rename RATE_DT?')", None)
second = step("ask_person('Is fx_old still used?')", None)
steps = [step(f"load('batch_{n}')", "ok") for n in range(6)]
empty = step("find_errors('fx_daily')", "")

chat = [rule, steps[0], rename, steps[1], empty, *steps[2:5]]
new = compact(chat, summarise)
check("the question is still there, before the summary", new[:2], [rule, rename])
check("the summary covers the finished steps", given[-1], [steps[0], steps[1], empty])
check("then the summary, and the last three steps", new[2:], [{"summary": "3 steps, all finished."}, *steps[2:5]])

new = compact([rename, steps[0], second, rule, *steps[1:4]], summarise)
check("two questions, in the order they were asked", new[:3], [rule, rename, second])
new = compact([steps[0], steps[1], *steps[2:4], rename], summarise)
check("a question in the last three isn't there twice", new.count(rename), 1)

new = compact([*new, *steps[:4]], summarise)
check("it's still there after a second summary", new.count(rename), 1)
check("and the second summary covers the first one", {"summary": "2 steps, all finished."} in given[-1], True)
