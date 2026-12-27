# Exercise 37.5: Will the fix arrive? (about 25 minutes)
#
# A replay test tells you which running jobs a deploy would stop. Write the report that
# also says which ones it would leave as they are. Run it before you deploy.
#
# `histories` is a dictionary from each open job to its history. `pretend` has a made-up
# answer for each step, because nothing real may happen in a rehearsal. `wanted` is the
# name of the new step. Put each job in one of three groups:
#
# - `stops`: the new code and the job's history don't agree
# - `fixed`: the job would do `wanted`, as a new step, within the next `more` new steps.
#   The step that it would do next is the first of them.
# - `old way`: all the others
#
# `Rerun(workflow, job, history)` replays a job for you, and handles `patched`. If the
# history doesn't fit, it raises `Mismatch`, straight away. After that, `rerun.asks` is
# the name of the next new step, or `None` if the job has ended, and `rerun.answer(value)`
# goes on to the one after it. `answer` can raise nothing.
#
# `deploy_report` returns a dictionary with the three groups, each a sorted list of jobs,
# and with `reached`: the share of the open jobs that are in `fixed`, rounded to 2 places.
# If there are no open jobs, `reached` is `None`.


def deploy_report(workflow, histories, pretend, wanted,
                  more=10):
    groups = {"stops": [], "fixed": [], "old way": []}
    for job, history in sorted(histories.items()):
        try:
            rerun = Rerun(workflow, job, history)
        except Mismatch:
            groups["stops"].append(job)
            continue
        group = "old way"
        for _ in range(more):
            if rerun.asks == wanted:
                group = "fixed"
            if rerun.asks in (wanted, None):
                break
            rerun.answer(pretend[rerun.asks])
        groups[group].append(job)
    reached = None
    if histories:
        share = len(groups["fixed"]) / len(histories)
        reached = round(share, 2)
    return {**groups, "reached": reached}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Mismatch(Exception):
    """The code and the history don't agree."""


class Rerun:
    """Replays a job, and stops at the first step that isn't in its history."""

    def __init__(self, workflow, job, history):
        self.steps, self.history, self.at, self.told = workflow(job), list(history), 0, {}
        self.on(None)

    def on(self, result):
        while True:
            try:
                name, *args = self.steps.send(result)
            except StopIteration:
                self.asks = None
                return
            if name == "patched":
                note = ("patched", args[0])
                if args[0] not in self.told:
                    if self.at == len(self.history):
                        self.history.append(note)
                    self.told[args[0]] = self.history[self.at] == note
                    self.at += self.told[args[0]]
                result = self.told[args[0]]
                continue
            if self.at == len(self.history):
                self.asks = name
                return
            was, result = self.history[self.at]
            if was != name:
                raise Mismatch(f"step {self.at + 1} was {was}, not {name}")
            self.at += 1

    def answer(self, value):
        if self.asks is None:
            raise RuntimeError("the job has ended, so there's nothing to answer")
        self.history.append((self.asks, value))
        self.at += 1
        self.on(value)


WEEK = [("read_reply", "not yet"), ("remind", None), ("wait", None)]
pretend = {"read_reply": "not yet", "remind": None, "wait": None, "still_wanted": True, "move_money": "moved"}


def workflow(style):
    def transfer(job):
        week = 0
        while True:
            week += 1
            new = True if style == "unguarded" else (yield "patched", {"one": "ask", "weekly": f"ask-{week}"}[style])
            if new and not (yield "still_wanted", job):
                return "cancelled"
            if (yield "read_reply", job) == "yes":
                return (yield "move_money", job)
            yield "remind", job
            yield "wait", job
    return transfer


asked = [("patched", "ask"), ("still_wanted", True)]
histories = {"815": asked + WEEK + [("still_wanted", True)], "812": WEEK * 6, "813": WEEK * 2 + WEEK[:1], "814": []}
saved = {job: list(history) for job, history in histories.items()}
check("without a patch", deploy_report(workflow("unguarded"), histories, pretend, "still_wanted"), {"stops": ["812", "813", "815"], "fixed": ["814"], "old way": [], "reached": 0.25})
check("one name for the whole job", deploy_report(workflow("one"), histories, pretend, "still_wanted"), {"stops": [], "fixed": ["814", "815"], "old way": ["812", "813"], "reached": 0.5})
del histories["815"]
check("a name for each week", deploy_report(workflow("weekly"), histories, pretend, "still_wanted"), {"stops": [], "fixed": ["812", "813", "814"], "old way": [], "reached": 1.0})
check("the histories are as they were", histories, {job: saved[job] for job in histories})
check("no open jobs", deploy_report(workflow("one"), {}, pretend, "still_wanted"), {"stops": [], "fixed": [], "old way": [], "reached": None})

one = {"813": WEEK + WEEK[:1]}
check("two steps ahead, and the question is the third", deploy_report(workflow("weekly"), one, pretend, "still_wanted", more=2)["old way"], ["813"])
check("three steps ahead", deploy_report(workflow("weekly"), one, pretend, "still_wanted", more=3)["fixed"], ["813"])
ending = {"812": WEEK, "816": WEEK * 3}
check("jobs that would end before it comes", deploy_report(workflow("one"), ending, pretend | {"read_reply": "yes"}, "still_wanted"), {"stops": [], "fixed": [], "old way": ["812", "816"], "reached": 0.0})


def once(job):
    if (yield "patched", "ask"):
        yield "still_wanted", job
    while True:
        yield "read_reply", job
        yield "remind", job
        yield "wait", job


check("a job that was asked long ago, and won't be again", deploy_report(once, {"815": asked + WEEK}, pretend, "still_wanted")["old way"], ["815"])
three = {"812": WEEK, "813": WEEK, "814": []}
check("one job in three", deploy_report(workflow("one"), three, pretend, "still_wanted")["reached"], 0.33)
