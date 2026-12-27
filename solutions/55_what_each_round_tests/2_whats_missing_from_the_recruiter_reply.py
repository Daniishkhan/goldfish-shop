# Exercise 55.2: What's missing from the recruiter reply
#
# A candidate got an invite for a senior AI engineer loop where the posting said nothing
# about visas or coding round rules. Fill in the three questions to ask in the reply
# (`"visa"`, `"ai_policy"`, `"focus"`), matching each question to the right check.

reply_questions = {
    "visa": "Does this role offer visa sponsorship and relocation support?",
    "ai_policy": "Which rounds allow AI coding tools, and which expect a blank editor?",
    "focus": "Does the team lean more towards retrieval and product evals, or durable agent runtimes?",
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("visa asks about sponsorship or relocation", "visa" in reply_questions["visa"].lower() or "sponsor" in reply_questions["visa"].lower(), True)
check("ai_policy asks about AI tools by round", "ai" in reply_questions["ai_policy"].lower() and "round" in reply_questions["ai_policy"].lower(), True)
check("focus asks about the role's technical weight", any(w in reply_questions["focus"].lower() for w in ("retrieval", "runtime", "eval", "platform")), True)
check("each is a genuine question", all(v.strip().endswith("?") for v in reply_questions.values()), True)
