# Exercise 19.3: Only what the customer said (about 20 minutes)
#
# Write the check that stands between the model and the notes. After a call, the model
# proposes some notes, and each looks like this: `{"about": "modem", "value": "hall",
# "quote": "it's in the hall"}`.
#
# `keep(proposed, call)` returns the ones that may be saved. A note may be saved if
#
# - its subject is in `SUBJECTS`,
# - its quote is in something that the customer said, and all of it in one turn,
# - its value is in its quote, and neither of them is empty.
#
# Upper and lower case don't matter, and neither do commas, spaces or line breaks. Only
# whole words count: there's no "hall" in "shall". `tidy` does all of that for you, if you
# use it on both sides.
#
# For each one that you keep, return `{"customer": …, "about": …, "value": …, "quote": …,
# "day": …}`. The customer and the day come from `call`, whatever the model says. Keep
# them in the order that they came in.

import re

SUBJECTS = {"language", "modem", "visits"}


def tidy(words: str) -> str:
    """"In  the Hall." becomes " in the hall "."""
    found = re.findall(r"\w+", words.lower())
    return f" {' '.join(found)} "


def keep(proposed: list[dict], call: dict) -> list[dict]:
    """call has "customer", "day" and "turns", and each turn
    is a pair: who spoke, and what they said."""
    said = [tidy(words) for who, words in call["turns"]
            if who == "customer"]
    kept = []
    for note in proposed:
        value, quote = tidy(note["value"]), tidy(note["quote"])
        if note["about"] not in SUBJECTS:
            continue
        if not value.strip() or value not in quote:
            continue
        if not any(quote in words for words in said):
            continue
        kept.append({
            "customer": call["customer"],
            "about": note["about"],
            "value": note["value"],
            "quote": note["quote"],
            "day": call["day"],
        })
    return kept


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def propose(about, value, quote, **more):
    return {"about": about, "value": value, "quote": quote, **more}


def values(proposed):
    return [note["value"] for note in keep(proposed, call)]


call = {"customer": 4417, "day": "2026-05-11", "turns": [
    ("assistant", "Your modem is in the basement, and you're on Basic. Is that right?"),
    ("customer", "No, it's in   the Hall.\nWe moved in May."),
    ("assistant", "Thank you. Shall we visit in the morning?"),
    ("customer", "I'm on Pro. Only after five, please."),
    ("customer", "..."),
]}
good = propose("modem", "hall", "it's in the hall")
check("what the customer said", keep([good], call), [{"customer": 4417, "about": "modem", "value": "hall", "quote": "it's in the hall", "day": "2026-05-11"}])
check("what the assistant said", values([propose("modem", "basement", "your modem is in the basement")]), [])
check("a quote that's made up", values([propose("modem", "garage", "it's in the garage")]), [])
check("a real quote, with another value", values([propose("modem", "garage", "it's in the hall")]), [])
check("the value was said, and the quote wasn't", values([propose("modem", "hall", "the hall is fine")]), [])
check("a quote put together from two turns", values([propose("visits", "after five", "we moved in may. i'm on pro. only after five")]), [])
check("a subject that billing owns", values([propose("plan", "Pro", "I'm on Pro")]), [])
check("no value", values([propose("modem", "", "it's in the hall")]), [])
check("only a space", values([propose("modem", " ", "it's in the hall")]), [])
check("no quote", values([propose("modem", "hall", "")]), [])
check("neither of them, and a customer who said nothing for a moment", values([propose("modem", " ", " ")]), [])
shall = {"customer": 9020, "day": "2026-05-12", "turns": [("customer", "Shall I ring back?")]}
check("there's a hall in shall", keep([propose("modem", "hall", "shall I ring back")], shall), [])
check("and half a word isn't a quote", keep([propose("modem", "hall", "hall I ring back")], shall), [])
check("the model adds another customer, another day, and how sure it is", keep([propose("modem", "hall", "in the hall", customer=9020, day="2027-01-01", sure=0.99)], call), [{"customer": 4417, "about": "modem", "value": "hall", "quote": "in the hall", "day": "2026-05-11"}])
check("some good and some bad, in order", values([propose("visits", "after five", "only after FIVE"), propose("modem", "basement", "in the basement"), good]), ["after five", "hall"])
check("nothing proposed", values([]), [])
quiet = {"customer": 9020, "day": "2026-05-12", "turns": [("assistant", "Your modem is in the hall.")]}
check("a customer who said nothing", keep([propose("modem", "hall", "in the hall")], quiet), [])
