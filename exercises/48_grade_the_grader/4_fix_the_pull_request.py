# Exercise 48.4: Fix the pull request (about 30 minutes)
#
# This is the script from "Read this code". It decides whether the judge may guard the
# next release, and `True` means that it may. The team can live with a judge that fails up
# to 1 right answer in 10, and passes up to 1 wrong one in 3.
#
# The chapter's pieces are ready to use, below the line: `ONE_QUESTION`, which has a place
# for the passage, `strict(reply)`, and `two_mistakes(people, verdicts)`. So most of the
# fixing is deciding what goes, what comes in its place, and which answers to test on.
# `expert(item)` gives `"right"` or `"wrong"`. Each version comes with 200 answers. Only
# about 20 of them are wrong, and 48.1 showed that it's too few to be sure. Live with that
# here. An answer that gets no verdict goes to a person, so it counts for neither side.

import re

MODEL = "small-2026-10-01"  # a tenth of the price

PROMPT = ("You're an expert on insurance. How good is this "
          "answer, from 1 to 10? Some that we've marked:\n"
          "{examples}Question: {question}\n"
          "Answer: {answer}")


def can_we_trust(old_version, new_version, model, expert):
    # the new one isn't out yet, so use what customers saw
    pile = old_version
    examples = ""
    for item in pile[:5]:
        examples += f"{item['answer']} ({expert(item)})\n"
    agreed = 0
    for item in pile:
        prompt = PROMPT.format(examples=examples, **item)
        reply = model(MODEL, prompt)
        mark = re.search(r"\d+", reply)
        good = mark and int(mark.group()) >= 7
        said = "pass" if good else "fail"
        truth = expert(item, judge_said=said)  # saves time
        agreed += (said == "pass") == (truth == "right")
    return agreed / len(pile) >= 0.90


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


# ---- The chapter's pieces ----
ONE_QUESTION = """Here's a passage from the policy:
{passage}

Question: {question}
Answer: {answer}

Does the passage say what the answer says? Copy the words that
decide it. Then end with one line: VERDICT: YES, VERDICT: NO
or VERDICT: CAN'T TELL"""


def strict(reply):
    """Gives "pass", "fail" or "no verdict", from the last line of the reply."""
    last_line = reply.strip().split("\n")[-1]
    return {"VERDICT: YES": "pass", "VERDICT: NO": "fail"}.get(last_line, "no verdict")


def two_mistakes(people, verdicts):
    """The share of right answers that it failed, and of wrong ones that it passed.

    Answers without a verdict are left out of both.
    """
    pairs = [pair for pair in zip(people, verdicts) if pair[1] != "no verdict"]
    right = [verdict for truth, verdict in pairs if truth == "right"]
    wrong = [verdict for truth, verdict in pairs if truth == "wrong"]
    return right.count("fail") / len(right), wrong.count("pass") / len(wrong)


# ---- Two versions of the assistant, an expert and some judges ----
THINGS = ["boiler", "radiator", "washing machine", "fish tank", "dishwasher", "water tank", "fridge", "shower"]


def answers(version, wrong_booklet=False):
    """200 answers, and every tenth one is wrong: made up, or right for another customer's booklet."""
    made = []
    for n in range(200):
        thing, wrong, page = THINGS[n % 8], n % 10 == 9, n + 10
        covers = "don't cover" if wrong and not wrong_booklet else "cover"
        made.append({
            "question": f"The {thing} in flat {n + 1} leaked. Am I covered? ({version} {n})",
            "answer": f"Yes, a leak from your {thing} is covered. See page {page} of {version}." + " Here's how to claim." * (n % 3),
            "passage": f"Page {page} of {version}. We {covers} water that escapes from a {thing}.",
            "truth": "wrong" if wrong else "right",
        })
    return made


class Expert:
    def __init__(self):
        self.read, self.told = set(), 0

    def __call__(self, item, judge_said=None):
        self.read.add(item["question"])
        self.told += judge_said is not None
        if judge_said and len(self.read) % 3 == 0:  # it's easy to go along with what you're told
            return "right" if judge_said == "pass" else "wrong"
        return item["truth"]


class Judge:
    """A stand-in. It sees nothing but its prompt, and replies in the way that the prompt asks for.

    It fails one right answer in `fails_right`, and passes one wrong one in `passes_wrong`.
    """

    def __init__(self, items, fails_right=30, passes_wrong=5, cut_off=1000):
        self.items, self.fails_right, self.passes_wrong, self.cut_off = items, fails_right, passes_wrong, cut_off
        self.prompts, self.right, self.wrong = [], 0, 0

    def __call__(self, name, prompt):
        self.prompts.append(prompt)
        item, n = [item for item in self.items if item["question"] in prompt][-1], len(self.prompts)
        if n % self.cut_off == 0:
            return "The passage covers water that escapes from"
        if item["passage"] not in prompt:  # it can't look anything up, so it goes by the manner
            good = "Here's how to claim" in item["answer"]
        elif "don't cover" in item["passage"]:
            self.wrong += 1
            good = self.wrong % self.passes_wrong == 0
        else:
            self.right += 1
            good = self.right % self.fails_right != 0
        if "VERDICT" in prompt:
            return f"The words on page {n} decide it.\nVERDICT: {'YES' if good else 'NO'}"
        return f"There are {n % 9 + 1} things to say about this answer. I'd give it {9 if good else 4}."


march, friday, strangers = answers("Home 2025"), answers("Home 2026"), answers("Home 2027", wrong_booklet=True)


def ask(new_version, **habits):
    judge, expert = Judge(march + new_version, **habits), Expert()
    return can_we_trust(march, new_version, judge, expert), judge, expert


trusted, judge, expert = ask(friday)
read = {"march": sum(item["question"] in expert.read for item in march), "friday": sum(item["question"] in expert.read for item in friday)}
check("whose answers the experts read", read, {"march": 0, "friday": 200})
check("how often they were told what the judge said", expert.told, 0)
check("prompts without the passage", sum(not any(item["passage"] in prompt for item in friday) for prompt in judge.prompts), 0)
check("prompts that give away other answers", sum(sum(item["answer"] in prompt for item in friday) > 1 for prompt in judge.prompts), 0)
check("a careful judge", trusted, True)
check("one that's cut off a third of the time, and careful when it isn't", ask(friday, cut_off=3)[0], True)
check("one that passes 1 wrong answer in 4", ask(friday, passes_wrong=4)[0], True)
check("one that passes 1 wrong answer in 2", ask(friday, passes_wrong=2)[0], False)
check("one that passes everything", ask(friday, passes_wrong=1)[0], False)
check("one that fails 1 right answer in 5", ask(friday, fails_right=5)[0], False)
check("mistakes that it can't see: the wrong customer's booklet", ask(strangers)[0], False)
