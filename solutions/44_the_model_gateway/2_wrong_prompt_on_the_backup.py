# Exercise 44.2: Wrong prompt on the backup
#
# When the primary model fails, `send_with_fallback` swaps `model` to `"backup-b"` but
# keeps sending `PROFILES["primary-a"]["prompt"]`. The backup model fails the formatting
# rule because it never receives its own tuned prompt. Fix `send_with_fallback` so each
# attempt uses that route's own paired prompt.

PROFILES = {
    "primary-a": {"model": "model-a", "prompt": "Return JSON with key ok."},
    "backup-b": {"model": "model-b", "prompt": "Output strict JSON: {\"ok\": true}."},
}


def send_with_fallback(call_fn, user_msg: str) -> tuple[str, str]:
    prompt = PROFILES["primary-a"]["prompt"]
    for route in ("primary-a", "backup-b"):
        model = PROFILES[route]["model"]
        prompt = PROFILES[route]["prompt"]
        try:
            return model, call_fn(model, prompt, user_msg)
        except RuntimeError:
            continue
    return "none", "failed"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


seen = []
def fake_provider(model, prompt, msg):
    seen.append((model, prompt))
    if model == "model-a":
        raise RuntimeError("503")
    if "strict JSON" not in prompt:
        return "wrong format"
    return '{"ok": true}'

out = send_with_fallback(fake_provider, "refund?")
print("result:", out)
check("fallback returned backup answer", out, ("model-b", '{"ok": true}'))
check("primary got its prompt", seen[0], ("model-a", PROFILES["primary-a"]["prompt"]))
check("backup got its own prompt", seen[1], ("model-b", PROFILES["backup-b"]["prompt"]))
