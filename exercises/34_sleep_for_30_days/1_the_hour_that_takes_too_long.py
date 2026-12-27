# Exercise 34.1: The hour that takes too long (about 5 minutes)
#
# This is the job that reads the mail every hour. On the busiest hour of the week there
# are 1,450 letters, and one reader needs 145 minutes for them. The run is still going at
# the next two whole hours, so both are skipped.
#
# Set `AT_ONCE`, the number of letters that are being read at the same time, so that the
# busiest hour is done before the next run is due. But the model's provider allows 60,000
# tokens a minute, and it refuses whatever goes over that.

AT_ONCE = 1  # <- change this number

BUSIEST = 1_450  # letters in an hour
SECONDS = 6  # to read one letter
TOKENS = 1_600  # for one letter, in and out

minutes = BUSIEST * SECONDS / 60 / AT_ONCE
tokens_a_minute = AT_ONCE * 60 / SECONDS * TOKENS
print(f"the busiest hour takes {minutes:.0f} minutes")
print(f"and uses {tokens_a_minute:,.0f} tokens a minute")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("a whole number of readers, and at least one", isinstance(AT_ONCE, int) and AT_ONCE >= 1, True)
check("the busiest hour is done before the next run", minutes < 60, True)
check("the provider doesn't refuse any", tokens_a_minute <= 60_000, True)
