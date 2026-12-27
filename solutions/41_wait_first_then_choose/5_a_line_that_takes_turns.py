# Exercise 41.5: A line that takes turns (about 35 minutes)
#
# Now the other half, from nothing and in plain Python: the queue that decides who's next.
#
# - `FairQueue(weights)` gets a dict with a weight for some customers, like `{"B": 4}`.
#   All the others have a weight of 1.
# - `add(customer, job, tokens)` puts a job at the end of that customer's own line.
# - `next()` takes out the first job of the customer that has had the least, and returns
#   `(customer, job)`. If there's nothing waiting, it returns `None`. If two customers
#   have had the same, it's the one whose name comes first in the alphabet.
# - A customer that gets a job is charged its `tokens` divided by their weight. So with
#   a weight of 4 you get four times as many tokens as with 1.
# - No saving up. When `next` picks a customer, remember how much that one had had
#   before this job. Whoever adds a job starts from that mark if they've had less.


class FairQueue:
    def __init__(self, weights):
        self.weights = weights
        self.lines = {}  # customer -> [(job, tokens), ...]
        self.used = {}
        self.floor = 0

    def add(self, customer, job, tokens):
        had = self.used.get(customer, 0)
        self.used[customer] = max(had, self.floor)
        line = self.lines.setdefault(customer, [])
        line.append((job, tokens))

    def next(self):
        ready = [who for who in self.lines if self.lines[who]]
        if not ready:
            return None
        who = min(ready, key=lambda who: (self.used[who], who))
        job, tokens = self.lines[who].pop(0)
        self.floor = self.used[who]
        self.used[who] += tokens / self.weights.get(who, 1)
        return who, job


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def fill(queue, customer, jobs, tokens):
    for n in range(1, jobs + 1):
        queue.add(customer, n, tokens)


def take(queue, times):
    """The next few customers, as one string."""
    return "".join((queue.next() or "-")[0] for _ in range(times))


queue = FairQueue({})
check("an empty queue", queue.next(), None)
fill(queue, "A", 1_000, 10)
check("A is alone", [queue.next(), queue.next(), queue.next()], [("A", 1), ("A", 2), ("A", 3)])
fill(queue, "B", 1, 10)
check("B comes with one job", [queue.next(), queue.next()][:2].count(("B", 1)), 1)
check("and then it's A again", take(queue, 3), "AAA")

queue = FairQueue({})
fill(queue, "C", 3, 10)
fill(queue, "B", 1, 10)
fill(queue, "A", 2, 10)
check("three customers in turn, until nothing's left", take(queue, 7), "ABCACC-")

queue = FairQueue({})
fill(queue, "A", 100, 400)
fill(queue, "B", 100, 20)
order = take(queue, 63)
check("A's jobs are 20 times as big, so while A gets 3, B gets", (order.count("A"), order.count("B")), (3, 60))

queue = FairQueue({"B": 4, "C": 0.5})
for name in "ABC":
    fill(queue, name, 200, 10)
order = take(queue, 110)
check("weights of 1, 4 and a half", [order.count(name) for name in "ABC"], [20, 80, 10])

queue = FairQueue({})
fill(queue, "A", 500, 10)
take(queue, 300)
fill(queue, "B", 50, 10)
order = take(queue, 20)
check("A has worked all morning, and B is new: of the next 20, B gets", order.count("B") in (10, 11), True)

queue = FairQueue({})
fill(queue, "B", 1, 10)
fill(queue, "A", 500, 10)
take(queue, 300)
fill(queue, "B", 50, 10)
order = take(queue, 20)
check("the same, but B had one job at nine o'clock", order.count("B") in (10, 11), True)

queue = FairQueue({})
fill(queue, "A", 100, 10)
take(queue, 101)
check("the queue was empty for a while", queue.next(), None)
fill(queue, "B", 50, 10)
fill(queue, "A", 50, 10)
order = take(queue, 20)
check("and now B is new, and A comes back: of the next 20, B gets", order.count("B") in (10, 11), True)

queue = FairQueue({})
fill(queue, "A", 5, 100)
fill(queue, "B", 100, 1)
order = ""
for n in range(50):
    order += take(queue, 1)
    queue.add("A", "more", 100)
check("adding more jobs doesn't get A another turn: of 50, A had", order.count("A"), 1)
queue.add("C", "one question", 1)
check("C is new, and it doesn't wait for A to come round", "C" in take(queue, 3), True)
check("two queues don't share anything", FairQueue({}).next(), None)
