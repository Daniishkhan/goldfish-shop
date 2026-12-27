# Exercise 7.4: Fix the pull request (about 30 minutes)
#
# This is the summary service from "Read this code". On short contracts and a good
# connection it works, and the checks below have neither.
#
# You're given:
#
# - `model.stream(text, limit)` gives you events, one after another. Words come in a
#   `content_block_delta`, and the stop reason in a `message_delta`. There can be others,
#   like a `ping` or an `error`, and all of them can be skipped. A stream can break in two
#   ways: it raises `ConnectionError`, or it ends without a stop reason.
# - `page.start()` clears the page and marks it as a draft. `page.add(words)` adds
#   words. `page.done()` says that it's finished, and `page.failed(why)` says that it
#   isn't going to be. After a refusal, it also takes the text away.
# - `missing(text)` lists the headings that a summary hasn't got.
#
# What it should do:
#
# - Give every call a limit of 4,000.
# - A broken stream gets another try, up to three in all, and each try starts with a
#   clean page. Nothing else gets another try: with this much room, a cut goes to a
#   person. (Leave out the wait between tries.)
# - Send the email only if the stop reason is `end_turn` and no heading is missing. Then
#   call `page.done()` and return the text.
# - Otherwise call `page.failed(why)` and return `None`. `why` is the stop reason, or
#   `"broken"` after three broken streams, or `"missing"` if it finished without all its
#   headings.
# - Call `log.add(contract.id, why)` once for each contract. For one that went well,
#   `why` is `"end_turn"`.


def summarise(contract, model, page, mail, log):
    for attempt in range(3):
        page.start()
        text, reason = "", None
        try:
            for event in model.stream(contract.text, 4000):
                if event["type"] == "content_block_delta":
                    text += event["delta"]["text"]
                    page.add(event["delta"]["text"])
                elif event["type"] == "message_delta":
                    reason = event["delta"]["stop_reason"]
                # anything else, like a ping: skip it
        except ConnectionError:
            pass  # there's no stop reason, so it's broken
        if reason is not None:
            break
    why = reason or "broken"
    if why == "end_turn" and missing(text):
        why = "missing"
    log.add(contract.id, why)
    if why != "end_turn":
        page.failed(why)
        return None
    mail.send(contract.client, text)
    page.done()
    return text


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


HEADINGS = ("Parties", "Term", "Payment", "Termination", "Liability", "Law")


def missing(text):
    """The headings that a summary hasn't got."""
    return [h for h in HEADINGS if f"{h}: " not in text]


class Contract:
    id, client, text = 812, "client@example.com", "the contract"


class Page:
    def __init__(self):
        self.text, self.state, self.drafts = "", "empty", []

    def start(self):
        self.text, self.state = "", "draft"

    def add(self, words):
        self.text += words
        self.drafts.append(self.state)

    def done(self):
        self.state = "done"

    def failed(self, why):
        self.state = f"failed: {why}"
        if why == "refusal":
            self.text = ""


class Mail(list):
    def send(self, to, text):
        self.append((to, text))


class Log(list):
    def add(self, id, why):
        self.append((id, why))


class Model:
    """Follows a script: a list of streams, one for each time it's asked."""

    def __init__(self, page, *streams):
        self.page, self.streams, self.limits, self.live = page, list(streams), [], []

    def stream(self, text, limit):
        self.limits.append(limit)
        for item in self.streams.pop(0):
            if item is ConnectionError:
                raise ConnectionError("the connection dropped")
            yield item
            if item["type"] == "content_block_delta":  # was it shown at once?
                self.live.append(self.page.text.endswith(item["delta"]["text"]))


def words(text):
    return {"type": "content_block_delta", "delta": {"type": "text_delta", "text": text}}


def stop(reason):
    return [{"type": "message_delta", "delta": {"stop_reason": reason}}, {"type": "message_stop"}]


START, PING = {"type": "message_start"}, {"type": "ping"}
ERROR = {"type": "error", "error": {"type": "overloaded_error"}}
GOOD = "".join(f"{h}: as agreed.\n" for h in HEADINGS)
HALF = GOOD[:70]
whole = [START, words(GOOD[:30]), PING, words(GOOD[30:])] + stop("end_turn")
half = [START, words(HALF)]


def run(*streams):
    page, mail, log = Page(), Mail(), Log()
    model = Model(page, *streams)
    try:
        got = summarise(Contract, model, page, mail, log)
    except (ConnectionError, IndexError) as error:
        got = f"raised {type(error).__name__}"
    return {"returned": got, "page": page.text, "state": page.state, "mail": list(mail), "log": list(log),
            "asked": len(model.limits), "limits": set(model.limits), "live": all(model.live), "drafts": set(page.drafts)}


def look(result, *keys):
    return {key: result[key] for key in keys}


good = {"returned": GOOD, "page": GOOD, "state": "done", "mail": [("client@example.com", GOOD)], "log": [(812, "end_turn")]}


def bad(why, page=HALF):
    return {"returned": None, "page": page, "state": f"failed: {why}", "mail": [], "log": [(812, why)]}


got = run(whole)
check("a good summary", look(got, *good), good)
check("asked once, with room for 4,000", look(got, "asked", "limits"), {"asked": 1, "limits": {4000}})
check("the words were shown as they came, as a draft", look(got, "live", "drafts"), {"live": True, "drafts": {"draft"}})
for name, broken in (("it raises", half + [ConnectionError]), ("it ends early", half), ("an error arrives", half + [ERROR])):
    got = run(broken, whole)
    check(f"{name}, and the second try is good", look(got, *good, "asked"), {**good, "asked": 2})
got = run(half, half + [ConnectionError], whole)
check("two broken, and the third is good", look(got, *good, "asked"), {**good, "asked": 3})
got = run(half, half + [ERROR], half + [ConnectionError], whole)
check("three broken", look(got, *good, "asked"), {**bad("broken"), "asked": 3})
for reason in ("max_tokens", "refusal", "model_context_window_exceeded", "pause_turn", "invented_next_year"):
    got = run(half + stop(reason), whole)
    check(f"{reason}: no email, and no second try", look(got, *good, "asked"), {**bad(reason, "" if reason == "refusal" else HALF), "asked": 1})
got = run(half, half + stop("refusal"), whole)
check("broken, and then refused", look(got, *good, "asked"), {**bad("refusal", ""), "asked": 2})
short = GOOD.replace("Law: as agreed.\n", "")
got = run([words(short)] + stop("end_turn"), whole)
check("finished, with a heading missing", look(got, *good, "asked"), {**bad("missing", short), "asked": 1})
got = run([words(GOOD)] + stop("max_tokens"), whole)
check("every heading is there, and it was still cut off", look(got, *good, "asked"), {**bad("max_tokens", GOOD), "asked": 1})
