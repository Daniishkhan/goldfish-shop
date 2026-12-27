# Exercise 55.5: Your own table (about 35 minutes)
#
# Write the table that tells you what to work on, from every posting that you want. Then
# put yourself in it.
#
# `table(postings, stories)` gets a list of postings, each of which is a list of asks, and
# your stories, which look like the ones in exercise 4. Return a list of rows, `(ask,
# how_many, state)`:
#
# - `ask` in lower case, without spaces at its ends, and by the name in `SAME` if it's
#   in there. So `"Evaluation"` and `"evals"` are one row. A story's asks need the same
#   treatment.
# - `how_many`: how many postings have it. A posting that names it twice still counts
#   once.
# - `state`: `"ready"` if at least one story for it has a `number` and a `source`.
#   `"thin"` if there are stories, and none of them has both. `"nothing"` if there's no
#   story.
#
# Every row that isn't `"ready"` comes before every row that is. Within each half, the
# most wanted come first, and equal ones go by the alphabet.
#
# When it passes, open three postings that you'd apply to today, write down their asks and
# your stories, and print your own table.

SAME = {
    "evaluation": "evals",
    "llm evaluation": "evals",
    "hitl": "human approval",
}


def table(postings, stories):
    def tidy(ask):
        ask = ask.strip().lower()
        return SAME.get(ask, ask)

    count = {}
    for posting in postings:
        for ask in {tidy(a) for a in posting}:
            count[ask] = count.get(ask, 0) + 1

    def state(ask):
        mine = [s for s in stories
                if ask in [tidy(a) for a in s["asks"]]]
        if any(s["number"] and s["source"] for s in mine):
            return "ready"
        return "thin" if mine else "nothing"

    rows = [(ask, n, state(ask)) for ask, n in count.items()]
    return sorted(rows, key=lambda row: (
        row[2] == "ready", -row[1], row[0]))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def story(asks, number="", source=""):
    return {"asks": asks, "text": "…", "number": number, "source": source}


check("no postings, no rows", table([], [story(["evals"])]), [])
check("one posting and no stories", table([["agents"]], []), [("agents", 1, "nothing")])
check("two names for one thing", table([["Evaluation", "evals "], ["LLM evaluation"]], []), [("evals", 2, "nothing")])
check("a story can use the other name too", table([["evals"]], [story([" Evaluation"], "60", "the test file")]), [("evals", 1, "ready")])
check("a number, and no idea where it came from", table([["evals"]], [story(["evals"], number="60")]), [("evals", 1, "thin")])
check("a source without a number", table([["evals"]], [story(["evals"], source="a report")]), [("evals", 1, "thin")])
check("two halves in two stories don't make a whole", table([["evals"]], [story(["evals"], number="60"), story(["evals"], source="a report")]), [("evals", 1, "thin")])
check("one ready story is enough", table([["evals"]], [story(["evals"]), story(["evals"], "60", "a file")]), [("evals", 1, "ready")])
postings = [
    ["Python", "agents", "HITL", "evaluation"],
    ["python", "retrieval", "human approval", "agents"],
    ["Python", "evals", "kafka", "agents", "retrieval"],
    ["python", "human approval", "arabic"],
]
stories = [
    story(["python"], "8 years", "my CV"),
    story(["evals", "agents"], "60 questions", "the test file"),
    story(["hitl"], "a manager approves over $50"),
]
rows = [
    ("human approval", 3, "thin"), ("retrieval", 2, "nothing"), ("arabic", 1, "nothing"), ("kafka", 1, "nothing"),
    ("python", 4, "ready"), ("agents", 3, "ready"), ("evals", 2, "ready"),
]
check("four postings: what to work on comes first", table(postings, stories), rows)
check("the order that you found them in doesn't matter", table(postings[::-1], stories[::-1]), rows)
check("and your lists are left as they were", postings[0], ["Python", "agents", "HITL", "evaluation"])
