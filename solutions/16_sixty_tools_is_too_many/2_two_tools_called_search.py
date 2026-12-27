# Exercise 16.2: Two tools called search
#
# Two servers—`billing` and `docs`—both expose a tool named `search`. Registering them
# into a flat dictionary overwrites `billing`'s `search` with `docs`'s. Fix `register_all`
# and `call_tool` to namespace every tool as `f"{server}__{tool}"`.


def register_all(servers: dict[str, dict]) -> dict[str, tuple[str, object]]:
    registry = {}
    for server_name, tools in servers.items():
        for tool_name, fn in tools.items():
            registry[f"{server_name}__{tool_name}"] = (server_name, fn)
    return registry


def call_tool(registry: dict, full_name: str, arg: str) -> str:
    _, fn = registry[full_name]
    return fn(arg)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


servers = {
    "billing": {"search": lambda q: f"billing:{q}"},
    "docs": {"search": lambda q: f"docs:{q}"},
}
reg = register_all(servers)
check("both tools kept", sorted(reg), ["billing__search", "docs__search"])
check("billing calls billing", call_tool(reg, "billing__search", "812"), "billing:812")
check("docs calls docs", call_tool(reg, "docs__search", "policy"), "docs:policy")
