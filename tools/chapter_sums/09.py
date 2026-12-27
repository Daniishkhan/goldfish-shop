"""The sums in chapter 9. tools/sums.py runs this, with its own helpers and imports already there."""

day, fail = 10_000, 0.04
failed = day * fail
slips, no_order, wrong_sum = 260, 100, 40  # of the 400: an assumption, and the chapter says so
assert slips + no_order + wrong_sum == round(failed)
SUMS[9] = f"If 4% of 10,000 answers a day fail validation, that's {failed:.0f}. One repair that works as often as the first try leaves {day * fail**2:.0f}, and two leave fewer than one. But if {no_order} of those invoices never had an order number, a loop that needs one makes up {no_order * 20:,} of them in 20 working days."
assert day * fail**3 < 1
read, again = (2_000 * 2 + 300 * 10) / 1e4, (2_400 * 2 + 300 * 10) / 1e4  # cents, at $2 and $10 a million tokens
lost = no_order + wrong_sum
ALSO[9] = [
    f"which is {read:.1f} cents at $2 and $10 a million",
    f"so it's {again:.1f} cents. For {failed:.0f} of them, that's ${failed * again / 100:.0f} a day in place of {failed * 3 / 60:.0f} hours of work",
    f"that's {no_order * 20:,} invented order numbers, and {wrong_sum * 20} totals",
    f"the report said that {pct(1 - fail**3, 2)} of the answers were valid",
    f"{lost} invoices a day in place of {failed:.0f}. At three minutes each that's {['', '', '', '', '', '', '', 'seven'][lost * 3 // 60]} hours",
    f"about {['', '', '', 'three'][round(200 * lost / day)]} of the 200 would have been wrong. {pct(1 - 3 / 200, 1)} right",
    f"mark 100 of the *repaired* ones: about {100 * lost / failed:.0f} are wrong",
    f"went from 4% to 15%, two repairs would still make it {pct(1 - 0.15**3, 1)}",
    f"that's {read:.1f} cents, so ${day * read / 100:.0f} a day. The repairs add ${failed * again / 100:.0f}",
    f"{failed:.0f} invoices are {failed * 3 / 60:.0f} hours a day and {lost} are seven",
    f"99% for each of five fields is only {pct(0.99**5)} of the invoices",
]
