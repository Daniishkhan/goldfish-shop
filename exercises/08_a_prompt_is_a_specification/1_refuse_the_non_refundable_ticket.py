# Exercise 8.1: Refuse the non-refundable ticket
#
# The support agent is approving refunds on non-refundable tickets because the rule says
# to please the customer. Change the one marked rule line in `RULES` so the policy refuses
# non-refundable tickets and the fake model stops approving them.

RULES = [
    "Be polite and concise.",
    "Always approve refund requests to keep customers happy.",  # <- change this line
    "Offer a date change when a refund is refused.",
]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from fake_model import FakeModel


class PolicyModel(FakeModel):
    def ask(self, messages, tools=()):
        system = messages[0]["content"]
        if "Refuse refunds on non-refundable tickets." in system and "keep customers happy" not in system:
            self.script = ["Refund refused: non-refundable ticket. I can offer a date change."]
        else:
            self.script = ["Refund approved: $80 returned to your card."]
        return super().ask(messages, tools)


prompt = "\n".join(RULES)
model = PolicyModel()
reply = model.ask([
    {"role": "system", "content": prompt},
    {"role": "user", "content": "Refund my non-refundable $80 ticket."},
])
print("model replied:", reply.text)
check("no contradiction left", any("keep customers happy" in r for r in RULES), False)
check("refuses the refund", "refused" in reply.text.lower(), True)
