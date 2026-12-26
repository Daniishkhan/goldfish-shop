"""The sum that surprises, one for each chapter, worked out rather than remembered.

    uv run python tools/sums.py        all of them
    uv run python tools/sums.py 17     one of them

CURRICULUM.md quotes these lines word for word, and tools/check.py makes sure that it does.
Where a sum needs an assumption (a price, a speed), the line says so.
"""

import math
import sys

SUMS: dict[int, str] = {}


def pct(x: float, digits: int = 0) -> str:
    return f"{100 * x:.{digits}f}%"


def per_arm(p: float, q: float) -> int:
    """Runs needed on each side to tell p from q: 5% significance, 80% power."""
    return math.ceil((1.96 + 0.8416) ** 2 * (p * (1 - p) + q * (1 - q)) / (p - q) ** 2)


# Part 1
ok = 0.99**30
SUMS[1] = f"A fish who's right 99% of the time, on a 30-step job, finishes {pct(ok)}. At 40 jobs a day, that's {40 * (1 - ok):.0f} unhappy customers before supper."
SUMS[2] = f"If she's 99% sure of each word, a 100-word answer takes the likeliest road from start to finish only {pct(0.99**100)} of the time."
SUMS[3] = f"Take two directions at random on a map with 1,000 dimensions: {pct(math.erf(0.1 * math.sqrt(1000) / math.sqrt(2)), 1)} of the time they're within 0.1 of a right angle, measured by cosine. Nearly everything is unrelated to nearly everything."
SUMS[4] = f"1,000 words make {1000 * 1001 // 2:,} looks back. 100,000 words make {100_000 * 100_001 // 2 / 1e9:.0f} billion: a hundred times the words, ten thousand times the looking."
SUMS[5] = f"Ten boxes on a form, each filled in properly 99% of the time: {pct(1 - 0.99**10)} of forms have something wrong with them."
SUMS[6] = f"100 phone calls of 2 seconds: {100 * 2} seconds one by one, 2 seconds all at once, {100 // 10 * 2} seconds with ten telephones."

# Part 2
SUMS[7] = f"An 800-token answer at 50 tokens a second takes {800 / 50:.0f} seconds. If the first word shows after 0.6 seconds, she seems {800 / 50 / 0.6:.0f} times quicker, and nothing has got faster."
SUMS[8] = f"Five instructions that can each be read in two ways make {2**5} different letters, and only one of them is yours."
SUMS[9] = f"If 4% of 10,000 answers a day come back broken, that's {10_000 * 0.04:.0f}. One repair that works as often as she does leaves {10_000 * 0.04**2:.0f}."
SUMS[10] = f"She picks the right tool 97% of the time and fills it in properly 97% of the time. Ten calls in a row: {pct((0.97 * 0.97) ** 10)}."
SUMS[11] = f"4,000 tokens of thinking at 80 tokens a second is {4000 / 80:.0f} seconds of silence before the first word."
sent = sum(10_000 + 1_000 * i for i in range(50))
cost_in, cost_out = sent * 2 / 1e6, 50 * 300 * 10 / 1e6
SUMS[12] = f"Fifty steps, 300 tokens written at each. Writing costs five times as much per token, and yet reading is {pct(cost_in / (cost_in + cost_out))} of the bill: ${cost_in:.2f} against ${cost_out:.2f} (at $2 and $10 a million, no cache)."

# Part 3
nights = 12 * 3600 // 4
SUMS[13] = f"A loop with no way out, at 4 seconds and 5 cents a step, left on overnight: {nights:,} steps and ${nights * 0.05:.0f}."
right, miss = 0.7, 0.2
rounds = sum(((1 - right) * (1 - miss)) ** i for i in range(3))
SUMS[14] = f"She's right 70% of the time and gets three tries. With a perfect checker, {pct(1 - 0.3**3)} come out right. With one that misses a mistake in five, it's {pct(right * rounds)}, and {pct((1 - right) * miss * rounds)} go out of the door wrong with a tick on them."
SUMS[15] = f"Say that after \"Error 400\" she puts it right 30% of the time, and after \"dates look like 2027-03-14\", 80%. Give her two goes: {pct(1 - 0.7**2)} against {pct(1 - 0.2**2)}."
SUMS[16] = f"60 tools at 350 tokens each, shown on all of 40 turns, is {60 * 350 * 40:,} tokens of labels. Five tools: {5 * 350 * 40:,}."


def bill(cached: bool, steps: int = 40, start: int = 20_000, grow: int = 1_000) -> float:
    """Input bill in dollars at $2 a million: writes cost 1.25 times, reads 0.1 times."""
    total, seen = 0.0, 0
    for i in range(steps):
        length = start + grow * i
        read = seen if cached else 0
        total += read * 0.1 + (length - read) * 1.25
        seen = length
    return total * 2 / 1e6


still, moving = bill(True), bill(False)
SUMS[17] = f"40 steps, 20,000 tokens to begin with and 1,000 more each step: ${still:.2f} when the beginning stays still, ${moving:.2f} with the time of day written at the top. That's {moving / still:.0f} times the bill, for a clock (reads at 0.1 of the price, writes at 1.25)."
SUMS[18] = f"Ten long tool results of 15,000 tokens, carried for 30 more steps, are read {10 * 15_000 * 30 / 1e6:.1f} million tokens' worth. Put them in files and carry a 200-token note for each: {10 * 200 * 30:,}."
SUMS[19] = f"One note in twenty is out of date. She reads ten for each job, so {pct(1 - 0.95**10)} of jobs begin with something that isn't true any more."
SUMS[20] = f"Cut a book every 200 words without looking, and a 20-word sentence is sliced in two {pct(19 / 200, 1)} of the time."
SUMS[21] = f"Third on both lists scores {2 / 63:.4f}. First on one list and missing from the other scores {1 / 61:.4f}. Two lukewarm votes beat one enthusiast (1 / (60 + rank))."
SUMS[22] = f"A trick note that works once in a hundred, on a fish who reads 500 pages a day: {pct(1 - 0.99**500, 1)} chance that one works today."

# Part 4
SUMS[23] = f"Five helpers can finish in {math.factorial(5)} different orders. If the order matters to your merge, you have up to {math.factorial(5)} different answers to one question."
SUMS[24] = f"A checker who sends 40% of letters back makes each letter take {1 / 0.6:.2f} drafts on average. That sounds harmless, but {pct(0.4**5)} go round more than five times."
SUMS[25] = f"Each of 20 branches is slow one time in twenty. The whole step waits for the slowest, so it's slow {pct(1 - 0.95**20)} of the time."
p, n = 0.98, 100
SUMS[26] = f"A 100-step job, with a 2% chance of a crash at each step: {(1 / p**n - 1) / (1 - p):.0f} steps paid for on average if every crash means starting again, {n / p:.0f} with a bookmark after each."
SUMS[27] = f"One step buys a ferry ticket and then stops to ask three questions. Each answer runs the step again from the top: {1 + 3} tickets."
SUMS[28] = f"Try 8 different endings to a 50-step job. From the beginning: {8 * 50} steps. From a bookmark at step 45: {50 + 8 * 5}, with the first walk included."
full = sum(2 * i for i in range(1, 201))
SUMS[29] = f"The state grows by 2 KB a step. Save all of it after each of 200 steps and you've written {full / 1000:.0f} MB. Save only what changed: {2 * 200 / 1000:.1f} MB."

# Part 5
SUMS[30] = f"300 decisions at 6 seconds each took {300 * 6 / 60:.0f} minutes. After a crash, reading them back from the diary at a tenth of a millisecond each takes {300 * 0.0001:.2f} seconds, and costs nothing."
SUMS[31] = f"A script that tosses a coin in 8 places plays back the same way once in {2**8}."
SUMS[32] = f"One reply in a hundred gets lost on the way back. With 10,000 orders a day, trying again without a name on the order charges {10_000 // 100} people twice."
SUMS[33] = f"A two-hour job goes quiet after a minute. With only a two-hour limit you find out {120 - 1} minutes later. With a heartbeat every 30 seconds, in half a minute."
SUMS[34] = f"10,000 jobs asleep until Thursday. If each keeps 1 MB awake, that's {10_000 / 1000:.0f} GB of nothing happening. As lines of 200 bytes in a file: {10_000 * 200 / 1e6:.0f} MB."
SUMS[35] = f"\"Has she said yes yet?\" every 5 seconds for three days is {3 * 86_400 // 5:,} questions. A knock on the door is one."
SUMS[36] = f"Five bookings, each fine 98% of the time: {pct(1 - 0.98**5, 1)} of trips need something undone. With 1,000 trips a day, undoing isn't a corner case. It's {1000 * (1 - 0.98**5):.0f} jobs."
SUMS[37] = f"Temporal stops a history at 51,200 events and warns at 10,240. At about 8 events an activity, and two activities a step, that's {51_200 // 16:,} steps, with a warning at {10_240 // 16}."
SUMS[38] = f"A 40-step agent inside one activity: a crash at step 40 throws away {40 - 1} finished steps. Each step as its own activity: you lose one at most, and pay about {40 * 8} events for it."

# Part 6
SUMS[39] = f"The lease is 30 seconds. If 2% of 1,000 jobs run longer and nobody renews, {1000 * 2 // 100} jobs are done twice, and both workers think they did well."
one_bowl = sum(10_000 * i for i in range(1, 21))
SUMS[40] = f"One fish reads 20 reports of 10,000 tokens, and carries each one to the end: {one_bowl / 1e6:.1f} million tokens. Twenty helpers with a clean bowl each, and 500 tokens back from each: {20 * 10_000 + 20 * 500:,} (no cache, and one step a report)."
SUMS[41] = f"One customer drops off 1,000 jobs, and then you arrive with one. First come, first served: you're number {1001:,}. A turn each: you're second."
SUMS[42] = f"If a connection drops once in a hundred minutes, {pct(1 - 0.99**120)} of two-hour jobs lose their audience at least once."
SUMS[43] = f"Suit A costs 10 cents a run and works half the time. Suit B costs 15 and works 90%. For each job that's actually done: {10 / 0.5:.0f} cents against {15 / 0.9:.0f}. The cheap one is dearer."
SUMS[44] = f"One supplier who's there 99.5% of the time is away {0.005 * 720:.1f} hours a month. Two of them, if they fail separately: {0.005**2 * 720 * 60:.0f} minute."
need = per_arm(0.02, 0.04)
SUMS[45] = f"Failures go from 2% to 4%. To be fairly sure you've seen it takes about {need:,} runs. If 1% of your 5,000 runs a day try the new version, that's {need / 50:.0f} days."

# Part 7
SUMS[46] = f"She gets a task right 80% of the time. At least once in three tries: {pct(1 - 0.2**3)}. All three times: {pct(0.8**3)}. Same fish, and both numbers are honest."
SUMS[47] = f"80 out of 100 means \"somewhere from {80 - 196 * math.sqrt(0.8 * 0.2 / 100):.0f} to {80 + 196 * math.sqrt(0.8 * 0.2 / 100):.0f}\". To tell 80% from 84%, you need about {per_arm(0.8, 0.84):,} tries of each."
SUMS[48] = "If 90 letters in 100 are good, a judge who says \"good\" to everything agrees with Juno 90% of the time, and has never found a bad one."
SUMS[49] = f"The right page is found 80% of the time, and used well 95% of the time: {pct(0.8 * 0.95)}. However clever the answerer gets, it stops at 80."
SUMS[50] = f"A kind of failure that makes up only 3% of them has a {pct(1 - 0.97**100)} chance of turning up if you read 100. In 10, it's {pct(1 - 0.97**10)}."
SUMS[51] = f"10,000 runs, and one person in 200 presses a thumb: {10_000 // 200} opinions. If 8% quietly ask again in other words, that's {10_000 * 8 // 100} more that nobody was counting."
SUMS[52] = f"200 checks that each pass 99.5% of the time, when nothing's wrong: the whole board is green {pct(0.995**200)} of the time."

# Part 8
SUMS[53] = f"One grid of 4,096 by 4,096 is {4096**2 / 1e6:.1f} million numbers. Two thin strips of rank 8 are {2 * 4096 * 8:,}: {pct(2 * 4096 * 8 / 4096**2, 1)} of them."
SUMS[54] = f"A million jobs at 2 cents: ${1_000_000 * 0.02:,.0f}. Give them all to a small fish at a tenth of a cent, and pass on the 10% she can't do: ${1_000_000 * 0.001 + 100_000 * 0.02:,.0f}."

# Part 9
SUMS[55] = f"Five rounds, and you'd pass each of them 80% of the time: {pct(0.8**5)}. Getting a no doesn't mean you were bad."
at_once = 10_000 * 40 * 6 / 86_400
SUMS[56] = f"10,000 jobs a day, 40 steps each, 6 seconds a step: {at_once:.0f} model calls going on at any moment. At five times that in the rush, {at_once * 5:.0f}. That sum takes a minute, and it draws half the diagram."
SUMS[57] = f"5,000 questions a day, 60% answered without a person, 2% of those wrong: {5000 * 0.6 * 0.02:.0f} wrong answers a day, sent with great confidence."
work = 400 * 8 / 3600
SUMS[58] = f"A week-long job with 400 steps of 8 seconds works for {work:.1f} hours out of 168. It's asleep {pct(1 - work / 168, 1)} of the time, so design the sleeping."
SUMS[59] = f"1,000 callers are turned away in the same second, and all wait exactly 10 seconds: 1,000 come back at once. Spread at random over those 10: {1000 // 10} a second."
SUMS[60] = f"If one application in ten gets an answer, there's a {pct(0.9**8)} chance that 8 of them bring silence, and {pct(0.9**40, 1)} that 40 do."


if __name__ == "__main__":
    wanted = [int(a) for a in sys.argv[1:]] or sorted(SUMS)
    for number in wanted:
        print(f"{number:>2}. {SUMS[number]}")
