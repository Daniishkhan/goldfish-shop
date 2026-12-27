# Exercise 40.2: The helper wasn't in the meeting (about 15 minutes)
#
# `write_brief` is all that a helper will ever know about the job. This one says "Check
# the letters to Alder Forge." The helper doesn't know where they are, which rules hold,
# or what to give back.
#
# `job` has a `goal`, a list of `rules`, the `shape` of the answer, and `files`, with a
# path for each borrower. It also has `notes`, which is what the analyst and the agent
# have been chatting about. Write a brief, as text, with:
#
# - the goal
# - the path of this borrower's file, and of no other
# - every rule, word for word
# - the shape of the answer
# - how many cents it may spend
#
# Leave the notes out. They're long, and they're about other borrowers.


def write_brief(job: dict, borrower: str, cents: int) -> str:
    return "\n".join([
        f"Goal: {job['goal']}",
        f"Borrower: {borrower}",
        f"Read: {job['files'][borrower]}, and no other file",
        *(f"Rule: {rule}" for rule in job["rules"]),
        f"Give back: {job['shape']}",
        f"You may spend {cents} cents.",
    ])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import re

job = {
    "goal": "find every customer that this borrower names",
    "rules": ["Use the audited figures, never the forecast.", "If a customer isn't named, write 'unnamed'."],
    "shape": "a list of customers, each with its share of sales and the page",
    "files": {"Alder Forge": "credit/alder.txt", "Corvo Castings": "credit/corvo.txt", "Garrow Springs": "credit/garrow.txt"},
    "notes": ["Garrow was late with its accounts again.", "The analyst thinks that Corvo is fine."],
}
other = {
    "goal": "find out who owns the building",
    "rules": ["Look at the lease, and not at the letterhead.", "Dates are day first.", "Don't guess a name."],
    "shape": "one name, or 'not in the file'",
    "files": {"Selby Linen": "leases/selby.pdf", "Marlow Print": "leases/marlow.pdf"},
    "notes": ["Selby moved in June."],
}

for what, borrower, cents in ((job, "Corvo Castings", 37), (job, "Alder Forge", 41), (other, "Marlow Print", 8)):
    brief = write_brief(what, borrower, cents)
    check(f"{borrower}: the brief is text", isinstance(brief, str), True)
    check("it says what the goal is", what["goal"] in brief, True)
    paths = [path for path in what["files"].values() if path in brief]
    check("the files that it sends the helper to", paths, [what["files"][borrower]])
    check("rules that are missing", [rule for rule in what["rules"] if rule not in brief], [])
    check("it says what to give back", what["shape"] in brief, True)
    check("it says what the helper may spend", str(cents) in re.findall(r"\d+", brief), True)
    check("notes that got in", [note for note in what["notes"] if note in brief], [])
    names = [name for name in what["files"] if name != borrower and name.split()[0].lower() in brief.lower()]
    check("other borrowers in it", names, [])
