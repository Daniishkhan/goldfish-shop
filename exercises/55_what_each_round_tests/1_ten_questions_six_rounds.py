# Exercise 55.1: Ten questions, six rounds (about 10 minutes)
#
# Every one of these questions is there to find something out, and each belongs to one
# round more than to the others. Put the number of the round behind it.
#
# 1. *Recruiter call:* why here, and do the practical things fit? 2. *Coding without AI:*
# can you write a small program by yourself, and explain it? 3. *Building with AI:* can
# you steer a tool, and check what it gives you? 4. *System design:* what do you ask, what
# do you choose, and what will break? 5. *Hiring manager:* what have you done yourself,
# and how well do you know it? 6. *Values:* how do you behave when it's difficult?

ROUND = {  # <- change the numbers
    "Why us, and not another AI company?": 0,
    "Write a bank account. Now add transfers.": 0,
    "How many questions did your eval have?": 0,
    "Two hours, any tools. Show us what you built.": 0,
    "When did you last change your mind?": 0,
    "10,000 people ask our assistant at once. Go.": 0,
    "Which of the agent's lines did you throw away?": 0,
    "When could you start, and from where?": 0,
    "Find the cells that point at each other.": 0,
    "What would you do differently in that project?": 0,
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


right = dict(zip(ROUND, (1, 2, 5, 3, 6, 4, 3, 1, 2, 5)))
found = sum(ROUND[question] == right[question] for question in right)
print(f"{found} of 10 are in the right round")
for question in right:
    check(f"{question} You put it in the right round", ROUND[question] == right[question], True)
