# Exercise 16.2: Two tools that become one (about 10 minutes)
#
# This gives every tool a name that says which server it came from, and it still loses
# tools without a word. The server `crm` has a tool `eu_search`, the server `crm_eu` has a
# tool `search`, and both become `crm_eu_search`.
#
# Fix `build`, so that a tool is never lost:
#
# - Join the two parts with two underscores: `crm__search`.
# - The first part is a label that you choose yourself. If it has anything in it but the
#   letters a to z and digits, raise a `ValueError`.
# - MCP allows a dot in a tool's name, and some model APIs don't. In the tool's part,
#   put `_` in place of every character that isn't a letter from a to z or A to Z, a
#   digit, `_` or `-`.
# - If two tools still end up with the same name, raise a `ValueError` that has the name
#   in it.
#
# `build` returns a dictionary from the full name to `(label, tool)`. That `tool` is the
# server's own name for it, unchanged, because the server doesn't know the new one.

import re


def build(servers: dict[str, list[str]]) -> dict:
    catalogue = {}
    for label, tools in servers.items():
        if not re.fullmatch("[a-z0-9]+", label):
            raise ValueError(f"{label!r} can't be a label")
        for tool in tools:
            safe = re.sub("[^a-zA-Z0-9_-]", "_", tool)
            name = f"{label}__{safe}"
            if name in catalogue:
                raise ValueError(f"two tools are called {name}")
            catalogue[name] = (label, tool)
    return catalogue


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def refused(servers):
    """The error's words, or None if it was accepted."""
    try:
        build(servers)
    except ValueError as error:
        return str(error)
    return None


two = build({"orders": ["search", "get"], "help": ["search"]})
check("two servers with a search", two, {
    "orders__search": ("orders", "search"),
    "orders__get": ("orders", "get"),
    "help__search": ("help", "search"),
})
check("a tool with a dot in its name", build({"admin": ["tools.list"]}), {"admin__tools_list": ("admin", "tools.list")})
check("other characters", build({"hr1": ["Staff-Find", "año/mes", "a  b"]}), {
    "hr1__Staff-Find": ("hr1", "Staff-Find"),
    "hr1__a_o_mes": ("hr1", "año/mes"),
    "hr1__a__b": ("hr1", "a  b"),
})
for label in ("crm_eu", "crm__eu", "CRM", "crm.eu", "crm eu", "", "crm\n", "crmé"):
    check(f"a label like {label!r} is refused", refused({label: ["search"]}) is not None, True)
check("two names that become the same are refused", "admin__tools_list" in (refused({"admin": ["tools.list", "tools_list"]}) or ""), True)
check("a server that lists a tool twice is refused", "crm__get" in (refused({"crm": ["get", "find", "get"]}) or ""), True)
check("a tool that starts with an underscore is fine", build({"a": ["_b", "b"]}), {"a___b": ("a", "_b"), "a__b": ("a", "b")})
check("no servers, no tools", build({}), {})
