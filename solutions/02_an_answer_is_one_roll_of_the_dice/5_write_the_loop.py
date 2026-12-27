# Exercise 2.5: Write the loop (about 40 minutes)
#
# Put it together: `generate` writes an answer one token at a time. `chances(scores,
# temperature)` and `pick(chances, roll)` are ready below the line.
#
# `model(tokens)` gives you a dict of scores for the token that comes after `tokens`.
# `model.window` is how many tokens fit, with the answer included. `roll()` gives you a
# fresh random number, and you need one for each token. `END` is the token that a model
# writes when it's finished.
#
# `generate(model, prompt, most, temperature, roll)` returns three things:
#
# - the answer, as a list of tokens, without `END`
# - why it stopped: `"end"` if the model wrote `END`, `"max_tokens"` if the answer has
#   `most` tokens, or `"window"` if the window is full. When the last two happen together,
#   it's `"max_tokens"`.
# - `lowest`: of all the tokens in the answer, the lowest chance that any of them had.
#   Take the model's own chance for it, at temperature 1, whatever temperature you're
#   picking with. `END` doesn't count, and an empty answer has 1.0.
#
# If the prompt leaves no room for even one token, raise a `ValueError` before you ask the
# model anything. Never cut a prompt to make it fit. And leave the caller's `prompt` as it
# was.


def generate(model, prompt, most, temperature, roll):
    if len(prompt) >= model.window:
        raise ValueError("the prompt fills the window")
    answer, lowest = [], 1.0
    while True:
        if len(answer) == most:
            return answer, "max_tokens", lowest
        text = [*prompt, *answer]
        if len(text) == model.window:
            return answer, "window", lowest
        scores = model(text)
        token = pick(chances(scores, temperature), roll())
        if token == END:
            return answer, "end", lowest
        answer.append(token)
        lowest = min(lowest, chances(scores, 1)[token])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import math

END = "<end>"


def chances(scores, temperature):
    top = max(scores, key=scores.get)
    if temperature == 0:
        return {token: 1.0 if token == top else 0.0 for token in scores}
    raised = {token: math.exp((s - scores[top]) / temperature) for token, s in scores.items()}
    total = sum(raised.values())
    return {token: r / total for token, r in raised.items()}


def pick(chances, roll):
    reached = 0.0
    for token, chance in chances.items():
        reached += chance
        if roll < reached:
            return token
    return token


class Model:
    """It looks at the whole text, and only knows a few of them."""

    def __init__(self, knows, window=100):
        self.knows, self.window, self.asked = knows, window, []

    def __call__(self, tokens):
        self.asked.append(list(tokens))
        return dict(self.knows.get("".join(tokens), {" and": 3.0, " so": 3.0}))


def rolls(*numbers):
    left = list(numbers)
    return lambda: left.pop(0)


def run(model, prompt, most, temperature, roll):
    try:
        answer, why, lowest = generate(model, prompt, most, temperature, roll)
        return answer, why, round(lowest, 2)
    except ValueError:
        return "ValueError"


paid = ["paid", " $"]
amounts = {
    "paid $": {"4": 2.4, "41": 2.0},
    "paid $4": {",": 9.0, END: 1.0},
    "paid $41": {",": 9.0, END: 1.0},
    "paid $4,": {"100": 9.0, "000": 1.0},
    "paid $41,": {"100": 1.0, "000": 9.0},
    "paid $4,100": {END: 5.0, " in": 4.0},
    "paid $41,000": {END: 5.0, " in": 4.0},
}
model = Model(amounts)
check("the likeliest answer", run(model, paid, 10, 0, lambda: 0.5), (["4", ",", "100"], "end", 0.6))
check("the model was shown the whole text each time", ["".join(asked) for asked in model.asked], ["paid $", "paid $4", "paid $4,", "paid $4,100"])
check("your prompt is still what it was", paid, ["paid", " $"])
check("another roll, another amount", run(Model(amounts), paid, 10, 1, rolls(0.9, 0.5, 0.5, 0.1)), (["41", ",", "000"], "end", 0.4))
check("a high temperature changes the pick, and not the chance you report", run(Model(amounts), paid, 10, 5, rolls(0.53, 0.5, 0.9, 0.1)), (["41", ",", "000"], "end", 0.4))
check("room for one token", run(Model(amounts), paid, 1, 0, lambda: 0.5), (["4"], "max_tokens", 0.6))
check("room for three, and it was finished anyway", run(Model(amounts), paid, 3, 0, lambda: 0.5), (["4", ",", "100"], "max_tokens", 0.6))
check("the window is full after two more tokens", run(Model(amounts, window=4), paid, 10, 0, lambda: 0.5), (["4", ","], "window", 0.6))
check("the window and the limit at once", run(Model(amounts, window=4), paid, 2, 0, lambda: 0.5), (["4", ","], "max_tokens", 0.6))
check("the window has room for one token", run(Model(amounts, window=3), paid, 10, 0, lambda: 0.5), (["4"], "window", 0.6))
model = Model(amounts, window=2)
check("a prompt that fills the window", (run(model, paid, 10, 0, lambda: 0.5), len(model.asked)), ("ValueError", 0))
model = Model(amounts, window=1)
check("a prompt that's longer than the window", (run(model, paid, 10, 0, lambda: 0.5), len(model.asked)), ("ValueError", 0))
check("a model with nothing to say", run(Model({"Hi": {END: 1.0, "!": 0.9}}), ["Hi"], 10, 0, lambda: 0.5), ([], "end", 1.0))
late = {"a": {"b": 9.0, "c": 8.5}, "ab": {"c": 1.0, "d": 0.8, "e": 0.8}, "abc": {"d": 9.0, "e": 1.0}, "abcd": {END: 1.0, "e": 0.9}}
check("the doubt is in the middle", run(Model(late), ["a"], 10, 0, lambda: 0.5), (["b", "c", "d"], "end", 0.38))
model = Model({})
check("a model that never stops", (run(model, ["a"], 25, 1, lambda: 0.7)[1], len(model.asked)), ("max_tokens", 25))
