# Exercise 55.4: Fix the pull request (about 30 minutes)
#
# This is the script from "Read this code". It works on the three postings that it was
# tried on.
#
# A posting looks like this: `{"asks": [...], "rounds": {"values": ["mentoring"]}, "visa":
# None}`. `visa` is `"yes"`, `"no"`, something vaguer, or `None`, and this engineer needs
# one. A story looks like this: `{"asks": ["evals"], "text": "…", "number": "60
# questions", "source": "the test file"}`, and its `asks` were written down by a person.
#
# These are ready below the line. `state(story)` gives you `"ready"` or `"thin"`.
# `polish(text)` stands in for a model, and gives back a smoother text. `made_up(draft,
# notes)` gives you the set of numbers in the draft that aren't in the notes.
#
# Return the same four things, and make them right:
#
# - `say`: for each ask, the text of the first story that has that ask and is ready. Use
#   the polished text, unless it has a made-up number in it. Then use your own. An ask
#   without a ready story isn't in there.
# - `work_on`: the round with the smallest share of its asks in `say`. If two are equal,
#   the first one.
# - `ask`: `["visa"]` if the posting gives neither a `"yes"` nor a `"no"`. Otherwise
#   it's empty.
# - `apply`: at least half of the asks are in `say`, and the posting doesn't say `"no"`
#   to a visa.


def plan(posting, stories):
    """What to say, what to work on, and to apply or not."""
    say = {}
    for ask in posting["asks"]:
        for story in stories:
            if ask in story["asks"] and state(story) == "ready":
                notes = story["text"]
                draft = polish(notes)
                false = made_up(draft, notes)
                say[ask] = notes if false else draft
                break

    ready = {}
    for name, asks in posting["rounds"].items():
        have = [a for a in asks if a in say]
        ready[name] = len(have) / len(asks)
    work_on = min(ready, key=ready.get)

    visa = posting.get("visa")
    enough = len(say) / len(posting["asks"]) >= 0.5
    return {
        "say": say,
        "work_on": work_on,
        "ask": [] if visa in ("yes", "no") else ["visa"],
        "apply": enough and visa != "no",
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import re

invents = set()  # texts that the stand-in adds a number to


def state(story):
    """Is there a number in it, and do you know where it came from?"""
    return "ready" if story.get("number") and story.get("source") else "thin"


def polish(text):
    """A stand-in for a model that makes your story sound better."""
    return f"I'm proud of this one: {text}" + (" It saved 40%." if text in invents else "")


def made_up(draft, notes):
    """The numbers in the draft that aren't in your notes."""
    def numbers(text):
        return set(re.findall(r"\d+(?:[.,]\d+)*%?", text))
    return numbers(draft) - numbers(notes)


def story(asks, text, number="1", source="my notes"):
    return {"asks": asks, "text": text, "number": number, "source": source}


vendors = story(["buying"], "I led the evals of 3 payment vendors.")
refunds = story(["evals", "agents"], "60 marked questions stopped a bad prompt.")
keys = story(["retries"], "Card payments that count once, 2 million a month.")
grew = story(["mentoring"], "I helped 2 engineers become seniors.")
vague = story(["evals"], "We tested it carefully.", number="")
unsure = story(["evals"], "Quality went up by 30.", source="")


def posting(rounds, visa="yes"):
    return {"asks": [a for asks in rounds.values() for a in asks], "rounds": rounds, "visa": visa}


def proud(s):
    return polish(s["text"])


full = posting({"design": ["agents", "retries"], "manager": ["evals"], "values": ["mentoring"]})
everything = [vendors, refunds, keys, grew]
got = plan(full, everything)
check("every ask gets its own story", got["say"], {"agents": proud(refunds), "retries": proud(keys), "evals": proud(refunds), "mentoring": proud(grew)})
check("buying vendors isn't an eval", plan(full, [vendors, keys, grew])["say"], {"retries": proud(keys), "mentoring": proud(grew)})
check("a story without a number isn't ready", plan(full, [vague, keys, grew])["say"], {"retries": proud(keys), "mentoring": proud(grew)})
check("or one whose number comes from nowhere", plan(full, [unsure, keys, grew])["say"], {"retries": proud(keys), "mentoring": proud(grew)})
check("a thin story doesn't hide the ready one behind it", plan(full, [vague, *everything])["say"].get("evals"), proud(refunds))
second = story(["evals"], "80 marked contracts, in Arabic and English.")
check("if two are ready, it's the first", plan(full, [*everything, second])["say"].get("evals"), proud(refunds))

invents.add(refunds["text"])
got = plan(full, everything)
check("the model adds 40% to a story: say your own words", got["say"].get("evals"), refunds["text"])
check("and the other stories are still polished", got["say"].get("retries"), proud(keys))
invents.clear()

check("nothing for the manager: work on that round", plan(full, [keys, grew])["work_on"], "manager")
wide = posting({"values": ["mentoring"], "design": ["agents", "retries", "retrieval", "queues"], "manager": ["evals"]})
check("2 of 4 is less ready than 1 of 1", plan(wide, everything)["work_on"], "design")
check("if all are equal, it's the first", plan(full, everything)["work_on"], "design")

check("half of the asks is enough to apply", plan(full, [keys, grew])["apply"], True)
check("one in four isn't", plan(full, [grew])["apply"], False)
for visa, ask, go in (("yes", [], True), ("no", [], False), (None, ["visa"], True), ("where applicable", ["visa"], True)):
    got = plan(posting(full["rounds"], visa), everything)
    check(f"the posting says {visa!r} about a visa", (got["ask"], got["apply"]), (ask, go))
