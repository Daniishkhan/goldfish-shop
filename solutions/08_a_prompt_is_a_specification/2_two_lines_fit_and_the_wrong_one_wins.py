# Exercise 8.2: Two lines fit, and the wrong one wins (about 10 minutes)
#
# No code this time. Repair the prompt, so that it says what the airline's policy says:
#
# - If the airline cancelled the flight, it's a refund, whatever else is true.
# - Otherwise, a passenger who's ill goes to a person, whatever the ticket.
# - Otherwise a Flex ticket gets a refund, and a Basic ticket doesn't.
# - Anything else, like the new Group ticket, goes to a person.
#
# A stand-in called `follow` plays the model. It reads from the top, and does what the
# first line that fits tells it to. A line looks like `Flex ticket: refund`, and ends in
# `refund`, `no refund` or `person`. You can add a reason after that. The words that
# `follow` understands are cancelled, ill, Flex, Basic and anything else. If two of them
# are in one line, both have to be true. If no line fits, it guesses, like a model that
# hasn't been given a way out.

PROMPT = """
You answer refund requests for an airline.
Go down the list, and stop at the first line that fits.

We cancelled the flight: refund. The law says so.
Passenger who is ill: person.
Flex ticket: refund.
Basic ticket: no refund.
Anything else: person.
"""


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import re

WORDS = {
    "cancelled": lambda b: b["cancelled"],
    "ill": lambda b: b.get("ill", False),
    "flex": lambda b: b["fare"] == "Flex",
    "basic": lambda b: b["fare"] == "Basic",
    "else": lambda b: True,
}


def follow(prompt, booking, no_line_fits="refund"):
    """Stands in for the model. It takes the first line that fits, and it doesn't read what's in <message>.

    A line looks like "Flex ticket: refund". If it has several of the WORDS in it, all of them have to be true.
    """
    prompt = re.sub(r"(?s)<message>\n.*?\n</message>", "", prompt)
    for line in prompt.splitlines():
        found = re.match(r"(.+?):\s*(no refund|refund|person)\b", line, re.I)
        if not found:
            continue
        when, _, unless = found[1].lower().partition("unless")
        words, but = ([fits for word, fits in WORDS.items() if re.search(rf"\b{word}\b", part)] for part in (when, unless))
        if words and all(fits(booking) for fits in words) and not any(fits(booking) for fits in but):
            return found[2].lower()
    return no_line_fits


def ticket(fare, cancelled=False, ill=False):
    return {"fare": fare, "cancelled": cancelled, "ill": ill}


for name, booking, right in (
    ("a Basic ticket", ticket("Basic"), "no refund"),
    ("a Flex ticket", ticket("Flex"), "refund"),
    ("a Basic ticket, and we cancelled", ticket("Basic", cancelled=True), "refund"),
    ("a Flex ticket, and we cancelled", ticket("Flex", cancelled=True), "refund"),
    ("a Basic ticket, and the passenger is ill", ticket("Basic", ill=True), "person"),
    ("a Flex ticket, and the passenger is ill", ticket("Flex", ill=True), "person"),
    ("Basic, ill, and we cancelled", ticket("Basic", cancelled=True, ill=True), "refund"),
    ("Flex, ill, and we cancelled", ticket("Flex", cancelled=True, ill=True), "refund"),
    ("a Group ticket, which no line mentions", ticket("Group"), "person"),
    ("a Group ticket, and we cancelled", ticket("Group", cancelled=True), "refund"),
    ("a Group ticket, and the passenger is ill", ticket("Group", ill=True), "person"),
):
    check(name, follow(PROMPT, booking), right)
