# Exercise 20.5: Cut a real document (about 40 minutes)
#
# `paragraphs` from this chapter was enough for short policies. Real ones have lists that
# mean nothing without the line above them, and paragraphs that are far too long. Write
# `cut(text, most)`, which gives back a list of pieces, in order. Each is `{"path":
# "Refund policy > Money back", "text": "…"}`.
#
# - A *heading* is a line that starts with one or more `#` and a space. It isn't in any
#   `text`, and it's in the `path` of everything below it, until a heading of the same or
#   a higher level. (`##` is higher than `###`.) If a level was left out, so that `###`
#   comes straight after `#`, the path has those two and no gap. Text before the first
#   heading has the path `""`.
# - *Blocks* are separated by blank lines or headings. A block can have several lines,
#   and its `text` keeps them as they are, with `"\n"` between them.
# - A block that ends with `:` belongs to the one after it, if there's no heading in
#   between. Join the two with `"\n"`, and treat them as one block. If that one ends with
#   `:` as well, it goes on.
# - A block of more than `most` words is *cut between sentences*. Each piece takes as
#   many whole sentences as fit in `most` words. A sentence ends with `.`, `!` or `?` and
#   then a space or a new line. That space or new line goes when you cut there, and
#   otherwise it stays. One sentence that's longer than `most` is a piece by itself. Never
#   cut a sentence.
#
# Count words with `len(text.split())`.

import re


def cut(text: str, most: int = 200) -> list[dict]:
    pieces, path, block = [], [], []

    def close():
        if block:
            for part in fit("\n".join(block), most):
                titles = " > ".join(title for _, title in path)
                pieces.append({"path": titles, "text": part})
        block.clear()

    for line in text.splitlines():
        heading = re.match(r"(#+) +(.+)", line)
        if heading:
            close()
            level = len(heading[1])
            path[:] = [p for p in path if p[0] < level]
            path.append((level, heading[2].strip()))
        elif line.strip():
            block.append(line)
        elif block and not block[-1].rstrip().endswith(":"):
            close()
    close()
    return pieces


def fit(block: str, most: int) -> list[str]:
    """Whole sentences, as many as fit in each part."""
    parts = []
    for sentence in re.split(r"(?<=[.!?])(?=\s)", block):
        longer = parts[-1] + sentence if parts else ""
        if parts and len(longer.split()) <= most:
            parts[-1] = longer
        else:
            parts.append(sentence.strip())
    return parts


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def tried(text, most=200):
    try:
        return [(piece["path"], piece["text"]) for piece in cut(text, most)]
    except Exception as error:
        return f"{type(error).__name__}: {error}"


check("nothing to cut", tried(""), [])
check("one block, no heading", tried("We open at ten."), [("", "We open at ten.")])
check("two blocks, with blank lines around them", tried("\n\nOne.\n\n\nTwo.\n"), [("", "One."), ("", "Two.")])
check("a block with two lines", tried("One\ntwo.\n\nThree."), [("", "One\ntwo."), ("", "Three.")])

tree = """# Refunds
All of it.
## Phones
In the box.
### Used
Half.
## Plans
Within 30 days.
# Shops
Open at ten."""
check("headings inside headings", tried(tree), [
    ("Refunds", "All of it."), ("Refunds > Phones", "In the box."), ("Refunds > Phones > Used", "Half."),
    ("Refunds > Plans", "Within 30 days."), ("Shops", "Open at ten."),
])
check("a level was left out, and then comes the one between", tried("# A\n### C\nx\n### D\ny\n## B\nz"), [("A > C", "x"), ("A > D", "y"), ("A > B", "z")])
check("a number sign that isn't a heading", tried("Call us:\n#1 is sales."), [("", "Call us:\n#1 is sales.")])

listed = """# Refunds
You get nothing back for:

- annual plans
- gift cards

Ask in a shop."""
check("a list stays with the line above it", tried(listed), [("Refunds", "You get nothing back for:\n- annual plans\n- gift cards"), ("Refunds", "Ask in a shop.")])
check("a colon, and then a heading", tried("See also:\n# Shops\nOpen."), [("", "See also:"), ("Shops", "Open.")])
check("a colon at the very end", tried("# A\nAs follows:\n\n"), [("A", "As follows:")])
check("one colon after another", tried("Rules:\n\nFor phones:\n\nIn the box.\n\nBye."), [("", "Rules:\nFor phones:\nIn the box."), ("", "Bye.")])

five = "One two three. Four five six! Seven eight? Nine ten eleven twelve. Last one."
check("at most 6 words", tried("# A\n" + five, 6), [("A", "One two three. Four five six!"), ("A", "Seven eight? Nine ten eleven twelve."), ("A", "Last one.")])
check("at most 5 words", tried(five, 5), [("", "One two three."), ("", "Four five six! Seven eight?"), ("", "Nine ten eleven twelve."), ("", "Last one.")])
check("exactly as many as it may have", tried(five, 14), [("", five)])
check("a sentence that's too long stays whole", tried("Hi. This one has six words. Bye.", 3), [("", "Hi."), ("", "This one has six words."), ("", "Bye.")])
check("a full stop inside a number isn't the end", tried("It costs 2.50 a day. Or 9.99 a week.", 5), [("", "It costs 2.50 a day."), ("", "Or 9.99 a week.")])
check("even when the sentence is too long", tried("It costs 2.50 a day.", 3), [("", "It costs 2.50 a day.")])
check("new lines between sentences", tried("One two.\nThree four.\nFive six.", 4), [("", "One two.\nThree four."), ("", "Five six.")])
check("two short blocks aren't joined", tried("One.\n\nTwo.", 50), [("", "One."), ("", "Two.")])

policy = "# Policy\n" + "\n\n".join(" ".join(f"Rule {i} has part {j}, except on day {j}." for j in range(i % 9 + 1)) for i in range(40))
pieces = cut(policy, 30)
check("40 rules: no words are lost or doubled", " ".join(p["text"] for p in pieces).split(), policy.split()[2:])
check("no piece is over the limit", [p["text"] for p in pieces if len(p["text"].split()) > 30], [])
check("every piece ends where a sentence ends", all(p["text"].endswith(".") for p in pieces), True)
