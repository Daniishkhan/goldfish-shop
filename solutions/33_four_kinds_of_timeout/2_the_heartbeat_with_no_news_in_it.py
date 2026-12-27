# Exercise 33.2: The heartbeat with no news in it (about 10 minutes)
#
# A report needs a document exported from an old archive, and that takes a while. So this
# step asks for the percentage every ten seconds, and sends a heartbeat each time. Last
# week an export got stuck at 40%. The heartbeats went on, and no alarm ever rang.
#
# Send a heartbeat only when the export has got further than it has ever been. The engine,
# below the line, stops a step that has been quiet for 60 seconds. It counts from the
# start, so 0% needs no heartbeat.


def wait_for_export(export, beat, clock):
    furthest = 0
    while True:
        percent = export(clock.now())
        if percent > furthest:
            furthest = percent
            beat(percent)
        if percent == 100:
            return "exported"
        clock.sleep(10)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Quiet(Exception):
    """The engine has stopped the step."""


class TooLate(Exception):
    """After 5,000 seconds the engine still hasn't."""


class Engine:
    def __init__(self):
        self.t, self.last, self.beats = 0, 0, []

    def now(self):
        return self.t

    def beat(self, percent):
        self.last = self.t
        self.beats.append(percent)

    def sleep(self, seconds):
        for _ in range(seconds):
            self.t += 1
            if self.t - self.last >= 60:
                raise Quiet
            if self.t > 5000:
                raise TooLate


def run(export):
    """What came of it, when it ended, and the news that it sent."""
    engine = Engine()
    try:
        result = wait_for_export(export, engine.beat, engine)
    except Quiet:
        result = "stopped"
    except TooLate:
        result = "never stopped"
    return result, engine.t, [p for p in engine.beats if p]


check("a healthy export", run(lambda t: min(100, t)), ("exported", 100, [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]))
check("a slow one that moves every 50 seconds", run(lambda t: min(100, t // 50 * 25)), ("exported", 200, [25, 50, 75, 100]))
check("one that's stuck at 40%", run(lambda t: min(40, t)), ("stopped", 100, [10, 20, 30, 40]))
check("one that never starts", run(lambda t: 0), ("stopped", 60, []))
check("one that goes back and forth between 30% and 20%", run(lambda t: 0 if t == 0 else 30 if t % 20 else 20), ("stopped", 70, [30]))
check("one that starts again from the beginning, and gets there", run(lambda t: min(100, t) if t < 50 else min(100, (t - 50) * 4)), ("exported", 80, [10, 20, 30, 40, 80, 100]))
