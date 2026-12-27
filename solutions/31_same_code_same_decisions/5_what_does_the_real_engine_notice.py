# Exercise 31.5: What does the real engine notice? (about 15 minutes)
#
# This one is the real Temporal SDK. It doesn't need a server: its `Replayer` runs your
# workflow against a history, and the history is written out below the line.
#
# A refund has got as far as the bank's report. The history has `pay_today` with $72, and
# then `bank_report`. Then the code changes in eight ways, and the job is replayed. For
# each one, write `"passes"` or `"stops"` before you run it. The checks ask the real
# `Replayer`.

GUESSES = {
    "pay_today gets $68, not $72": "passes",
    "pay_tomorrow, not pay_today": "stops",
    "bank_report comes first": "stops",
    "bank_report is gone": "stops",
    "a new step at the end": "passes",
    "a new step in between the two": "stops",
    "pay_today gets another time limit": "passes",
    "a minute's sleep at the start": "stops",
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import asyncio
import logging
from datetime import timedelta

from temporalio import workflow
from temporalio.api.enums.v1 import EventType
from temporalio.api.history.v1 import History
from temporalio.client import WorkflowHistory
from temporalio.converter import default
from temporalio.worker import Replayer


async def step(name, detail, minutes=1):
    limit = timedelta(minutes=minutes)
    await workflow.execute_activity(
        name, detail, start_to_close_timeout=limit)


@workflow.defn(name="Refund")
class Refund:
    @workflow.run
    async def run(self, change: str) -> None:
        name, amount, minutes = "pay_today", "$72", 1
        if change.startswith("pay_tomorrow"):
            name = "pay_tomorrow"
        if "$68" in change:
            amount = "$68"
        if "time limit" in change:
            minutes = 5

        if "sleep" in change:
            await workflow.sleep(60)
        if "comes first" in change:
            await step("bank_report", "812")
        await step(name, amount, minutes)
        if "in between" in change:
            await step("tell_finance", "812")
        if not change.startswith("bank_report"):
            await step("bank_report", "812")
        if "at the end" in change:
            await step("tell_finance", "812")
        await step("letter", "We have paid you.")


def history(change):
    """What Temporal would have written down."""
    events = History().events
    pack = default().payload_converter.to_payloads

    def add(kind):
        """Adds an event, and gives back its fields."""
        e = events.add(event_id=len(events) + 1)
        e.event_type = getattr(EventType, "EVENT_TYPE_" + kind)
        e.event_time.FromJsonString("2026-12-01T09:00:00Z")
        fields = getattr(e, kind.lower() + "_event_attributes")
        fields.SetInParent()
        return e.event_id, fields

    def workflow_task(finished=True):
        asked, e = add("WORKFLOW_TASK_SCHEDULED")
        e.task_queue.name = "refunds"
        began, e = add("WORKFLOW_TASK_STARTED")
        e.scheduled_event_id = asked
        if finished:
            _, e = add("WORKFLOW_TASK_COMPLETED")
            e.scheduled_event_id = asked
            e.started_event_id = began
            # New workers write this. Without it, the names
            # aren't compared.
            e.sdk_metadata.core_used_flags.append(1)

    _, e = add("WORKFLOW_EXECUTION_STARTED")
    e.workflow_type.name = "Refund"
    e.task_queue.name = "refunds"
    e.original_execution_run_id = "run-812"
    e.input.payloads.extend(pack([change]))
    workflow_task()
    steps = [("pay_today", "$72"), ("bank_report", "812")]
    for n, (name, detail) in enumerate(steps, 1):
        asked, e = add("ACTIVITY_TASK_SCHEDULED")
        e.activity_id, e.activity_type.name = str(n), name
        e.task_queue.name = "refunds"
        e.workflow_task_completed_event_id = asked - 1
        e.input.payloads.extend(pack([detail]))
        began, e = add("ACTIVITY_TASK_STARTED")
        e.scheduled_event_id = asked
        _, e = add("ACTIVITY_TASK_COMPLETED")
        e.scheduled_event_id = asked
        e.started_event_id = began
        e.result.payloads.extend(pack(["ok"]))
        workflow_task(finished=n == 1)
    return WorkflowHistory("refund-812", events)


async def ask(change):
    replayer = Replayer(workflows=[Refund])
    result = await replayer.replay_workflow(
        history(change), raise_on_replay_failure=False)
    error = result.replay_failure
    if error is None:
        return "passes"
    if isinstance(error, workflow.NondeterminismError):
        return "stops"
    return f"something else went wrong: {error}"


async def ask_all():
    changes = ["nothing at all", *GUESSES]
    return {change: await ask(change) for change in changes}


if __name__ == "__main__":  # the sandbox imports it again
    logging.disable()
    real = asyncio.run(ask_all())
    same = real.pop("nothing at all")
    check("the code as it was", same, "passes")
    check("all eight are still there", len(real), 8)
    for change, what in real.items():
        check(change, GUESSES[change], what)
