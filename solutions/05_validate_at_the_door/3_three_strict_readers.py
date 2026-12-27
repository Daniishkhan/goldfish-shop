# Exercise 5.3: Three strict readers (about 20 minutes)
#
# Write the readers for a number of pallets, a yes or no, and a date. Each is given one
# value from the model's JSON. It returns the value, ready to use, or it raises a
# `ValueError`.
#
# - `whole` takes a whole number, 1 or more, that arrived as a number. `"12"`, `12.0`
#   and `True` are refused.
# - `yes_no` takes `True` or `False` and nothing else.
# - `day` takes text like `"2027-03-15"` and returns a `date`. Text that isn't a real
#   date is refused, and so is anything that isn't text.
#
# The error is what the model gets to see, so it has to help. Put the `repr` of the bad
# value in the message (`{value!r}` in an f-string). And in `day`, show what a good one
# looks like, with the example `2027-03-15`.

from datetime import date


def whole(value) -> int:
    if type(value) is not int or value < 1:
        raise ValueError(f"{value!r} isn't a number from 1 up")
    return value


def yes_no(value) -> bool:
    if type(value) is not bool:
        raise ValueError(f"{value!r} isn't true or false")
    return value


def day(value) -> date:
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError):
        raise ValueError(
            f"{value!r} isn't a date like 2027-03-15")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def tried(reader, value):
    """What it returns, or "refused" if it raises a ValueError that names the value."""
    try:
        return reader(value)
    except ValueError as error:
        return "refused" if repr(value) in str(error) else f"refused, but the message doesn't show {value!r}"
    except Exception as error:
        return f"{type(error).__name__}, which isn't a ValueError"


def all_of(reader, *values):
    return {repr(value): tried(reader, value) for value in values}


def refused(*values):
    return {repr(value): "refused" for value in values}


check("whole: good ones", all_of(whole, 1, 12, 6200), {"1": 1, "12": 12, "6200": 6200})
bad = (0, -3, 12.0, 12.9, "12", "twelve", "", float("nan"), [12], {})
check("whole: bad ones", all_of(whole, *bad), refused(*bad))
check("whole: True and False aren't numbers here", all_of(whole, True, False), refused(True, False))
check("yes_no: good ones", [tried(yes_no, value) is value for value in (True, False)], [True, True])
bad = ("no", "false", "true", "", 0, 1, [], 1.0)
check("yes_no: bad ones", all_of(yes_no, *bad), refused(*bad))
check("day: good ones", all_of(day, "2027-03-15", "2028-02-29"), {"'2027-03-15'": date(2027, 3, 15), "'2028-02-29'": date(2028, 2, 29)})
bad = ("soon", "", "03/04/2027", "2027-02-29", "2027-13-01", "next Friday", 20270315, 1800000000, True, ["2027-03-15"])
check("day: bad ones", all_of(day, *bad), refused(*bad))
try:
    day("soon")
    message = "nothing was raised"
except Exception as error:
    message = str(error)
check("day: the message shows a good one", "2027-03-15" in message, True)
