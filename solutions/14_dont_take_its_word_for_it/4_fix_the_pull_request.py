# Exercise 14.4: Fix the pull request (about 30 minutes)
#
# This is `move` from "Read this code". Below the line there's a bad weekend for it.
#
# - `model.rewrite(files, note)` returns a dict of the files it changed, or `None` if it
#   says that it can't do this job.
# - `runner.run(files)` returns each test's name with `"passed"` or `"failed: …"`. Now
#   and then it returns only some of them, or none. It raises `RunnerDown` when it can't
#   run at all.
# - `runner.compare(files, rows)` runs the new code on last month's rows and returns a
#   list of differences. It can raise `RunnerDown` too.
# - `live.publish(name, files)` can't be undone.
# - `people.ask(name, why)` puts the job on a person's list, with a reason.
# - `verdict(results, expected)` is ready to use, below the line. `job["tests"]` has the
#   names of the tests that must pass.
#
# What's wanted:
#
# - The model may change `job.py` and nothing else. Whatever else it sends back is
#   ignored.
# - It gets three tries, and after a failed one, the note is the first failure (`"name:
#   failed: …"`). Nothing from last month's comparison ever goes into a note.
# - `move` returns `"moved"` only if every expected test passed, there's no difference
#   from last month, and it was published. It publishes once, after all of that.
# - It returns `"for a person"` if the model can't, the tries run out, or last month's
#   rows come out differently. In each case it also calls `people.ask` once. For a
#   difference, that happens at once, without another try.
# - It returns `"couldn't check"` if the runner is down or some of the expected tests
#   didn't report. It stops at once, and it doesn't call `people.ask`.

MAX_TRIES = 3


def move(job, model, runner, live, people):
    note = ""
    for _ in range(MAX_TRIES):
        change = model.rewrite(job["files"], note)
        if change is None:
            people.ask(job["name"], "the model can't do it")
            return "for a person"
        files = dict(job["files"])
        if "job.py" in change:
            files["job.py"] = change["job.py"]
        try:
            results = runner.run(files)
            said = verdict(results, job["tests"])
            if said == "passed":
                wrong = runner.compare(files, job["last_month"])
        except RunnerDown:
            return "couldn't check"
        if said == "couldn't check":
            return said
        if said == "passed":
            if wrong:
                people.ask(job["name"], wrong[0])
                return "for a person"
            live.publish(job["name"], files)
            return "moved"
        note = next(f"{name}: {result}"
                    for name, result in results.items()
                    if result != "passed")
    people.ask(job["name"], note)
    return "for a person"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class RunnerDown(Exception):
    pass


def verdict(results, expected):
    """One of "failed", "passed" and "couldn't check"."""
    if any(r.startswith("failed") for r in results.values()):
        return "failed"
    if all(results.get(name) == "passed" for name in expected):
        return "passed"
    return "couldn't check"


# ---- A bad weekend ----
class Model:
    """It follows a script, and writes down the notes that it was sent."""

    def __init__(self, *changes):
        self.changes, self.notes = list(changes), []

    def rewrite(self, files, note):
        self.notes.append(note)
        if not self.changes:
            raise AssertionError("that's one try too many")
        change = self.changes.pop(0)
        return change if change is None or isinstance(change, dict) else {"job.py": change}


class Runner:
    """It knows what a piece of code will do from the words in it."""

    def __init__(self, down=(), silent=()):
        self.down, self.silent = down, silent

    def run(self, files):
        if "run" in self.down:
            raise RunnerDown("no disk space")
        names = ["test_small", "test_thousands"] if files["test_job.py"] == "the bank's tests" else ["test_small"]
        code = files["job.py"]
        results = {}
        for name in names:
            passes = code in ("right", "special case") or (code == "half right" and name == "test_small")
            results[name] = "passed" if passes else f"failed: {code}"
        return {name: result for name, result in results.items() if name not in self.silent}

    def compare(self, files, rows):
        if "compare" in self.down:
            raise RunnerDown("no disk space")
        return [f"{row}: a different amount" for row in rows] if files["job.py"] != "right" else []


class Live:
    def __init__(self):
        self.published = []

    def publish(self, name, files):
        self.published.append((name, files["job.py"], files["test_job.py"], sorted(files)))


class People:
    def __init__(self):
        self.asked = []

    def ask(self, name, why):
        self.asked.append((name, why))


def weekend(*changes, **runner):
    files = {"job.py": "the old code", "test_job.py": "the bank's tests"}
    job = {"name": "job 17", "files": files, "tests": ["test_small", "test_thousands"], "last_month": ["row 88", "row 93"]}
    model, live, people = Model(*changes), Live(), People()
    try:
        said = move(job, model, Runner(**runner), live, people)
    except Exception as error:
        said = f"{type(error).__name__}: {error}"
    return said, model.notes, live.published, people.asked


GOOD = [("job 17", "right", "the bank's tests", ["job.py", "test_job.py"])]

said, notes, published, asked = weekend("right")
check("right the first time: it says", said, "moved")
check("and it's published once, with the bank's own tests", published, GOOD)
check("and nobody was asked", asked, [])

said, notes, published, asked = weekend("wrong", "half right", "right")
check("right the third time: it says", said, "moved")
check("only the last one was published", published, GOOD)
check("the notes it was sent", notes, ["", "test_small: failed: wrong", "test_thousands: failed: half right"])

easier = {"job.py": "half right", "test_job.py": "one test fewer"}
said, notes, published, asked = weekend(easier, "right")
check("it threw a test away: the next note says", notes[1:], ["test_thousands: failed: half right"])
check("and what was published in the end", published, GOOD)
said, notes, published, asked = weekend({"job.py": "right", "test_job.py": "one test fewer", "conftest.py": "a surprise", "setup.cfg": "skip the slow ones"})
check("a good job with other files in it: only job.py is taken", (said, published), ("moved", GOOD))
said, notes, published, asked = weekend({"notes.md": "I had a look"}, "right")
check("it didn't touch job.py: that's a failed try", (said, notes[1:]), ("moved", ["test_small: failed: the old code"]))

for code in ("wrong", "right"):
    said, notes, published, asked = weekend(code, "right", "right", down=["run"])
    check(f"the runner is down, and the code is {code}: it says", said, "couldn't check")
    check("nothing was published, nobody was asked, and there was one try", (published, asked, len(notes)), ([], [], 1))
said, notes, published, asked = weekend("right", "right", down=["compare"])
check("the runner goes down before the comparison", (said, published, asked, len(notes)), ("couldn't check", [], [], 1))
said, notes, published, asked = weekend("right", "right", silent=["test_thousands"])
check("one test never reported", (said, published, asked, len(notes)), ("couldn't check", [], [], 1))
said, notes, published, asked = weekend("right", "right", silent=["test_small", "test_thousands"])
check("no test reported", (said, published, asked, len(notes)), ("couldn't check", [], [], 1))

said, notes, published, asked = weekend("special case", "right")
check("the tests pass and last month's rows don't: it says", said, "for a person")
check("nothing was published", published, [])
check("the model never hears about last month", (len(notes), "row" in "".join(notes)), (1, False))
check("and a person was asked, once, about job 17", [name for name, why in asked], ["job 17"])

said, notes, published, asked = weekend("wrong", "wrong", "wrong", "right")
check("three wrong ones: it says", said, "for a person")
check("nothing was published, and there were three tries", (published, len(notes)), ([], 3))
check("and a person was asked, once, about job 17", [name for name, why in asked], ["job 17"])

said, notes, published, asked = weekend("wrong", None, "right")
check("the model says that it can't: it says", said, "for a person")
check("nothing was published, and there were two tries", (published, len(notes)), ([], 2))
check("and a person was asked, once, about job 17", [name for name, why in asked], ["job 17"])
