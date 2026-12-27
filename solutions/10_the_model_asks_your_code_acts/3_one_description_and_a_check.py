# Exercise 10.3: One description, and a check (about 25 minutes)
#
# Write the two functions that stand between a Python function and a model.
#
# `describe(function)` returns a dict with `name`, `description` (the docstring, cleaned
# up by `inspect.getdoc`) and `input_schema`. The schema has three keys: `type`, which is
# `"object"`, then `properties` and `required`.
#
# - An `int`, `str` or `bool` becomes `{"type": "integer"}`, `{"type": "string"}` or
#   `{"type": "boolean"}`.
# - A `Literal["roof", "garage"]` is a choice, and becomes `{"type": "string", "enum":
#   ["roof", "garage"]}`.
# - An input that has a default isn't in `required`.
# - Inputs whose names are in `OURS` are filled in by your code, so the model never
#   hears of them.
#
# `problem(function, given)` looks at the inputs that a model sent. If they fit, it
# returns `None`. If not, it returns a sentence for the model, and the name of the input
# that's wrong has to be in it. Four things can be wrong: one is missing, there's one that
# the schema doesn't have, a value is of the wrong type, or it's not one of the choices.
# (In Python `True` counts as an `int`. For a model that's a mistake.)

import inspect
from typing import Literal, get_args, get_origin

OURS = {"claim"}
KINDS = {int: "integer", str: "string", bool: "boolean"}

# get_origin(Literal["a", "b"]) is Literal
# get_args(Literal["a", "b"]) is ("a", "b")


def describe(function) -> dict:
    properties, required = {}, []
    inputs = inspect.signature(function).parameters
    for name, p in inputs.items():
        if name in OURS:
            continue
        if get_origin(p.annotation) is Literal:
            choices = list(get_args(p.annotation))
            properties[name] = {"type": "string",
                                "enum": choices}
        else:
            properties[name] = {"type": KINDS[p.annotation]}
        if p.default is p.empty:
            required.append(name)
    return {
        "name": function.__name__,
        "description": inspect.getdoc(function),
        "input_schema": {
            "type": "object",
            "properties": properties,
            "required": required,
        },
    }


def problem(function, given: dict) -> str | None:
    schema = describe(function)["input_schema"]
    for name in schema["required"]:
        if name not in given:
            return f"{name} is missing"
    for name, value in given.items():
        wanted = schema["properties"].get(name)
        if wanted is None:
            return f"there's no input called {name}"
        if KINDS.get(type(value)) != wanted["type"]:
            return f"{name} has to be {wanted['type']}"
        if value not in wanted.get("enum", [value]):
            return f"{name} has to be one of {wanted['enum']}"
    return None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def book_visit(claim: int, day: str, place: Literal["roof", "garage"], people: int = 1, urgent: bool = False):
    """Books a surveyor.

    Use open_days first.
    """


def find_claim(claim: int):
    """Everything about this customer's claim."""


def open_days(week: int, region: str = "north"):
    """The days when a surveyor is free."""


got = describe(book_visit)
check("the name", got.get("name"), "book_visit")
check("the description", got.get("description"), "Books a surveyor.\n\nUse open_days first.")
schema = got.get("input_schema", {})
check("the inputs that the model sees", sorted(schema.get("properties", {})), ["day", "people", "place", "urgent"])
check("a string, a whole number, and yes or no", [schema["properties"][n] for n in ("day", "people", "urgent")], [{"type": "string"}, {"type": "integer"}, {"type": "boolean"}])
check("a choice", schema["properties"]["place"], {"type": "string", "enum": ["roof", "garage"]})
check("the ones that it has to send", sorted(schema.get("required", [])), ["day", "place"])
check("the schema says that it's an object", schema.get("type"), "object")
check("a tool with nothing to decide", describe(find_claim).get("input_schema"), {"type": "object", "properties": {}, "required": []})
check("another function", describe(open_days).get("input_schema"), {"type": "object", "properties": {"week": {"type": "integer"}, "region": {"type": "string"}}, "required": ["week"]})


def names(function, given, wanted):
    """Does the sentence name the input that's wrong, and none of the others?"""
    said = problem(function, given)
    if said is None:
        return "it said that it's fine"
    return "it names it" if isinstance(said, str) and wanted in said else said


good = {"day": "Tuesday", "place": "roof"}
check("inputs that fit", problem(book_visit, good), None)
check("and with everything filled in", problem(book_visit, {**good, "people": 2, "urgent": True}), None)
check("zero, no and an empty text are values too", problem(book_visit, {"day": "", "place": "garage", "people": 0, "urgent": False}), None)
check("no inputs, where none are needed", problem(find_claim, {}), None)
check("place is missing", names(book_visit, {"day": "Tuesday"}, "place"), "it names it")
check("day is missing", names(book_visit, {"place": "roof"}, "day"), "it names it")
check("an input that isn't there", names(book_visit, {**good, "colour": "red"}, "colour"), "it names it")
check("a claim number from the model", names(book_visit, {**good, "claim": 4417}, "claim"), "it names it")
check("a number that's a string", names(book_visit, {**good, "people": "2"}, "people"), "it names it")
check("a string that's a number", names(book_visit, {**good, "day": 11}, "day"), "it names it")
check("True isn't a number of people", names(book_visit, {**good, "people": True}, "people"), "it names it")
check("1 isn't a yes", names(book_visit, {**good, "urgent": 1}, "urgent"), "it names it")
check("nothing isn't a day", names(book_visit, {**good, "day": None}, "day"), "it names it")
check("not one of the choices", names(book_visit, {**good, "place": "cellar"}, "place"), "it names it")
check("a list where a choice should be", names(book_visit, {**good, "place": ["roof"]}, "place"), "it names it")
check("another function's inputs", names(open_days, {"week": "32"}, "week"), "it names it")
