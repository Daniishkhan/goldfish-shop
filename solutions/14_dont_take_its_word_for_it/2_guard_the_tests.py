# Exercise 14.2: Guard the tests
#
# A coding agent tried to fix a billing bug, modified `tests/test_billing.py`, and
# reported a clean pass. Fix `allowed_edit(path)` so edits inside `tests/` (or any file
# starting with `test_`) are refused, while normal source files are allowed.


def allowed_edit(path: str) -> bool:
    clean = path.lstrip("./")
    name = clean.rsplit("/", 1)[-1]
    if clean.startswith("tests/") or name.startswith("test_"):
        return False
    return clean.endswith(".py")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("source file allowed", allowed_edit("src/billing.py"), True)
check("root source file allowed", allowed_edit("app.py"), True)
check("tests folder blocked", allowed_edit("tests/test_billing.py"), False)
check("dot-slash tests blocked", allowed_edit("./tests/helpers.py"), False)
check("top-level test file blocked", allowed_edit("test_refund.py"), False)
check("non-python blocked", allowed_edit("README.md"), False)
