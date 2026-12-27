# Exercise 38.3: Durable agent loop in Temporal
#
# Write `run_agent_activity(order_id: str)` decorated with `@activity.defn` that runs
# `SCRIPT` (below) through `FakeModel`, calling `activity.heartbeat(step + 1)` after each
# step. If `activity.info().heartbeat_details` is non-empty, resume from `start_step =
# activity.info().heartbeat_details[0]` instead of 0—skipping already-completed steps and
# calling `FakeModel(*SCRIPT[start_step:])` so only the remaining steps execute. Return
# `{"steps_run": len(SCRIPT) - start_step, "final": last_text}`.

import asyncio
import dataclasses
from fake_model import FakeModel, call
from temporalio import activity
from temporalio.testing import ActivityEnvironment

SCRIPT = [
    call("lookup", order_id="812"),
    call("policy", days=9),
    call("draft", amount=40),
    "Approved $40 refund.",
]


@activity.defn
async def run_agent_activity(order_id: str) -> dict:
    details = activity.info().heartbeat_details
    start_step = details[0] if details else 0
    model = FakeModel(*SCRIPT[start_step:])
    messages = [{"role": "user", "content": f"Order {order_id}"}]
    last_text = ""
    for step in range(start_step, len(SCRIPT)):
        reply = model.ask(messages)
        if reply.tool_calls:
            tc = reply.tool_calls[0]
            messages.append({"role": "tool", "content": f"{tc.name}:{tc.input}"})
        else:
            last_text = reply.text
        activity.heartbeat(step + 1)
        await asyncio.sleep(0)
    return {"steps_run": len(SCRIPT) - start_step, "final": last_text}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


async def verify():
    env1 = ActivityEnvironment()
    beats = []

    def on_beat(*args):
        beats.append(args[0])
        if args[0] == 2:
            env1.cancel()

    env1.on_heartbeat = on_beat
    try:
        await env1.run(run_agent_activity, "812")
    except asyncio.CancelledError:
        pass

    check("recorded heartbeats before kill", beats, [1, 2])

    env2 = ActivityEnvironment()
    env2.info = dataclasses.replace(env2.info, heartbeat_details=(beats[-1],), attempt=2)
    res = await env2.run(run_agent_activity, "812")
    check("resumed only remaining 2 steps", res["steps_run"], 2)
    check("finished with final text", res["final"], "Approved $40 refund.")


if __name__ == "__main__":
    asyncio.run(verify())
