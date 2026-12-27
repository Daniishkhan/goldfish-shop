# Exercise 51.3: Take the customer out, and leave the failure in (about 20 minutes)
#
# Write the two functions that turn a customer's numbers into stand-ins. They do account
# numbers, meter numbers and phone numbers. (Names are done elsewhere.)
#
# `stand_in(number, rng)` gives back a text of the same length. Each digit from 1 to 9 is
# replaced by one from 1 to 9 that `rng` chooses. Zeros and everything else stay as they
# are, so `"0048213"` could become `"0073946"`.
#
# `scrub(task, numbers, rng)` gives back a copy of the task with every one of `numbers`
# replaced by its stand-in, wherever it is: in the question, and in the keys and values of
# `lookup`. The task itself doesn't change.
#
# - The same number gets the same stand-in everywhere.
# - No two numbers get the same stand-in, and no stand-in is one of the real `numbers`.
# - One number can be part of another one. Then the longer one is replaced as a whole.
# - With no numbers, the copy says the same as the task.

import json
import re


def stand_in(number: str, rng) -> str:
    return "".join(
        rng.choice("123456789") if c in "123456789" else c
        for c in number)


def scrub(task: dict, numbers: list[str], rng) -> dict:
    fakes = {}
    for number in sorted(numbers, key=len, reverse=True):
        fake = stand_in(number, rng)
        while fake in numbers or fake in fakes.values():
            fake = stand_in(number, rng)
        fakes[number] = fake
    text = json.dumps(task, ensure_ascii=False)
    if fakes:
        any_of_them = "|".join(map(re.escape, fakes))
        text = re.sub(any_of_them, lambda m: fakes[m[0]], text)
    return json.loads(text)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy
import random


def shape(text):
    return "".join("9" if c in "123456789" else c for c in text)


got = [stand_in("0048213", random.Random(n)) for n in range(40)]
check("a stand-in keeps the shape: same length, same zeros", {shape(g) for g in got}, {"0099999"})
check("different dice, different stand-ins", len(set(got)) > 30, True)
check("the same dice, the same stand-in", stand_in("0048213", random.Random(7)) == stand_in("0048213", random.Random(7)), True)
check("the plus and the spaces stay", shape(stand_in("+44 20 7946 0958", random.Random(1))), "+99 90 9999 0999")

account, meter = "0048213", "0048213550"
task = {
    "question": f"Account {account}, meter {meter}. Why does {account} say $412?",
    "lookup": {account: "$412", f"meter {meter}": {"account": account, "city": "Zürich", "read": [1, 2]}},
    "must_say": "$412",
}
before = copy.deepcopy(task)
for seed in range(20):
    new = scrub(task, [account, meter], random.Random(seed))
    text = json.dumps(new, ensure_ascii=False)
    check("no real number is left", [n for n in (account, meter) if n in text], [])
    words = new["question"].replace(".", "").replace(",", "").split()
    fake, fake_meter = words[1], words[3]
    check("both stand-ins have the right shape", (shape(fake), shape(fake_meter)), ("0099999", "0099999990"))
    check("the same stand-in in the question both times", words[6], fake)
    check("the meter has a stand-in of its own, and not the account's with the end stuck on", fake_meter.startswith(fake), False)
    check("and in the keys and values of the lookup", new["lookup"], {fake: "$412", f"meter {fake_meter}": {"account": fake, "city": "Zürich", "read": [1, 2]}})
    check("the right answer hasn't changed", new["must_say"], "$412")
check("the task itself hasn't changed", task, before)

flats = {"question": "Flat 07, flat 04 or flat 02?", "lookup": {"07": "a", "04": "b", "02": "c"}, "must_say": "a"}
for seed in range(60):
    new = scrub(flats, ["07", "04", "02"], random.Random(seed))
    check("three numbers get three stand-ins", len(new["lookup"]), 3)
    check("and none of them is a real one", {"07", "04", "02"} & set(new["lookup"]), set())
    check("in the order that they were in", list(new["lookup"].values()), ["a", "b", "c"])
czech = {"question": "Dvořák here, at extension 0159.", "lookup": {"0159": "Dvořák"}, "must_say": "Dvořák"}
new = scrub(czech, ["0159"], random.Random(1))
check("a name with letters that aren't in English", (new["question"][:6], new["must_say"]), ("Dvořák", "Dvořák"))
check("no numbers, no change", scrub(task, [], random.Random(1)), before)
