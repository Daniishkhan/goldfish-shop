# Exercise 8.3: Render a prompt, or fail fast
#
# Write `render(template, facts)`, which fills every `{name}` placeholder in `template`
# from `facts`. If any placeholder in `template` is missing from `facts`, or its value is
# `None` or an empty string `""`, raise a `ValueError` naming that missing field instead
# of leaving `{name}` or `None` in the prompt.

import string


def render(template: str, facts: dict) -> str:
    fields = [name for _, name, _, _ in string.Formatter().parse(template) if name is not None]
    for name in fields:
        if name not in facts or facts[name] in (None, ""):
            raise ValueError(f"missing fact: {name}")
    return template.format(**facts)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


tmpl = "Role: {role}\nCustomer: {customer}\nTier: {tier}"
ok_out = render(tmpl, {"role": "support", "customer": "Nadia", "tier": "pro"})
check("renders when all facts exist", ok_out, "Role: support\nCustomer: Nadia\nTier: pro")

for label, bad_facts in [
    ("missing key", {"role": "support", "customer": "Nadia"}),
    ("empty string", {"role": "support", "customer": "Nadia", "tier": ""}),
    ("None value", {"role": "support", "customer": "Nadia", "tier": None}),
]:
    raised = False
    msg = ""
    try:
        render(tmpl, bad_facts)
    except ValueError as err:
        raised = True
        msg = str(err)
    check(f"raises ValueError on {label}", raised, True)
    check(f"names missing field on {label}", "tier" in msg, True)
