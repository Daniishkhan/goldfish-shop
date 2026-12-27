# Exercise 6.3: 50 calls and one budget (about 15 minutes)
#
# A call costs `MOST` cents at most, and you only know the real price when the answer is
# in. This code looks at the budget, waits, and pays. When 50 questions arrive together,
# all of them look before any of them has paid.
#
# Change `ask` so that `budget.left` never goes below zero, however many calls there are
# at once:
#
# - Reserve `MOST` before the call, and return `None` without calling the model if there
#   isn't that much left.
# - Afterwards, only `reply.cents` has been spent. The rest goes back.
# - A call that raises an error has cost nothing, so all of it goes back, and the error
#   still comes out.
#
# The calls still have to run at the same time.

import asyncio

MOST = 4  # cents: no single call costs more


class Budget:
    def __init__(self, cents):
        self.left = cents


async def ask(model, question, budget):
    """The answer, or None if there's no money left."""
    if budget.left < MOST:
        return None
    budget.left -= MOST
    spent = 0
    try:
        reply = await model.ask(question)
        spent = reply.cents
        return reply.text
    finally:
        budget.left += MOST - spent


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from types import SimpleNamespace


class Model:
    def __init__(self, budget, cents, broken=()):
        self.budget, self.cents, self.broken = budget, cents, broken
        self.calls = self.open = self.most_open = 0
        self.lowest = budget.left

    async def ask(self, question):
        self.calls += 1
        self.open += 1
        self.most_open = max(self.most_open, self.open)
        self.lowest = min(self.lowest, self.budget.left)
        await asyncio.sleep(0.01)
        self.open -= 1
        self.lowest = min(self.lowest, self.budget.left)
        if question in self.broken:
            raise ConnectionError("the provider hung up")
        return SimpleNamespace(text=f"answer {question}", cents=self.cents)


async def ask_together(count, cents, budget, broken=()):
    model = Model(budget, cents, broken)
    answers = await asyncio.gather(*(ask(model, n, budget) for n in range(count)), return_exceptions=True)
    return model, answers


class NotYet(Exception):
    """Carries a wrong result out of asyncio before it's shown."""


def say(what, got, wanted):
    if got != wanted:
        raise NotYet(what, got, wanted)
    check(what, got, wanted)


async def main():
    budget = Budget(41)
    model, answers = await ask_together(50, 4, budget)
    say("50 questions, 41 cents, 4 each: calls made", model.calls, 10)
    say("cents left", budget.left, 1)
    say("it never went below zero", min(model.lowest, budget.left) >= 0, True)
    say("the first and the last answer", (answers[0], answers[-1]), ("answer 0", None))
    say("they ran at the same time", model.most_open, 10)

    budget = Budget(30)
    model, answers = await ask_together(3, 1, budget)
    say("3 questions that cost 1 cent each: cents left", budget.left, 27)
    say("while they ran, this much was still free", model.lowest <= 18, True)

    budget = Budget(4)
    say("exactly enough for one call", await ask(Model(budget, 3), 7, budget), "answer 7")
    model = Model(budget, 3)
    say("and then not enough for another", (await ask(model, 8, budget), model.calls, budget.left), (None, 0, 1))

    budget = Budget(12)
    model, answers = await ask_together(3, 2, budget, broken=(1,))
    say("one of three fails: what came back", [type(a).__name__ for a in answers], ["str", "ConnectionError", "str"])
    say("and it cost nothing", budget.left, 8)


try:
    asyncio.run(main())
except NotYet as wrong:
    check(*wrong.args)
