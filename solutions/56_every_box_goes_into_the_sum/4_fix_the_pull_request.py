# Exercise 56.4: Fix the pull request (about 30 minutes)
#
# This is the program from "Read this code". Make it tell the truth about the design.
#
# `plan(day, steps, limits)` now gets `limits["busiest"]` as well, which is the share of
# the day's questions that come in the busiest hour. It returns two things:
#
# - a list of the names of the limits that are in trouble, in this order: `"wait"`,
#   `"queries"`, `"tokens"`, `"year"`. If the design fits, the list is empty.
# - the report, with those same four names. `wait` is in seconds for each question,
#   `queries` is how many run at once in the busiest hour, `tokens` is how many go in
#   during a minute of that hour, and `year` is in dollars.
#
# Every box counts, checks too. A question goes through a box `times` times on average,
# and that goes for its tokens, its dollars and its queries. `wait` is the exception: it's
# already what the person waits for that box, on average and in all.
#
# Queries and tokens are rates, and questions don't arrive evenly, so those two are in
# trouble above 80% of their limit. The wait and the year are in trouble above the limit
# itself.

WORKDAYS = 250
IN, OUT = 2 / 1e6, 10 / 1e6  # dollars for a token


def plan(day, steps, limits):
    a_minute = day * limits["busiest"] / 60
    wait = tokens = dollars = querying = 0
    for step in steps:
        times = step["times"]
        wait += step["wait"]
        tokens += times * step["tokens_in"]
        dollars += times * (step["tokens_in"] * IN
                            + step["tokens_out"] * OUT)
        querying += times * step["query"]
    queries = a_minute * querying / 60
    year = dollars * day * WORKDAYS
    report = {"wait": wait, "queries": queries,
              "tokens": tokens * a_minute, "year": year}
    room = {"wait": 1, "queries": 0.8, "tokens": 0.8, "year": 1}
    trouble = [name for name in report
               if report[name] > limits[name] * room[name]]
    return trouble, report


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def step(name, times, wait, tokens_in=0, tokens_out=0, query=0, check=False):
    return {"name": name, "times": times, "wait": wait, "tokens_in": tokens_in, "tokens_out": tokens_out, "query": query, "check": check}


LIMITS = {"busiest": 1 / 4, "wait": 30, "queries": 10, "tokens": 3_000_000, "year": 400_000}
first_drawing = [
    step("understand", 1, 4, 10_000, 300),
    step("find tables", 1, 4, 10_000, 300),
    step("write query", 1, 4, 10_000, 300),
    step("run query", 1, 8, query=8),
    step("write answer", 1, 4, 10_000, 300),
]
three_ways = [
    step("understand", 1, 4, 10_000, 300),
    step("find tables", 1, 4, 10_000, 300),
    step("write query", 3, 5, 10_000, 300),
    step("repair query", 0.75, 1, 10_000, 300, check=True),
    step("run query", 3, 10, query=8),
    step("write answer", 1, 4, 10_000, 300),
]
everything = [*three_ways, step("judge", 1, 4, 10_000, 300, check=True)]


def tidy(result):
    trouble, report = result
    trouble = trouble if isinstance(trouble, bool) else list(trouble)
    return trouble, {name: round(float(report[name]), 2) for name in ("wait", "queries", "tokens", "year")}


trouble, report = tidy(plan(12_000, first_drawing, LIMITS))
check("the first drawing, on Monday at nine: queries at once", report["queries"], 6.67)
check("tokens a minute", report["tokens"], 2_000_000.0)
check("a year", report["year"], 276_000.0)
check("and nothing is in trouble", trouble, [])

trouble, report = tidy(plan(12_000, three_ways, LIMITS))
check("three ways, with repairs", report, {"wait": 28.0, "queries": 20.0, "tokens": 3_375_000.0, "year": 465_750.0})
check("in trouble", trouble, ["queries", "tokens", "year"])

trouble, report = tidy(plan(12_000, everything, LIMITS))
check("with the judge as well", report, {"wait": 32.0, "queries": 20.0, "tokens": 3_875_000.0, "year": 534_750.0})
check("everything is in trouble", trouble, ["wait", "queries", "tokens", "year"])

calm = {**LIMITS, "busiest": 1 / 8}
trouble, report = tidy(plan(12_000, first_drawing, calm))
check("a company without a bad Monday: queries at once", report["queries"], 3.33)
check("the year doesn't depend on the busiest hour", report["year"], 276_000.0)

one = [step("run query", 0.5, 6, query=12), step("check", 0.25, 1, 8_000, 100, check=True)]
trouble, report = tidy(plan(6_000, one, {"busiest": 0.2, "wait": 7, "queries": 2.51, "tokens": 40_000, "year": 6_376}))
check("boxes that only some questions go through", report, {"wait": 7.0, "queries": 2.0, "tokens": 40_000.0, "year": 6_375.0})
check("a wait at its limit is fine, and so are queries just under 80%. Tokens at 100% aren't", trouble, ["tokens"])

nearly = [step("run query", 1, 8, query=8)]
check("84% of the warehouse is too much", tidy(plan(12_000, nearly, {**LIMITS, "queries": 7.9}))[0], ["queries"])
check("67% isn't", tidy(plan(12_000, nearly, LIMITS))[0], [])
check("only the wait", tidy(plan(12_000, first_drawing, {**LIMITS, "wait": 20}))[0], ["wait"])
check("only the year", tidy(plan(12_000, first_drawing, {**LIMITS, "year": 275_000}))[0], ["year"])
