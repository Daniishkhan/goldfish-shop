# Exercise 37.3: Build patched
#
# Write `ReplayCtx.patched(self, name)`. - If `self.pos < len(self.history)`: - If
# `self.history[self.pos] == ("patch", name)`: advance `self.pos += 1` and return `True`.
# - Otherwise (an older history without this patch): leave `self.pos` unchanged and return
# `False`. - If `self.pos >= len(self.history)` (fresh execution): - Append `("patch",
# name)` to `self.history`, advance `self.pos += 1`, and return `True`.


class ReplayCtx:
    def __init__(self, history: list[tuple[str, str]]):
        self.history = history
        self.pos = 0

    def do(self, what: str) -> str:
        if self.pos < len(self.history):
            kind, val = self.history[self.pos]
            if kind != what:
                raise RuntimeError(f"mismatch: {kind!r} != {what!r}")
            self.pos += 1
            return val
        val = f"ok:{what}"
        self.history.append((what, val))
        self.pos += 1
        return val

    def patched(self, name: str) -> bool:
        if self.pos < len(self.history):
            if self.history[self.pos] == ("patch", name):
                self.pos += 1
                return True
            return False
        self.history.append(("patch", name))
        self.pos += 1
        return True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def wf(ctx):
    if ctx.patched("v2-first"):
        return (ctx.do("audit"), ctx.do("email"))
    return (ctx.do("email"), ctx.do("audit"))

# Old run recorded before v2-first existed:
old_hist = [("email", "ok:email")]
check("old run takes old branch on replay", wf(ReplayCtx(old_hist)), ("ok:email", "ok:audit"))

# Fresh run records the patch marker and replays the new branch:
new_hist = []
check("new run takes new branch", wf(ReplayCtx(new_hist)), ("ok:audit", "ok:email"))
check("patch recorded first", new_hist[0], ("patch", "v2-first"))
check("new run replays cleanly", wf(ReplayCtx(new_hist)), ("ok:audit", "ok:email"))
