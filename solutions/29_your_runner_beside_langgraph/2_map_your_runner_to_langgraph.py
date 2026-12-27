# Exercise 29.2: Map your runner to LangGraph
#
# Match each primitive you built in chapters 23 to 28 with its real LangGraph 1.3.6
# counterpart from this list: `"Annotated[T, add]"`, `"StateGraph"`, `"Send"`,
# `"SqliteSaver"`, `"Command(resume=...)"`, `"update_state"`.

MAPPING = {
    "field reducer (Ch 23)": "Annotated[T, add]",
    "nodes & edges (Ch 24)": "StateGraph",
    "dynamic fan-out (Ch 25)": "Send",
    "checkpoint storage (Ch 26)": "SqliteSaver",
    "wake an interrupt (Ch 27)": "Command(resume=...)",
    "fork a checkpoint (Ch 28)": "update_state",
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


expected = {
    "field reducer (Ch 23)": "Annotated[T, add]",
    "nodes & edges (Ch 24)": "StateGraph",
    "dynamic fan-out (Ch 25)": "Send",
    "checkpoint storage (Ch 26)": "SqliteSaver",
    "wake an interrupt (Ch 27)": "Command(resume=...)",
    "fork a checkpoint (Ch 28)": "update_state",
}
for k, v in expected.items():
    check(k, MAPPING.get(k), v)
