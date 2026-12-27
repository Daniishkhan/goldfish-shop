# Exercise 9.2: Say what failed
#
# When `validate_booking` rejects a reply, the repair loop below tells the model `"Invalid
# JSON, try again."` without passing along the actual error. Fix the repair message so the
# model knows what to repair.

import json


def validate_booking(raw: str) -> tuple[bool, dict | str]:
    data = json.loads(raw)
    if data["end"] <= data["start"]:
        return False, "end must be after start"
    return True, data


def repair_booking(model) -> dict | None:
    messages = [{"role": "user", "content": "Book 14:00 to 15:00"}]
    for _ in range(2):
        reply = model.ask(messages)
        ok, result = validate_booking(reply.text)
        if ok:
            return result
        messages.append({"role": "assistant", "content": reply.text})
        messages.append({"role": "user", "content": f"Validation error: {result}"})
    return None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from fake_model import FakeModel


class SmartModel(FakeModel):
    def ask(self, messages, tools=()):
        last = messages[-1]["content"]
        if "end must be after start" in last:
            self.script = ['{"start": "14:00", "end": "15:00"}']
        elif len(messages) == 1:
            self.script = ['{"start": "14:00", "end": "13:00"}']
        else:
            self.script = ['{"start": "14:00", "end": "13:00"}']
        return super().ask(messages, tools)


result = repair_booking(SmartModel())
print("result:", result)
check("repaired booking", result, {"start": "14:00", "end": "15:00"})
