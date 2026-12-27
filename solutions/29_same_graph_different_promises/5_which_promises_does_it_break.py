# Exercise 29.5: Which promises does it break? (about 40 minutes)
#
# Write the test that you'd run on any runner before you move a job to it.
# `new_runner(world, disk)` starts a worker. Workers that get the same `disk` share what
# they've saved, and a new `{}` is an empty disk.
#
# `worker.send(job, start=[1, 2])` starts a job with two records. `worker.send(job,
# ok=True)` gives a person's answer. Both return `"waiting"` if the job is waiting for a
# person, or the list of its notes if it's over. An undisturbed job with the records 1 and
# 2 returns `"waiting"`, and after a yes it returns `["read 1", "read 2", "paid",
# "mailed"]`. After a no it returns the same without `"paid"`.
#
# The `world` counts: `world.paid` is a list with the job's name for each payment. Set
# `world.die_in = "mail"`, and the next worker to reach the letter raises `Died`, once.
# After that, that worker is gone, so go on with a new one on the same disk.
#
# `broken_promises(new_runner, new_world)` returns a set with the names of the promises
# that this runner breaks:
#
# - `"yes"`: an undisturbed job with a yes gives the right notes, and pays once
# - `"no"`: after a no, the notes are right and nothing is paid
# - `"start twice"`: the start comes twice, then a yes, and the notes are right
# - `"yes twice"`: the yes comes twice, and it's paid once
# - `"jobs apart"`: two jobs wait at the same time, on one worker. The first gets a yes
#   and the second a no, and both end with the right notes
# - `"crash"`: the worker dies at the letter. The next one gets the same yes, the notes
#   are right, and it was paid once
#
# Use a new world and a new disk for each promise. A runner that raises an error during a
# test (other than the `Died` that you asked for) breaks that promise.


def broken_promises(new_runner, new_world) -> set[str]:
    done = ["read 1", "read 2", "paid", "mailed"]
    refused = ["read 1", "read 2", "mailed"]

    def yes(world, start):
        worker = start()
        worker.send("a", start=[1, 2])
        return (worker.send("a", ok=True) == done
                and world.paid == ["a"])

    def no(world, start):
        worker = start()
        worker.send("a", start=[1, 2])
        return (worker.send("a", ok=False) == refused
                and world.paid == [])

    def start_twice(world, start):
        worker = start()
        worker.send("a", start=[1, 2])
        worker.send("a", start=[1, 2])
        return worker.send("a", ok=True) == done

    def yes_twice(world, start):
        worker = start()
        worker.send("a", start=[1, 2])
        worker.send("a", ok=True)
        worker.send("a", ok=True)
        return world.paid == ["a"]

    def jobs_apart(world, start):
        worker = start()
        worker.send("a", start=[1, 2])
        worker.send("b", start=[1, 2])
        return (worker.send("a", ok=True) == done
                and worker.send("b", ok=False) == refused)

    def crash(world, start):
        worker = start()
        worker.send("a", start=[1, 2])
        world.die_in = "mail"
        try:
            worker.send("a", ok=True)
        except Died:
            worker = start()
        return (worker.send("a", ok=True) == done
                and world.paid == ["a"])

    broken = set()
    for test in (yes, no, start_twice, yes_twice,
                 jobs_apart, crash):
        world, disk = new_world(), {}
        try:
            kept = test(world, lambda: new_runner(world, disk))
        except Exception:
            kept = False
        if not kept:
            broken.add(test.__name__.replace("_", " "))
    return broken


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy


class Died(BaseException):
    """The worker's process is gone."""


class World:
    def __init__(self):
        self.paid, self.die_in = [], ""

    def mail(self):
        if self.die_in == "mail":
            self.die_in = ""
            raise Died


class Runner:
    """A small runner, with one thing wrong with it, or nothing."""

    fault = ""

    def __init__(self, world, disk):
        self.world, self.disk, self.memory = world, disk, {}

    def send(self, job, start=None, ok=None):
        fault = self.fault
        name = "all" if fault == "one thread for all" else job
        if fault == "gives each answer to the newest job":
            name = self.disk["newest"] = job if start is not None else self.disk["newest"]
        disk = self.memory if fault == "only in memory" else self.disk
        if name in disk and not (fault == "starts again" and start is not None):
            step, state = copy.deepcopy(disk[name])
        elif name in disk:  # it adds the new input to the old state, as LangGraph does
            step, state = "read", {**copy.deepcopy(disk[name][1]), "todo": list(start)}
        else:
            step, state = "read", {"todo": list(start), "notes": []}
        if ok is not None and fault == "a yes always pays" and step == "end" and ok:
            self.world.paid.append(job)
        if ok is not None and step == "ask":
            state["ok"] = ok
        while step != "end":
            if step == "read":
                state["notes"].append(f"read {state['todo'].pop(0)}")
                step = "read" if state["todo"] else "ask"
            elif step == "ask":
                if "ok" not in state:
                    break
                step = "pay" if state["ok"] or fault == "never hears a no" else "mail"
            elif step == "pay":
                self.world.paid.append(job)
                state["notes"].append("paid")
                step = "mail"
            else:
                self.world.mail()
                state["notes"].append("mailed")
                step = "end"
            if not (fault == "saves late" and step == "mail"):
                disk[name] = copy.deepcopy((step, state))
        if fault == "breaks on the second yes" and ok and getattr(self, "said", False):
            raise RuntimeError("this job is over")
        self.said = bool(ok)
        if step == "ask":
            return "waiting"
        return state["notes"][:-1] if fault == "loses the last note" else state["notes"]


def runner(name):
    return type("Runner", (Runner,), {"fault": name})


for fault, wanted in (
    ("", set()),
    ("starts again", {"start twice"}),
    ("a yes always pays", {"yes twice"}),
    ("never hears a no", {"no", "jobs apart"}),
    ("saves late", {"crash"}),
    ("only in memory", {"crash"}),
    ("one thread for all", {"jobs apart"}),
    ("breaks on the second yes", {"yes twice"}),
    ("gives each answer to the newest job", {"jobs apart"}),
    ("loses the last note", {"yes", "no", "start twice", "jobs apart", "crash"}),
):
    check(f"a runner that {fault}" if fault else "a runner with nothing wrong", broken_promises(runner(fault), World), wanted)
