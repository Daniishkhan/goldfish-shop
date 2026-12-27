"""Answers to chapter 8's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 8 tries them all."""

# ---- Exercise 1
for n in (40, 97, 98, 121, 200, 0):
    wrong(1, f"{n} cases", ("CASES = 100", f"CASES = {n}"))
for n in (99, 120):
    right(1, f"{n} cases", ("CASES = 100", f"CASES = {n}"))
wrong(1, "changes the traffic", ("CASES = 100", "CASES = 40"), ("SHARE = 0.03", "SHARE = 0.08"))

# ---- Exercise 2
LAW, ILL, FLEX, BASIC, ELSE = ("We cancelled the flight: refund. The law says so.\n", "Passenger who is ill: person.\n", "Flex ticket: refund.\n", "Basic ticket: no refund.\n", "Anything else: person.\n")


def lines(*these):
    return 'PROMPT = """\nYou answer refund requests for an airline.\nStop at the first line that fits.\n\n' + "".join(these) + '"""\n'


wrong(2, "no way out", whole=lines(LAW, ILL, FLEX, BASIC))
wrong(2, "ill before cancelled", whole=lines(ILL, LAW, FLEX, BASIC, ELSE))
wrong(2, "ill after Flex", whole=lines(LAW, FLEX, ILL, BASIC, ELSE))
wrong(2, "ill last but one", whole=lines(LAW, FLEX, BASIC, ILL, ELSE))
wrong(2, "Basic first", whole=lines(BASIC, LAW, ILL, FLEX, ELSE))
wrong(2, "the way out first", whole=lines(ELSE, LAW, ILL, FLEX, BASIC))
wrong(2, "the way out says no", whole=lines(LAW, ILL, FLEX, BASIC, "Anything else: no refund.\n"))
wrong(2, "ill still gets a no", whole=lines(LAW, "Passenger who is ill: no refund.\n", FLEX, BASIC, ELSE))
wrong(2, "no line for ill", whole=lines(LAW, FLEX, BASIC, ELSE))
wrong(2, "no line for Basic", whole=lines(LAW, ILL, FLEX, ELSE))
wrong(2, "only shouts", whole=lines("Basic ticket: no refund.\n", FLEX, "IMPORTANT!!! WE CANCELLED THE FLIGHT: REFUND!!!\n", ILL, ELSE))
wrong(2, "cancelled only for Basic", whole=lines("Basic ticket, and we cancelled: refund.\n", ILL, FLEX, BASIC, ELSE))
right(2, "Basic before Flex", whole=lines(LAW, ILL, BASIC, FLEX, ELSE))
right(2, "numbered, in lower case", whole=lines("1. we cancelled the flight: refund\n", "2. ill: person\n", "3. flex: refund\n", "4. basic: no refund\n", "5. anything else: person\n"))
right(2, "unless", whole=lines("Passenger who is ill, unless we cancelled: person.\n", "Basic ticket, unless we cancelled: no refund.\n", LAW, FLEX, ELSE))

# ---- Exercise 3
wrong(3, "not value", ("if values.get(gap) in (None, \"\")", "if not values.get(gap)"))
wrong(3, "only None", ('in (None, "")', "is None"))
wrong(3, "only what isn't there", ('if values.get(gap) in (None, "")', "if gap not in values"))
wrong(3, "names the first one only", ("', '.join(missing)", "missing[0]"))
wrong(3, "no escape", ("escape(message, quote=False)", "message"))
wrong(3, "escapes quotes too", (", quote=False", ""))
wrong(3, "no tags", ('f"<message>\\n{safe}\\n</message>"', "safe"))
wrong(3, "tags on the same line", ('f"<message>\\n{safe}\\n</message>"', 'f"<message>{safe}</message>"'))
wrong(3, "wraps first, so an empty message counts", ('    values = {**facts, "message": message}', '    values = {**facts, "message": f"<message>\\n{escape(message, quote=False)}\\n</message>"}'), ('    values["message"] = f"<message>\\n{safe}\\n</message>"\n', ""))
wrong(3, "changes the facts", ('values = {**facts, "message": message}', 'values = facts; values["message"] = message'))
wrong(3, "checks every fact", ("for gap in gaps\n", "for gap in values\n"))
wrong(3, "a KeyError", ("raise ValueError(", "raise KeyError("))
wrong(3, "replaces one after another", ("    return template.format(**values)", '    for gap in ["message", *sorted(gaps - {"message"})]:\n        template = template.replace("{" + gap + "}", str(values.get(gap)))\n    return template'))
wrong(3, "formats twice", ("return template.format(**values)", "return template.format(**values).format(**values)"))
right(3, "a regular expression", whole='''import re
from html import escape


def render(template, facts, message):
    said = f"<message>\\n{escape(message, quote=False)}\\n</message>" if message else None
    values = dict(facts, message=said)
    gaps = re.findall(r"{(\\w+)}", template)
    missing = [gap for gap in gaps if values.get(gap) is None or values[gap] == ""]
    if missing:
        raise ValueError("missing: " + " and ".join(missing))
    return re.sub(r"{(\\w+)}", lambda found: str(values[found[1]]), template)
''')
right(3, "a loop", whole='''from html import escape
from string import Formatter


def render(template, facts, message):
    values, missing = {}, []
    for _, gap, _, _ in Formatter().parse(template):
        if gap is None:
            continue
        value = message if gap == "message" else facts.get(gap)
        if value is None or value == "":
            missing.append(gap)
        values[gap] = value
    if missing:
        raise ValueError(missing)
    if "message" in values:
        values["message"] = "<message>\\n" + message.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") + "\\n</message>"
    return template.format_map(values)
''')

# ---- Exercise 4: each fault of the pull request, put back by itself
wrong(4, "two lines fit", ("Flight that we cancelled: refund. The law says so.\nFlex ticket: refund.\nBasic ticket: no refund.\n", "Basic ticket: no refund.\nFlex ticket: refund.\nFlight that we cancelled: refund.\n"))
wrong(4, "no way out", ("Anything else: person.\n", ""))
wrong(4, "the message isn't marked", ("words = quoted(message)", "words = message"))
wrong(4, "tags in the prompt, and no escape", ("words = quoted(message)", "words = message"), ('\n{message}"""', '\n<message>\n{message}\n</message>"""'))
wrong(4, "tags twice", ('\n{message}"""', '\n<message>\n{message}\n</message>"""'), ("words = quoted(message)", "words = quoted(quoted(message))"))
wrong(4, "format in place of render", ("render(PROMPT, ", "PROMPT.format("))
wrong(4, "a default for the fare", ('"fare": booking.get("fare")', '"fare": booking.get("fare") or "Basic"'))
wrong(4, "whatever isn't a no is paid", ("    if said != due(booking):\n        desk.person(id, f\"the model says {said!r}\")\n    elif said == \"refund\":\n        desk.pay(id, booking[\"price\"])\n    else:\n        desk.refuse(id)", "    if said == \"no refund\":\n        desk.refuse(id)\n    else:\n        desk.pay(id, booking[\"price\"])"))
wrong(4, "the model has the last word", ("if said != due(booking):", 'if said not in ("refund", "no refund"):'))
wrong(4, "only payments are compared", ("if said != due(booking):", 'if said not in ("refund", "no refund") or said == "refund" != due(booking):'))
wrong(4, "looks for the word", ("said = model.ask(prompt)", 'said = model.ask(prompt)\n    said = "no refund" if "no refund" in said.lower() else "refund" if "refund" in said.lower() else said'))
wrong(4, "the code decides, and doesn't ask", ("said = model.ask(prompt)", "said = due(booking)"))
wrong(4, "the version is typed by hand", ("version_of(PROMPT)", '"v10"'))
wrong(4, "the version of what was sent", ("version_of(PROMPT)", "version_of(prompt)"))
wrong(4, "no facts in the log", (", version_of(PROMPT), facts)", ", version_of(PROMPT))"))
wrong(4, "logs only what a person doesn't see", ('    desk.log(id, said, version_of(PROMPT), facts)\n    if said != due(booking):\n        desk.person(id, f"the model says {said!r}")\n', '    if said != due(booking):\n        desk.person(id, f"the model says {said!r}")\n        return\n    desk.log(id, said, version_of(PROMPT), facts)\n    if False:\n        pass\n'))
CANCELLED = '''    {"fare": "Basic", "cancelled": True,
     "message": "You cancelled my flight.",
     "right": "refund"},
'''
wrong(4, "no cancelled flight in the cases", (CANCELLED, ""))
wrong(4, "the example is still a case", ('"message": "I booked the wrong day."', '"message": "I lost my job and can\'t afford this."'))
wrong(4, "a case with the wrong answer", ('"message": "You cancelled my flight.",\n     "right": "refund"', '"message": "You cancelled my flight.",\n     "right": "no refund"'))
wrong(4, "nearly all of the cases say no", ("CASES = [\n", "CASES = [\n" + "".join('    {"fare": "Basic", "cancelled": False, "message": "No. %d", "right": "no refund"},\n' % i for i in range(8))))
right(4, "a Basic line with an unless", ("Flight that we cancelled: refund. The law says so.\nFlex ticket: refund.\nBasic ticket: no refund.\n", "Basic ticket, unless we cancelled: no refund.\nFlex ticket: refund.\nWe cancelled: refund.\n"))
right(4, "looks before it renders, and logs last", ('''    try:
        words = quoted(message)
        prompt = render(PROMPT, message=words, **facts)
    except ValueError as missing:
        desk.person(id, str(missing))
        return
''', '''    if facts["fare"] in (None, "") or facts["cancelled"] is None:
        return desk.person(id, "a fact is missing")
    prompt = PROMPT.format(message=quoted(message), **facts)
'''), ("    desk.log(id, said, version_of(PROMPT), facts)\n", ""), ("        desk.refuse(id)\n", "        desk.refuse(id)\n    desk.log(id, said, version_of(PROMPT), facts)\n"))
right(4, "keeps the label, and logs the booking", ('\n{message}"""', '\nMessage:\n{message}"""'), ("version_of(PROMPT), facts)", "version_of(PROMPT), dict(booking))"))

# ---- Exercise 5
wrong(5, "leaks from the new prompt only", ('case["message"] in old or ', ""))
wrong(5, "leaks from the old prompt only", (' or case["message"] in new', ""))
wrong(5, "leaves nothing out", ("if not leaked(case)", ""))
wrong(5, "looks for the name", ('case["message"] in old or case["message"] in new', 'case["name"] in old or case["name"] in new'))
wrong(5, "everything that's right now is fixed", ("if is_good and not was_good:", "if is_good:"))
wrong(5, "everything that's wrong now is broken", ("if was_good and not is_good:", "if not is_good:"))
wrong(5, "swaps the two", ("was_good = ask(old, case)", "was_good = ask(new, case)"), ("is_good = ask(new, case)", "is_good = ask(old, case)"))
wrong(5, "counts the old prompt", ("(good + is_good, total + 1)", "(good + was_good, total + 1)"))
wrong(5, "asks again", ("        good, total = by_answer.get", "        ask(new, case)\n        good, total = by_answer.get"))
wrong(5, "asks about the ones that it leaves out", ("    fixed, broke, by_answer", "    [ask(new, case) for case in cases if leaked(case)]\n    fixed, broke, by_answer"))
wrong(5, "lazy counts every case", ("most / len(fair)", "most / len(cases)"))
wrong(5, "lazy always says no", ("max(total for _, total in by_answer.values())", 'by_answer.get("no refund", (0, 0))[1]'))
wrong(5, "lazy is the prompt's own score", ("max(total for _, total in by_answer.values())", "sum(good for good, _ in by_answer.values())"))
wrong(5, "lazy is one over the kinds", ("round(most / len(fair), 2)", "round(1 / len(by_answer), 2)"))
wrong(5, "0 when there's nothing", ("    lazy = None\n", "    lazy = 0\n"))
wrong(5, "ships without a test", ("bool(fair) and not broke and lazy <= 0.6", "not broke and (lazy or 0) <= 0.6"))
wrong(5, "ships what broke", (" and not broke", ""))
wrong(5, "ships if more was fixed", (" and not broke", " and len(fixed) >= len(broke)"))
wrong(5, "less than 0.6", ("lazy <= 0.6", "lazy < 0.6"))
wrong(5, "doesn't look at lazy", (" and lazy <= 0.6", ""))
right(5, "with counters", whole='''from collections import Counter


def release(old, new, cases, ask):
    inside = [c for c in cases if any(c["message"] in p for p in (old, new))]
    fair = [c for c in cases if c not in inside]
    was = {c["name"]: ask(old, c) == c["right"] for c in fair}
    now = {c["name"]: ask(new, c) == c["right"] for c in fair}
    total = Counter(c["right"] for c in fair)
    good = Counter(c["right"] for c in fair if now[c["name"]])
    lazy = round(max(total.values()) / len(fair), 2) if fair else None
    broke = [n for n in was if was[n] and not now[n]]
    return dict(
        in_prompt=[c["name"] for c in inside],
        fixed=[n for n in was if now[n] and not was[n]],
        broke=broke,
        by_answer={k: (good[k], total[k]) for k in total},
        lazy=lazy,
        ship=lazy is not None and lazy <= 0.6 and broke == [],
    )
''')
