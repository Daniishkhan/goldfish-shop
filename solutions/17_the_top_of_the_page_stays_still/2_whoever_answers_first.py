# Exercise 17.2: Whoever answers first
#
# The tools come from two servers. Whichever answers first goes first, so the list comes
# out in a different order from one step to the next. Put it in alphabetical order, so
# that it's the same every time.


def tool_list(answers: list[list[str]]) -> list[str]:
    tools = []
    for server in answers:
        tools += server
    return sorted(tools)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


files = ["read_file", "write_file"]
post = ["send_letter", "find_address"]

before = tool_list([files, post])
after = tool_list([post, files])
print("one step: ", before)
print("the next: ", after)
check("in order", before, ["find_address", "read_file", "send_letter", "write_file"])
check("the same both times", after, before)
