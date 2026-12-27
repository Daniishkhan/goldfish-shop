# Exercise 19.2: The old answer wins (about 10 minutes)
#
# A job reads the calls at night. Last night it caught up on a call from March that it had
# missed, and now the technician is sent to the basement again, though the customer said
# in May that the modem is in the hall.
#
# Each note has two dates: `said`, the day of the call, and `written`, when the job saved
# it. `current` should return the newest value for each subject, and it goes by the wrong
# date.
#
# - What the customer said last wins, whenever it was written.
# - If they said two things on the same day, the one that was written later wins.
# - `notes` can come in any order, and you leave the list as it is.


def current(notes: list[dict]) -> dict[str, str]:
    newest = {}
    for note in sorted(
            notes, key=lambda n: (n["said"], n["written"])):
        newest[note["about"]] = note["value"]
    return newest


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def note(about, value, said, written):
    return {"about": about, "value": value, "said": said, "written": written}


march = note("modem", "basement", "2026-03-02", "2026-06-09 02:00")
may = note("modem", "hall", "2026-05-11", "2026-05-12 02:00")
check("the call from March, read in June", current([may, march]), {"modem": "hall"})
check("in the other order", current([march, may]), {"modem": "hall"})

first = note("language", "English", "2026-05-11", "2026-05-12 02:00")
second = note("language", "Arabic", "2026-05-11", "2026-05-12 02:05")
check("they changed their mind in one day", current([second, first]), {"language": "Arabic"})
check("in the other order", current([first, second]), {"language": "Arabic"})

older = note("language", "French", "2026-01-05", "2026-06-10 02:00")
everything = [second, may, older, march, first]
check("two subjects, all mixed up", current(everything), {"language": "Arabic", "modem": "hall"})
check("the list is still in its order", everything, [second, may, older, march, first])
check("no notes at all", current([]), {})
