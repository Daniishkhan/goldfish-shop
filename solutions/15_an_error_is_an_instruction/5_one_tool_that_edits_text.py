# Exercise 15.5: One tool that edits text (about 45 minutes)
#
# A coding agent's most used tool. `edit(text, old, new)` replaces `old` with `new` if it
# can only mean one place. It returns a dict:
#
# - `text`: the text afterwards. If nothing was changed, it's exactly the text that came
#   in.
# - `changed`: `True` or `False`
# - `lines`: a list of line numbers, counted from 1
# - `say`: the message for the model. Every number in `lines` is in it.
#
# The cases, in this order:
#
# - `old` is empty, or the same as `new`: nothing is changed, and `lines` is empty.
# - `old` is in the text once: replace it. Leave every other character as it was, tabs
#   and line endings included. `lines` has the line where `old` started. `say` has `new`
#   in it.
# - It's there more than once: nothing is changed. `lines` has each line where it
#   starts, even if two of them overlap. A line is listed once.
# - It isn't there: nothing is changed. Maybe the model got the spaces wrong. So compare
#   whole lines, without the spaces and tabs at either end of each. `lines` has every line
#   where `old` would then fit. If there's none, it's empty.
#
# Whenever nothing was changed, `say` starts with "Nothing was changed".


def edit(text: str, old: str, new: str) -> dict:
    def answer(after, lines, say):
        if after == text:
            say = "Nothing was changed. " + say
        where = ", ".join(map(str, lines))
        return {"text": after, "changed": after != text,
                "lines": lines, "say": say.format(where=where)}

    if not old:
        return answer(text, [], "`old` is empty.")
    if old == new:
        return answer(text, [], "`old` and `new` are the same.")

    places, at = [], text.find(old)
    while at >= 0:
        places.append(at)
        at = text.find(old, at + 1)
    lines = sorted({text.count("\n", 0, at) + 1 for at in places})
    if len(places) == 1:
        at = places[0]
        after = text[:at] + new + text[at + len(old):]
        done = answer(after, lines, "Edited line {where}: ")
        done["say"] += new or "(nothing, it was deleted)"
        return done
    if places:
        return answer(text, lines, (
            "It's there more than once, from line {where}. "
            "Send more of the lines around the one you mean."))

    have = [line.strip() for line in text.split("\n")]
    want = [line.strip() for line in old.split("\n")]
    near = [i + 1 for i in range(len(have) - len(want) + 1)
            if have[i:i + len(want)] == want]
    if near:
        return answer(text, near, (
            "Line {where} differs only in its spaces. Copy it "
            "exactly."))
    return answer(text, [], "It isn't there. Read the file again.")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def look(result, *keys):
    result = result if isinstance(result, dict) else {}
    return {key: result.get(key, "missing") for key in keys}


def refused(text, old, new, lines):
    """Nothing may change, and the message has to say so."""
    got = edit(text, old, new)
    check("  nothing changed, and these lines", look(got, "text", "changed", "lines"), {"text": text, "changed": False, "lines": lines})
    check("  it says so first", str(got.get("say"))[:19], "Nothing was changed")
    check("  and gives the line numbers", [n for n in lines if str(n) not in got["say"]], [])


def edited(text, old, new, after, line):
    got = edit(text, old, new)
    check("  the text, and the line", look(got, "text", "changed", "lines"), {"text": after, "changed": True, "lines": [line]})
    check("  the message has the line and the new text", str(line) in got["say"] and new in got["say"] and not got["say"].startswith("Nothing"), True)


CODE = "def total(items):\n    t = 0\n    for i in items:\n        t += i.price\n    return t\n"
print("one place:")
edited(CODE, "i.price", "i.price * i.count", CODE.replace("i.price", "i.price * i.count"), 4)
print("two lines, one place:")
edited(CODE, "t = 0\n    for i in items:", "t = 0\n    for i in reversed(items):", CODE.replace("in items", "in reversed(items)"), 2)
print("curly braces in the new text:")
edited(CODE, "return t", "return {t}", CODE.replace("return t", "return {t}"), 5)
print("deleting:")
edited(CODE, "    t = 0\n", "", CODE.replace("    t = 0\n", ""), 2)
MAKE = "build:\n\tgo build\n\ntest:\n\tgo test\n"
print("a Makefile, with tabs:")
edited(MAKE, "go build", "go build -v", "build:\n\tgo build -v\n\ntest:\n\tgo test\n", 2)
print("Windows line endings, and spaces at the end:")
edited("a = 1  \r\nb = 2\r\nc = 3\t\r\n", "b = 2", "b = 5", "a = 1  \r\nb = 5\r\nc = 3\t\r\n", 2)
print("the new text has the old one in it:")
edited("x = 1", "x", "xx", "xx = 1", 1)

print("nothing to look for:")
refused(CODE, "", "hello", [])
print("nothing to change:")
refused(CODE, "return t", "return t", [])
print("nothing to change, and it isn't there either:")
refused(CODE, "zebra", "zebra", [])
print("in three places:")
refused("ok\nx = 1\ny = 2\nx = 1\nz = 3\nx = 1\n", "x = 1", "x = 9", [2, 4, 6])
print("two lines, in two places:")
refused("ok\na\nb\nc\na\nb\n", "a\nb", "z", [2, 5])
print("two that overlap:")
refused("a\nb\na\nb\na\n", "a\nb\na", "z", [1, 3])
print("twice on the same line:")
refused("one\nx = x + 1\n", "x", "y", [2])
print("the spaces are wrong:")
refused(CODE, "t += i.price\nreturn t", "return 0", [4])
print("the spaces are wrong, and it would fit twice:")
refused("if a:\n    go()\nif b:\n\tgo()\n", "  go()  ", "stop()", [2, 4])
print("a piece of a line isn't a whole line:")
refused("a  = 1\n", "a = 1", "a = 2", [])
refused("\tvalue = 10\n", "    value = 1", "value = 2", [])
print("it isn't there at all:")
refused(CODE, "zebra", "horse", [])
