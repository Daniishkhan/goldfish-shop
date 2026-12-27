# Exercise 33.4: Fix the pull request (about 30 minutes)
#
# This is the worker from "Read this code". Times are in minutes. Everything it needs is
# there already, and most of the fixing is deciding when to call it:
#
# - `queue.take()` gives the oldest job, or `None`. `job.asked` is when the person
#   asked.
# - `queue.beat(job, now)` says that you got further. It returns `False` if the job
#   isn't yours any more. Then leave it, and tell the queue nothing.
# - `queue.finish(job, report)` delivers the report. `queue.retry(job)` puts the job
#   back in the queue. `queue.refuse(job)` tells the person at once that it can't be done
#   in time. `queue.stopped(job)` writes down that it was cancelled.
# - `agent.steps(job)` does one step at a time and gives you the report so far. It
#   raises `Stopped` when the person has pressed cancel. Any other `Exception` means that
#   this try has failed.
# - `files.lock(company)` gives you a lock of your own. `lock.release()` has to happen
#   however the try ends, also when the worker is told to shut down. That arrives as
#   `Shutdown`, which isn't an `Exception`, and it has to get through.
#
# A try that has taken more than `TRY` minutes has failed. A job may only begin if at
# least `TRY` minutes are left of the `TOTAL` that was promised. A job that's refused is
# never locked.

TRY = 45     # minutes for one try
TOTAL = 120  # promised to the person who asked


def work_once(queue, agent, files, clock):
    job = queue.take()  # the oldest first
    if job is None:
        return
    started = clock.now()
    if started + TRY > job.asked + TOTAL:
        queue.refuse(job)
        return
    lock = files.lock(job.company)
    try:
        for report in agent.steps(job):  # each costs money
            if not queue.beat(job, clock.now()):
                return  # it isn't ours any more
            if clock.now() - started > TRY:
                raise TimeoutError("this try is too slow")
        queue.finish(job, report)
    except Stopped:
        queue.stopped(job)
    except Exception as error:
        print("failed:", job.company, error)
        queue.retry(job)
    finally:
        lock.release()


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Stopped(Exception):
    """The person who asked has pressed cancel."""


class Shutdown(BaseException):
    """This worker has to stop now."""


class Job:
    def __init__(self, asked):
        self.asked, self.company = asked, "Harbour Foods"


class World:
    """The queue, the agent, the files and the clock, for one job."""

    def __init__(self, asked=0, now=0, steps=(10, 10, 10), ends=None, taken_after=None):
        self.t, self.steps_wanted, self.ends, self.taken_after = now, steps, ends, taken_after
        self.job = None if asked is None else Job(asked)
        self.said, self.paid, self.beats, self.locks, self.locked = [], 0, 0, 0, 0

    # the clock
    def now(self):
        return self.t

    def sleep(self, minutes):
        self.t += minutes

    # the queue
    def take(self):
        return self.job

    def beat(self, job, now):
        self.beats += 1
        return self.taken_after is None or self.beats < self.taken_after

    def finish(self, job, report):
        self.said.append(f"finished: {report}")

    def retry(self, job):
        self.said.append("back in the queue")

    def refuse(self, job):
        self.said.append("refused")

    def stopped(self, job):
        self.said.append("stopped")

    # the files
    def lock(self, company):
        world = self
        self.locks += 1
        self.locked += 1

        class Lock:
            released = False

            def release(self):
                if not self.released:
                    self.released, world.locked = True, world.locked - 1

        return Lock()

    # the agent
    def steps(self, job):
        for n, minutes in enumerate(self.steps_wanted, 1):
            self.paid += 1
            self.t += minutes
            yield f"{n} steps"
        if self.ends:
            raise self.ends


def run(**what):
    """What the queue was told, how many steps were paid for, and how many locks are left."""
    world = World(**what)
    try:
        work_once(world, world, world, world)
    except Shutdown:
        world.said.append("shut down")
    return world.said, world.paid, world.locked


check("an empty queue", run(asked=None), ([], 0, 0))
check("a healthy job", run(), (["finished: 3 steps"], 3, 0))
check("one that begins with 45 minutes left, and needs 44", run(asked=20, now=95, steps=(20, 24)), (["finished: 2 steps"], 2, 0))
check("one that would begin with 44 minutes left", run(asked=20, now=96), (["refused"], 0, 0))
late = World(asked=0, now=100)
work_once(late, late, late, late)
check("a refused job is never locked", late.locks, 0)
check("a slow try is stopped at the first step past 45 minutes", run(asked=100, now=130, steps=(10,) * 12), (["back in the queue"], 5, 0))
check("another worker has it since the second step", run(taken_after=2, steps=(5,) * 6), ([], 2, 0))
check("another worker has it since the very last step", run(taken_after=3), ([], 3, 0))
check("another worker has it, and the step was slow too", run(taken_after=1, steps=(50, 5)), ([], 1, 0))
check("the person presses cancel", run(ends=Stopped("cancelled")), (["stopped"], 3, 0))
check("a step fails", run(steps=(10,), ends=ValueError("no such company")), (["back in the queue"], 1, 0))
check("a call times out", run(steps=(10,), ends=TimeoutError()), (["back in the queue"], 1, 0))
check("the worker is shut down", run(steps=(10,), ends=Shutdown()), (["shut down"], 1, 0))
