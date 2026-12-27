# Exercise 26.5: Kill it after every step (about 30 minutes)
#
# Write the test that would have warned the bank. `crash_test(job, steps)` stops a job
# once in each of its steps, lets a clean server carry on, and tells you where that went
# wrong.
#
# - `job()` gives you a new world, with nothing saved in it.
# - `world.server()` gives you a clean server in that world.
# - `server.run()` carries on from the last checkpoint, and returns what the job found
#   out. An error can come out of it, if the job notices that something's missing.
# - `server.run(dies_in=3)` raises `Died` in step 3, at the worst moment: when the work
#   is done and the checkpoint isn't saved.
# - `world.sent` is a list of everything that was sent to other systems.
#
# Compare each step, from 1 to `steps`, with a run that was never stopped. Return a dict
# with a line for each step that went wrong:
#
# - `"didn't stop"` if `run(dies_in=…)` never raised `Died`, because then you haven't
#   tested anything
# - `"failed"` if carrying on raised an error
# - `"different"` if what it returned, or what was sent, isn't the same as in the run
#   that was never stopped
#
# Leave out the steps that went well. So `{}` is a job that survives everything.


class Died(BaseException):
    """The server is gone, with its disk."""


def crash_test(job, steps):
    world = job()
    wanted = (world.server().run(), world.sent)
    wrong = {}
    for step in range(1, steps + 1):
        world = job()
        try:
            world.server().run(dies_in=step)
            wrong[step] = "didn't stop"
            continue
        except Died:
            pass
        try:
            found = world.server().run()
        except Exception:
            wrong[step] = "failed"
            continue
        if (found, world.sent) != wanted:
            wrong[step] = "different"
    return wrong


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json


class World:
    TEXTS = ["Sales rose by 4%.", "The company faces a lawsuit over its pipes.", "A new plant opened."]

    def __init__(self, **faults):
        self.faults, self.saved, self.bucket, self.sent = faults, None, {}, []

    def server(self):
        return Server(self)


class Server:
    """Three fetches, a search, and a letter: five steps. Each fault is one from the chapter."""

    def __init__(self, world):
        self.world, self.disk = world, {}

    def run(self, dies_in=None):
        world, faults = self.world, self.world.faults
        files = self.disk if faults.get("on_disk") else world.bucket
        step, facts = json.loads(world.saved) if world.saved else (0, {"names": []})
        while step < 5:
            step += 1
            if faults.get("saves_first"):
                world.saved = json.dumps([step, facts])
            if step <= 3:
                files[f"filing-{step}"] = world.TEXTS[step - 1]
                facts["names"].append(f"filing-{step}")
            elif step == 4:
                texts = [files[name] for name in facts["names"]] if faults.get("notices") else files.values()
                facts["lawsuits"] = sum("lawsuit" in text for text in texts)
            elif not (faults.get("has_a_key") and world.sent):
                world.sent.append(f"lawsuits: {facts.get('lawsuits')}")
            if step == dies_in and not faults.get("cant_be_stopped"):
                raise Died
            if not faults.get("saves_first"):
                world.saved = json.dumps([step, facts])
        return facts


def job(**faults):
    return lambda: World(**faults)


check("a job that survives everything", crash_test(job(has_a_key=True), 5), {})
check("a letter without a key goes out twice", crash_test(job(), 5), {5: "different"})
check("files on the server's own disk", crash_test(job(has_a_key=True, on_disk=True), 5), {3: "different", 4: "different"})
check("the same, in a job that notices a missing file", crash_test(job(has_a_key=True, on_disk=True, notices=True), 5), {2: "failed", 3: "failed", 4: "failed"})
check("only its first three steps", crash_test(job(has_a_key=True, on_disk=True), 3), {3: "different"})
check("a job that saves before the work", crash_test(job(has_a_key=True, saves_first=True), 5), dict.fromkeys(range(1, 5), "different"))
check("a job that can't be stopped", crash_test(job(has_a_key=True, cant_be_stopped=True), 5), dict.fromkeys(range(1, 6), "didn't stop"))
