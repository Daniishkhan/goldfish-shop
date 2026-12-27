# Exercise 52.2: The shadow that actually sent it
#
# This runner mirrors live requests to a candidate agent in shadow mode. Because it passes
# the live `mailer` directly, customers receive duplicate emails whenever the shadow agent
# runs. Fix `run_shadow` so the shadow agent logs its intended email into `shadow_log`
# instead of calling `send_real_email`.


def run_shadow(prompt: str, agent_fn, send_real_email, shadow_log: list[str]) -> str:
    def shadow_mailer(to: str, body: str) -> str:
        shadow_log.append(f"would send to {to}: {body}")
        return "shadow_ok"

    return agent_fn(prompt, shadow_mailer)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


real_sent = []
shadow_log = []


def live_mailer(to, body):
    real_sent.append((to, body))
    return "sent"


def dummy_agent(prompt, mailer):
    status = mailer("ali@example.com", f"Reply to: {prompt}")
    return f"done ({status})"


out = run_shadow("Where is order 812?", dummy_agent, live_mailer, shadow_log)
check("no real emails sent", real_sent, [])
check("shadow call logged", len(shadow_log), 1)
check("agent still got realistic stub status", out, "done (shadow_ok)")
