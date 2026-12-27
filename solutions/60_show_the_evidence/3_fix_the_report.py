# Exercise 60.3: Fix the report (about 30 minutes)
#
# This is the script from "Read this code". `cases` is 40 pairs of a question and its
# right page, in random order. `model.answer(prompt, question)` gives a dict like
# `{"page": 12, "text": "...", "request": {...}}`, and sometimes it raises an error.
# `repo.write(name, text)` writes a file, and `repo.push()` makes the repo public.
#
# Make it do this:
#
# - Keep the last 15 cases back. Choose the prompt on the first 25: ask each prompt all
#   of them in 5 runs, and take the one with the most right in total. If two are level,
#   take the earlier one.
# - Then ask the chosen prompt the 15 once, as one run.
# - A question that ends in an error counts as wrong, and it isn't saved.
# - `saved` is the recording. An answer that's in it doesn't cost a call. Every prompt,
#   run and question has an answer of its own.
# - `recording.json` holds `saved`, and `saved` holds page numbers and nothing else from
#   the reply. The checks read the file back, and run your report again from it without a
#   model.
# - `README.md` says exactly this, with your numbers: `13 of 15 right on questions kept
#   back, after 3 prompts`
# - Push once, at the end, and return the chosen prompt.

import json


def count(model, saved, prompt, run, cases):
    """How many it gets right. An error counts as wrong."""
    right = 0
    for question, page in cases:
        key = f"{prompt} | {run} | {question}"
        if key not in saved:
            try:
                reply = model.answer(prompt, question)
                saved[key] = reply["page"]
            except Exception:
                continue
        right += saved[key] == page
    return right


def report(model, prompts, cases, saved, repo):
    work, kept = cases[:25], cases[25:]

    def total(prompt):
        return sum(count(model, saved, prompt, run, work)
                   for run in range(5))

    best = max(prompts, key=total)
    right = count(model, saved, best, "kept", kept)
    repo.write("recording.json", json.dumps(saved))
    repo.write("README.md",
               f"{right} of {len(kept)} right on questions "
               f"kept back, after {len(prompts)} prompts")
    repo.push()
    return best


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


SECRET = "Bearer sk-live-4417"
CASES = [(f"question {n}", n % 23 + 1) for n in range(40)]
KEPT = {question for question, _ in CASES[25:]}


class Repo:
    def __init__(self):
        self.files, self.pushed, self.public = {}, 0, {}

    def write(self, name, text):
        self.files[name] = text

    def push(self):
        self.pushed += 1
        self.public = dict(self.files)


class Model:
    """right(prompt, nth time, n) says whether question n comes out right. It may raise."""

    def __init__(self, right):
        self.right, self.calls = right, []

    def answer(self, prompt, question):
        nth = self.calls.count((prompt, question))
        self.calls.append((prompt, question))
        n = int(question.split()[1])
        page = n % 23 + 1
        return {
            "page": page if self.right(prompt, nth, n) else 99,
            "text": "Handbook, internal: managers get a bonus of",
            "request": {"headers": {"authorization": SECRET}, "question": question},
        }


class NoKey:
    def answer(self, prompt, question):
        raise ConnectionError("there's no key on this machine")


def run(right, prompts, saved=None):
    model, repo, saved = Model(right), Repo(), {} if saved is None else saved
    return report(model, prompts, list(CASES), saved, repo), repo, model, saved


def steady(prompt, nth, n):
    """A gets 20 of the 25 each time. B gets all 25 once and 15 after that. C gets 18. Kept back: A gets 13 of 15."""
    if n >= 25:
        return n not in (28, 33)
    return n < {"A": 20, "B": 25 if nth == 0 else 15, "C": 18}[prompt]


best, repo, model, saved = run(steady, ["C", "B", "A"])
check("A is steady, and B was lucky once. The choice is", best, "A")
check("the README says", repo.public.get("README.md"), "13 of 15 right on questions kept back, after 3 prompts")
asked = [(p, q) for p, q in model.calls if q in KEPT]
check("the questions that were kept back went to", {p for p, _ in asked}, {"A"})
check("and each of them was asked once", (len(asked), len(set(asked))), (15, 15))
check("calls in all: 3 prompts, 5 runs, 25 questions, and then 15", len(model.calls), 390)
check("it's pushed once", repo.pushed, 1)

recording = repo.public.get("recording.json", "")
check("the API key isn't in what was pushed", "sk-live" in "".join(repo.public.values()), False)
check("and the company's handbook isn't either", "Handbook" in "".join(repo.public.values()), False)
again = Repo()
replayed = report(NoKey(), ["C", "B", "A"], list(CASES), json.loads(recording), again)
check("a reviewer without a key gets the same choice", replayed, "A")
check("and the same README", again.public.get("README.md"), repo.public["README.md"])
check("the recording has pages, and nothing else", {type(v).__name__ for v in saved.values()}, {"int"})

best, repo, model, _ = run(lambda p, nth, n: n % 2 == 0 or p == "last", ["first", "second", "last"])
check("each prompt gets answers of its own, so the best is", best, "last")
check("and now the README says", repo.public["README.md"], "15 of 15 right on questions kept back, after 3 prompts")
best, _, _, _ = run(lambda p, nth, n: True, ["first", "second"])
check("two prompts that are level: it takes", best, "first")


def shaky(prompt, nth, n):
    if n in (26, 30, 31, 39) or (prompt == "B" and 5 <= n < 25):
        raise TimeoutError("the model didn't answer")
    return prompt == "B" or n < 20 or n >= 25


best, repo, model, saved = run(shaky, ["B", "A"])
check("B is right whenever it answers, and mostly it doesn't. The choice is", best, "A")
check("four that were kept back end in an error", repo.public["README.md"], "11 of 15 right on questions kept back, after 2 prompts")
_, repo, model, _ = run(lambda p, nth, n: True, ["B", "A"], saved)
check("run it again, and it all works: it asks B the 100 that failed, and then the 15", len(model.calls), 115)
check("so now it says", repo.public["README.md"], "15 of 15 right on questions kept back, after 2 prompts")


def broken(prompt, nth, n):
    raise TimeoutError("the model never answers")


_, repo, _, _ = run(broken, ["A", "B"])
check("nothing works at all", repo.public.get("README.md"), "0 of 15 right on questions kept back, after 2 prompts")
