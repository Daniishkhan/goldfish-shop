# Exercise 34.3: One run for each working day (about 20 minutes)
#
# A report is due on certain weekdays, at a certain local time. A loop calls `run_to_make`
# every minute, or less often if the service has been down. The answer is the name of the
# run to make now, which is a `date`, or `None` if there's nothing to do.
#
# - `now` is a `datetime` in UTC, and `zone` is the customer's time zone.
#   `now.astimezone(zone)` gives you their clock.
# - `at` is the local time, like `time(1, 30)`. `days` is a set of weekdays, where
#   Monday is 0, as in `date.weekday()`. It's never empty.
# - `last` is the name of the last run that was made.
#
# A run's time has come when the customer's clock has reached `at` on that date. The
# answer is the newest run whose time has come, but only if it's later than `last`. If
# several were missed, only the newest is made.
#
# The clocks change in these checks. Each date must still get one run, and never two.

from datetime import date, datetime, time, timedelta


def run_to_make(now, last, at, days, zone):
    local = now.astimezone(zone)
    name = local.date()
    if local.time() < at:
        name -= timedelta(days=1)
    while name.weekday() not in days:
        name -= timedelta(days=1)
    return name if name > last else None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from datetime import timezone, tzinfo, UTC


class LondonTime(tzinfo):
    """London in any year, for a browser that has no time zone files."""

    def change(self, year, month):
        last = datetime(year, month, 31)
        return last - timedelta(days=(last.weekday() + 1) % 7) + timedelta(hours=1)

    def fromutc(self, dt):
        u = dt.replace(tzinfo=None)
        a, b = self.change(u.year, 3), self.change(u.year, 10)
        local = u + timedelta(hours=1) if a <= u < b else u
        return local.replace(tzinfo=self, fold=int(b <= u < b + timedelta(hours=1)))

    def utcoffset(self, dt):
        w = dt.replace(tzinfo=None, fold=0)
        a, b = self.change(w.year, 3), self.change(w.year, 10) + timedelta(hours=1)
        if a <= w < a + timedelta(hours=1):
            return timedelta(hours=dt.fold)
        if b - timedelta(hours=1) <= w < b:
            return timedelta(hours=1 - dt.fold)
        return timedelta(hours=1 if a <= w < b else 0)

    def dst(self, dt):
        return self.utcoffset(dt)


LONDON, DUBAI = LondonTime(), timezone(timedelta(hours=4))
EVERY_DAY, WORKDAYS = set(range(7)), {0, 1, 2, 3, 4}


def utc(month, day, hour=0, minute=0):
    return datetime(2026, month, day, hour, minute, tzinfo=UTC)


def runs(start, end, last, at, days, zone, step=1):
    """Calls it every `step` minutes, and collects what was made, and when."""
    made, now = [], start
    while now < end:
        name = run_to_make(now, last, at, days, zone)
        if name:
            last = name
            made.append((str(name), f"{now:%d %H:%M}"))
        now += timedelta(minutes=step)
    return made


SEVEN, HALF_ONE = time(7), time(1, 30)
check("a minute before its time", run_to_make(utc(5, 6, 2, 59), date(2026, 5, 5), SEVEN, EVERY_DAY, DUBAI), None)
check("at its time, which is 3:00 UTC for a customer in Dubai", run_to_make(utc(5, 6, 3), date(2026, 5, 5), SEVEN, EVERY_DAY, DUBAI), date(2026, 5, 6))
check("it has been made", run_to_make(utc(5, 6, 3, 1), date(2026, 5, 6), SEVEN, EVERY_DAY, DUBAI), None)
check("in Dubai it's already the 7th", run_to_make(utc(5, 6, 21), date(2026, 5, 6), HALF_ONE, EVERY_DAY, DUBAI), None)
check("and now it's 1:30 there", run_to_make(utc(5, 6, 21, 30), date(2026, 5, 6), HALF_ONE, EVERY_DAY, DUBAI), date(2026, 5, 7))
check("late by five hours", run_to_make(utc(5, 6, 8), date(2026, 5, 5), SEVEN, EVERY_DAY, DUBAI), date(2026, 5, 6))
check("yesterday's was missed, and today's isn't due yet", run_to_make(utc(5, 6, 1), date(2026, 5, 4), SEVEN, EVERY_DAY, DUBAI), date(2026, 5, 5))
check("four were missed: only the newest is made", run_to_make(utc(5, 8, 9), date(2026, 5, 4), SEVEN, EVERY_DAY, DUBAI), date(2026, 5, 8))
check("Friday's was missed, and it's Sunday", run_to_make(utc(5, 10, 9), date(2026, 5, 7), SEVEN, WORKDAYS, DUBAI), date(2026, 5, 8))
check("Friday's was made, and it's Sunday", run_to_make(utc(5, 10, 9), date(2026, 5, 8), SEVEN, WORKDAYS, DUBAI), None)
check("Friday's was missed, and it's early on Monday", run_to_make(utc(5, 11, 1), date(2026, 5, 7), SEVEN, WORKDAYS, DUBAI), date(2026, 5, 8))
check("Mondays only, on a Thursday", run_to_make(utc(5, 14, 9), date(2026, 5, 4), SEVEN, {0}, DUBAI), date(2026, 5, 11))

check("two nights in March, when 1:30 is missing in London",
      runs(utc(3, 28, 12), utc(3, 30, 12), date(2026, 3, 28), HALF_ONE, EVERY_DAY, LONDON), [("2026-03-29", "29 01:00"), ("2026-03-30", "30 00:30")])
check("two nights in October, when it comes twice",
      runs(utc(10, 24, 12), utc(10, 26, 12), date(2026, 10, 24), HALF_ONE, EVERY_DAY, LONDON), [("2026-10-25", "25 00:30"), ("2026-10-26", "26 01:30")])
check("a loop that only looks every seven hours", [name for name, _ in runs(utc(5, 4, 5), utc(5, 12, 5), date(2026, 5, 3), SEVEN, WORKDAYS, LONDON, step=420)],
      ["2026-05-04", "2026-05-05", "2026-05-06", "2026-05-07", "2026-05-08", "2026-05-11"])
