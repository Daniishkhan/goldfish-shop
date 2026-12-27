# Exercise 15.3: One edit_file tool
#
# Build `edit_file(files, path, old, new)` to replace five brittle line-editing tools. -
# If `path` is not in `files`, return `"error: file not found: <path>"`. - Count how many
# times `old` appears in `files[path]`. If 0, return an `"error: ..."` message saying
# `old` was not found. - If `old` appears more than once, return an `"error: ..."` message
# saying how many times it matched and asking for more surrounding context, leaving the
# file untouched. - If `old` appears exactly once, replace it with `new` in `files[path]`
# and return `"edited <path>"`.


def edit_file(files: dict[str, str], path: str, old: str, new: str) -> str:
    if path not in files:
        return f"error: file not found: {path}"
    text = files[path]
    hits = text.count(old)
    if hits == 0:
        return f"error: text not found in {path}; read the file first"
    if hits > 1:
        return f"error: matched {hits} times in {path}; include more surrounding context"
    files[path] = text.replace(old, new, 1)
    return f"edited {path}"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


files = {
    "app.py": "def a():\n    return 1\n\ndef b():\n    return 1\n",
}

missing = edit_file(files, "nope.py", "1", "2")
check("missing file error", missing.startswith("error:") and "nope.py" in missing, True)

not_found = edit_file(files, "app.py", "return 99", "return 2")
check("not found error", not_found.startswith("error:") and "not found" in not_found, True)

ambiguous = edit_file(files, "app.py", "return 1", "return 2")
check("ambiguous error", ambiguous.startswith("error:") and "2" in ambiguous, True)
check("file untouched on ambiguous match", files["app.py"].count("return 1"), 2)

ok = edit_file(files, "app.py", "def b():\n    return 1", "def b():\n    return 2")
check("unique edit succeeds", ok, "edited app.py")
check("only b changed", files["app.py"], "def a():\n    return 1\n\ndef b():\n    return 2\n")
