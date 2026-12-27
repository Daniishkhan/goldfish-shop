# Exercise 5.5: The whole order, and every problem in it (about 40 minutes)
#
# Real orders have lines. Write `parse_order(raw, sent_on)` for answers like this one,
# where `sent_on` is the `date` of the email:
#
# `{"customer": "Al Noor", "deliver_on": "2027-03-15", "lines": [{"sku": "PAV-20",
# "quantity": 12}]}`
#
# It returns three things: `(order, problems, missing)`. It never raises, whatever `raw`
# is.
#
# - `order` is an `Order` if there are no problems and nothing's missing, and `None` if
#   not. Its `lines` are a tuple of `Line`.
# - `problems` is a list of texts. Each starts with where it is and a colon:
#   `"deliver_on: …"`, `"lines[1].quantity: …"`. Count lines from 0. What comes after the
#   colon is up to you.
# - `missing` is a list of places, without a colon, where the value is `None`.
#
# These are problems: a field that isn't there, a value that its reader refuses, a field
# that you don't know (`"lines[0].colour: …"`), a delivery date before `sent_on`, `lines`
# that isn't a list or is empty, a line that isn't a dict (`"lines[1]: …"`), and an answer
# that isn't a dict at all (`"order: …"`). Report all of them, once each, in any order.
#
# `text`, `whole` and `day` are ready below the line. Each returns the value or raises a
# `ValueError`.

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Line:
    sku: str
    quantity: int


@dataclass(frozen=True)
class Order:
    customer: str
    deliver_on: date
    lines: tuple[Line, ...]


def parse_order(raw, sent_on):
    problems, missing = [], []

    def fields(where, raw, readers):
        """Reads the fields of one dict. A bad one is None."""
        if not isinstance(raw, dict):
            problems.append(f"{where}: {raw!r} isn't an object")
            return dict.fromkeys(readers)
        dot = "" if where == "order" else f"{where}."
        for name in raw:
            if name not in readers:
                problems.append(f"{dot}{name}: no such field")
        good = dict.fromkeys(readers)
        for name, reader in readers.items():
            if name not in raw:
                problems.append(f"{dot}{name}: it isn't there")
            elif raw[name] is None:
                missing.append(f"{dot}{name}")
            else:
                try:
                    good[name] = reader(raw[name])
                except ValueError as error:
                    problems.append(f"{dot}{name}: {error}")
        return good

    def all_lines(value):
        if not isinstance(value, list) or not value:
            raise ValueError("it needs a list of lines")
        readers = {"sku": text, "quantity": whole}
        read = [fields(f"lines[{i}]", line, readers)
                for i, line in enumerate(value)]
        return tuple(Line(**line) for line in read)

    def delivery(value):
        found = day(value)
        if found < sent_on:
            raise ValueError(f"{found} is before the email")
        return found

    good = fields("order", raw, {
        "customer": text, "deliver_on": delivery,
        "lines": all_lines})
    order = None if problems or missing else Order(**good)
    return order, problems, missing


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{value!r} isn't a text")
    return value


def whole(value):
    if type(value) is not int or value < 1:
        raise ValueError(f"{value!r} isn't a whole number")
    return value


def day(value):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        raise ValueError(f"{value!r} isn't a date like 2027-03-15")


SENT = date(2027, 3, 1)
LINE = {"sku": "PAV-20", "quantity": 12}
GOOD = {"customer": "Al Noor", "deliver_on": "2027-03-15", "lines": [LINE, {"sku": "SAND-1", "quantity": 3}]}


def result(raw):
    """The order, and the places of the problems and of what's missing, sorted."""
    try:
        order, problems, missing = parse_order(raw, SENT)
    except Exception as error:
        return f"it raised {type(error).__name__}", [], []
    places = sorted(str(p).split(":")[0] if ":" in str(p) else f"no colon in {p!r}" for p in problems)
    return order, places, sorted(missing)


want = Order("Al Noor", date(2027, 3, 15), (Line("PAV-20", 12), Line("SAND-1", 3)))
check("a good order", result(GOOD), (want, [], []))
check("delivered on the day of the email", result(GOOD | {"deliver_on": "2027-03-01"})[1:], ([], []))
check("delivered the day before it", result(GOOD | {"deliver_on": "2027-02-28"}), (None, ["deliver_on"], []))
check("no date in the email", result(GOOD | {"deliver_on": None}), (None, [], ["deliver_on"]))
check("the date's field isn't there", result({k: v for k, v in GOOD.items() if k != "deliver_on"}), (None, ["deliver_on"], []))
check("the field has another name", result({"customer": "Al Noor", "delivery_date": "2027-03-15", "lines": [LINE]}), (None, ["deliver_on", "delivery_date"], []))
check("bad lines", result(GOOD | {"lines": [LINE, {"sku": "", "quantity": True}, {"quantity": 2}, LINE | {"quantity": None, "colour": "grey"}]}), (None, ["lines[1].quantity", "lines[1].sku", "lines[2].sku", "lines[3].colour"], ["lines[3].quantity"]))
check("a line that's a text, a null and a list", result(GOOD | {"lines": ["12 pavers", None, [], LINE]}), (None, ["lines[0]", "lines[1]", "lines[2]"], []))
check("everything at once", result({"customer": 7, "deliver_on": "soon", "lines": [{}], "vip": True}), (None, ["customer", "deliver_on", "lines[0].quantity", "lines[0].sku", "vip"], []))
check("no lines", [result(GOOD | {"lines": lines}) for lines in ([], "PAV-20", {}, 0)], [(None, ["lines"], [])] * 4)
check("the email doesn't say what they want", result(GOOD | {"lines": None}), (None, [], ["lines"]))
check("not an order at all", [result(raw) for raw in (None, [], "sorry, I can't", 7, [GOOD])], [(None, ["order"], [])] * 5)
check("an empty answer", result({}), (None, ["customer", "deliver_on", "lines"], []))
order, problems, missing = parse_order(GOOD, SENT)
check("the lines are kept as a", type(getattr(order, "lines", None)).__name__, "tuple")
raw = {"customer": "Al Noor", "deliver_on": "soon", "lines": [dict(LINE)]}
result(raw)
check("the answer that came in hasn't been changed", raw, {"customer": "Al Noor", "deliver_on": "soon", "lines": [LINE]})
check("the next good order is still good", result(GOOD), (want, [], []))
