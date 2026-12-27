# Exercise 27.5: The question that got no answer (about 25 minutes)
#
# A question that waits for ever is a lost order. Write `tend(questions, now, backups,
# send)`, which a timer calls every hour.
#
# Each question is a dict with an `id`, a `state`, a `stage`, an `approver` and
# `asked_at`, in hours. A new one is in stage `"asked"`. Only questions whose `state` is
# `"waiting"` matter. Look at how old each of them is, and bring it to the stage where it
# belongs:
#
# - From 24 hours: `"reminded"`. Send its approver `"reminder"`.
# - From 48 hours: `"moved"`. The approver becomes `backups[approver]`, or `"duty
#   manager"` if there isn't one. Send the new approver `"please decide"`.
# - From 100 hours: `"closed"`. The `state` becomes `"expired"`, and the approver stays
#   who it is. Send `"sales"` the message `"no answer"`.
#
# A stage happens once, however often `tend` is called. And if the timer was down for a
# day or two, go straight to the right stage, and don't send the messages that were
# missed.
#
# `send(to, id, text)` sends one message. Change the dicts in place. `tend` returns
# nothing.


def tend(questions, now, backups, send):
    order = ["asked", "reminded", "moved", "closed"]
    for q in questions:
        if q["state"] != "waiting":
            continue
        age = now - q["asked_at"]
        stage = ("closed" if age >= 100 else
                 "moved" if age >= 48 else
                 "reminded" if age >= 24 else "asked")
        if order.index(stage) <= order.index(q["stage"]):
            continue
        q["stage"] = stage
        if stage == "reminded":
            send(q["approver"], q["id"], "reminder")
        elif stage == "moved":
            q["approver"] = backups.get(
                q["approver"], "duty manager")
            send(q["approver"], q["id"], "please decide")
        else:
            q["state"] = "expired"
            send("sales", q["id"], "no answer")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def question(id, asked_at=0, approver="ana", state="waiting", stage="asked"):
    return {"id": id, "state": state, "stage": stage, "approver": approver, "asked_at": asked_at}


def watch(questions, hours, backups):
    """Calls tend at each of these hours, and says what was sent when."""
    sent = []
    for now in hours:
        tend(questions, now, backups, lambda to, id, text: sent.append((now, to, id, text)))
    return sent


backups = {"ana": "ben", "ben": "carla"}
one = [question(1)]
check("the first day", watch(one, range(0, 24), backups), [])
check("it's still", one, [question(1)])
check("the second day", watch(one, range(24, 48), backups), [(24, "ana", 1, "reminder")])
check("from 48 hours to 99", watch(one, range(48, 100), backups), [(48, "ben", 1, "please decide")])
check("Ben has it now", (one[0]["approver"], one[0]["state"]), ("ben", "waiting"))
check("from 100 hours", watch(one, range(100, 200), backups), [(100, "sales", 1, "no answer")])
check("it ends as", one, [question(1, approver="ben", state="expired", stage="closed")])

late = [question(1, asked_at=10)]
check("the timer was down until hour 60, and the question is 50 hours old", watch(late, [60, 61, 62], backups), [(60, "ben", 1, "please decide")])
late = [question(1, asked_at=10)]
check("the timer was down for a week", watch(late, [200, 201], backups), [(200, "sales", 1, "no answer")])
check("and the question is", late, [question(1, asked_at=10, state="expired", stage="closed")])

several = [question(1, 30), question(2, 0, "carla"), question(3, 0, state="answered"), question(4, 28, "ben"), question(5, 0, state="withdrawn")]
check("several at once, and only the ones that wait", watch(several, [53], backups), [(53, "duty manager", 2, "please decide"), (53, "ben", 4, "reminder")])
check("nothing happens to the others", [several[0], several[2], several[4]], [question(1, 30), question(3, 0, state="answered"), question(5, 0, state="withdrawn")])
several[3]["state"] = "answered"
check("one was answered, and the first is due", watch(several, [54, 55], backups), [(54, "ana", 1, "reminder")])

moved = [question(1)]
watch(moved, [24], {"ana": "ben"})
check("the backup is looked up when it's needed, and not before", watch(moved, [48], {"ana": "dana"}), [(48, "dana", 1, "please decide")])
