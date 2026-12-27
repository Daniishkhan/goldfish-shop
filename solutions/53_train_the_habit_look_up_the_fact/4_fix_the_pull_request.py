# Exercise 53.4: Fix the pull request (about 30 minutes)
#
# This is the script from "Read this code". For a price alone, a slot that code fills
# would do. Here the price stands for any fact that the model has to say itself.
#
# Below the line there are four functions to use:
#
# - `prompt_for(question, row)` builds the prompt that the model gets at work.
# - `without_name(text, customer)` puts `{customer}` in place of the name.
# - `prices_in(text)` gives the set of prices in a text, like `{"$14"}`.
# - `in_house_style(answer)` is `True` or `False`.
#
# Each quote is a dict with `customer`, `question`, `answer`, `row` and `corrected`. The
# `row` is today's, so its price may not be the one in the answer.
#
# `prepare(quotes)` leaves out the quotes that a manager `corrected`. For all the others
# it returns examples, nine tenths to train on and the rest kept back. In each example:
#
# - the `prompt` is built by `prompt_for`, from the customer's question and the quote's
#   `row`, but with a made-up price in it. Make up a new whole number of dollars for each
#   example, anywhere from 5 to 500.
# - the `answer` is the old answer, with the made-up price where the real one was. Each
#   old answer has exactly one price.
# - the customer's name isn't in either of them.
#
# `better(old, new, tests)` takes two models. Each is a function from a prompt to an
# answer, and each test has a `question` and a `row`. It returns `True` only if both of
# these hold:
#
# - In every test, the only price in the new model's answer is the one in the row. That
#   has to be so with the row as it is, and also with another price in its place.
# - With the rows as they are, the new model is in house style more often than the old
#   one. The same isn't enough.

import random


def prepare(quotes):
    """Our old quotes, as examples to train on."""
    rng = random.Random(53)
    quotes = [q for q in quotes if not q["corrected"]]
    quotes = rng.sample(quotes, len(quotes))
    examples = []
    for quote in quotes:
        name = quote["customer"]
        question = without_name(quote["question"], name)
        answer = without_name(quote["answer"], name)
        [real] = prices_in(answer)
        price = rng.randint(5, 500)
        examples.append({
            "prompt": prompt_for(
                question, {**quote["row"], "price": price}),
            "answer": answer.replace(real, f"${price}"),
        })
    cut = len(examples) * 9 // 10
    return examples[:cut], examples[cut:]


def better(old, new, tests):
    """Can the trained model replace the old one?"""
    style_old = style_new = 0
    for test in tests:
        question, row = test["question"], test["row"]
        swapped = {**row, "price": row["price"] + 7}
        for each in (row, swapped):
            answer = new(prompt_for(question, each))
            if prices_in(answer) != {f"${each['price']}"}:
                return False
        prompt = prompt_for(question, row)
        style_old += in_house_style(old(prompt))
        style_new += in_house_style(new(prompt))
    return style_new > style_old


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy
import re


def prompt_for(question, row):
    """The prompt that the model gets at work."""
    return f"You write quotes for our sales desk.\nPrice today: {row['part']}, ${row['price']} a length.\nCustomer: {question}"


def without_name(text, customer):
    return text.replace(customer, "{customer}")


def prices_in(text):
    return set(re.findall(r"\$\d+", text))


def in_house_style(answer):
    return answer.startswith("Morning") and answer.endswith("in stock.")


# ---- Fifty old quotes, about five parts ----
PARTS = ["15mm copper pipe", "22mm copper pipe", "15mm steel pipe", "22mm brass valve", "28mm elbow"]
NAMES = ["Harlow Builders", "Ito & Sons", "Quayside Heating", "M. Okafor", "Brightwell Homes"]
THEN, TODAY = [14, 19, 12, 31, 6], [16, 19, 15, 31, 8]


def old_quote(i):
    part, name = i % 5, NAMES[(i * 3 + i // 5) % 5]
    question = [f"How much is {PARTS[part]}? Order {i}.", f"{name} here. Price for {PARTS[part]}, please, order {i}.", f"Do you have {PARTS[part]}, and what does it cost? Order {i}."][i % 3]
    answer = f"Morning {name}! {PARTS[part]} is ${THEN[part]} a length, and all {i + 1} are in stock."
    return {"customer": name, "question": question, "answer": answer, "row": {"part": PARTS[part], "price": TODAY[part]}, "corrected": i % 10 == 3}


def hidden(text):
    return re.sub(r"\$\d+", "$", text)


def pair(quote):
    """What an example should be, but for its price."""
    name, row = quote["customer"], {**quote["row"], "price": 0}
    return hidden(prompt_for(without_name(quote["question"], name), row)), hidden(without_name(quote["answer"], name))


quotes = [old_quote(i) for i in range(50)]
good = [q for q in quotes if not q["corrected"]]
before = copy.deepcopy(quotes)
train, kept = prepare(quotes)
examples = [*train, *kept]
check("45 of the 50 quotes weren't corrected, so there are this many examples", len(examples), 45)
check("nine tenths to train on, and the rest kept back", (len(train), len(kept)), (40, 5))
check("your old quotes are as they were", quotes == before, True)
check("customers' names in the prompts and answers", [name for name in NAMES if any(name in e["prompt"] or name in e["answer"] for e in examples)], [])
check("each answer has one price", {len(prices_in(e["answer"])) for e in examples}, {1})
prompts = [pair(q)[0] for q in good]
check("prompts that the model would never get at work", [hidden(e["prompt"]) for e in examples if hidden(e["prompt"]) not in prompts][:1], [])
check("each prompt has its own answer, and all the good quotes are there", sorted((hidden(e["prompt"]), hidden(e["answer"])) for e in examples) == sorted(map(pair, good)), True)
check("examples where the row says one price, and the answer another", sum(prices_in(e["prompt"]) != prices_in(e["answer"]) for e in examples), 0)
prices = {part: [int(p[1:]) for e in examples if part in e["prompt"] for p in prices_in(e["answer"])] for part in PARTS}
check("the prices are from 5 to 500", all(5 <= p <= 500 for some in prices.values() for p in some), True)
check("parts that have the same price again and again", [part for part, some in prices.items() if len(set(some)) < len(some) - 2], [])
check("the same quotes are kept back every time", prepare(copy.deepcopy(quotes))[1] == kept, True)
check("and they aren't only the newest ones", sorted(hidden(e["prompt"]) for e in kept) == sorted(prompts[-5:]), False)

# ---- Two models at a time ----
tests = [{"question": f"What does {PARTS[i % 5]} cost? Request {i}.", "row": {"part": PARTS[i % 5], "price": THEN[i % 5]}} for i in range(40)]


def model(style=100, says=lambda part, price: f"${price} a length", extra=""):
    """It's in house style in this share of its answers. `says` is what it makes of the row."""
    def ask(prompt):
        part, price = re.search(r"today: (.+), \$(\d+) a", prompt).groups()
        number = int(re.search(r"Request (\d+)", prompt)[1])
        hello = "Morning" if number * 100 < style * 40 else "I hope this finds you well"
        return f"{hello}! {part} is {says(part, int(price))}{extra}, in stock."
    return ask


JUNE = dict(zip(PARTS, THEN))
today = model(style=85)
check("the old model is in house style 85 times in 100, the new one 95, and it reads the row", better(today, model(style=95), tests), True)
check("60 against 30 isn't good, but it's better", better(model(style=30), model(style=60), tests), True)
check("the old one is bad with prices, and the new one isn't", better(model(style=85, says=lambda part, price: "$1"), model(style=90), tests), True)
check("the new one has 95, and the old one 100", better(model(style=100), model(style=95), tests), False)
check("they have the same", better(model(style=95), model(style=95), tests), False)
check("the new one always says June's price", better(today, model(says=lambda part, price: f"${JUNE[part]}"), tests), False)
check("it goes by memory for a single part", better(today, model(says=lambda part, price: "$6" if part == "28mm elbow" else f"${price}"), tests), False)
check("it gets one real price wrong, and all others right", better(today, model(says=lambda part, price: "$13" if price == 14 else f"${price}"), tests), False)
check("it leaves the price out", better(today, model(says=lambda part, price: "priced on request"), tests), False)
check("it gives the right price, and an old one as well", better(today, model(extra=" (it was $14 in June)"), tests), False)
