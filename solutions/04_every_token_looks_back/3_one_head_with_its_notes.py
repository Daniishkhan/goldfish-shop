# Exercise 4.3: One head, with its notes (about 25 minutes)
#
# Write one attention head that reads a sentence a word at a time and never works out the
# same thing twice.
#
# - `look(query, keys, values)` scores the query against each key with `dot`, divides
#   each score by the square root of the query's length, turns the scores into shares with
#   `softmax`, and gives back the mix: a list as long as one value.
# - `step(word, notes)` reads one more word. It works out the word's query, key and
#   value from the tables `ASK`, `LABEL` and `GIVE`, adds the key and the value to
#   `notes["keys"]` and `notes["values"]`, and gives back what this word takes from all
#   the words so far, itself included.
#
# `dot`, `softmax` and `times` are the ones from the chapter, and `ASK`, `LABEL` and
# `GIVE` are tables of numbers. All six are ready to use, below the line.

from math import exp, sqrt


def look(query, keys, values):
    size = sqrt(len(query))
    shares = softmax([dot(query, key) / size for key in keys])
    return [dot(shares, column) for column in zip(*values)]


def step(word, notes):
    query = times(word, ASK)
    notes["keys"].append(times(word, LABEL))
    notes["values"].append(times(word, GIVE))
    return look(query, notes["keys"], notes["values"])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import random

worked_out = 0


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def softmax(scores):
    top = max(scores)
    e = [exp(s - top) for s in scores]
    return [x / sum(e) for x in e]


def times(word, table):
    global worked_out
    worked_out += 1
    return [dot(word, column) for column in zip(*table)]


def tidy(numbers):
    return [round(x, 3) for x in numbers]


dice = random.Random(4)


def table(rows, columns):
    return [[round(dice.uniform(-2, 2), 2) for _ in range(columns)] for _ in range(rows)]


# a word is 3 numbers, a query and a key are 4, and a value is 5
ASK, LABEL, GIVE = table(3, 4), table(3, 4), table(3, 5)

check("look: two keys that fit equally well", tidy(look([1, 0], [[2, 5], [2, -5]], [[10, 0, 4], [20, 6, 0]])), [15.0, 3.0, 2.0])
check("look: one key fits better", tidy(look([2, 0, 0, 0], [[1, 0, 0, 0], [0, 1, 0, 0]], [[1], [0]])), [0.731])

words = [[1, 0, 0], [0, 1, 0.5], [0.3, 0, 1], [1, 1, 0], [0, 0.2, 1], [0.5, 0.5, 0.5]]


def the_long_way(words):
    """The last word's answer, with every key and value worked out again."""
    query = [dot(words[-1], c) for c in zip(*ASK)]
    scores = [dot(query, [dot(w, c) for c in zip(*LABEL)]) / 2 for w in words]
    parts = softmax(scores)
    return tidy(sum(p * dot(w, c) for p, w in zip(parts, words)) for c in zip(*GIVE))


notes = {"keys": [], "values": []}
for n, word in enumerate(words, 1):
    worked_out = 0
    check(f"step: word {n} takes", tidy(step(word, notes)), the_long_way(words[:n]))
    check(f"after word {n} there are this many keys and values", (len(notes["keys"]), len(notes["values"])), (n, n))
    check(f"for word {n} it used the tables this often", worked_out, 3)

check("a key is as long as a query, and a value isn't", (len(notes["keys"][0]), len(notes["values"][0])), (4, 5))
other = {"keys": [], "values": []}
check("another sentence starts with notes of its own", tidy(step(words[2], other)), the_long_way([words[2]]))
check("and leaves the first one's alone", len(notes["keys"]), 6)
