# Exercise 54.5: Let the check do the teaching (about 25 minutes)
#
# Some answers can be checked by code. Then you needn't throw away a question because the
# teacher got it wrong once. Ask again, and keep what passes.
#
# Write `gather(questions, ask, passes, tries=4, keep=2)`:
#
# - `ask(question)` gives one answer. It can be different each time, and each call costs
#   money.
# - `passes(question, answer)` says whether it's right.
# - For each question, ask up to `tries` times. Keep the answers that pass, but at most
#   `keep` of them, or the easy questions fill the whole pile. As soon as you have that
#   many, stop asking.
# - The same answer twice is one example, and not two. It doesn't count towards `keep`.
# - If a call raises an error, that's one try gone. Go on with the next.
#
# Return `(examples, unsolved)`. `examples` is a list of `(question, answer)`, in the
# order in which they came. `unsolved` lists the questions for which nothing passed, so
# that a person can look at them.


def gather(questions, ask, passes, tries=4, keep=2):
    examples, unsolved = [], []
    for question in questions:
        good = []
        for _ in range(tries):
            try:
                answer = ask(question)
            except Exception:
                continue
            if answer in good or not passes(question, answer):
                continue
            good.append(answer)
            if len(good) == keep:
                break
        examples += [(question, answer) for answer in good]
        if not good:
            unsolved.append(question)
    return examples, unsolved


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Teacher:
    """Gives the next answer from its script, and counts the calls."""

    def __init__(self, **script):
        self.script, self.calls = script, {}

    def __call__(self, question):
        n = self.calls[question] = self.calls.get(question, 0) + 1
        answer = self.script[question][n - 1]
        if isinstance(answer, Exception):
            raise answer
        return answer


def adds_up(question, answer):
    """An answer is a list of lines. They have to add up to the total on the invoice."""
    return sum(answer) == TOTALS[question]


TOTALS = {"easy": 100, "hard": 70, "twins": 30, "never": 55, "down": 12, "zero": 0}
teacher = Teacher(
    easy=[[60, 40], [50, 50], [90, 10], [100]],
    hard=[[70, 10], [60], [7], [30, 40]],
    twins=[[10, 20], [10, 20], [25, 5], [30]],
    never=[[50], [5], [55, 1], [54]],
    down=[ConnectionError("down"), [6, 6], TimeoutError("slow"), [12]],
    zero=[[], [1], [2], [3]],
)
questions = ["never", "easy", "hard", "twins", "down", "zero"]
examples, unsolved = gather(questions, teacher, adds_up)
found = {q: [a for asked, a in examples if asked == q] for q in questions}
check("an easy one: two answers are kept", found["easy"], [[60, 40], [50, 50]])
check("and then you stop paying", teacher.calls["easy"], 2)
check("a hard one: the fourth try passes", found["hard"], [[30, 40]])
check("the same answer twice is one example", found["twins"], [[10, 20], [25, 5]])
check("an error is one try gone", found["down"], [[6, 6], [12]])
check("an empty answer can be right", found["zero"], [[]])
check("it's asked four times, and no more", (teacher.calls["never"], teacher.calls["zero"]), (4, 4))
check("what never passed is for a person", unsolved, ["never"])
check("the examples are in order", [q for q, _ in examples], ["easy", "easy", "hard", "twins", "twins", "down", "down", "zero"])

teacher = Teacher(easy=[[60, 40], [50, 50], [90, 10], [100]], hard=[[1], [70], [30, 40], [70]])
examples, unsolved = gather(["hard", "easy"], teacher, adds_up, tries=2, keep=1)
check("two tries, and one to keep", examples, [("hard", [70]), ("easy", [60, 40])])
check("so this many calls", teacher.calls, {"hard": 2, "easy": 1})
teacher = Teacher(easy=[[60, 40], [50, 50], [90, 10], [100]], hard=[[1], [70], [30, 40], [70]])
check("one try each", gather(["hard", "easy"], teacher, adds_up, tries=1), ([("easy", [60, 40])], ["hard"]))
