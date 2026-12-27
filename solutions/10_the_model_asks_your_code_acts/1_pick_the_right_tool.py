# Exercise 10.1: Pick the right tool
#
# A customer asks to cancel a subscription, and the model picks `lookup_order` instead of
# `cancel_subscription` because the description of `cancel_subscription` is misleading.
# Change that one description line so the model chooses `cancel_subscription`.

TOOLS = [
    {
        "name": "lookup_order",
        "description": "Look up an order's delivery status and tracking number.",
    },
    {
        "name": "cancel_subscription",
        "description": "Cancel a customer's active subscription so they are not billed again.",  # <- change this line
    },
]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from fake_model import FakeModel, call


class DescriptionRouter(FakeModel):
    def ask(self, messages, tools=()):
        by_name = {t["name"]: t["description"].lower() for t in tools}
        if "cancel" in by_name.get("cancel_subscription", ""):
            self.script = [call("cancel_subscription", customer_id="cus_42")]
        else:
            self.script = [call("lookup_order", customer_id="cus_42")]
        return super().ask(messages, tools)


model = DescriptionRouter()
reply = model.ask([{"role": "user", "content": "Cancel my subscription."}], tools=TOOLS)
picked = reply.tool_calls[0].name
print("model picked:", picked)
check("picks cancel_subscription", picked, "cancel_subscription")
