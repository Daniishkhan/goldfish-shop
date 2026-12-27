# Exercise 32.4: Fix the pull request (about 30 minutes)
#
# This is the code from "Read this code". It works on a quiet day, and the checks below
# are a bad week.
#
# A workflow engine runs `pay_claim`, and the function gets `step` from it. `step(name,
# do, hours=None, never_retry=())` calls `do()` and writes down what it returned. If the
# worker dies, the engine runs `pay_claim` again from the top, and a step that has
# finished gives its old result without calling `do` again. If `do` raises an error,
# `step` tries again with growing waits, for ever. It stops when `hours` have passed since
# the first try, or at once if the error is one of the types in `never_retry`. Then it
# raises `StepFailed`, and `failed.cause` is the last error. So leave all of the retrying
# to `step`.
#
# Each claim ends in one of these ways. Return the word. For all but the first, also set
# `people[claim["parcel"]]` to the same word, so that a person looks at it.
#
# - `"paid"`: it's paid and in the books.
# - `"unread"`: the model couldn't be reached for an hour.
# - `"check"`: the model read more than `claim["declared"]`, the value that the sender
#   declared. Nothing is paid.
# - `"refused"`: the API said `Refused`. Nothing is paid.
# - `"unknown"`: 20 hours have passed, and you don't know. The API forgets a key after
#   24.
#
# The books can be closed for days, and an entry may wait for as long as that takes.
# There's one payment for each lost parcel, however many emails come in about it.


def pay_claim(claim, step, model, api, books, people):
    parcel, account = claim["parcel"], claim["account"]

    def to_a_person(why):
        people[parcel] = why
        return why

    try:
        amount = step(
            "read",
            lambda: model.read_amount(claim["email"]),
            hours=1)
    except StepFailed:
        return to_a_person("unread")
    if amount > claim["declared"]:
        return to_a_person("check")
    key = f"lost-parcel:{parcel}"
    try:
        payment = step(
            "pay",
            lambda: api.pay(key, account, amount),
            hours=20, never_retry=(Refused,))
    except StepFailed as failed:
        no = isinstance(failed.cause, Refused)
        return to_a_person("refused" if no else "unknown")
    step(
        "book",
        lambda: books.record(parcel, payment, amount))
    return "paid"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


HOUR = 3600


class Refused(Exception):
    """The API's answer is no, and nothing was paid."""


class StepFailed(Exception):
    def __init__(self, cause):
        super().__init__(repr(cause))
        self.cause = cause


class Died(BaseException):
    """The worker's process is gone."""


class Clock:
    t = 0


class Engine:
    """A small stand-in for Temporal. The waits are Temporal's defaults: 1 second, doubling, up to 100."""

    def __init__(self, clock):
        self.clock, self.done, self.began = clock, {}, {}

    def step(self, name, do, hours=None, never_retry=()):
        if name in self.done:
            return self.done[name]
        end = self.began.setdefault(name, self.clock.t) + (30 * 24 if hours is None else hours) * HOUR
        n, cause = 0, None
        while self.clock.t < end:
            try:
                self.done[name] = do()
                return self.done[name]
            except tuple(never_retry) as error:
                raise StepFailed(error) from None
            except StepFailed:
                raise
            except Exception as error:
                cause, n = error, n + 1
                self.clock.t += min(100, 2 ** min(n - 1, 9))
        raise StepFailed(cause or TimeoutError())

    def run(self, claim, *others, down=60):
        for _ in range(20):
            try:
                return pay_claim(dict(claim), self.step, *others)
            except Died:
                self.clock.t += down  # until there's a new worker
            except StepFailed:
                return "the workflow failed"
        return "it never ended"


class Model:
    def __init__(self, clock, *amounts, down=0):
        self.clock, self.amounts, self.down, self.reads = clock, list(amounts) or [240], down * HOUR, 0

    def read_amount(self, email):
        self.reads += 1
        if self.clock.t < self.down:
            raise ConnectionError("the model can't be reached")
        return self.amounts.pop(0) if len(self.amounts) > 1 else self.amounts[0]


class API:
    """It remembers a key for 24 hours. `faults` says what goes wrong with each request, and `down` is from when to when."""

    def __init__(self, clock, *faults, down=(0, 0), closed=False):
        self.clock, self.faults, self.closed = clock, list(faults), closed
        self.down, self.seen, self.sent, self.calls = [h * HOUR for h in down], {}, [], []

    def pay(self, key, account, amount):
        now = self.clock.t
        self.calls.append(now)
        if self.closed:
            raise Refused("that account is closed")
        if self.down[0] <= now < self.down[1]:
            raise TimeoutError
        fault = self.faults.pop(0) if self.faults else None
        if key in self.seen and now - self.seen[key][0] < 24 * HOUR:
            _, payment, before = self.seen[key]
            if before != (account, amount):
                raise Refused("that key was used for another payment")
        else:
            self.sent.append(amount)
            payment = f"payment {len(self.sent)}"
            self.seen[key] = (now, payment, (account, amount))
        if fault == "answer lost":
            raise TimeoutError
        if fault == "worker dies":
            raise Died
        return payment


class Books:
    def __init__(self, clock, closed=0):
        self.clock, self.closed, self.rows = clock, closed * HOUR, {}

    def record(self, parcel, payment, amount):
        if self.clock.t < self.closed:
            raise RuntimeError("the books are closed")
        self.rows[parcel] = (payment, amount)


CLAIM = {"email_id": 9001, "email": "My parcel is lost", "parcel": "PX-7731", "account": "ACC-52", "declared": 250}


def week(*faults, amounts=(240,), model_down=0, api_down=(0, 0), refuses=False, books_closed=0, worker_down=60):
    clock, people = Clock(), {}
    model, api, books = Model(clock, *amounts, down=model_down), API(clock, *faults, down=api_down, closed=refuses), Books(clock, books_closed)
    ended = Engine(clock).run(CLAIM, model, api, books, people, down=worker_down)
    return ended, api, books, people, model


ended, api, books, people, model = week()
check("a quiet day: it ends as", ended, "paid")
check("sent, and in the books", (api.sent, books.rows), ([240], {"PX-7731": ("payment 1", 240)}))
check("and no person has to look", people, {})

ended, api, books, people, model = week(books_closed=63)
check("the books are closed for 63 hours: sent", api.sent, [240])
check("and in the books on Monday", (ended, books.rows), ("paid", {"PX-7731": ("payment 1", 240)}))

ended, api, books, people, model = week("answer lost", amounts=(240, 24, 250, 24))
check("an answer is lost, and the model would read another amount each time: sent", api.sent, [240])
ended, api, books, people, model = week("worker dies", amounts=(240, 24, 250, 24))
check("the worker dies after paying, with the same model: sent, and in the books", (api.sent, books.rows), ([240], {"PX-7731": ("payment 1", 240)}))
ended, api, books, people, model = week("worker dies", worker_down=30 * HOUR)
check("the same, and there's no worker for 30 hours: sent", api.sent, [240])

ended, api, books, people, model = week(*["answer lost"] * 7)
check("seven answers lost in a row: sent, and it ends as", (api.sent, ended), ([240], "paid"))

ended, api, books, people, model = week("answer lost", api_down=(0.0001, 26))
check("the answer is lost, and then the API is down for 26 hours: sent", api.sent, [240])
check("you can't know, so it ends as", (ended, people), ("unknown", {"PX-7731": "unknown"}))
check("and the books don't say that it wasn't paid", books.rows, {})

ended, api, books, people, model = week(api_down=(0, 15))
check("the API is down for 15 hours: sent, and it ends as", (api.sent, ended), ([240], "paid"))
ended, api, books, people, model = week(api_down=(0, 1 / 6))
check(f"the API is down for ten minutes: {len(api.calls)} calls, and 15 is plenty", len(api.calls) <= 15, True)

ended, api, books, people, model = week(refuses=True)
check("the account is closed: it ends as, for a person", (ended, people), ("refused", {"PX-7731": "refused"}))
check("and we asked this many times", len(api.calls), 1)

ended, api, books, people, model = week(amounts=(2400,))
check("the model read $2,400, and $250 was declared: sent, and it ends as", (api.sent, ended, people), ([], "check", {"PX-7731": "check"}))
ended, api, books, people, model = week(amounts=(250,))
check("exactly what was declared: sent", api.sent, [250])

ended, api, books, people, model = week(model_down=500)
check("the model can't be reached: it ends as, for a person", (ended, people, api.sent), ("unread", {"PX-7731": "unread"}, []))
check(f"after an hour, and not after a month: {model.reads} calls to the model", model.reads < 60, True)
ended, api, books, people, model = week(model_down=0.5)
check("the model is away for half an hour: it ends as", ended, "paid")

clock, people = Clock(), {}
model, api, books = Model(clock), API(clock), Books(clock)
for email_id in (9001, 9002):
    Engine(clock).run(CLAIM | {"email_id": email_id}, model, api, books, people)
check("two emails about one parcel: sent", api.sent, [240])
Engine(clock).run(CLAIM | {"parcel": "PX-7732"}, model, api, books, people)
check("and another parcel, worth the same: sent", api.sent, [240, 240])
