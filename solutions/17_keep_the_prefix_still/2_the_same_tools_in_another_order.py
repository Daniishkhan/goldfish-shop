# Exercise 17.2: The same tools in another order (about 10 minutes)
#
# Each worker asks three systems for their tools and puts them in a list as the answers
# arrive. A job moves from one worker to another between steps, and its cache hit rate is
# close to zero.
#
# `front` makes the start of the request. Make it come out the same, letter for letter,
# whichever worker builds it: the tools in alphabetical order of their names, and the keys
# inside each tool in alphabetical order as well. The caller's list has to stay as it was.

import json


def front(rules, tools):
    ordered = sorted(tools, key=lambda tool: tool["name"])
    return json.dumps(ordered, sort_keys=True) + "\n" + rules


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def tool(name, *fields):
    return {"name": name, "description": f"Use {name}", "input": {field: {"type": "string"} for field in fields}}


read, get, email = tool("read_page", "doc", "page"), tool("get_document", "supplier"), tool("email_supplier", "to", "text")
turned = {"input": {"page": {"type": "string"}, "doc": {"type": "string"}}, "description": "Use read_page", "name": "read_page"}
RULES = "Read every page.\nQuote what you find."

on_a = [read, get, email]
made = front(RULES, on_a)
check("worker A's own list is still in its own order", [t["name"] for t in on_a], ["read_page", "get_document", "email_supplier"])
check("the rules are still at the end", made.endswith("\n" + RULES), True)
listed = json.loads(made[: -len(RULES) - 1])
check("the tools, in alphabetical order", [t["name"] for t in listed], ["email_supplier", "get_document", "read_page"])
check("and each one is whole", listed, [email, get, read])
check("worker B's tools arrived in another order", front(RULES, [email, read, get]) == made, True)
check("worker C has the keys in another order", front(RULES, [get, turned, email]) == made, True)
many = [tool(name) for name in "hbfdgaec"]
check("eight tools, in alphabetical order", [t["name"] for t in json.loads(front("", many))], list("abcdefgh"))
check("a tool with another description is another front", front(RULES, [get, email, {**read, "description": "Reads"}]) == made, False)
