# Exercise 9.4: Fix the pull request (about 30 minutes)
#
# This is `extract.py` from "Read this code". It works on a good day, and the checks below
# are the others.
#
# `model.ask(messages)` gives you a reply with a `text` and a `stop_reason`. The text is
# only sure to be whole if the reason is `"end_turn"`. The schema lets `po_number` be
# `None`.
#
# `read_invoice` has to return three things: the invoice, a state, and how many calls it
# took. The states are:
#
# - `"done"`: the last answer passed every check.
# - `"review"`: it didn't, and a person has to look. That's after two repairs, or as
#   soon as the model gives an answer that it has given before for this invoice. Return
#   the last answer with it.
# - `"cut off"`: any stop reason but `"end_turn"`. Don't ask again, and return `None`
#   for the invoice.
#
# `not_on_page(invoice, text)` is ready to use, below the line. It does what yours did in
# the last exercise, but it returns messages. Each message to the model has to start with
# the field's name and a colon, and may not contain a value that would pass. Whenever you
# ask again, send the whole conversation: the invoice, the model's own answers and what
# was wrong with them.

import json
import re
from decimal import Decimal

REPAIRS = 2
PROMPT = "Read this invoice into JSON.\n\n"


def money(printed):
    return Decimal(printed.replace(",", ""))


def find_problems(invoice, text):
    found = []
    order = invoice["po_number"]
    if order and not re.fullmatch(r"PO-\d{6}", order):
        found.append(f"po_number: {order} isn't PO- and six digits")
    if invoice["due"] < invoice["issued"]:
        found.append("due: it's before the date of issue")
    total = sum(money(line) for line in invoice["lines"])
    if money(invoice["total"]) != total:
        found.append("total: it isn't the sum of the lines")
    return found + not_on_page(invoice, text)


def read_invoice(model, text):
    messages = [{"role": "user", "content": PROMPT + text}]
    seen = []
    for calls in range(1, REPAIRS + 2):
        reply = model.ask(messages)
        if reply.stop_reason != "end_turn":
            return None, "cut off", calls
        invoice = json.loads(reply.text)
        problems = find_problems(invoice, text)
        if not problems:
            return invoice, "done", calls
        if invoice in seen:
            break  # it stands by its answer, so ask a person
        seen.append(invoice)
        fix = "Read the invoice again. If a value isn't there, "
        fix += "answer null.\n" + "\n".join(problems)
        messages.append({"role": "assistant", "content": reply.text})
        messages.append({"role": "user", "content": fix})
    return invoice, "review", calls


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from collections import Counter, namedtuple


def not_on_page(invoice, text):
    """A message for each field that the page doesn't back up."""
    found, order = [], invoice["po_number"]
    orders = re.findall(r"\bPO-\d{6}\b", text)
    amounts = Counter(money(a) for a in re.findall(r"\d[\d,]*\.\d\d", text))
    if order is None and orders:
        found.append("po_number: you left it out, and the page has one")
    if order is not None and order not in orders:
        found.append(f"po_number: {order} isn't on the page")
    if money(invoice["total"]) not in amounts:
        found.append(f"total: {invoice['total']} isn't on the page")
    lines = Counter(money(line) for line in invoice["lines"])
    if any(n > amounts[line] for line, n in lines.items()):
        found.append("lines: not all of them are on the page")
    return found


# ---- Two stand-ins for a model ----
Reply = namedtuple("Reply", "text stop_reason")


class Model:
    """It starts with some mistakes, and puts right what your last message names.

    If the message has a value in it that would pass, it copies that. If it can't see the page, it makes something up.
    """

    def __init__(self, page, truth, first, stop="end_turn"):
        self.page, self.truth, self.now, self.stop = page, truth, {**truth, **first}, stop
        self.asked = []

    def ask(self, messages):
        self.asked.append([dict(m) for m in messages])
        if self.stop != "end_turn":
            return Reply(json.dumps(self.now)[:40], self.stop)
        if len(self.asked) > 1:
            sees = any(self.page in m["content"] for m in messages)
            message = messages[-1]["content"].replace(self.page, "")
            for field in set(re.findall(r"(\w+):", message)) & {"po_number", "due", "total", "lines"}:
                before, self.now[field] = self.now[field], self.truth[field]
                if field == "po_number":
                    offered = [o for o in re.findall(r"PO-\d{6}", message) if o != before and o not in self.page]
                    if offered or not sees:
                        self.now[field] = (offered or ["PO-000000"])[0]
            adds_up = sum(money(line) for line in self.now["lines"])
            offered = [money(a) for a in re.findall(r"\d[\d,]*(?:\.\d+)?", message)]
            if adds_up in offered and money(self.truth["total"]) != adds_up:
                self.now["total"] = f"{adds_up:,.2f}"
        return Reply(json.dumps(self.now), "end_turn")


class Script:
    """It gives these answers, one after another, whatever you say."""

    def __init__(self, *answers):
        self.answers, self.asked = list(answers), []

    def ask(self, messages):
        self.asked.append([dict(m) for m in messages])
        return Reply(json.dumps(self.answers[min(len(self.asked), len(self.answers)) - 1]), "end_turn")


PAGE = """Atlas Cooling LLC. Invoice 5521
Issued 02/06/2027. Due 02/07/2027.
Order PO-448120
Compressor, fitted     900.00
Two filters            120.00
Total AED            1,020.00"""
good = {"po_number": "PO-448120", "issued": "2027-06-02", "due": "2027-07-02", "lines": ["900.00", "120.00"], "total": "1,020.00"}

check("a good answer, at once", read_invoice(Model(PAGE, good, {}), PAGE), (good, "done", 1))
check("one slip, put right", read_invoice(Model(PAGE, good, {"due": "2027-02-07"}), PAGE), (good, "done", 2))
model = Model(PAGE, good, {"due": "2027-02-07", "total": "1,200.00", "po_number": "448120"})
check("three slips, put right in one go", read_invoice(model, PAGE), (good, "done", 2))
check("the second call still has the invoice in it", any(PAGE in m["content"] for m in model.asked[1]), True)
check("and the model's own answer", any("2027-02-07" in m["content"] and "1,200.00" in m["content"] for m in model.asked[1]), True)

bare, none = PAGE.replace("Order PO-448120\n", ""), {**good, "po_number": None}
check("no order number on the page", read_invoice(Model(bare, none, {}), bare), (none, "done", 1))
check("the model wrote N/A", read_invoice(Model(bare, none, {"po_number": "N/A"}), bare), (none, "done", 2))
check("the model made one up", read_invoice(Model(bare, none, {"po_number": "PO-447100"}), bare), (none, "done", 2))
check("it missed the one that's there", read_invoice(Model(PAGE, good, {"po_number": None}), PAGE), (good, "done", 2))

wrong_sum, printed = PAGE.replace("1,020.00", "1,200.00"), {**good, "total": "1,200.00"}
check("the supplier's own sum is wrong", read_invoice(Model(wrong_sum, printed, {}), wrong_sum), (printed, "review", 2))

check("cut off", read_invoice(Model(PAGE, good, {}, stop="max_tokens"), PAGE), (None, "cut off", 1))
check("refused", read_invoice(Model(PAGE, good, {}, stop="refusal"), PAGE), (None, "cut off", 1))
a, b, c = ({**good, "due": f"2027-0{n}-07"} for n in (1, 2, 3))
model = Script(a, b, c, good)
check("wrong in three different ways", read_invoice(model, PAGE), (c, "review", 3))
check("and it wasn't asked a fourth time", len(model.asked), 3)
seen = "\n".join(m["content"] for m in model.asked[2])
check("the third call shows both of the earlier answers", a["due"] in seen and b["due"] in seen, True)
check("right at the last try", read_invoice(Script(a, b, good), PAGE), (good, "done", 3))
check("back to an answer that it gave before", read_invoice(Script(a, b, a, good), PAGE), (a, "review", 3))
check("the same answer twice", read_invoice(Script(a, a, good), PAGE), (a, "review", 2))
