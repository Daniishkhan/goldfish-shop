# Exercise 60.2: The recording that fills in the gaps (about 10 minutes)
#
# A reviewer without a key plays your answers back from `saved`. Two things go wrong, and
# in both the score looks normal.
#
# - An answer that isn't in the recording comes back as `""`. The grader marks that as
#   wrong, so the reviewer sees 24 of 40 and thinks that your system is bad. When there's
#   no model and no saved answer, raise a `LookupError` that has the question in its
#   message.
# - You changed the words of prompt `v11` and kept its name. The old answers still come
#   back. Look answers up by the prompt's words, and by the run and the question as
#   before.
#
# An answer that you do have in the recording must still come back without a call.


def ask(model, saved, prompt, run, question):
    """prompt has a "name" and a "text". model may be None."""
    key = f"{prompt['text']} | {run} | {question}"
    if key not in saved:
        if model is None:
            raise LookupError(f"no saved answer: {question}")
        saved[key] = model(prompt["text"], question)
    return saved[key]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


calls = []


def model(text, question):
    calls.append((text, question))
    return f"answer {len(calls)}"


def error(*args):
    try:
        return f"no error, and it gave {ask(*args)!r}"
    except LookupError as e:
        return "it names the question" if args[-1] in str(e) else f"the message is {e}"


old = {"name": "v11", "text": "Answer with a page."}
new = {"name": "v11", "text": "Answer with one page number."}
copy = {"name": "v12", "text": "Answer with a page."}
saved = {}
first = ask(model, saved, old, 0, "How much leave?")
check("the first time, the model answers", first, "answer 1")
check("the same again comes from the recording", (ask(model, saved, old, 0, "How much leave?"), len(calls)), ("answer 1", 1))
check("another run is a new answer", ask(model, saved, old, 1, "How much leave?"), "answer 2")
check("and so is another question", ask(model, saved, old, 0, "Who signs?"), "answer 3")
check("the prompt's words changed, so it asks again", ask(model, saved, new, 0, "How much leave?"), "answer 4")
check("the same words under another name don't cost a call", ask(model, saved, copy, 0, "How much leave?"), "answer 1")
check("the reviewer gets what you got", [ask(None, saved, old, run, "How much leave?") for run in (0, 1)], ["answer 1", "answer 2"])
check("a question that isn't there", error(None, saved, old, 0, "Can I work abroad?"), "it names the question")
check("a run that isn't there", error(None, saved, old, 7, "Who signs?"), "it names the question")
check("words that aren't there", error(None, saved, {"name": "v11", "text": "Be brief."}, 0, "Who signs?"), "it names the question")
check("and asking didn't put anything in the recording", len(saved), 4)
empty = {}
ask(lambda text, question: "", empty, old, 0, "Who signs?")
check("an empty answer that was recorded is still an answer", ask(None, empty, old, 0, "Who signs?"), "")
import json
check("the recording can be saved as JSON", json.loads(json.dumps(saved)) == saved, True)
