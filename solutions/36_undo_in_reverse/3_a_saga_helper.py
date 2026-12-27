# Exercise 36.3: A Saga helper
#
# Write `Saga` with two methods: - `add(action, undo)`: records a `(action, undo)` pair. -
# `run()`: iterates through the pairs, registering each `undo` before calling `action()`.
# If all actions succeed, return `("ok", results)` where `results` is the list of action
# return values. If any `action()` raises, unwind all registered undos in reverse order
# (catching any `Exception` an `undo()` raises so earlier undos still run) and return
# `("rolled_back", undo_errors)` where `undo_errors` is the list of `str(err)` from failed
# undos.


class Saga:
    def __init__(self):
        self.steps = []

    def add(self, action, undo):
        self.steps.append((action, undo))

    def run(self):
        undos = []
        results = []
        try:
            for action, undo in self.steps:
                undos.append(undo)
                results.append(action())
            return ("ok", results)
        except Exception:
            errors = []
            for undo in reversed(undos):
                try:
                    undo()
                except Exception as err:
                    errors.append(str(err))
            return ("rolled_back", errors)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


log = []
s1 = Saga()
s1.add(lambda: (log.append("f"), "fl_1")[1], lambda: log.append("undo_f"))
s1.add(lambda: (log.append("h"), "ht_2")[1], lambda: log.append("undo_h"))
check("happy path", s1.run(), ("ok", ["fl_1", "ht_2"]))
check("no undos run on success", log, ["f", "h"])

log.clear()
def fail():
    raise RuntimeError("sold out")

def broken_undo():
    log.append("undo_h_failed")
    raise RuntimeError("hotel api down")

s2 = Saga()
s2.add(lambda: log.append("f"), lambda: log.append("undo_f"))
s2.add(lambda: log.append("h"), broken_undo)
s2.add(fail, lambda: log.append("undo_c"))
status, errs = s2.run()
check("rolled back status", status, "rolled_back")
check("undo error captured", errs, ["hotel api down"])
check("all earlier undos ran despite hotel undo error", log, ["f", "h", "undo_c", "undo_h_failed", "undo_f"])
