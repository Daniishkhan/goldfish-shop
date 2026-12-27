# Exercise 9.3: Is it on the page? (about 20 minutes)
#
# Write `not_on_page`. It takes what the model read and the text of the invoice, and
# returns a list with the names of the fields that the page doesn't back up, in any order:
#
# - `po_number`, if the model gave one that isn't printed, or gave `None` although
#   there's one on the page.
# - `total`, if no such amount is printed. `1020.00` and `1,020.00` are the same amount.
# - `lines`, if one of the amounts isn't printed, or if it's in the list more often than
#   it is on the page. It's `lines` once, however many are wrong.
#
# `ORDER` and `AMOUNT` find every order number and every amount in a text. `money` turns
# an amount into a number.

import re
from collections import Counter
from decimal import Decimal

ORDER = re.compile(r"\bPO-\d{6}\b")
AMOUNT = re.compile(r"\d[\d,]*\.\d\d")


def money(printed):
    return Decimal(printed.replace(",", ""))


def not_on_page(invoice, text):
    missing = []
    order, orders = invoice["po_number"], ORDER.findall(text)
    if order is None and orders:
        missing.append("po_number")
    if order is not None and order not in orders:
        missing.append("po_number")
    printed = Counter(money(a) for a in AMOUNT.findall(text))
    if money(invoice["total"]) not in printed:
        missing.append("total")
    lines = Counter(money(line) for line in invoice["lines"])
    if any(n > printed[line] for line, n in lines.items()):
        missing.append("lines")
    return missing


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


PAGE = """Atlas Cooling LLC. Invoice 5521
Issued 02/06/2027. Due 02/07/2027.
Order PO-448120
Compressor, fitted     900.00
Two filters            120.00
Total AED            1,020.00"""
right_one = {"po_number": "PO-448120", "lines": ["900.00", "120.00"], "total": "1,020.00"}


def missing(page=PAGE, **changes):
    return sorted(not_on_page({**right_one, **changes}, page))


check("all of it is on the page", missing(), [])
check("the same amounts without the comma", missing(total="1020.00"), [])
check("an order number that's made up", missing(po_number="PO-447100"), ["po_number"])
check("half an order number", missing(po_number="PO-4481"), ["po_number"])
check("no order number, and the page has one", missing(po_number=None), ["po_number"])
bare = PAGE.replace("Order PO-448120\n", "")
check("no order number, and the page has none", missing(bare, po_number=None), [])
check("made up, and the page has none", missing(bare), ["po_number"])
two = PAGE.replace("Order PO-448120", "Order PO-300777\nOrder PO-448120")
check("the second of two orders", missing(two), [])
check("a total that's only part of a longer amount", missing(total="20.00"), ["total"])
check("a total that adds up and isn't printed", missing(PAGE.replace("1,020.00", "1,200.00")), ["total"])
check("a line that isn't there", missing(lines=["900.00", "120.00", "180.00"]), ["lines"])
check("two lines that aren't there", missing(lines=["901.00", "121.00"]), ["lines"])
check("one line, counted twice", missing(lines=["900.00", "120.00", "120.00"]), ["lines"])
twice = PAGE.replace("Two filters            120.00", "A filter   120.00\nA filter   120.00")
check("two lines that are the same on the page as well", missing(twice, lines=["900.00", "120.00", "120.00"]), [])
check("a big one, written without its commas", missing(PAGE.replace("1,020.00", "1,234,567.80"), total="1234567.80"), [])
check("everything is wrong", missing(po_number="PO-111111", lines=["1.00"], total="1.00"), ["lines", "po_number", "total"])
