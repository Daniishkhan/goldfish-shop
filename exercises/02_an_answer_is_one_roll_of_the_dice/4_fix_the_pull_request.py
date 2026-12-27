# Exercise 2.4: Fix the pull request (about 30 minutes)
#
# This is the function from "Read this code". It has to give back `("done", amount)`, with
# the amount in whole dollars, or `("review", None)` when a person has to look.
#
# What the pieces do:
#
# - `model.ask(text, max_tokens, temperature=1)` gives you a reply. `reply.text` is the
#   answer. `reply.stop` is `"end"` if the model had finished, and `"max_tokens"` if it
#   was cut off. If the text and the answer don't both fit in the window, the oldest
#   tokens are dropped without a word.
# - `model.count(text)` is how many tokens a text has, and `model.window` is how many
#   fit, with the answer included.
# - `amount(text)`, below the line, turns "$4,100.00" into 4100. It returns `None` if
#   the text isn't an amount.
#
# Leave 30 tokens for the answer. If the file, the question and those 30 don't fit, send
# the file to a person and don't pay for a reading. If any reading is cut off, isn't an
# amount, or gives another amount than the rest, it's for a person as well. It still has
# to be three readings, and each of them has to be free to come out differently.

from collections import Counter

MAX_CHARS = 120_000  # the window is 32,768 tokens
ASK = "\nHow much did we pay? Give only the amount."


def read_amount(model, doc):
    doc = doc[:MAX_CHARS]
    answers = []
    for _ in range(3):
        reply = model.ask(
            doc + ASK,
            max_tokens=4,  # "$41,000" is four tokens
            temperature=0)  # QA: same file, same answer
        answers.append(reply.text)
    votes = Counter(answers)
    answer, count = votes.most_common(1)[0]
    if count < 2:
        return "review", None
    value = int(answer.strip("$ ").replace(",", ""))
    return "done", value


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import re


def amount(text):
    """The amount in whole dollars, or None if the text isn't an amount."""
    found = re.fullmatch(r"\$?(\d{1,3}(?:,\d{3})+|\d+)(?:\.\d\d)?", text.strip())
    return int(found[1].replace(",", "")) if found else None


# ---- A stand-in for the model: it has its readings ready, and gives them in turn ----
def pieces(text):
    return re.findall(r"\s?[A-Za-z]+|\d{1,3}|\s?[^\w\s]", text)


class Reply:
    def __init__(self, text, stop):
        self.text, self.stop = text, stop


class Model:
    window = 32_768

    def __init__(self, *readings):
        self.readings, self.asked, self.saw, self.settings = readings, 0, [], []

    def count(self, text):
        return len(pieces(text))

    def ask(self, text, max_tokens, temperature=1):
        n, self.asked = self.asked, self.asked + 1
        tokens = pieces(text)
        self.saw.append("".join(tokens[max(0, len(tokens) + max_tokens - self.window):]))
        self.settings.append((max_tokens, temperature))
        # the first reading is the likeliest one, and with the dice turned down it's the only one
        answer = pieces(self.readings[n % len(self.readings) if temperature >= 0.5 else 0])
        return Reply("".join(answer[:max_tokens]), "end" if len(answer) <= max_tokens else "max_tokens")


FILE = "We paid the builder $41,000 in May."

model = Model("$41,000")
check("a clear file", read_amount(model, FILE), ("done", 41000))
check("it was read this many times", model.asked, 3)
check("the model saw the file, and the question", "paid the builder" in model.saw[0] and "How much" in model.saw[0], True)
check("the biggest claims are in one piece", read_amount(Model("$1,250,000"), FILE), ("done", 1250000))
check("the first two agree, and the third doesn't", read_amount(Model("$4,100", "$4,100", "$41,000"), FILE), ("review", None))
check("only the first one is different", read_amount(Model("$4,100", "$41,000", "$41,000"), FILE), ("review", None))
check("the first and the last agree", read_amount(Model("$4,100", "$41,000", "$4,100"), FILE), ("review", None))
check("three different amounts", read_amount(Model("$4,100", "$41,000", "$900"), FILE), ("review", None))
check("one amount, written in three ways", read_amount(Model("$4,100", "4,100.00", "$4100"), FILE), ("done", 4100))
check("no amount to be found, three times", read_amount(Model("No payment was made."), FILE), ("review", None))
check("no amount, once", read_amount(Model("$4,100", "$4,100", "I can't tell."), FILE), ("review", None))
long_answer = "$4,100 and then " + "a second payment and " * 10
check("an answer that goes on and on", read_amount(Model(long_answer), FILE), ("review", None))
sneaky = "$4,100" + " " * 3 + "." * 40
check("one reading out of three is cut off", read_amount(Model("$4,100", "$4,100", sneaky), FILE), ("review", None))

few = Model("$41,000").count(FILE + "\nHow much did we pay? Give only the amount.")
model = Model("$41,000")
fits = "9 " * (model.window - few - 30) + FILE
check("a file that only just fits: it's", (read_amount(model, fits), model.asked), (("done", 41000), 3))
model = Model("$4,100")
check("one token more than that: it's", read_amount(model, "9 " + fits), ("review", None))
check("and nothing was paid for", model.asked, 0)
model = Model("$4,100")
numbers = FILE + " 7 3" * 20_000  # only 80,000 characters, and 40,000 tokens
check("a file that's full of numbers: it's", (read_amount(model, numbers), model.asked), (("review", None), 0))
model = Model("$41,000")
words = "Correspondence regarding reconstruction " * 7_000 + FILE
check("a long file of ordinary words, which fits: it's", read_amount(model, words), ("done", 41000))
check("and the model saw its last page", "paid the builder" in model.saw[0], True)
