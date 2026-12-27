# Exercise 59.2: Find the bug first (about 20 minutes)
#
# The model's answer arrives in pieces, and the page should show as much of it as there
# is. `so_far(text)` gets JSON that was cut off somewhere, and returns the value up to
# there. It's for looking at, and never for acting on.
#
# It has two bugs, and both of them show the reader something that isn't true or hide
# something that is. Find an input for each *before you change a line*. Cutting `whole` in
# every possible place is a good way to look for them.
#
# - Text that was cut is shown as far as it goes: `{"to": "An` gives `{"to": "An"}`. If
#   the cut is inside an escape like `\n` or `\u00e9`, leave out that one character.
# - A number at the very end may not be all there, so leave it out. `{"n": 41` gives
#   `{}`, and `{"n": 41,` gives `{"n": 41}`. A list works the same way: `[7, 41` gives
#   `[7]`.
# - If the name of a field is cut, or its value hasn't begun, leave the field out.
# - If there's nothing to show yet, return `None`.

import json
import re


def so_far(text):
    closers, inside, escaped = [], False, False
    for char in text:
        if escaped:
            escaped = False
        elif inside and char == "\\":
            escaped = True
        elif char == '"':
            inside = not inside
        elif not inside and char in "{[":
            closers.append("}" if char == "{" else "]")
        elif not inside and char in "}]":
            closers.pop()
    if not inside:
        text = re.sub(r"-?\d[\d.eE+-]*$", "", text)
    end = "".join(reversed(closers))
    while text:  # close it, and if that's no good, cut one more
        for quote in ('"', "") if inside else ("",):
            try:
                return json.loads(text + quote + end)
            except ValueError:
                pass
        text = text[:-1]
    return None


whole = r'{"to": "An \"old\" caf\u00e9", "n": 4100, "ok": true}'
for cut in (12, 20, 42, len(whole)):
    print(whole[:cut], "->", so_far(whole[:cut]))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("text that was cut", so_far('{"to": "An'), {"to": "An"})
check("a quote inside the text", so_far(r'{"to": "An \"old'), {"to": 'An "old'})
check("a quote, and then a bracket", so_far(r'{"to": "a \" {[", "ok": tr'), {"to": 'a " {['})
check("a list that comes after a quote like that", so_far(r'{"to": "a \"b\"", "in": [80, {"x": "y'), {"to": 'a "b"', "in": [80, {"x": "y"}]})
check("a backslash at the end of the text", so_far('{"path": "C:\\\\", "to": "An'), {"path": "C:\\", "to": "An"})
check("cut inside an escape", [so_far(r'{"to": "An' + tail) for tail in ("\\", r"\u", r"\u00", r"\u00e")], [{"to": "An"}] * 4)
check("a number that may not be finished", so_far('{"n": 41'), {})
check("a number that is", so_far('{"n": 41,'), {"n": 41})
check("the last number in a list", so_far('[7, -41'), [7])
check("a number like 4.1e3, cut anywhere", [so_far('{"a": 1, "n": 4.1e+3'[:cut]) for cut in range(15, 21)], [{"a": 1}] * 6)
check("digits inside a text are only text", so_far('{"to": "room 41'), {"to": "room 41"})
check("a true at the end is all there", so_far('{"ok": true'), {"ok": True})
check("a field with half a name", so_far('{"a": 1, "am'), {"a": 1})
check("a field with no value yet", so_far('{"a": 1, "am":'), {"a": 1})
check("lists in objects in lists", so_far('[{"a": [1, {"b": "x'), [{"a": [1, {"b": "x"}]}])
check("nothing to show", (so_far(""), so_far("tr")), (None, None))


def fits(part, all_of_it):
    """Is this something that you'd see on the way to the whole value?"""
    if isinstance(all_of_it, str):
        return isinstance(part, str) and all_of_it.startswith(part)
    if isinstance(all_of_it, dict):
        return isinstance(part, dict) and all(k in all_of_it and fits(v, all_of_it[k]) for k, v in part.items())
    if isinstance(all_of_it, list):
        return isinstance(part, list) and len(part) <= len(all_of_it) and all(map(fits, part, all_of_it))
    return part == all_of_it and type(part) is type(all_of_it)


big = json.dumps({"to": 'She said "no" \\ caf\u00e9 {[', "sums": [4100, -2.5e-07, [80, "x"]], "ok": True, "none": None, "in": {"n": 41}})
wrong = [big[:cut] for cut in range(2, len(big)) if not fits(so_far(big[:cut]), json.loads(big))]
check("a long one, cut in every place: cuts that show something untrue", wrong[:1], [])
check("and in one piece", so_far(big), json.loads(big))
