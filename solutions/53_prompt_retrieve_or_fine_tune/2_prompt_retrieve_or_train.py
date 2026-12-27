# Exercise 53.2: Prompt, retrieve or train
#
# Eight bug reports came in about a support and coding system. For each one, fill in the
# best first lever: `"prompt"`, `"retrieval"` or `"training"`.

fix_with = {
    "Quotes last month's shipping fee instead of today's.": "retrieval",
    "Signs emails 'Regards' instead of 'Accounts team'.": "prompt",
    "Every 2-cent call includes 3,500 tokens of style examples.": "training",
    "Misses a brand-new internal API added this morning.": "retrieval",
    "Calls delete_order without asking first, though no rule forbids it.": "prompt",
    "Struggles with dense domain shorthand at 1M calls a day on a small model.": "training",
    "Returns prose instead of JSON when no schema was sent.": "prompt",
    "Cannot find a customer's invoice from Tuesday.": "retrieval",
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


choices = {"prompt", "retrieval", "training"}
check("every answer is one of the three", set(fix_with.values()) <= choices, True)
wanted = {
    "Quotes last month's shipping fee instead of today's.": "retrieval",
    "Signs emails 'Regards' instead of 'Accounts team'.": "prompt",
    "Every 2-cent call includes 3,500 tokens of style examples.": "training",
    "Misses a brand-new internal API added this morning.": "retrieval",
    "Calls delete_order without asking first, though no rule forbids it.": "prompt",
    "Struggles with dense domain shorthand at 1M calls a day on a small model.": "training",
    "Returns prose instead of JSON when no schema was sent.": "prompt",
    "Cannot find a customer's invoice from Tuesday.": "retrieval",
}
for report, expected in wanted.items():
    check(report, fix_with[report], expected)
