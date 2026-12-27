# Exercise 43.2: The span that never ends (about 10 minutes)
#
# This `span` writes its row when the work is over. So a run that's still going isn't in
# `rows`, and neither is one that ended with an error.
#
# Change it so that:
#
# - the row is in `rows` before the work starts, with `ended` still `None`
# - `ended` gets the time when the work is over, also after an error
# - after an error, `error` is the name of its type, like `"ValueError"`, and the error
#   still reaches the code outside

from contextlib import contextmanager


@contextmanager
def span(rows, name, clock):
    row = {"name": name, "started": clock.now(), "ended": None,
           "cents": 0, "error": None}
    rows.append(row)
    try:
        yield row
    except Exception as error:
        row["error"] = type(error).__name__
        raise
    finally:
        row["ended"] = clock.now()


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Clock:
    t = 100

    def now(self):
        return self.t


def attempt(error=None, seconds=30):
    """One run with one model call in it. Gives the rows, what was in them during the call, and what came out."""
    rows, clock, out = [], Clock(), None
    try:
        with span(rows, "run", clock):
            with span(rows, "model", clock) as call:
                during = [dict(r) for r in rows]
                clock.t += seconds
                call["cents"] = 4
                if error:
                    raise error
            clock.t += 5
    except Exception as problem:
        out = problem
    return rows, during, out


rows, during, out = attempt()
check("while the model is working, the rows are", [r["name"] for r in during], ["run", "model"])
check("and none of them has ended", [r["ended"] for r in during], [None, None])
check("no error was invented", (out, [r["error"] for r in rows]), (None, [None, None]))
check("each piece is there once", [r["name"] for r in rows], ["run", "model"])
check("the call ended after 30 seconds, and the run 5 later", [r["ended"] for r in rows], [135, 130])
check("what the call cost is still on it", rows[1]["cents"], 4)

for problem, seconds in ((ValueError("the papers won't open"), 12), (TimeoutError(), 47)):
    kind = type(problem).__name__
    rows, during, out = attempt(problem, seconds)
    check(f"a {kind}: the code outside gets it", out is problem, True)
    check("the rows are", [(r["name"], r["error"]) for r in rows], [("run", kind), ("model", kind)])
    check("they ended when it happened", [r["ended"] for r in rows], [100 + seconds] * 2)
    check("and the call still cost", rows[1]["cents"], 4)
