# Exercise 58.2: When the sandbox dies
#
# This coding-agent recovery function restarts the job from an empty workspace whenever
# the sandbox container crashes, throwing away every patch the agent already verified. Fix
# `recover_run` so it boots a fresh sandbox from the latest durable `last_patch` and
# resumes from `last_step`, only starting at `0` with `""` when no checkpoint exists.


def recover_run(checkpoint: dict | None) -> dict:
    if checkpoint is None:
        return {"step": 0, "workspace_patch": "", "sandbox": "fresh-box"}
    return {
        "step": checkpoint["last_step"],
        "workspace_patch": checkpoint["last_patch"],
        "sandbox": "fresh-box",
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


saved = {"last_step": 14, "last_patch": "diff --git a/app.py b/app.py\n+fixed"}
check("resumes from durable patch and step", recover_run(saved), {
    "step": 14,
    "workspace_patch": "diff --git a/app.py b/app.py\n+fixed",
    "sandbox": "fresh-box",
})
check("no checkpoint starts clean", recover_run(None), {
    "step": 0,
    "workspace_patch": "",
    "sandbox": "fresh-box",
})
