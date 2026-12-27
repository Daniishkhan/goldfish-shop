# Exercise 7.2: What do you do about each one? (about 10 minutes)
#
# This function knows one way for an answer to go wrong. So refusals, pauses and broken
# streams all get used as if they were finished.
#
# `reason` is the stop reason, or `None` if the stream broke before there was one. `tries`
# is how many times you've asked so far, so it's 1 after the first answer. Return one of
# these:
#
# - `"use"`: the model finished.
# - `"longer"`: it reached `max_tokens`. Ask again with a higher limit, but only after
#   the first try. If it's cut off again, it goes to a person.
# - `"again"`: the stream broke. Ask again, up to three tries. After the third, it goes
#   to a person.
# - `"send back"`: `pause_turn`. The provider wants the reply back, so that the model
#   can go on.
# - `"run the tool"`: `tool_use`. It's asking for a tool.
# - `"person"`: everything else. That's a refusal, a full context window, and any stop
#   reason that doesn't exist yet.


def next_step(reason, tries):
    if reason == "end_turn":
        return "use"
    if reason == "max_tokens" and tries == 1:
        return "longer"
    if reason is None and tries < 3:
        return "again"
    if reason == "pause_turn":
        return "send back"
    if reason == "tool_use":
        return "run the tool"
    return "person"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


for reason, tries, wanted in (
    ("end_turn", 1, "use"),
    ("end_turn", 3, "use"),
    ("max_tokens", 1, "longer"),
    ("max_tokens", 2, "person"),
    ("max_tokens", 3, "person"),
    (None, 1, "again"),
    (None, 2, "again"),
    (None, 3, "person"),
    ("pause_turn", 1, "send back"),
    ("pause_turn", 4, "send back"),
    ("tool_use", 1, "run the tool"),
    ("tool_use", 5, "run the tool"),
    ("refusal", 1, "person"),
    ("refusal", 2, "person"),
    ("model_context_window_exceeded", 1, "person"),
    ("model_context_window_exceeded", 2, "person"),
    ("invented_next_year", 1, "person"),
    ("end_turn_early", 1, "person"),
):
    check(f"{reason}, after {tries}", next_step(reason, tries), wanted)
