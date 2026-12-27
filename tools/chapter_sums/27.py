"""The sums in chapter 27. tools/sums.py runs this, with its own helpers and imports already there."""

week, dearer = 1_500, 640  # orders a week that need an OK, and what one of them comes to on average
friday = week // 5
waits = 72 - 3  # asked at five on Friday, answered at two on Monday
SUMS[27] = f"Of the {week:,} orders a week that need a person's OK, the {friday} from Friday are answered on Monday, up to 72 hours later. The payment service forgets the charge's key after 24, so when the step runs again it charges again: ${friday * dearer:,.0f} every weekend, at ${dearer} an order."
low, high = likely(14, 20)
wrong_ones = week * 2 // 100
ALSO[27] = [
    f"{friday} customers are charged a second time, ${friday * dearer:,} in all",
    f"at five on Friday and answered at two on Monday, which is {waits} hours",
    f"{friday} questions at two minutes each are {friday * 2 // 60} hours a day",
    f"In a day that's {friday * 3 // 100} orders, and {friday * 3 // 100 * 2} minutes",  # 3% of the cards are declined
    f"somewhere between {pct(low)} and {pct(high)}",
    f"{wrong_ones} wrong orders a week, and {wrong_ones * 6 // 20} of them go out",
    f"{friday // 5} questions a day, and ten minutes for each",
    f"{100 - 97} in 100 were refused",
    f"At two minutes each that's {['', '', '', '', '', '', '', '', '', '', 'ten'][friday * 2 // 60]} hours of clicking a day",
]
