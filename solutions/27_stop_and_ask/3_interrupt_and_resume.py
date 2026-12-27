# Exercise 27.3: Interrupt and resume
#
# Build `InterruptRunner` with `start(thread_id, node, state)` and `resume(thread_id,
# node, value)`. When `node(state, interrupt)` calls `interrupt(prompt)` without a stored
# answer for that call index, `interrupt` must raise `Pause(prompt)` so the runner saves
# the prompt and returns `("waiting", prompt)`. When resumed with `value`, append `value`
# to the thread's answers, re-run `node` from the top feeding stored answers in order, and
# when `node` returns an update dict, merge it into `state` and return `("done",
# new_state)`.


class Pause(Exception):
    def __init__(self, prompt):
        self.prompt = prompt


class InterruptRunner:
    def __init__(self):
        self.threads = {}

    def _exec(self, thread_id: str, node):
        slot = self.threads[thread_id]
        idx = 0

        def interrupt(prompt):
            nonlocal idx
            if idx < len(slot["answers"]):
                val = slot["answers"][idx]
                idx += 1
                return val
            raise Pause(prompt)

        try:
            upd = node(dict(slot["state"]), interrupt)
            slot["state"] = {**slot["state"], **upd}
            return ("done", dict(slot["state"]))
        except Pause as p:
            return ("waiting", p.prompt)

    def start(self, thread_id: str, node, state: dict):
        self.threads[thread_id] = {"state": dict(state), "answers": []}
        return self._exec(thread_id, node)

    def resume(self, thread_id: str, node, value):
        self.threads[thread_id]["answers"].append(value)
        return self._exec(thread_id, node)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def refund_approval(state, interrupt):
    ok = interrupt(f"Refund {state['order']}?")
    if not ok:
        return {"status": "denied"}
    note = interrupt("Reason?")
    return {"status": "approved", "reason": note}


ir = InterruptRunner()
check("pauses on first question", ir.start("t1", refund_approval, {"order": "812"}), ("waiting", "Refund 812?"))
check("pauses on second question", ir.resume("t1", refund_approval, True), ("waiting", "Reason?"))
check("finishes on second answer", ir.resume("t1", refund_approval, "9 days late"), ("done", {"order": "812", "status": "approved", "reason": "9 days late"}))

ir2 = InterruptRunner()
check("separate thread starts fresh", ir2.start("t2", refund_approval, {"order": "900"}), ("waiting", "Refund 900?"))
check("denied skips second question", ir2.resume("t2", refund_approval, False), ("done", {"order": "900", "status": "denied"}))
