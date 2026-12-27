# Exercise 51.2: The signal that fires when people are happy (about 10 minutes)
#
# `needs_reading` decides which conversations go on the pile for people to read. It flags
# every customer who asks two questions, and every customer who gets an answer and leaves.
# Most of those are fine.
#
# A conversation is a list of events, in order. `("asks", "bill")` is a question, with its
# topic. `("answer", "")` is the assistant's reply. `("thanks", "")` and `("pays", "")`
# are signs that whatever was asked before them is settled. `("calls", "")` means that the
# customer rang the call centre.
#
# Return `True` in two cases, and `False` in all others:
#
# - The customer asks about a topic that they've asked about before, and there was no
#   `thanks` or `pays` in between.
# - The customer calls.


def needs_reading(events: list[tuple[str, str]]) -> bool:
    unsettled = set()
    for what, topic in events:
        if what == "calls":
            return True
        if what in ("thanks", "pays"):
            unsettled.clear()
        if what == "asks":
            if topic in unsettled:
                return True
            unsettled.add(topic)
    return False


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


A, T, P, C = ("answer", ""), ("thanks", ""), ("pays", ""), ("calls", "")


def ask(topic):
    return ("asks", topic)


check("one question, one answer, and they leave", needs_reading([ask("bill"), A]), False)
check("two questions about different things", needs_reading([ask("bill"), A, ask("moving"), A]), False)
check("the same question twice", needs_reading([ask("bill"), A, ask("bill"), A]), True)
check("the same question, with another one in between", needs_reading([ask("bill"), A, ask("moving"), A, ask("bill"), A]), True)
check("asks, pays, and asks about the next bill", needs_reading([ask("bill"), A, P, ask("bill"), A]), False)
check("asks twice, and says thanks at the end", needs_reading([ask("bill"), A, ask("bill"), A, T]), True)
check("says thanks for one thing, and then asks twice about another", needs_reading([ask("bill"), A, T, ask("solar"), A, ask("solar"), A]), True)
check("two things settled by one thank-you, and one comes up again", needs_reading([ask("bill"), A, ask("moving"), A, T, ask("bill"), A]), False)
check("says thanks, and then asks the same thing twice more", needs_reading([ask("bill"), A, T, ask("bill"), A, ask("bill"), A]), True)
check("one question, and then a phone call", needs_reading([ask("bill"), A, C]), True)
check("says thanks, and calls all the same", needs_reading([ask("bill"), A, T, C]), True)
check("calls, and then writes thanks", needs_reading([ask("bill"), A, C, T]), True)
check("nothing happened at all", needs_reading([]), False)
