# Exercise 42.3: Pick up after event n
#
# Write `events_after(run, n)` and `Client`. `run` is a list of event dicts `{"id": int,
# "kind": str, "data": str}` stored in increasing `id` order. `events_after(run, n)`
# returns all events in `run` with `ev["id"] > n`, in order. `Client` starts with `cursor
# = 0` and `seen = []`. `Client.catch_up(run)` fetches `events_after(run, self.cursor)`,
# appends each event to `self.seen` (never adding an event whose `id <= self.cursor`), and
# updates `self.cursor` to the latest `id` seen. Return the number of newly applied
# events.


def events_after(run: list[dict], n: int) -> list[dict]:
    return [ev for ev in run if ev["id"] > n]


class Client:
    def __init__(self):
        self.cursor = 0
        self.seen = []

    def catch_up(self, run: list[dict]) -> int:
        fresh = events_after(run, self.cursor)
        for ev in fresh:
            if ev["id"] > self.cursor:
                self.seen.append(ev)
                self.cursor = ev["id"]
        return len(fresh)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


run = [
    {"id": 1, "kind": "token", "data": "Hi"},
    {"id": 2, "kind": "progress", "data": "50%"},
]
check("events_after 0", [e["id"] for e in events_after(run, 0)], [1, 2])
check("events_after 1", [e["id"] for e in events_after(run, 1)], [2])
check("events_after 2", events_after(run, 2), [])

c = Client()
check("first catch up", c.catch_up(run), 2)
check("cursor is 2", c.cursor, 2)
check("repeat catch up adds nothing", c.catch_up(run), 0)

run.append({"id": 3, "kind": "approval", "data": "ok to pay?"})
run.append({"id": 4, "kind": "token", "data": " waiting"})
check("reconnect after drop", c.catch_up(run), 2)
check("client saw all 4 in order", [e["id"] for e in c.seen], [1, 2, 3, 4])
check("approval was not skipped", c.seen[2]["kind"], "approval")
