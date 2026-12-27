# Exercise 27.2: Swapped answers
#
# This runner tracks resume answers for a node that asks two questions in a row. Because
# `resume()` inserts the latest answer at index `0` (`answers.insert(0, value)`) instead
# of appending at the end, the second question gets the first question's answer and vice
# versa. Fix the bug so the first question receives `"Maya"` and the second receives
# `"$40"`.


class Pause(Exception):
    pass


class Runner:
    def __init__(self):
        self.answers = []

    def step(self, node, resume_value=None):
        if resume_value is not None:
            self.answers.insert(0, resume_value)
        idx = 0

        def interrupt(_q):
            nonlocal idx
            if idx < len(self.answers):
                val = self.answers[idx]
                idx += 1
                return val
            raise Pause()

        try:
            return "done", node(interrupt)
        except Pause:
            return "waiting", None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def two_questions(interrupt):
    who = interrupt("Approver name?")
    amount = interrupt("Amount?")
    return {"who": who, "amount": amount}


r = Runner()
check("pauses on first question", r.step(two_questions), ("waiting", None))
check("pauses on second question", r.step(two_questions, "Maya"), ("waiting", None))
status, out = r.step(two_questions, "$40")
print("result:", out)
check("finished", status, "done")
check("approver matched", out["who"], "Maya")
check("amount matched", out["amount"], "$40")
