# Exercise 31.6: Run it again in another world (about 30 minutes)
#
# Build the test that would have caught both of this chapter's bugs. It takes a job that
# has finished, replays it in another world (a later hour, a new fee), and lists
# everything that comes out differently. It looks at the details too, which the engine
# doesn't.
#
# `differences(workflow, history, world)` returns a list of texts. `workflow(world)` gives
# you a generator that yields `(name, detail)`. `history` is a list of `(name, detail,
# result)`. Steps count from 1.
#
# - The same step with another detail: `step 3: letter was $72, now $68`. Hand over the
#   recorded result and go on, because there may be more.
# - Another step: `step 1: pay_today became pay_tomorrow`. Stop there, because after
#   that nothing can be compared.
# - The code ends too early: `step 3: letter is missing`. Stop there too.
# - The code wants more than the history has: `step 4: tell is new`. Stop there too.
#
# `failures(workflow, history, worlds)` gets a dict of worlds by name. It returns a dict
# with the same names, but only for the worlds in which something came out differently.


def differences(workflow, history, world):
    job, result, found = workflow(world), None, []
    for n, (was, old, recorded) in enumerate(history, 1):
        try:
            name, detail = job.send(result)
        except StopIteration:
            return [*found, f"step {n}: {was} is missing"]
        if name != was:
            return [*found, f"step {n}: {was} became {name}"]
        if detail != old:
            found.append(
                f"step {n}: {name} was {old}, now {detail}")
        result = recorded
    try:
        name, _ = job.send(result)
    except StopIteration:
        return found
    return [*found, f"step {len(history) + 1}: {name} is new"]


def failures(workflow, history, worlds):
    all_of_them = {
        name: differences(workflow, history, world)
        for name, world in worlds.items()
    }
    return {name: d for name, d in all_of_them.items() if d}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def first(world):  # both bugs
    amount = 80 * (100 - world["fee"]) // 100
    yield ("pay_today" if world["hour"] < 12 else "pay_tomorrow"), f"${amount}"
    yield "bank_report", ""
    yield "letter", f"${amount}"


def better(world):  # both fixed: the fee and the hour are steps
    hour = yield "read_hour", ""
    fee = yield "read_fee", ""
    yield ("pay_today" if hour in range(12) else "pay_tomorrow"), f"${80 * (100 - (fee or 0)) // 100}"
    paid = yield "bank_report", ""
    yield "letter", paid


def chatty(world):
    yield "pay_today", "$72"
    if world["hour"] > 12:
        yield "tell", "finance"


def short(world):
    yield "pay_today", "$72"
    if world["hour"] < 12:
        yield "bank_report", ""
        yield "letter", "$72"


def mixed(world):  # a new detail, and then another step
    yield "pay_today", f"${world['fee']}"
    yield "bank_report", "" if world["hour"] < 12 else None
    yield ("letter" if world["hour"] < 12 else "tell"), f"${world['fee']}"
    yield "archive", ""


def broken_off(world):
    yield "pay_today", f"${world['fee']}"


MORNING = {"hour": 9, "fee": 10}
FIRST = [("pay_today", "$72", "ok"), ("bank_report", "", "$72"), ("letter", "$72", "ok")]
BETTER = [("read_hour", "", 9), ("read_fee", "", 10), *FIRST]
CHATTY = [("pay_today", "$72", "ok")]
MIXED = [("pay_today", "$10", "ok"), ("bank_report", "", "ok"), ("letter", "$10", "ok"), ("archive", "", "ok")]

check("the same world", differences(first, FIRST, MORNING), [])
check("the afternoon", differences(first, FIRST, {"hour": 18, "fee": 10}), ["step 1: pay_today became pay_tomorrow"])
check("a new fee", differences(first, FIRST, {"hour": 9, "fee": 15}), ["step 1: pay_today was $72, now $68", "step 3: letter was $72, now $68"])
check("the better one, with both changed", differences(better, BETTER, {"hour": 18, "fee": 15}), [])
check("the code wants more", differences(chatty, CHATTY, {"hour": 18, "fee": 10}), ["step 2: tell is new"])
check("the code ends too early", differences(short, FIRST, {"hour": 18, "fee": 10}), ["step 2: bank_report is missing"])
check("a new detail, and then another step", differences(mixed, MIXED, {"hour": 18, "fee": 15}), ["step 1: pay_today was $10, now $15", "step 2: bank_report was , now None", "step 3: letter became tell"])
check("a new detail, and then the end", differences(broken_off, MIXED, {"hour": 9, "fee": 15}), ["step 1: pay_today was $10, now $15", "step 2: bank_report is missing"])
check("a new detail, and then something new", differences(first, FIRST[:2], {"hour": 9, "fee": 15}), ["step 1: pay_today was $72, now $68", "step 3: letter is new"])
worlds = {"as it was": MORNING, "the afternoon": {"hour": 18, "fee": 10}, "a new fee": {"hour": 9, "fee": 15}}
check("in which worlds the first one fails", list(failures(first, FIRST, worlds)), ["the afternoon", "a new fee"])
check("and what it says about them", failures(first, FIRST, worlds).get("the afternoon"), ["step 1: pay_today became pay_tomorrow"])
check("the better one fails in", failures(better, BETTER, worlds), {})
check("with no worlds at all", failures(first, FIRST, {}), {})
