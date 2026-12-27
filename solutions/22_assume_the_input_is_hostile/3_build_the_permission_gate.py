# Exercise 22.3: Build the permission gate
#
# Build `PermissionGate(tiers, root="/workspace")`. - `tiers` maps tool names to
# `"read_only"`, `"reversible"`, or `"irreversible"`. - `decide(tool, path=None,
# approved=False)` returns `(decision, reason)` where `decision` is `"allow"`, `"ask"`, or
# `"refuse"`: 1. If `tool` is not in `tiers`: return `("refuse", f"unknown tool:
# {tool}")`. 2. If `path` is given and escapes `root` (starts with `"/"` or normalises
# outside `root`): return `("refuse", f"outside workspace: {path}")`. 3. If tier is
# `"irreversible"` and not `approved`: return `("ask", f"approval needed for {tool}")`. 4.
# Otherwise: return `("allow", f"{tier} permitted")`. - Append `{"tool": tool, "path":
# path, "decision": decision, "reason": reason}` to `self.log` on every call.

import posixpath


class PermissionGate:
    def __init__(self, tiers: dict[str, str], root: str = "/workspace"):
        self.tiers = tiers
        self.root = posixpath.normpath(root)
        self.log = []

    def decide(self, tool: str, path: str | None = None, approved: bool = False) -> tuple[str, str]:
        tier = self.tiers.get(tool)
        if tier is None:
            decision, reason = "refuse", f"unknown tool: {tool}"
        elif path is not None and (
            path.startswith("/")
            or not (
                posixpath.normpath(posixpath.join(self.root, path)) == self.root
                or posixpath.normpath(posixpath.join(self.root, path)).startswith(self.root + "/")
            )
        ):
            decision, reason = "refuse", f"outside workspace: {path}"
        elif tier == "irreversible" and not approved:
            decision, reason = "ask", f"approval needed for {tool}"
        else:
            decision, reason = "allow", f"{tier} permitted"
        self.log.append({"tool": tool, "path": path, "decision": decision, "reason": reason})
        return decision, reason


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


gate = PermissionGate(
    {"read_file": "read_only", "edit_file": "reversible", "send_email": "irreversible"},
    root="/workspace",
)

check("read allowed", gate.decide("read_file", "notes.md"), ("allow", "read_only permitted"))
check("escape refused", gate.decide("edit_file", "../.ssh/id_rsa"), ("refuse", "outside workspace: ../.ssh/id_rsa"))
check("unknown tool refused", gate.decide("drop_db"), ("refuse", "unknown tool: drop_db"))
check("irreversible asks", gate.decide("send_email"), ("ask", "approval needed for send_email"))
check("approved irreversible allows", gate.decide("send_email", approved=True), ("allow", "irreversible permitted"))
check("all 5 decisions audited", len(gate.log), 5)
check("audit log records reasons", [e["decision"] for e in gate.log], ["allow", "refuse", "refuse", "ask", "allow"])
