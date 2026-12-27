# Exercise 5.4: Fix the pull request (about 30 minutes)
#
# This is the code from "Read this code". It gets the first complete email right. The
# checks below are the other days.
#
# `model.read(email, problems)` returns the model's answer as a dict with five keys:
# `customer`, `pallets`, `deliver_on`, `tail_lift`, and `date_words`, which is a copy of
# the words in the email that the date came from. The model has been told to write `None`
# where the email doesn't say.
#
# Every email has to end in exactly one of three ways:
#
# - `desk.accept(order)`, if everything's there and it holds up. The only note is `"tail
#   lift"`, and only if this order needs one.
# - `desk.ask_customer(email, missing)`, if the answer has no problems but some fields
#   are `None`. `missing` is the list of their names. Don't ask the model again about
#   those.
# - `desk.to_person(email, reasons)`, if three answers in a row had problems (the
#   reasons are the last answer's problems), or if the date's words don't back up the date
#   (`["deliver_on"]`), or if it's more than `MOST` pallets (`["pallets"]`). For the last
#   two, don't ask the model again.
#
# A problem is a key that isn't there, or a value that its reader refuses. When you ask
# the model again, send all the problems of its last answer in one list. Each is a text
# that starts with the field's name and a colon, like `"pallets: 'twelve' isn't a whole
# number"`.
#
# Below the line there are `READERS`, which has a reader for each of the five keys, and a
# reader returns the value or raises a `ValueError`. There's also `read_day(words,
# email)`. It gives you the date that these words stand for, or `None` if they aren't in
# the email or it can't read them. Compare that with `deliver_on`.

from dataclasses import dataclass
from datetime import date

MOST = 5000  # pallets. Our biggest order so far had 1,900


@dataclass(frozen=True)
class Order:
    customer: str
    pallets: int
    deliver_on: date
    notes: tuple


def take_order(email, model, desk):
    problems = []
    for attempt in range(3):
        raw = model.read(email, problems)
        problems, missing, good = [], [], {}
        for name, reader in READERS.items():
            if name not in raw:
                problems.append(f"{name}: it isn't there")
            elif raw[name] is None:
                missing.append(name)
            else:
                try:
                    good[name] = reader(raw[name])
                except ValueError as error:
                    problems.append(f"{name}: {error}")
        if not problems:
            break
    if problems:
        return desk.to_person(email, problems)
    if missing:
        return desk.ask_customer(email, missing)
    said = read_day(good["date_words"], email)
    if said != good["deliver_on"]:
        return desk.to_person(email, ["deliver_on"])
    if good["pallets"] > MOST:
        return desk.to_person(email, ["pallets"])
    notes = ("tail lift",) if good["tail_lift"] else ()
    desk.accept(Order(good["customer"], good["pallets"],
                      good["deliver_on"], notes))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


# ---- The chapter's functions ----


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{value!r} isn't a text")
    return value


def whole(value):
    if type(value) is not int or value < 1:
        raise ValueError(f"{value!r} isn't a whole number")
    return value


def yes_no(value):
    if type(value) is not bool:
        raise ValueError(f"{value!r} isn't true or false")
    return value


def day(value):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        raise ValueError(f"{value!r} isn't a date like 2027-03-15. If the email doesn't give one, write null")


READERS = {"customer": text, "pallets": whole, "deliver_on": day, "tail_lift": yes_no, "date_words": text}


def read_day(words, email):
    """The date that these words stand for, or None if they aren't in the email or it can't read them."""
    import re
    from datetime import datetime

    def tidy(some):
        return " " + " ".join(re.findall(r"\w+", some.lower())) + " "
    if tidy(words) not in tidy(email):
        return None
    for form in ("%d %B %Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(" ".join(words.split()), form).date()
        except ValueError:
            pass
    return None


# ---- The other days ----
class NeverStops(BaseException):
    pass


class Model:
    """A stand-in. It gives the answers in the list, one for each call, and then the last one again and again."""

    def __init__(self, *answers):
        self.answers, self.told = answers, []

    def read(self, email, problems=()):
        self.told.append(list(problems))
        if len(self.told) > 20:
            raise NeverStops
        return dict(self.answers[min(len(self.told), len(self.answers)) - 1])


class Desk:
    def __init__(self):
        self.got = []

    def accept(self, order):
        self.got.append(("accept", order))

    def ask_customer(self, email, missing):
        self.got.append(("ask_customer", missing))

    def to_person(self, email, reasons):
        self.got.append(("to_person", reasons))


EMAIL = "12 pallets of grey pavers please, for 15 March 2027. No forklift on the site. Al Noor"
SOON = "12 pallets of grey pavers please. Soon as you can. No forklift on the site. Al Noor"
GOOD = {"customer": "Al Noor", "pallets": 12, "deliver_on": "2027-03-15", "tail_lift": True, "date_words": "15 March 2027"}


def without(name, answer=GOOD):
    return {key: value for key, value in answer.items() if key != name}


def day_with(email, *answers):
    """Where the email ended up, with what, and what the model was told on each call."""
    import contextlib, io
    model, desk = Model(*answers), Desk()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            take_order(email, model, desk)
    except NeverStops:
        return "it never stops asking", [], model.told
    except Exception as error:
        return f"{type(error).__name__}: {error}", [], model.told
    if len(desk.got) != 1:
        return f"{len(desk.got)} ways out, and there has to be one", [], model.told
    return *desk.got[0], model.told


def plain(what):
    """The list, or a list with the one thing that came in its place."""
    return list(what) if isinstance(what, (list, tuple)) else [str(what)]


def names(problems):
    return sorted(str(problem).split(":")[0] for problem in plain(problems))


end, order, told = day_with(EMAIL, GOOD)
check("a good answer", (end, order), ("accept", Order("Al Noor", 12, date(2027, 3, 15), ("tail lift",))))
check("it asked the model", len(told), 1)
end, order, told = day_with(EMAIL, GOOD | {"tail_lift": False, "date_words": "15  march 2027"})
check("the next customer has a forklift, so no notes", (end, getattr(order, "notes", None)), ("accept", ()))

end, missing, told = day_with(SOON, GOOD | {"deliver_on": None, "date_words": None}, GOOD)
check("the email doesn't name a date: it goes to", end, "ask_customer")
check("and that's about the date", "deliver_on" in plain(missing), True)
check("the model was asked", len(told), 1)
end, missing, told = day_with("Pavers for 15 March 2027 please", GOOD | {"pallets": None, "tail_lift": None})
check("the email doesn't say how many, or about a lift", (end, sorted(plain(missing))), ("ask_customer", ["pallets", "tail_lift"]))

end, reasons, told = day_with(SOON, GOOD)
check("a date that the email never gave", (end, plain(reasons)), ("to_person", ["deliver_on"]))
check("the model wasn't asked again", len(told), 1)
end, reasons, told = day_with(SOON, GOOD | {"date_words": "Soon as you can"})
check("the words are in the email, and they aren't a date", (end, plain(reasons)), ("to_person", ["deliver_on"]))
end, reasons, told = day_with(EMAIL, GOOD | {"deliver_on": "2027-05-15"})
check("the words say March, and the date says May", (end, plain(reasons)), ("to_person", ["deliver_on"]))
end, reasons, told = day_with(SOON, GOOD | {"deliver_on": "soon", "date_words": "Soon as you can"}, GOOD)
check("the date appears when you ask again, and it's made up", (end, plain(reasons)), ("to_person", ["deliver_on"]))

end, order, told = day_with(EMAIL, without("pallets"), GOOD)
check("the model forgot the pallets, and then it didn't", (end, getattr(order, "pallets", None)), ("accept", 12))
check("on the second call it was told about", names(told[-1]), ["pallets"])
end, order, told = day_with(EMAIL, GOOD | {"tail_lift": "no"}, GOOD | {"tail_lift": False})
check('"no" as a text is a problem, and not a yes', (end, getattr(order, "notes", None), len(told)), ("accept", (), 2))
end, order, told = day_with(EMAIL, GOOD | {"pallets": 12.9}, GOOD)
check("12.9 pallets is a problem", (end, getattr(order, "pallets", None), len(told)), ("accept", 12, 2))

three = without("tail_lift") | {"pallets": "twelve", "deliver_on": "15/3"}
end, order, told = day_with(EMAIL, three, GOOD)
check("three problems at once: the model was told about", names(told[-1]), ["deliver_on", "pallets", "tail_lift"])
check("and that took this many calls", len(told), 2)
end, order, told = day_with(EMAIL, three, GOOD | {"pallets": 0}, GOOD)
check("the third answer is good", (end, len(told)), ("accept", 3))
check("the third call was only told what was still wrong", names(told[-1]), ["pallets"])

end, reasons, told = day_with(EMAIL, three, GOOD | {"customer": " "})
check("it's never right: it goes to, after this many calls", (end, len(told)), ("to_person", 3))
check("with the reasons", names(reasons), ["customer"])
end, missing, told = day_with(SOON, GOOD | {"deliver_on": None, "date_words": None, "pallets": "12"}, GOOD | {"deliver_on": None, "date_words": None})
check("a problem and a missing date: first the model, then the customer", (end, "deliver_on" in plain(missing), len(told)), ("ask_customer", True, 2))
check("the model was only asked about the problem", names(told[-1]), ["pallets"])

end, reasons, told = day_with(EMAIL, GOOD | {"pallets": 6200}, GOOD)
check("6,200 pallets", (end, plain(reasons), len(told)), ("to_person", ["pallets"], 1))
end, order, told = day_with(EMAIL, GOOD | {"pallets": 5000})
check("5,000 is still fine", (end, getattr(order, "pallets", None)), ("accept", 5000))
