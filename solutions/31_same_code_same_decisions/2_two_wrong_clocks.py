# Exercise 31.2: Two wrong clocks (about 10 minutes)
#
# A refund of $500 or more waits for a manager first. This workflow asks the machine's
# clock twice, so a replay can take the other branch, or put another day in the letter.
#
# `job.hour()` and `job.day()` give the time from the history: when the last result came
# back. They move on only when the workflow gets a result.
#
# - The bank's rule is about the moment when the money is sent: before 12, `pay_today`,
#   and otherwise `pay_tomorrow`.
# - The letter has to give the day on which the money was sent, and not the day of the
#   bank's report.


def refund(job):
    amount = yield "look_up", ""
    if amount >= 500:
        yield "approval", f"${amount}"
    hour, day = job.hour(), job.day()
    if hour < 12:
        yield "pay_today", f"${amount}"
    else:
        yield "pay_tomorrow", f"${amount}"
    yield "bank_report", ""
    yield "letter", f"Sent on day {day}."


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Clock:
    """Hours since the start of day 0."""

    def __init__(self, at):
        self.at = at

    def hour(self):
        return self.at % 24

    def day(self):
        return self.at // 24


clock = Clock(0)  # the machine's own


def run(history, start, results, until):
    """One life of the job: from the top, up to the first result that hasn't come yet."""
    clock.at, job = until, Clock(start)
    steps, result = refund(job), None
    for at in range(20):
        try:
            name, detail = steps.send(result)
        except StopIteration:
            return "finished"
        if at == len(history):
            when, answer = results.get(name, (0, "ok"))
            if when > until:
                return "waiting"
            history.append((max(when, job.at), name, detail, answer))
        job.at, was, old, result = history[at]
        if (name, detail) != (was, old):
            return f"stopped: the history has {was} {old!r}, and the code asked for {name} {detail!r}"
    return "it never ends"


def lives(start, amount, bank, approval=0):
    """A new worker after every hour, and one that comes a week later."""
    history, results = [], {"look_up": (start, amount), "approval": (approval, "yes"), "bank_report": (bank, "ok")}
    for until in [*range(start, bank + 3), bank + 7 * 24 + 15]:
        how = run(history, start, results, until)
        if how.startswith("stopped"):
            return how
    return [f"{name} {detail}".strip() for _, name, detail, _ in history if name not in ("look_up", "bank_report")]


check("$72, asked for at 9, and the bank reports at 18", lives(9, 72, 18), ["pay_today $72", "letter Sent on day 0."])
check("$72, asked for at 14, and the bank reports the next day", lives(14, 72, 42), ["pay_tomorrow $72", "letter Sent on day 0."])
check("$600, asked for at 9, and approved at 15", lives(9, 600, 42, 15), ["approval $600", "pay_tomorrow $600", "letter Sent on day 0."])
check("$600, asked for at 15, and approved at 10 the next day", lives(15, 600, 42, 34), ["approval $600", "pay_today $600", "letter Sent on day 1."])
check("$500 exactly, approved within the hour", lives(11, 500, 18, 11), ["approval $500", "pay_today $500", "letter Sent on day 0."])
