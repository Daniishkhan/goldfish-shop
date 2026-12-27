"""Answers to chapter 5's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 5 tries them all."""

# ---- Exercise 1
N = "ALARM_BELOW = 2.6"
for wrong_number in ("0.9", "2.2", "3.2", "4", "100", "-1", "1"):
    wrong(1, f"below {wrong_number}", (N, f"ALARM_BELOW = {wrong_number}"))
for right_number in ("2.3", "3", "3.1"):
    right(1, f"below {right_number}", (N, f"ALARM_BELOW = {right_number}"))

# ---- Exercise 2
wrong(2, "a tuple of the shared list", whole=unsolved(2).replace("Order(customer, notes)", "Order(customer, tuple(notes))"))
wrong(2, "clears the shared list", whole=unsolved(2).replace("    if unpaid", "    if not unpaid:\n        notes.clear()\n    if unpaid").replace("Order(customer, notes)", "Order(customer, tuple(notes))"))
wrong(2, "None as the default, and the caller's list is changed", whole=unsolved(2).replace("notes=[]", "notes=None").replace("    if unpaid", "    notes = [] if notes is None else notes\n    if unpaid").replace("Order(customer, notes)", "Order(customer, tuple(notes))"))
wrong(2, "None as the default, and still a list", whole=unsolved(2).replace("notes=[]", "notes=None").replace("    if unpaid", "    notes = list(notes or [])\n    if unpaid"))
wrong(2, "forgets the notes that came in", ('notes + ("unpaid",)', '("unpaid",)'))
wrong(2, "never says unpaid", ("    if unpaid:\n        notes = notes + (\"unpaid\",)\n", ""))
wrong(2, "unpaid comes first", ('notes + ("unpaid",)', '("unpaid",) + notes'))
wrong(2, "says unpaid twice", ('notes + ("unpaid",)', 'notes + ("unpaid", "unpaid")'))
wrong(2, "a list of its own when unpaid, and the caller's when not", whole=answer(2).replace("    notes = tuple(notes)\n", "").replace('notes + ("unpaid",)', '(*notes, "unpaid")'))
right(2, "None, a copy, and a tuple at the end", whole=unsolved(2).replace("notes=[]", "notes=None").replace("    if unpaid", "    notes = list(notes or [])\n    if unpaid").replace("Order(customer, notes)", "Order(customer, tuple(notes))"))
right(2, "one expression", whole=answer(2)[:answer(2).index("def make_order")] + 'def make_order(customer, notes=(), unpaid=False):\n    return Order(customer, (*notes, *(["unpaid"] if unpaid else [])))\n')
right(2, "in __post_init__", whole='''from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    customer: str
    notes: tuple = ()

    def __post_init__(self):
        object.__setattr__(self, "notes", tuple(self.notes))


def make_order(customer, notes=(), unpaid=False):
    return Order(customer, list(notes) + ["unpaid"] * unpaid)
''')

# ---- Exercise 3
wrong(3, "isinstance int", ("type(value) is not int or", "not isinstance(value, int) or"))
wrong(3, "0 is fine", ("value < 1", "value < 0"))
wrong(3, "no lower limit", (" or value < 1", ""))
wrong(3, "a limit of 5,000 that wasn't asked for", ("value < 1", "not 1 <= value <= 5000"))
wrong(3, "checks int(value) == value", ("type(value) is not int or value < 1", "int(value) != value or value < 1"))
wrong(3, "isdigit", ("type(value) is not int or value < 1", "not str(value).isdigit() or int(value) < 1"))
wrong(3, "yes_no: in (True, False)", ("type(value) is not bool", "value not in (True, False)"))
wrong(3, "yes_no: == True or == False", ("type(value) is not bool", "not (value == True or value == False)"))
wrong(3, "yes_no: reads texts too", ('    if type(value) is not bool:', '    if value in ("true", "false"):\n        return value == "true"\n    if type(value) is not bool:'))
wrong(3, "yes_no: returns bool(value)", ('        raise ValueError(f"{value!r} isn\'t true or false")\n', '        return bool(value)\n'))
wrong(3, "day: only catches ValueError", ("except (TypeError, ValueError)", "except ValueError"))
wrong(3, "day: str() first", ("date.fromisoformat(value)", "date.fromisoformat(str(value))"))
wrong(3, "day: Python's own message", ("""    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        raise ValueError(
            f"{value!r} isn't a date like 2027-03-15")""", """    if not isinstance(value, str):
        raise ValueError(repr(value))
    return date.fromisoformat(value)"""))
wrong(3, "day: no example", (" like 2027-03-15", ""))
wrong(3, "day: returns the text", ("return date.fromisoformat(value)", "date.fromisoformat(value)\n        return value"))
wrong(3, "day: today when it can't", ('raise ValueError(\n            f"{value!r} isn\'t a date like 2027-03-15")', "return date.today()"))
wrong(3, "day: None when it can't", ('raise ValueError(\n            f"{value!r} isn\'t a date like 2027-03-15")', "return None"))
wrong(3, "whole: the message doesn't show the value", ("{value!r} isn't a number from 1 up", "that isn't a number"))
wrong(3, "whole: raises a TypeError", ('raise ValueError(f"{value!r} isn\'t a number', 'raise TypeError(f"{value!r} isn\'t a number'))
right(3, "isinstance, without bool", ("type(value) is not int or value < 1", "isinstance(value, bool) or not isinstance(value, int) or value <= 0"))
right(3, "yes_no with is", ("type(value) is not bool", "value is not True and value is not False"))
right(3, "day with strptime", ("from datetime import date", "from datetime import date, datetime"), ("date.fromisoformat(value)", 'datetime.strptime(value, "%Y-%m-%d").date()'))

# ---- Exercise 4
wrong(4, "a missing key counts as None", ("""            if name not in raw:
                problems.append(f"{name}: it isn't there")
            elif raw[name] is None:""", "            if raw.get(name) is None:"))
wrong(4, "None is a problem", ("missing.append(name)", 'problems.append(f"{name}: it\'s empty")'))
wrong(4, "two calls at most", ("range(3)", "range(2)"))
wrong(4, "four calls at most", ("range(3)", "range(4)"))
wrong(4, "stops at the first problem", ("""                except ValueError as error:
                    problems.append(f"{name}: {error}")
""", """                except ValueError as error:
                    problems.append(f"{name}: {error}")
                    break
"""))
wrong(4, "problems pile up", ("problems, missing, good = [], [], {}", "problems, missing, good = list(problems), [], {}"))
wrong(4, "never tells the model", ("model.read(email, problems)", "model.read(email, [])"))
wrong(4, "the date's words aren't looked for", ('''    said = read_day(good["date_words"], email)
    if said != good["deliver_on"]:
        return desk.to_person(email, ["deliver_on"])
''', ""))
wrong(4, "looks for the date itself in the email", ('said != good["deliver_on"]', 'str(good["deliver_on"]) not in email'))
wrong(4, "only looks whether the words are there", ('said != good["deliver_on"]', 'good["date_words"].lower() not in email.lower()'))
wrong(4, "only looks whether the words are a date", ('said != good["deliver_on"]', 'read_day(good["date_words"], email) is None'))
wrong(4, "a made-up date goes back to the model", ("        if not problems:\n            break\n", """        if not problems and not missing and read_day(good["date_words"], email) != good["deliver_on"]:
            problems.append("deliver_on: that isn't in the email")
        if not problems:
            break
"""))
wrong(4, "too many pallets goes back to the model", ("        if not problems:\n            break\n", """        if good.get("pallets", 0) > MOST:
            problems.append("pallets: that's too many")
        if not problems:
            break
"""))
wrong(4, "no limit on pallets", ('''    if good["pallets"] > MOST:
        return desk.to_person(email, ["pallets"])
''', ""))
wrong(4, "5,000 is too many", ("> MOST", ">= MOST"))
wrong(4, "the customer is asked before the problems are sorted out", ("        if not problems:\n            break\n", "        if missing or not problems:\n            break\n"), ("    if problems:\n        return desk.to_person", "    if problems and not missing:\n        return desk.to_person"))
wrong(4, "always a tail lift", ('("tail lift",) if good["tail_lift"] else ()', '("tail lift",)'))
wrong(4, "the shared list is still there", ("def take_order(email, model, desk):", "def take_order(email, model, desk, notes=[]):"), ('    notes = ("tail lift",) if good["tail_lift"] else ()\n', '    if good["tail_lift"]:\n        notes.append("tail lift")\n'), ('good["deliver_on"], notes))', 'good["deliver_on"], tuple(notes)))'))
wrong(4, "asks a customer and accepts as well", ("        return desk.ask_customer(email, missing)", "        desk.ask_customer(email, missing)"))
wrong(4, "gives up without telling a person", ("        return desk.to_person(email, problems)", "        return None"))
wrong(4, "only the loop is limited", whole=unsolved(4).replace("while True:", "for _ in range(3):"))
wrong(4, "problems without the field's name", ('f"{name}: {error}"', "str(error)"))
right(4, "a while with a count", ("    for attempt in range(3):\n", "    calls = 0\n    while calls < 3:\n        calls += 1\n"))
right(4, "returns from inside the loop", whole=answer(4)[:answer(4).index("def take_order")] + '''def sort(raw):
    problems, missing, good = [], [], {}
    for name in ("customer", "pallets", "deliver_on", "date_words", "tail_lift"):
        try:
            value = raw[name]
            if value is None:
                missing.append(name)
            else:
                good[name] = READERS[name](value)
        except KeyError:
            problems.append(name + ": missing from the answer")
        except ValueError as error:
            problems.append(name + ": " + str(error))
    return problems, missing, good


def take_order(email, model, desk, tries=3, problems=()):
    problems, missing, good = sort(model.read(email, list(problems)))
    if problems:
        if tries == 1:
            return desk.to_person(email, problems)
        return take_order(email, model, desk, tries - 1, problems)
    if missing:
        return desk.ask_customer(email, missing)
    if read_day(good.pop("date_words"), email) != good["deliver_on"]:
        return desk.to_person(email, ["deliver_on"])
    if good["pallets"] > MOST:
        return desk.to_person(email, ["pallets"])
    desk.accept(Order(notes=("tail lift",) * good.pop("tail_lift"), **good))
''')

# ---- Exercise 5
wrong(5, "unknown fields are ignored", ("""        for name in raw:
            if name not in readers:
                problems.append(f"{dot}{name}: no such field")
""", ""))
wrong(5, "None is a problem", ('missing.append(f"{dot}{name}")', 'problems.append(f"{dot}{name}: empty")'))
wrong(5, "a field that isn't there is missing", ('problems.append(f"{dot}{name}: it isn\'t there")', 'missing.append(f"{dot}{name}")'))
wrong(5, "lines are counted from 1", ("lines[{i}]", "lines[{i + 1}]"))
wrong(5, "an empty list is fine", ("not isinstance(value, list) or not value", "not isinstance(value, list)"))
wrong(5, "anything that isn't empty is a list", ("not isinstance(value, list) or not value", "not value"))
wrong(5, "the day of the email is too early", ("found < sent_on", "found <= sent_on"))
wrong(5, "no check on the date before the email", ("found < sent_on", "False"))
wrong(5, "lines are kept as a list", ("return tuple(Line(**line) for line in read)", "return [Line(**line) for line in read]"))
wrong(5, "doesn't check that it's a dict", ("if not isinstance(raw, dict):", "if raw is None:"))
wrong(5, "an order with holes in it", ("None if problems or missing else", "None if problems else"))
wrong(5, "an order with problems", ("None if problems or missing else", "None if missing else"))
wrong(5, "stops at the first problem", ("""                except ValueError as error:
                    problems.append(f"{dot}{name}: {error}")
""", """                except ValueError as error:
                    problems.append(f"{dot}{name}: {error}")
                    break
"""))
wrong(5, "takes the fields out of the answer", ("        dot = ", "        raw.pop('deliver_on', None) if raw.get('deliver_on') == 'soon' and problems.append('deliver_on: soon') is None else None\n        dot = "))
wrong(5, "lists shared between calls", ("def parse_order(raw, sent_on):\n    problems, missing = [], []\n", "def parse_order(raw, sent_on, problems=[], missing=[]):\n"))
right(5, "one plain loop for each", whole=answer(5)[:answer(5).index("def parse_order")] + '''def parse_order(raw, sent_on):
    problems, missing = [], []
    if type(raw) is not dict:
        return None, ["order: not an object"], []

    def get(d, key, at, reader):
        if key not in d:
            problems.append(at + ": absent")
        elif d[key] is None:
            missing.append(at)
        else:
            try:
                return reader(d[key])
            except ValueError as e:
                problems.append(f"{at}: {e}")

    for key in raw.keys() - {"customer", "deliver_on", "lines"}:
        problems.append(f"{key}: unknown")
    customer = get(raw, "customer", "customer", text)
    when = get(raw, "deliver_on", "deliver_on", day)
    if when and when < sent_on:
        problems.append("deliver_on: in the past")
    rows, lines = get(raw, "lines", "lines", lambda x: x), []
    if rows is not None and (type(rows) is not list or not rows):
        problems.append("lines: not a list, or empty")
    elif rows:
        for i, row in enumerate(rows):
            if type(row) is not dict:
                problems.append(f"lines[{i}]: not an object")
                continue
            for key in row.keys() - {"sku", "quantity"}:
                problems.append(f"lines[{i}].{key}: unknown")
            lines.append(Line(get(row, "sku", f"lines[{i}].sku", text), get(row, "quantity", f"lines[{i}].quantity", whole)))
    if problems or missing:
        return None, problems, missing
    return Order(customer, when, tuple(lines)), problems, missing
''')
right(5, "other words after the colon", ("it isn't there", "MISSING: add it"), ("no such field", "what's this?"))
