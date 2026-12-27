# Exercise 60.5: What would a stranger doubt? (about 40 minutes)
#
# Write the check that you'll put your own CV through. `claims` is a list like `[{"text":
# "Built search that finds the right page for 34 of 40 questions", "source":
# "search-eval"}]`. `sources` says what backs them up: `{"search-eval": {"public": True,
# "role": "built", "numbers": [], "counts": [[34, 40]]}}`.
#
# `doubts(claims, sources)` returns a list with one entry for each claim, in the same
# order. An entry is a list of these words, in this order, and it's empty when a stranger
# has nothing to doubt:
#
# - `"no source"`: the claim's `source` is `None` or isn't in `sources`. Then that's the
#   only word.
# - `"not public"`: the source can't be opened by a stranger.
# - `"nothing to check"`: there's no number in the text.
# - `"number"`: a number in the text isn't in the source.
# - `"your part"`: the text has one of the words in `MINE`, in capitals or not, and the
#   source's `role` isn't `"built"`.
#
# About the numbers:
#
# - `1,200` is the same as `1200`, and `$0.40` is the same as `0.4`.
# - A digit that's joined to a letter, as in `v11`, `p95` or `40ms`, belongs to a name
#   and isn't a number.
# - The source has the numbers in `numbers`. It also has both numbers of each pair in
#   `counts`, and the percentage that the pair makes, rounded to a whole number: `[34,
#   40]` makes `85%`.
# - A percentage has to be a percentage in the source too. `85%` is there if a pair
#   makes it, or if `"85%"` is in `numbers`, as text. And `85` without the sign doesn't
#   match either of those.

MINE = {"built", "designed", "led", "owned", "wrote"}


def doubts(claims: list[dict], sources: dict) -> list[list]:
    return [doubt(c["text"], sources.get(c["source"]))
            for c in claims]


def numbers_in(text: str) -> set[str]:
    import re
    found = re.findall(
        r"(?<![\w.,])(\d[\d,]*(?:\.\d+)?)(%?)(?![^\W_])", text)
    return {plain(n) + sign for n, sign in found}


def plain(number) -> str:
    return f"{float(str(number).replace(',', '')):.10g}"


def known(source: dict) -> set[str]:
    all_of_them = set()
    for n in source["numbers"]:
        n = str(n)
        sign = "%" if n.endswith("%") else ""
        all_of_them.add(plain(n.rstrip("%")) + sign)
    for right, total in source["counts"]:
        share = round(100 * right / total)
        all_of_them |= {plain(right), plain(total),
                        plain(share) + "%"}
    return all_of_them


def doubt(text: str, source: dict | None) -> list[str]:
    if source is None:
        return ["no source"]
    said = numbers_in(text)
    words = {w.strip(".,;:()").lower() for w in text.split()}
    tests = [
        ("not public", not source["public"]),
        ("nothing to check", not said),
        ("number", bool(said - known(source))),
        ("your part",
         bool(words & MINE) and source["role"] != "built"),
    ]
    return [name for name, true in tests if true]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


SOURCES = {
    "search-eval": {"public": True, "role": "built", "numbers": [], "counts": [[34, 40]]},
    "queue": {"public": True, "role": "built", "numbers": [1200, 0.4, "12%"], "counts": []},
    "bank": {"public": False, "role": "helped", "numbers": [8000, 3], "counts": [[13, 15]]},
}


def one(text, source="search-eval"):
    found = doubts([{"text": text, "source": source}], SOURCES)
    return found[0] if len(found) == 1 else f"{len(found)} entries for one claim"


check("no claims, no doubts", doubts([], SOURCES), [])
check("a claim with its number", one("Built search that finds the right page for 34 of 40 questions"), [])
check("the same as a percentage", one("Search that's right 85% of the time."), [])
check("a better number than the source has", one("Finds the right page for 38 of 40 questions"), ["number"])
check("a percentage that no pair makes", one("Right 95% of the time"), ["number"])
check("85 without the sign", one("Answered 85 questions"), ["number"])
check("34% isn't 34", one("Cut the cost by 34%"), ["number"])
check("adjectives only", one("Built a fast and reliable search"), ["nothing to check"])
check("names with digits in them", one("Moved from v11 to v12, with p95 under 40ms"), ["nothing to check"])
check("a name and a number", one("With v11, 34 right"), [])
check("no source", one("Built a thing for 34 people", None), ["no source"])
check("a source that isn't there", one("Built a fast thing", "my-memory"), ["no source"])
check("1,200 is 1200", one("A queue that reads 1,200 files a minute", "queue"), [])
check("$0.40 is 0.4", one("Each file costs $0.40, and it was 12% dearer", "queue"), [])
check("12% is there, and 12 isn't", one("It took 12 days", "queue"), ["number"])
check("1,201 isn't", one("It reads 1,201 files a minute.", "queue"), ["number"])
check("a number at the end of a sentence", one("The files that it reads each minute: 1,200.", "queue"), [])
check("in brackets", one("Reads files quickly (1,200 a minute)", "queue"), [])
check("you helped, and you say so", one("Helped to move 8,000 users", "bank"), ["not public"])
check("you helped, and you say that you led", one("Led the move of 8,000 users", "bank"), ["not public", "your part"])
check("in the middle, before a comma", one("Designed, with two others, a move for 8,000 users", "bank"), ["not public", "your part"])
check("everything at once", one("I OWNED the move of 9,000 users", "bank"), ["not public", "number", "your part"])
check("adjectives, and not yours", one("Led a complex move", "bank"), ["not public", "nothing to check", "your part"])
check("a word that only contains one of yours", one("Unbuilt and misled: 8,000 users", "bank"), ["not public"])
check("13 of 15 is 87%", one("87% right", "bank"), ["not public"])
claims = [{"text": "34 right", "source": "search-eval"}, {"text": "Good", "source": None}, {"text": "38 right", "source": "search-eval"}]
check("several claims, in order", doubts(claims, SOURCES), [[], ["no source"], ["number"]])
