"""Answers to chapter 48's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 48 tries them all."""

# ---- Exercise 1
for many in (0, 20, 40, 41, 80, 126, 150, 180, 200):
    wrong(1, f"{many} wrong ones", ("WRONG_ONES = 100", f"WRONG_ONES = {many}"))
for many in (81, 90, 125):
    right(1, f"{many} wrong ones", ("WRONG_ONES = 100", f"WRONG_ONES = {many}"))

# ---- Exercise 2
SCORE = "def score(replies: list[str]) -> tuple[float, int]:\n"
COUNT = """    passed = failed = unread = 0
    for reply in replies:
%s
    return %s, unread
"""


def reading(lines, share="passed / (passed + failed)"):
    return SCORE + COUNT % ("\n".join("        " + line for line in lines), share)


LAST = 'last = reply.strip().split("\\n")[-1]'
EXACT = ['if last == "VERDICT: YES":', "    passed += 1", 'elif last == "VERDICT: NO":', "    failed += 1", "else:", "    unread += 1"]
LOOSE = ['if "VERDICT: YES" in last:', "    passed += 1", 'elif "VERDICT: NO" in last:', "    failed += 1", "else:", "    unread += 1"]
wrong(2, "endswith, and the rest are fails", whole=SCORE + '    return sum(r.strip().endswith("VERDICT: YES") for r in replies) / len(replies), 0\n')
wrong(2, "endswith, but it doesn't ask for a line of its own", whole=reading(["last = reply.strip()", 'if last.endswith("VERDICT: YES"):', *EXACT[1:2], 'elif last.endswith("VERDICT: NO"):', *EXACT[3:]]) + "\n")
wrong(2, "somewhere in the last line", whole=reading([LAST, *LOOSE]))
wrong(2, "counts the unread ones, and still divides by all of them", whole=reading([LAST, *EXACT], "passed / len(replies)"))
wrong(2, "no strip", whole=reading(['last = reply.split("\\n")[-1]', *EXACT]))
wrong(2, "anywhere, and YES wins", whole=reading(["last = reply", *LOOSE]))
wrong(2, "anywhere, and NO wins", whole=reading(["last = reply", *LOOSE[2:4], "elif" + LOOSE[0][2:], *LOOSE[1:2], *LOOSE[4:]]).replace("elif", "if", 1))
wrong(2, "the unread ones are left out, and not counted", whole=reading([LAST, *EXACT[:4]]))
wrong(2, "unread counts as a pass", whole=reading([LAST, *EXACT], "(passed + unread) / len(replies)"))
wrong(2, "the first verdict", whole="import re\n\n\n" + SCORE + '''    found = [re.search(r"VERDICT: (YES|NO)", r) for r in replies]
    said = [m[1] for m in found if m]
    return said.count("YES") / len(said), found.count(None)
''')
wrong(2, "the last verdict, wherever it is", whole="import re\n\n\n" + SCORE + '''    found = [re.findall(r"VERDICT: (YES|NO)", r) for r in replies]
    said = [f[-1] for f in found if f]
    return said.count("YES") / len(said), len(replies) - len(said)
''')
wrong(2, "only replies of two lines", whole=reading(['last = reply.strip().split("\\n")[1] if "\\n" in reply.strip() else ""', *EXACT]))
right(2, "a regular expression at the end of the reply", whole="import re\n\n\n" + SCORE + '''    ends = [re.search(r"(?:^|\\n)VERDICT: (YES|NO)\\s*$", r) for r in replies]
    said = [m[1] for m in ends if m]
    return said.count("YES") / len(said), len(ends) - len(said)
''')
right(2, "rsplit, and count", whole=SCORE + '''    lasts = [r.rstrip().rsplit("\\n", 1)[-1] for r in replies]
    yes, no = lasts.count("VERDICT: YES"), lasts.count("VERDICT: NO")
    return yes / (yes + no), len(lasts) - yes - no
''')
right(2, "splitlines, and a match", whole=SCORE + '''    passed = failed = unread = 0
    for reply in replies:
        match reply.strip().splitlines()[-1:]:
            case ["VERDICT: YES"]:
                passed += 1
            case ["VERDICT: NO"]:
                failed += 1
            case _:
                unread += 1
    return passed / (passed + failed), unread
''')

# ---- Exercise 3
ALL_WRONG = "all_right, all_wrong = 1 - false_alarms, false_passes"
KAPPA = "    if luck == 1:\n        return 0.0\n    return (agreed - luck) / (1 - luck)"
LUCK = "luck = right * passed + (1 - right) * (1 - passed)"
wrong(3, "the two shares the other way round", ("return (failed_right / people.count(\"right\"),\n            passed_wrong / people.count(\"wrong\"))", "return (passed_wrong / people.count(\"wrong\"), failed_right / people.count(\"right\"))"))
wrong(3, "shares of the whole pile", ('/ people.count("right")', "/ len(people)"), ('/ people.count("wrong")', "/ len(people)"))
wrong(3, "shares of what the judge failed and passed", ('/ people.count("right")', '/ max(1, verdicts.count("fail"))'), ('/ people.count("wrong")', '/ max(1, verdicts.count("pass"))'))
wrong(3, "gives what it catches, and not what it passes", ('(("wrong", "pass"))', '(("wrong", "fail"))'))
wrong(3, "luck is a half", (LUCK, "luck = 0.5"))
wrong(3, "luck is only the passes", (LUCK, "luck = right * passed"))
wrong(3, "luck is what a stamp would get", (LUCK, "luck = right"))
wrong(3, "kappa isn't divided", ("(agreed - luck) / (1 - luck)", "agreed - luck"))
wrong(3, "luck of 1 is forgotten", (KAPPA, "    return (agreed - luck) / (1 - luck)"))
wrong(3, "kappa is never below 0", (KAPPA, "    return 0.0 if luck == 1 else max(0.0, (agreed - luck) / (1 - luck))"))
wrong(3, "the correction isn't kept between 0 and 1", ("return min(1.0, max(0.0, share))", "return share"))
wrong(3, "takes what it catches for what it passes", (ALL_WRONG, "all_right, all_wrong = 1 - false_alarms, 1 - false_passes"))
wrong(3, "takes away the false passes, and adds the false alarms", ("share = (said - all_wrong) / (all_right - all_wrong)", "share = said + false_alarms - false_passes"))
wrong(3, "None only when they're equal", ("if all_right <= all_wrong:", "if all_right == all_wrong:"))
wrong(3, "never None", ("if all_right <= all_wrong:\n        return None\n", "all_right += 1e-9\n"))
right(3, "sums, a Counter, and the formula from the textbook", whole='''from collections import Counter


def two_mistakes(people, verdicts):
    right = [v for p, v in zip(people, verdicts) if p == "right"]
    wrong = [v for p, v in zip(people, verdicts) if p == "wrong"]
    return sum(v == "fail" for v in right) / len(right), sum(v == "pass" for v in wrong) / len(wrong)


def kappa(people, verdicts):
    n, said = len(people), ["right" if v == "pass" else "wrong" for v in verdicts]
    a, b = Counter(people), Counter(said)
    luck = sum(a[k] * b[k] for k in ("right", "wrong")) / n**2
    if luck == 1:
        return 0
    return 1 - (1 - sum(x == y for x, y in zip(people, said)) / n) / (1 - luck)


def corrected(said, false_alarms, false_passes):
    gap = 1 - false_alarms - false_passes
    if gap <= 1e-12:
        return None
    return min(max((said - false_passes) / gap, 0), 1)
''')
right(3, "None in a different order", ("if all_right <= all_wrong:", "if not all_wrong < all_right:"))
right(3, "kappa in one line", (LUCK, "luck = 1 - right - passed + 2 * right * passed"))

# ---- Exercise 4: each fault of the pull request, put back into the right answer
OLD, NEW = unsolved(4), answer(4)
TOP = NEW[: NEW.index("def can_we_trust")]
ASK = "reply = model(MODEL, ONE_QUESTION.format(**item))\n        verdicts.append(strict(reply))"
LIMITS = "false_alarms <= 1 / 10 and false_passes <= 1 / 3"
wrong(4, "it asks for a mark, and the number's read with care", (ASK, '''reply = model(MODEL, f"How good is this answer, from 1 to 10?\\nQuestion: {item['question']}\\nAnswer: {item['answer']}")
        verdicts.append("pass" if "give it 9" in reply else "fail")'''))
wrong(4, "the right question, without the passage", (ASK, 'verdicts.append(strict(model(MODEL, ONE_QUESTION.format(**{**item, "passage": "(not given)"}))))'))
wrong(4, "last month's answers", ("in new_version", "in old_version"))
wrong(4, "both versions together", ("in new_version", "in old_version + new_version"))
wrong(4, "the first number in the reply", (ASK, '''reply = model(MODEL, ONE_QUESTION.format(**item))
        verdicts.append("pass" if int(re.search(r"\\d+", reply).group()) >= 7 else "fail")'''), ("MODEL = ", "import re\n\nMODEL = "))
wrong(4, "the experts hear the judge first", ("people.append(expert(item))\n        " + ASK, ASK + "\n        people.append(expert(item, judge_said=verdicts[-1]))"))
wrong(4, "90% agreement is enough", ("    false_alarms, false_passes = two_mistakes(people, verdicts)\n    return " + LIMITS, '    agreed = sum((p == "right") == (v == "pass") for p, v in zip(people, verdicts))\n    return agreed / len(people) >= 0.90'))
wrong(4, "examples from the same pile", ("people, verdicts = [], []", 'people, verdicts = [], []\n    examples = "\\n".join(item["answer"] for item in new_version[:5])'), ("ONE_QUESTION.format(**item)", "examples + ONE_QUESTION.format(**item)"))
wrong(4, "only the pile is changed", whole=OLD.replace("pile = old_version", "pile = new_version"))
wrong(4, "only the false passes", (LIMITS, "false_passes <= 1 / 3"))
wrong(4, "only the false alarms", (LIMITS, "false_alarms <= 1 / 10"))
wrong(4, "the limits the wrong way round", (LIMITS, "false_alarms <= 1 / 3 and false_passes <= 1 / 10"))
wrong(4, "the limits added up", (LIMITS, "false_alarms + false_passes <= 1 / 10 + 1 / 3"))
wrong(4, "either limit will do", (LIMITS, "false_alarms <= 1 / 10 or false_passes <= 1 / 3"))
wrong(4, "no verdict is a fail", (ASK, 'verdicts.append("pass" if strict(model(MODEL, ONE_QUESTION.format(**item))) == "pass" else "fail")'))
wrong(4, "no verdict is a pass", (ASK, 'verdicts.append("fail" if strict(model(MODEL, ONE_QUESTION.format(**item))) == "fail" else "pass")'))
wrong(4, "only the first hundred", ("in new_version", "in new_version[:100]"))
right(4, "the experts first, and then the judge", whole=TOP + '''def can_we_trust(old_version, new_version, model, expert):
    truths = [expert(answer) for answer in new_version]
    replies = [model(MODEL, ONE_QUESTION.format(passage=a["passage"], question=a["question"], answer=a["answer"])) for a in new_version]
    alarms, passes = two_mistakes(truths, [strict(reply) for reply in replies])
    if alarms > 0.10:
        return False
    return passes < 0.34
''')
right(4, "examples from the last version, which is another pile", ("people, verdicts = [], []", 'people, verdicts = [], []\n    shown = "Some that we\'ve marked: " + "; ".join(item["answer"] for item in old_version[:5]) + "\\n\\n"'), ("ONE_QUESTION.format(**item)", "shown + ONE_QUESTION.format(**item)"))
right(4, "a verdict before the expert, who isn't told", ("people.append(expert(item))\n        " + ASK, ASK + "\n        people.append(expert(item))"))

# ---- Exercise 5
HEAD = "from math import sqrt\nfrom random import Random\n\n\ndef decide(old, new, expert, rng):\n"
PASSES, FAILS = "rng.sample(passed, min(150, len(passed)))", "rng.sample(failed, min(50, len(failed)))"
MARGIN = "sqrt(old_margin**2 + new_margin**2)"
wrong(5, "compares what the judge says", whole=HEAD + '''    a, b = [sum(x["verdict"] == "pass" for x in v) / len(v) for v in (old, new)]
    return "ship" if b > a else "don't ship"
''')
wrong(5, "corrects the judge with last month's marks", whole=HEAD + '''    a, b = [(sum(x["verdict"] == "pass" for x in v) / len(v) - 0.3) / (174 / 180 - 0.3) for v in (old, new)]
    return "can't tell" if abs(b - a) < 0.02 else "ship" if b > a else "don't ship"
''')
wrong(5, "reads only the new version, and takes 90% for the old one", ("(old_right, old_margin), (new_right, new_margin) = found", "(_, _), (new_right, new_margin) = found\n    old_right, old_margin = 0.9, 0"))
wrong(5, "the first ones, and not at random", (PASSES, "passed[:150]"), (FAILS, "failed[:50]"))
wrong(5, "the last ones, and not at random", (PASSES, "passed[-150:]"), (FAILS, "failed[-50:]"))
wrong(5, "half the margin", (MARGIN, "sqrt(old_margin**2 + new_margin**2) / 2"))
wrong(5, "no margin", ("if abs(better) <= margin:", "if better == 0:"))
wrong(5, "the margins added up", (MARGIN, "old_margin + new_margin"))
wrong(5, "only the bigger margin", (MARGIN, "max(old_margin, new_margin)"))
wrong(5, "both piles count the same", ("len(passed) / len(answers),", "0.5,"))
wrong(5, "weighted by what was read", ("len(passed) / len(answers),", "0.75,"))
wrong(5, "reads only the passes", ("[expert(answer) for answer in some_failed]", "[]"))
wrong(5, "600 marks", ("min(150,", "min(200,"), ("min(50,", "min(100,"))
wrong(5, "50 fails, whether or not there are 50", ("min(50, len(failed))", "50"))
wrong(5, "the other way round", ("better = new_right - old_right", "better = old_right - new_right"))
wrong(5, "gives up on a version without 50 fails", ("    found = []\n", "    found = []\n    if min(sum(a['verdict'] == 'fail' for a in v) for v in (old, new)) < 50:\n        return \"can't tell\"\n"))
wrong(5, "never ships when it can't tell", ("return \"can't tell\"", "return \"don't ship\""))
right(5, "a helper, a shuffle, and 170 with 30", whole='''from math import sqrt
from random import Random


def share_right(answers, expert, rng):
    piles, heard = {"pass": [], "fail": []}, {}
    for a in answers:
        piles[a["verdict"]].append(a)
    for name, many in (("pass", 170), ("fail", 30)):
        rng.shuffle(piles[name])
        heard[name] = [expert(a) for a in piles[name][:many]]
    return estimate(len(piles["pass"]) / len(answers), heard["pass"], heard["fail"])


def decide(old, new, expert, rng):
    (a, ma), (b, mb) = share_right(old, expert, rng), share_right(new, expert, rng)
    if (b - a) ** 2 <= ma**2 + mb**2:
        return "can't tell"
    return "ship" if b > a else "don't ship"
''')
right(5, "100 and 100", ("min(150,", "min(100,"), ("min(50,", "min(100,"))
right(5, "hypot, and the sign last", (MARGIN, "hypot(old_margin, new_margin)"), ("from math import sqrt", "from math import hypot, sqrt"))
