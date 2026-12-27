# Exercise 42.2: The same words, twice (about 10 minutes)
#
# The agent writes its report as a step called `report`, and the words are saved as
# events. The worker died halfway, so the step was run again, and the page shows both
# tries, one after the other.
#
# Every event says which `step` it belongs to and which `attempt` that was. `add` puts one
# event on the page, where `page[step]` holds the text of that step and the attempt that
# it came from. Change `add` so that:
#
# - words from a newer attempt replace what the older one wrote
# - words from an older attempt that turn up late are ignored. (That worker wasn't dead,
#   only slow.)
# - other steps aren't touched


def add(page: dict, event: dict) -> None:
    step, attempt = event["step"], event["attempt"]
    old = page.get(step, {"attempt": attempt, "text": ""})
    if attempt < old["attempt"]:
        return
    if attempt > old["attempt"]:
        old = {"text": ""}
    page[step] = {"attempt": attempt,
                  "text": old["text"] + event["text"]}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def show(*events):
    page = {}
    for step, attempt, text in events:
        add(page, {"step": step, "attempt": attempt, "text": text})
    return page


R, S = "report", "summary"
check("one try", show((R, 1, "It owes "), (R, 1, "$30 million.")),
      {R: {"attempt": 1, "text": "It owes $30 million."}})
check("the second try replaces the first",
      show((R, 1, "The company "), (R, 1, "owes $3"), (R, 2, "It owes "), (R, 2, "$30 million.")),
      {R: {"attempt": 2, "text": "It owes $30 million."}})
check("late words from the first try",
      show((R, 1, "The company "), (R, 2, "It owes "), (R, 1, "owes $3"), (R, 2, "$30 million.")),
      {R: {"attempt": 2, "text": "It owes $30 million."}})
check("a third try, after a second that said nothing",
      show((R, 1, "The company "), (R, 3, "It owes "), (R, 3, "$30 million."), (R, 1, " x")),
      {R: {"attempt": 3, "text": "It owes $30 million."}})
check("another step keeps its words",
      show((S, 1, "Lend. "), (R, 1, "The company "), (R, 2, "It owes "), (S, 1, "But ask.")),
      {S: {"attempt": 1, "text": "Lend. But ask."}, R: {"attempt": 2, "text": "It owes "}})
check("the same words twice in one try are meant that way",
      show((R, 1, "very "), (R, 1, "very "), (R, 1, "late"))[R]["text"], "very very late")
page = {R: {"attempt": 1, "text": "The company "}}
add(page, {"step": R, "attempt": 2, "text": ""})
check("a new try that has no words yet clears the old ones", page[R], {"attempt": 2, "text": ""})
