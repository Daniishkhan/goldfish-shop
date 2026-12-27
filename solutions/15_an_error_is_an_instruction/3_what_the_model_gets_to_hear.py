# Exercise 15.3: What the model gets to hear (about 20 minutes)
#
# Every tool goes through `run_tool`. It returns a dict with `content`, the text for the
# model, and `is_error`, which is `True` or `False`. Write the four cases:
#
# - The tool returns text: pass it on.
# - It raises `CantDo`: the tool wrote that message for the model, so pass on
#   `str(error)`, marked as an error. Don't call the tool again.
# - It raises `Busy`: nothing happened, and it'll pass. Wait `error.wait` seconds with
#   `clock.sleep`, and call it again. Three calls in all, and no wait after the last. If
#   the third is busy too, the content is `STILL_BUSY`, marked as an error.
# - It raises any other `Exception`: you don't know what it did, so don't call it again.
#   `log(error)` writes the details down and gives you a number. The content is `BROKEN`
#   with that number in it, marked as an error. Nothing from the error itself may reach
#   the model.

STILL_BUSY = ("Nothing was done. The system is busy, and it has been "
              "tried three times. Tell the customer to come back "
              "later.")
BROKEN = ("The tool broke, and it may have made the change or not. "
          "Don't call it again. An engineer has it, as number "
          "{number}.")


class CantDo(Exception):
    """The tool refuses. Its message is written for the model."""


class Busy(Exception):
    def __init__(self, wait):
        super().__init__(f"busy, wait {wait}")
        self.wait = wait  # in seconds


def run_tool(tool, args, clock, log):
    for call in range(3):
        try:
            return {"content": tool(**args), "is_error": False}
        except CantDo as error:
            return {"content": str(error), "is_error": True}
        except Busy as error:
            if call < 2:
                clock.sleep(error.wait)
        except Exception as error:
            text = BROKEN.format(number=log(error))
            return {"content": text, "is_error": True}
    return {"content": STILL_BUSY, "is_error": True}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Clock:
    def __init__(self):
        self.waits = []

    def sleep(self, seconds):
        self.waits.append(seconds)


def go(*script, number=4711, **args):
    """One tool that follows a script. Gives back everything that happened."""
    clock, calls, logged, script = Clock(), [], [], list(script)

    def tool(**given):
        calls.append(given)
        if len(calls) > 20:
            raise SystemExit("not yet  the tool was called more than 20 times")
        line = script.pop(0) if len(script) > 1 else script[0]
        if isinstance(line, Exception):
            raise line
        return line

    def log(error):
        logged.append(error)
        return number

    try:
        result = run_tool(tool, args, clock, log)
    except Exception as error:
        result = f"it raised {type(error).__name__}"
    return {"result": result, "calls": len(calls), "waits": clock.waits, "logged": len(logged), "args": calls[-1] if calls else None}


def wanted(content, is_error, calls=1, waits=(), logged=0, args=None):
    return {"result": {"content": content, "is_error": is_error}, "calls": calls, "waits": list(waits), "logged": logged, "args": args or {}}


check("it works", go("Refunded $49.90.", order="7731"), wanted("Refunded $49.90.", False, args={"order": "7731"}))
check("it says something with 'error' in it, and that's fine", go("The customer reports error 57."), wanted("The customer reports error 57.", False))
check("it refuses", go(CantDo("Nothing was refunded. It needs a person.")), wanted("Nothing was refunded. It needs a person.", True))
check("busy once, and then it works", go(Busy(2), "ok then", item="lamp"), wanted("ok then", False, 2, [2], args={"item": "lamp"}))
check("busy twice, and then it works", go(Busy(2), Busy(7), "ok then"), wanted("ok then", False, 3, [2, 7]))
check("busy three times", go(Busy(3), Busy(5), Busy(9), "too late"), wanted(STILL_BUSY, True, 3, [3, 5]))
check("busy, and then it refuses", go(Busy(4), CantDo("Nothing was done.")), wanted("Nothing was done.", True, 2, [4]))
secret = ConnectionError("postgres://refunds:hunter2@10.0.0.7 closed the connection")
check("it breaks", go(secret), wanted(BROKEN.format(number=4711), True, logged=1))
check("it breaks in another way", go(KeyError("cents"), "it would work now", number=12), wanted(BROKEN.format(number=12), True, logged=1))
check("a timeout isn't 'busy'", go(TimeoutError(), "it would work now"), wanted(BROKEN.format(number=4711), True, logged=1))
check("busy, and then it breaks", go(Busy(1), secret, "too late"), wanted(BROKEN.format(number=4711), True, 2, [1], 1))
