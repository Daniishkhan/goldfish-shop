# Exercise 3.1: The floor that hid everything (about 5 minutes)
#
# A search shows a page only if its score reaches the floor. The floor was 0.80 with the
# old embedding model, and it worked well. With the new model, the search finds nothing at
# all.
#
# Here are ten real questions with their best score from the new model. Five of them have
# a page that answers them, and five don't. Set `FLOOR` so that all five pages are shown,
# and at most one of the other five questions gets a page.

FLOOR = 0.33  # <- change this number

has_a_page = {
    "get my money back": 0.71,
    "my card was stolen": 0.63,
    "when do you open on Saturday": 0.58,
    "i can't get into my account": 0.44,
    "why was I charged twice": 0.39,
}
has_no_page = {
    "do you insure pets": 0.41,
    "are you hiring": 0.27,
    "what's the exchange rate tomorrow": 0.21,
    "can you fix my phone": 0.18,
    "where can I park": 0.12,
}

for name, scores in (("has a page", has_a_page),
                     ("has no page", has_no_page)):
    shown = [q for q, s in scores.items() if s >= FLOOR]
    print(f"{name}: {len(shown)} of {len(scores)} get one")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


hidden = [q for q, score in has_a_page.items() if score < FLOOR]
wrong = [q for q, score in has_no_page.items() if score >= FLOOR]
check("questions whose page is hidden", hidden, [])
check(f"questions without a page that get one: {len(wrong)}, and 1 is allowed", len(wrong) <= 1, True)
