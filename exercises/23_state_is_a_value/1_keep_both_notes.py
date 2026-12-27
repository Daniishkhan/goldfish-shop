# Exercise 23.1: Keep both notes
#
# Two parallel workers return findings for `"notes"`. Right now `"notes"` uses `replace`,
# so the second worker overwrites the first. Change the reducer on `"notes"` from
# `"replace"` to `"append"` so both findings survive.


def combine(current, update, mode):
    if mode == "replace":
        return update
    if mode == "append":
        return [*(current or []), *update]
    raise ValueError(mode)


REDUCERS = {
    "notes": "replace",  # <- change this line
}

state = {"notes": ["9 days late"]}
for update in ({"notes": ["policy: 30d"]}, {"notes": ["vip: yes"]}):
    state = {**state, "notes": combine(state["notes"], update["notes"], REDUCERS["notes"])}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


print("notes:", state["notes"])
check("all three notes are kept", state["notes"], ["9 days late", "policy: 30d", "vip: yes"])
