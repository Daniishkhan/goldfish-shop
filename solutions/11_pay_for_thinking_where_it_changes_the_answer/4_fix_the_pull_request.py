# Exercise 11.4: Fix the pull request (about 30 minutes)
#
# This is the function from "Read this code". Put it right, so that the checks below pass.
#
# You have these to work with:
#
# - `models.kind_of(question)` lets the small model name the kind, in one word. It
#   raises an error when the router is down.
# - `models.ask(lane, question, effort, limit)` returns a reply with `text`,
#   `stop_reason` and `tokens`. The `tokens` are all that you pay for, with the thinking.
#   The fast lane doesn't think, so its effort is `"none"`, and a limit of 1,000 is
#   plenty.
# - `wrong_lane(text)` says whether an answer decides something that the fast lane may
#   not decide.
# - `A_PERSON` is what the customer sees when a person takes over.
#
# What's wanted:
#
# - Only the kinds in `FAST` go to the fast lane. Everything else goes to the slow one,
#   and so does every question when the router is down.
# - A whole answer has the stop reason `end_turn`. Never send one that has any other.
# - If the fast lane's answer isn't whole, or is one for `wrong_lane`, the slow lane
#   starts on the question.
# - The slow lane gets 4,800 tokens for a question, for all its tries together. It first
#   tries `medium`, with 3,200 at most, and then `low` with what's left. After that it's a
#   person.
# - For each question that a model saw, the log gets one entry. Its `lane` is who
#   answered in the end: `"fast"`, `"slow"` or `"person"`. Its `tokens` are those of every
#   try, in both lanes.

BUTTONS = {
    "When are you open?": "From 9 to 5, Monday to Friday.",
}
FAST = {"hours", "forms", "payments"}


def answer(question, models, log):
    if question in BUTTONS:
        return BUTTONS[question]
    try:
        easy = models.kind_of(question) in FAST
        lane = "fast" if easy else "slow"
    except Exception:
        lane = "slow"
    text, paid = A_PERSON, 0
    if lane == "fast":
        reply = models.ask("fast", question, "none", 1_000)
        paid += reply.tokens
        text = reply.text
        if reply.stop_reason != "end_turn" or wrong_lane(text):
            lane = "slow"
    if lane == "slow":
        lane, text, left = "person", A_PERSON, 4_800
        for effort, most in (("medium", 3_200), ("low", 4_800)):
            reply = models.ask("slow", question, effort,
                               min(most, left))
            left -= reply.tokens
            paid += reply.tokens
            if reply.stop_reason == "end_turn":
                lane, text = "slow", reply.text
                break
    log.append({"lane": lane, "tokens": paid})
    return text


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from collections import namedtuple

Reply = namedtuple("Reply", "text stop_reason tokens")
A_PERSON = "This one needs a person. We'll write to you today."


def wrong_lane(text):
    """Does it decide about cover? Then it's not for the fast lane."""
    words = ("covered", "not cover", "we'll pay", "we won't pay", "excluded")
    return any(w in text.lower() for w in words)


# ---- Two models and a router that follow a script ----
class Models:
    def __init__(self, kind="cover", needs=1_000, fast="Send it to the address on page 1.", fast_stop="end_turn", slow="Yes, you're covered, unless he is over 25.", stops=(), down=False):
        self.kind, self.needs, self.fast, self.fast_stop = kind, needs, fast, fast_stop
        self.slow, self.stops, self.down, self.calls = slow, list(stops), down, []

    def kind_of(self, question):
        if self.down:
            raise ConnectionError("the router is down")
        return self.kind

    def ask(self, lane, question, effort, limit):
        if lane == "fast":
            reply = Reply(self.fast, self.fast_stop, 90)
        elif self.stops:
            reply = Reply("", self.stops.pop(0), 700)
        else:
            thinking = int(self.needs * {"none": 0, "low": 1 / 8, "medium": 3 / 8, "high": 1, "xhigh": 2, "max": 3}[effort])
            room = max(0, min(limit, 128_000) - thinking)
            whole = room >= 200
            reply = Reply(self.slow if whole else self.slow[: len(self.slow) * room // 200], "end_turn" if whole else "max_tokens", min(limit, thinking + 200))
        self.calls.append((lane, effort, reply.tokens))
        return reply

    def paid(self, lane):
        return sum(tokens for where, _, tokens in self.calls if where == lane)


def ask(question, **about):
    models, log = Models(**about), []
    try:
        return answer(question, models, log), models, log
    except ConnectionError as error:
        return "", models, [{"lane": f"your function stopped: {error}"}]


WHOLE = "Yes, you're covered, unless he is over 25."
SPAIN = "Is my son covered in Spain?"
STORY = "I've been with you for eleven years and never claimed, and I rang twice today and waited twenty minutes each time. All I want to know is where the form goes."

said, models, log = ask("When are you open?")
check("a button still answers by itself", (said, models.calls), ("From 9 to 5, Monday to Friday.", []))

said, models, log = ask(STORY, kind="forms")
check("a long, easy question: the slow model is asked", models.paid("slow") > 0, False)
check("and the customer sees", said, "Send it to the address on page 1.")
check("and the log has", log, [{"lane": "fast", "tokens": 90}])

said, models, log = ask(SPAIN)
check("a short, hard question: the customer sees", said, WHOLE)
check("the fast model isn't asked", models.paid("fast"), 0)
check("and the log has the thinking in it", log, [{"lane": "slow", "tokens": 575}])

said, models, log = ask("Do you insure drones?", kind="other")
check("a kind that isn't on the list goes to", log[0]["lane"], "slow")
said, models, log = ask("Do you insure drones?", kind="forms", down=True)
check("the router is down: the question goes to", log[0]["lane"], "slow")

said, models, log = ask("Can I send the form for my son?", kind="forms", fast="Yes, and he's covered in Spain.")
check("the fast lane decides about cover: the customer sees", said, WHOLE)
check("and the log has both models' tokens", log, [{"lane": "slow", "tokens": 665}])
said, models, log = ask("Where do I send the form?", kind="forms", fast="Send it to", fast_stop="max_tokens")
check("half an answer from the fast lane: the customer sees", said, WHOLE)

said, models, log = ask(SPAIN, needs=8_000)
check("a question that needs 3,200 tokens at medium: tries", len(models.calls), 1)
check("and the customer sees", said, WHOLE)

said, models, log = ask(SPAIN, needs=8_300)  # cut off in the middle of the answer
check("medium stops halfway through the answer: the customer sees", said, WHOLE)
check("the second try used", [effort for _, effort, _ in models.calls], ["medium", "low"])

said, models, log = ask(SPAIN, needs=11_000)
check("a very hard one: low answers it", said, WHOLE)
check("and the log has both tries", log, [{"lane": "slow", "tokens": 3_200 + 1_575}])

said, models, log = ask(SPAIN, needs=12_000)
check("one that's too hard: the customer sees", said, A_PERSON)
check("the small model isn't asked to guess", models.paid("fast"), 0)
check("the slow lane used no more than 4,800 tokens", models.paid("slow") <= 4_800, True)
check("and the log says", log, [{"lane": "person", "tokens": models.paid("slow")}])

said, models, log = ask(SPAIN, stops=["refusal", "refusal"])
check("the model refuses twice, which isn't an answer either: the customer sees", said, A_PERSON)

said, models, log = ask("Where's the form?", kind="forms", fast="He's covered.", needs=12_000)
check("both lanes fail: the customer sees", said, A_PERSON)
check("and the log has every token", log, [{"lane": "person", "tokens": 90 + 4_800}])
