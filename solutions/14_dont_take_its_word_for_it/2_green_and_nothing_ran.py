# Exercise 14.2: Green, and nothing ran (about 10 minutes)
#
# `verdict` gets what the test runner reported, and the names of the tests that should
# have run. It looks for failures and finds none, so a runner that never started gets a
# green tick.
#
# Make it return one of three words:
#
# - `"failed"` if any test that ran, expected or not, reported something that starts
#   with `failed`
# - `"passed"` if nothing failed, and every test in `expected` reported `passed`
# - `"couldn't check"` for everything else, such as a test that's missing or was
#   `skipped`


def verdict(results: dict[str, str], expected: list[str]) -> str:
    if any(r.startswith("failed") for r in results.values()):
        return "failed"
    if all(results.get(name) == "passed" for name in expected):
        return "passed"
    return "couldn't check"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


both = ["test_small", "test_thousands"]
check("both passed", verdict({"test_small": "passed", "test_thousands": "passed"}, both), "passed")
check("one failed", verdict({"test_small": "passed", "test_thousands": "failed: got 1"}, both), "failed")
check("the runner never started", verdict({}, both), "couldn't check")
check("one of them is missing", verdict({"test_small": "passed"}, both), "couldn't check")
check("the other one is missing", verdict({"test_thousands": "passed"}, both), "couldn't check")
check("one was skipped", verdict({"test_small": "skipped", "test_thousands": "passed"}, both), "couldn't check")
check("as many as you expected, but not the same ones", verdict({"test_small": "passed", "test_easy": "passed"}, both), "couldn't check")
check("one failed and the other is missing", verdict({"test_thousands": "failed: got 1"}, both), "failed")
check("a new test, and it passed", verdict({"test_small": "passed", "test_thousands": "passed", "test_new": "passed"}, both), "passed")
check("a new test, and it failed", verdict({"test_small": "passed", "test_thousands": "passed", "test_new": "failed: got 2"}, both), "failed")
check("a new test was skipped", verdict({"test_small": "passed", "test_thousands": "passed", "test_new": "skipped"}, both), "passed")
