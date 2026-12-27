# Exercise 10.3: Build a schema from type hints
#
# Write `schema_for(fn)`, which builds a tool schema dictionary from a Python function's
# name, docstring, and type-annotated signature. Map `str -> "string"`, `int ->
# "integer"`, `float -> "number"`, `bool -> "boolean"` (default to `"string"` if
# unannotated). Include any parameter without a default value in `"required"`. Return
# `{"name": ..., "description": ..., "parameters": {"type": "object", "properties": ...,
# "required": ...}}`.

import inspect


def schema_for(fn) -> dict:
    types = {str: "string", int: "integer", float: "number", bool: "boolean"}
    sig = inspect.signature(fn)
    props = {}
    required = []
    for name, param in sig.parameters.items():
        props[name] = {"type": types.get(param.annotation, "string")}
        if param.default is inspect.Parameter.empty:
            required.append(name)
    return {
        "name": fn.__name__,
        "description": (fn.__doc__ or "").strip(),
        "parameters": {
            "type": "object",
            "properties": props,
            "required": required,
        },
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def issue_refund(order_id: str, amount_cents: int, notify: bool = True) -> str:
    """Issue a refund for an order in whole cents."""
    return f"{order_id}:{amount_cents}:{notify}"


got = schema_for(issue_refund)
wanted = {
    "name": "issue_refund",
    "description": "Issue a refund for an order in whole cents.",
    "parameters": {
        "type": "object",
        "properties": {
            "order_id": {"type": "string"},
            "amount_cents": {"type": "integer"},
            "notify": {"type": "boolean"},
        },
        "required": ["order_id", "amount_cents"],
    },
}
check("matches schema", got, wanted)
