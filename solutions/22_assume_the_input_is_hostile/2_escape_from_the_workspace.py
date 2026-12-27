# Exercise 22.2: Escape from the workspace
#
# `safe_path(root, user_path)` is meant to lock file tools inside `/workspace/repo`. Right
# now, it fails in two ways: `posixpath.join` lets an absolute path like `"/etc/passwd"`
# reset the root, and `startswith(clean_root)` without a trailing `"/"` lets a sibling
# folder `"/workspace/repo-secrets/key"` sneak past. Fix `safe_path` so both escapes
# return `None`.

import posixpath


def safe_path(root: str, user_path: str) -> str | None:
    clean_root = posixpath.normpath(root)
    if user_path.startswith("/"):
        return None
    resolved = posixpath.normpath(posixpath.join(clean_root, user_path))
    if resolved == clean_root or resolved.startswith(clean_root + "/"):
        return resolved
    return None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


root = "/workspace/repo"
check("normal relative path works", safe_path(root, "src/app.py"), "/workspace/repo/src/app.py")
check("nested dots inside root work", safe_path(root, "src/../README.md"), "/workspace/repo/README.md")
check("dot-dot escape blocked", safe_path(root, "../secrets.txt"), None)
check("absolute path blocked", safe_path(root, "/etc/passwd"), None)
check("sibling prefix trick blocked", safe_path(root, "../repo-secrets/key"), None)
