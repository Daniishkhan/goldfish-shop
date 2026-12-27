# Exercise 54.4: Fix the pull request (about 30 minutes)
#
# This is the script from "Read this code". The terms have been checked, and this use is
# allowed. The rest is yours to fix.
#
# - Customers whose number ends in 0 are for the test. None of their tickets are used
#   for training, or sent to the big model.
# - If `big.sort(text)` raises an error, the ticket isn't an example. Count it as
#   failed.
# - If the big model and `closed` don't agree, `people.sort(text)` gives you the right
#   queue. Use that for training, and count it as read.
# - `train(examples)` takes a list of `(text, queue)`, and returns a student.
#   `student.sort(text)` returns `(queue, sure)`.
# - What's right in the test is what `people.sort(text)` says, for every test ticket.
# - A queue's missed share at some level is: of the test tickets that belong in that
#   queue, how many does the student get wrong while it's at least that sure? (Less sure
#   ones go to the big model, so they don't count as missed.)
# - Choose the lowest of `LEVELS` at which no queue misses more than 5%. If there's
#   none, use 1.01, so that everything goes to the big model.
#
# Return the student, the level, and a report: `{"failed": 3, "read": 40, "missed":
# {"fraud": 0.04, …}}`. `missed` is at the level that you chose, for each queue that
# people found in the test. Don't round it.

LEVELS = (0.5, 0.8, 0.9, 0.95, 0.99)


def build_sorter(tickets, big, people, train):
    examples, failed, read = [], 0, 0
    for t in tickets:
        if t["customer"] % 10 == 0:
            continue  # this customer is for the test
        try:
            queue = big.sort(t["text"])
        except Exception:
            failed += 1
            continue
        if queue != t["closed"]:
            queue = people.sort(t["text"])
            read += 1
        examples.append((t["text"], queue))
    student = train(examples)

    marked = []
    for t in tickets:
        if t["customer"] % 10 == 0:
            right = people.sort(t["text"])
            marked.append((right, *student.sort(t["text"])))

    def missed(level):
        wrong, total = {}, {}
        for right, queue, sure in marked:
            total[right] = total.get(right, 0) + 1
            if sure >= level and queue != right:
                wrong[right] = wrong.get(right, 0) + 1
        return {q: wrong.get(q, 0) / total[q] for q in total}

    for level in (*LEVELS, 1.01):
        report = missed(level)
        if max(report.values(), default=0) <= 0.05:
            break
    return student, level, {
        "failed": failed, "read": read, "missed": report}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Sorter:
    """The big model, or a person. It knows some answers by heart, and remembers what it was asked."""

    def __init__(self, answers):
        self.answers, self.asked = answers, []

    def sort(self, text):
        self.asked.append(text)
        if isinstance(self.answers[text], Exception):
            raise self.answers[text]
        return self.answers[text]


class Trainer:
    """Remembers what it was trained on. What the student says is in the script."""

    def __init__(self, script):
        self.script, self.examples = script, None

    def __call__(self, examples):
        self.examples = list(examples)
        return self

    def sort(self, text):
        return self.script[text]


tickets, truth, said, script = [], {}, {}, {}


def add(customer, text, right, big, closed, student=("payments", 0.4)):
    tickets.append({"customer": customer, "text": text, "closed": closed})
    truth[text], said[text], script[text] = right, big, student


for i in range(60):  # easy ones, for training
    add(4001 + 10 * i, f"parcel {i}", "delivery", "delivery", "delivery")
for i in range(12):  # the big model sees the fraud, and the records don't
    add(5002 + 10 * i, f"not mine {i}", "fraud", "fraud", "payments")
for i in range(5):  # here it's the big model that's wrong
    add(6003 + 10 * i, f"sent back {i}", "returns", "delivery", "returns")
add(6503, "both are wrong", "account", "product", "returns")
for i in range(7):  # the provider is down, and these were closed in payments
    add(7004 + 10 * i, f"lost {i}", "account", ConnectionError("down"), "payments")
for i in range(40):  # the test: 40 easy ones, 30 of payments, and 20 fraud reports
    add(8000 + 10 * i, f"test parcel {i}", "delivery", "delivery", "delivery", ("delivery", 0.97) if i else ("returns", 0.6))
for i in range(30):
    add(8400 + 10 * i, f"test card {i}", "payments", "payments", "payments", ("payments", 0.995))
for i in range(20):  # it's wrong about 8 of them, and only fairly sure of 7 of those
    wrong = ("payments", 0.85 if i < 4 else 0.92 if i < 7 else 0.96)
    add(8700 + 10 * i, f"test not mine {i}", "fraud", "fraud", "payments", wrong if i < 8 else ("fraud", 0.99))
add(8010, "test parcel, again", "delivery", "delivery", "delivery", ("delivery", 0.99))  # a customer who writes twice
tickets = tickets[1::2] + tickets[::2]


def attempt(**changes):
    big, people, trainer = Sorter(said), Sorter(truth), Trainer({**script, **changes})
    student, level, report = build_sorter([dict(t) for t in tickets], big, people, trainer)
    return big, people, trainer, student, level, report


big, people, trainer, student, level, report = attempt()
learned = dict(trainer.examples)
test = {t["text"] for t in tickets if t["customer"] % 10 == 0}
check("test tickets that it was trained on", len(test & set(learned)), 0)
check("test tickets that the big model was paid for", len(test & set(big.asked)), 0)
check("tickets that the big model couldn't answer aren't examples", [text for text in learned if text.startswith("lost")], [])
check("it has learned the fraud reports that the records had wrong", sum(learned.get(f"not mine {i}") == "fraud" for i in range(12)), 12)
check("and not the big model's own mistakes", {learned.get(f"sent back {i}") for i in range(5)}, {"returns"})
check("when both are wrong, people know", learned.get("both are wrong"), "account")
check("each example once", (len(trainer.examples), len(learned)), (78, 78))
check("people marked the whole test", test <= set(people.asked), True)
check("they weren't asked about training tickets that the two agree on", [t for t in people.asked if t.startswith("parcel")], [])
check("you get the student back", student is trainer, True)
check("failed, and read", (report.get("failed"), report.get("read")), (7, 18))
check("the level: at 0.95, one fraud report in 20 is missed, and that's allowed", level, 0.95)
check("what's missed at that level", report.get("missed"), {"delivery": 0.0, "payments": 0.0, "fraud": 0.05})

*_, level, report = attempt(**{"test not mine 6": ("payments", 0.95)})
check("two missed at 0.95, because at least that sure means 0.95 too: the level", level, 0.99)
check("and what's missed there", report.get("missed"), {"delivery": 0.0, "payments": 0.0, "fraud": 0.0})

*_, level, report = attempt(**{f"test not mine {i}": ("payments", 1.0) for i in range(8)})
check("a student that's completely sure, and wrong: everything goes up", level, 1.01)
check("so nothing is missed", report.get("missed"), {"delivery": 0.0, "payments": 0.0, "fraud": 0.0})

*_, level, report = attempt(**{f"test not mine {i}": ("fraud", 0.99) for i in range(8)})
check("a good student: the lowest level will do", level, 0.5)
check("and this is what's missed", report.get("missed"), {"delivery": 1 / 41, "payments": 0.0, "fraud": 0.0})
