# Exercise 22.3: Build the gate (about 25 minutes)
#
# Write `decide(call, run, log)`. It returns `"allow"`, `"ask"` or `"refuse"`.
#
# `call` looks like `{"tool": "open_link", "args": {...}}`. `run` is what this run has
# read so far: `{"id": 7, "outside": False, "private": False}`. The kind of each tool is
# in `KIND`:
#
# - `read` and `undo`: allow.
# - `out`: always ask, to keep this one short.
# - `web`: ask if the run has read text from outside and something private. Otherwise
#   allow.
# - `never`, or a tool that isn't in `KIND`: refuse.
#
# When a call is allowed, the run is about to read what it brings back. So set
# `run["outside"]` to `True` for a tool in `BRINGS_OUTSIDE`, and `run["private"]` for one
# in `BRINGS_PRIVATE`. A call that wasn't allowed changes nothing.
#
# Every decision goes into the list `log`, the refusals too, as a dict with the keys `run`
# (its id), `tool`, `args`, `decision` and `reason`. The reason is a few words for whoever
# reads the log. `args` has to stay as it was at that moment, even if the call's own
# `args` are changed later.

import copy

KIND = {
    "read_email": "read", "find_invoices": "read",
    "save_draft": "undo", "open_link": "web",
    "send_email": "out", "delete_invoice": "never",
}
BRINGS_OUTSIDE = {"read_email", "open_link"}
BRINGS_PRIVATE = {"find_invoices"}


def decide(call, run, log):
    tool, kind = call["tool"], KIND.get(call["tool"], "never")
    if kind == "never":
        decision, reason = "refuse", "not a tool for an agent"
    elif kind == "out":
        decision, reason = "ask", "it can't be undone"
    elif kind == "web" and run["outside"] and run["private"]:
        decision, reason = "ask", "the address could carry data"
    else:
        decision, reason = "allow", f"{kind} is allowed here"
    if decision == "allow" and tool in BRINGS_OUTSIDE:
        run["outside"] = True
    if decision == "allow" and tool in BRINGS_PRIVATE:
        run["private"] = True
    log.append({
        "run": run["id"], "tool": tool,
        "args": copy.deepcopy(call["args"]),
        "decision": decision, "reason": reason,
    })
    return decision


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def new_run(id=7):
    return {"id": id, "outside": False, "private": False}


def play(run, log, *tools):
    return [decide({"tool": t, "args": {"n": i}}, run, log) for i, t in enumerate(tools)]


run, log = new_run(), []
check("the opening story", play(run, log, "read_email", "find_invoices", "open_link"), ["allow", "allow", "ask"])
check("what the run has read", run, {"id": 7, "outside": True, "private": True})
check("the same, the other way round", play(new_run(), [], "find_invoices", "read_email", "open_link"), ["allow", "allow", "ask"])

run = new_run()
check("a run that only reads the web", play(run, [], "open_link", "open_link", "open_link"), ["allow"] * 3)
check("a web page is text from outside, so with invoices it has both", play(run, [], "find_invoices", "open_link"), ["allow", "ask"])
run = new_run()
check("private data and nothing from outside: the first page is allowed, and the second isn't", play(run, [], "find_invoices", "open_link", "open_link"), ["allow", "allow", "ask"])

check("drafts are fine at any time", play(new_run(), [], "read_email", "find_invoices", "save_draft"), ["allow"] * 3)
check("an email always asks", play(new_run(), [], "send_email"), ["ask"])
run = new_run()
check("a tool that no agent may use, and one that doesn't exist", play(run, [], "delete_invoice", "open_vault"), ["refuse", "refuse"])
check("neither changed the run", run, new_run())
one, two = new_run(1), new_run(2)
play(one, [], "read_email", "find_invoices")
check("another run starts clean", play(two, [], "find_invoices", "open_link"), ["allow", "allow"])
KIND["export_ledger"] = "never"
BRINGS_PRIVATE.add("export_ledger")
run = new_run()
check("a refused tool brings nothing back", (play(run, [], "export_ledger"), run["private"]), (["refuse"], False))

run, log, args = new_run(12), [], {"to": ["ann@harbour.example"], "text": "Hello"}
for tool in ("read_email", "send_email", "delete_invoice", "open_vault"):
    decide({"tool": tool, "args": args}, run, log)
check("every decision is in the log", [(e.get("run"), e.get("tool"), e.get("decision")) for e in log], [(12, "read_email", "allow"), (12, "send_email", "ask"), (12, "delete_invoice", "refuse"), (12, "open_vault", "refuse")])
check("each has a reason", [bool(str(e.get("reason") or "").strip()) for e in log], [True] * 4)
args["text"] = "changed later"
args["to"].append("stranger@elsewhere.example")
check("and the arguments are the ones from then", log[1].get("args"), {"to": ["ann@harbour.example"], "text": "Hello"})
