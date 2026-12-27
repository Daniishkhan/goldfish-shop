# Exercise 9.2: The message that gives the answer away (about 10 minutes)
#
# These messages go back to the model, and they're too helpful. Each one contains a value
# that would pass the check, so the model can copy it without looking at the invoice
# again. And only the first problem is sent, so two mistakes cost two repairs.
#
# Change the three messages and the last line, and leave the conditions alone:
#
# - One message for each problem, and all of them are returned.
# - Each starts with the name of its field and a colon, like `due: `.
# - Each contains the value that the model gave, so that it knows what you're talking
#   about.
# - None of them contains a value that would pass.
#
# (The amounts are whole numbers here, to keep it short.)

import re

ORDER = re.compile(r"PO-\d{6}")


def find_problems(invoice):
    order, lines = invoice["po_number"], invoice["lines"]
    issued, due = invoice["issued"], invoice["due"]
    total = invoice["total"]
    found = []
    if order is not None and not ORDER.fullmatch(order):
        found.append(f'po_number: "{order}" isn\'t PO- and six digits')
    if due < issued:
        found.append(f"due: {due} is before the date of issue")
    if sum(lines) != total:
        found.append(f"total: {total} isn't the sum of the lines")
    return found


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def fields(invoice):
    return [message.split(":")[0] for message in find_problems(invoice)]


def copied(invoice):
    """A lazy model: it tries every value that it finds in your message. Which ones get through?"""
    through = []
    for message in find_problems(invoice):
        for value in re.findall(r"PO-\d+", message):
            if ORDER.fullmatch(value):
                through.append(value)
        for value in re.findall(r"\d{4}-\d\d-\d\d", message):
            if value >= invoice["issued"]:
                through.append(value)
        for value in re.findall(r"\d[\d,]*", re.sub(r"PO-\d+|\d{4}-\d\d-\d\d", "", message)):
            if int(value.replace(",", "")) == sum(invoice["lines"]):
                through.append(value)
    return through


good = {"po_number": "PO-448120", "issued": "2027-06-02", "due": "2027-07-02", "lines": [900, 120], "total": 1020}
bad = {"po_number": "448120", "issued": "2027-06-02", "due": "2027-02-07", "lines": [900, 120], "total": 1200}
check("nothing to say about a good one", find_problems(good), [])
check("an empty order number is allowed", find_problems({**good, "po_number": None}), [])
check("all three problems, by name", fields(bad), ["po_number", "due", "total"])
check("two of them", fields({**bad, "due": "2027-07-02"}), ["po_number", "total"])
check("values that the model could copy", copied(bad), [])
other = {"po_number": "N/A", "issued": "2027-08-15", "due": "2027-05-30", "lines": [75, 25, 310], "total": 41}
check("and in another invoice", copied(other), [])
for invoice in (bad, other):
    for field, message in zip(("po_number", "due", "total"), find_problems(invoice)):
        given = str(invoice[field])
        check(f"the message about {field} says {given}", given in message.replace(",", ""), True)
