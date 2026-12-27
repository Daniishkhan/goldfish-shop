"""The sum that surprises, one for each chapter, worked out rather than remembered.

    uv run python tools/sums.py        all of them
    uv run python tools/sums.py 17     one of them

CURRICULUM.md quotes these lines word for word, and tools/check.py makes sure that it does.
Where a sum needs an assumption (a price, a speed), the line says so.

A chapter that's written has more numbers than one. They're in ALSO, in the words that the chapter uses, and
tools/check.py looks for each of them in the chapter. So if you change an assumption, it tells you
which sentences are now wrong.
"""

import math
import sys

SUMS: dict[int, str] = {}
ALSO: dict[int, list[str]] = {}


def pct(x: float, digits: int = 0) -> str:
    return f"{100 * x:.{digits}f}%"


def rounded(x: float, digits: int = 2) -> str:
    """12,345 to two digits is 12,000."""
    return f"{round(x, digits - 1 - math.floor(math.log10(x))):,.0f}"


def likely(right: int, marked: int) -> tuple[float, float]:
    """Where the real share probably is, after marking a sample (Wilson's interval, 95%)."""
    p, z = right / marked, 1.96
    middle, width = p + z * z / (2 * marked), z * math.sqrt(p * (1 - p) / marked + z * z / (4 * marked**2))
    return (middle - width) / (1 + z * z / marked), (middle + width) / (1 + z * z / marked)


def per_arm(p: float, q: float) -> int:
    """Runs needed on each side to tell p from q: 5% significance, 80% power."""
    return math.ceil((1.96 + 0.8416) ** 2 * (p * (1 - p) + q * (1 - q)) / (p - q) ** 2)


# Part 1
ok = 0.99**30
SUMS[1] = f"An agent that gets 99% of its steps right finishes {pct(ok)} of its 30-step jobs. At 40 jobs a day, that's {40 * (1 - ok):.0f} failed jobs, every day."
SUMS[2] = f"If the model gives 99% to its top choice at every token, a 100-token answer follows the likeliest path from start to finish only {pct(0.99**100)} of the time."
SUMS[3] = f"Take two random directions in 1,000 dimensions: {pct(math.erf(0.1 * math.sqrt(1000) / math.sqrt(2)), 1)} of the time their cosine similarity is within 0.1 of zero. Nearly everything is unrelated to nearly everything."
SUMS[4] = f"1,000 tokens need {1000 * 1001 // 2:,} attention scores in each head. 100,000 tokens need {100_000 * 100_001 // 2 / 1e9:.0f} billion: 100 times the tokens, 10,000 times the work."
SUMS[5] = f"Ten fields, each filled in correctly 99% of the time: {pct(1 - 0.99**10)} of records have something wrong with them."
SUMS[6] = f"100 API calls of 2 seconds: {100 * 2} seconds one by one, 2 seconds all at once, {100 // 10 * 2} seconds with a limit of ten at a time."

# Part 2
SUMS[7] = f"An 800-token answer at 50 tokens a second takes {800 / 50:.0f} seconds. Stream it, with the first token after 0.6 seconds, and the wait before anything appears is {800 / 50 / 0.6:.0f} times shorter. Nothing has got faster."
SUMS[8] = f"Five instructions that can each be read in two ways describe {2**5} different behaviours, and you wanted one of them."
SUMS[9] = f"If 4% of 10,000 answers a day fail validation, that's {10_000 * 0.04:.0f}. One retry that works as often as the first try leaves {10_000 * 0.04**2:.0f}."
SUMS[10] = f"The model picks the right tool 97% of the time, and gets the arguments right 97% of the time. Ten calls in a row: {pct((0.97 * 0.97) ** 10)}."
SUMS[11] = f"4,000 thinking tokens at 80 tokens a second is {4000 / 80:.0f} seconds before the first word of the answer."
sent = sum(10_000 + 1_000 * i for i in range(50))
cost_in, cost_out = sent * 2 / 1e6, 50 * 300 * 10 / 1e6
SUMS[12] = f"Fifty steps, with 300 tokens written at each. Output costs five times as much per token, and yet input is {pct(cost_in / (cost_in + cost_out))} of the bill: ${cost_in:.2f} against ${cost_out:.2f} (at $2 and $10 a million, no cache)."

# Part 3
overnight = 12 * 3600 // 4
SUMS[13] = f"An agent loop with no exit, at 4 seconds and 5 cents a step, left running for 12 hours: {overnight:,} steps and ${overnight * 0.05:.0f}."
right, miss = 0.7, 0.2
rounds = sum(((1 - right) * (1 - miss)) ** i for i in range(3))
SUMS[14] = f"The model is right 70% of the time and gets three tries. With a perfect checker, {pct(1 - 0.3**3)} come out right. With one that misses a mistake in five, it's {pct(right * rounds)}, and {pct((1 - right) * miss * rounds)} ship wrong with a green tick."
SUMS[15] = f"Say the model recovers from \"Error 400\" 30% of the time, and from \"dates look like 2027-03-14\" 80% of the time. After two retries: {pct(1 - 0.7**2)} against {pct(1 - 0.2**2)}."
SUMS[16] = f"60 tools at 350 tokens each, sent on all of 40 turns, is {60 * 350 * 40:,} tokens of schemas. Five tools: {5 * 350 * 40:,}."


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
SUMS[17] = f"40 steps, 20,000 tokens to begin with and 1,000 more each step: ${still:.2f} when the prefix stays still, ${moving:.2f} with a timestamp at the top. That's {moving / still:.0f} times the bill, for one line (reads at 0.1 of the price, writes at 1.25)."
SUMS[18] = f"Ten tool results of 15,000 tokens, carried for 30 more steps, are {10 * 15_000 * 30 / 1e6:.1f} million input tokens. Put them in files and carry a 200-token note for each: {10 * 200 * 30:,}."
SUMS[19] = f"One stored memory in twenty is out of date. The agent reads ten for each job, so {pct(1 - 0.95**10)} of jobs start with something that isn't true any more."
SUMS[20] = f"Split a document every 200 words without looking, and a 20-word sentence is cut in two {pct(19 / 200, 1)} of the time."
SUMS[21] = f"Third in both rankings scores {2 / 63:.4f}. First in one and missing from the other scores {1 / 61:.4f}. Two moderate votes beat one strong one (1 / (60 + rank))."
SUMS[22] = f"An injection that works once in 100 tries, against an agent that reads 500 untrusted pages a day: {pct(1 - 0.99**500, 1)} chance that one works today."

# Part 4
SUMS[23] = f"Five parallel workers can finish in {math.factorial(5)} different orders. If your merge depends on the order, one question has up to {math.factorial(5)} different answers."
SUMS[24] = f"A reviewer node that rejects 40% of drafts makes each one take {1 / 0.6:.2f} drafts on average. That sounds harmless, but {pct(0.4**5)} go round more than five times."
SUMS[25] = f"Each of 20 branches is slow one time in twenty. The whole step waits for the slowest, so it's slow {pct(1 - 0.95**20)} of the time."
p, n = 0.98, 100
SUMS[26] = f"A 100-step job, with a 2% chance of a crash at each step: {(1 / p**n - 1) / (1 - p):.0f} steps paid for on average if every crash means starting again, {n / p:.0f} with a checkpoint after each."
SUMS[27] = f"One node charges a card, and then stops to ask three questions. Each answer runs the node again from the top: {1 + 3} charges."
SUMS[28] = f"Try 8 different endings to a 50-step run. From the beginning: {8 * 50} steps. From a checkpoint at step 45: {50 + 8 * 5}, with the first run included."
full = sum(2 * i for i in range(1, 201))
SUMS[29] = f"The state grows by 2 KB a step. Save all of it after each of 200 steps and you've written {full / 1000:.0f} MB. Save only what changed: {2 * 200 / 1000:.1f} MB."

# Part 5
SUMS[30] = f"300 model calls at 6 seconds each took {300 * 6 / 60:.0f} minutes. After a crash, replaying them from the history at a tenth of a millisecond each takes {300 * 0.0001:.2f} seconds, and costs nothing."
SUMS[31] = f"A workflow that makes 8 coin-flip decisions outside its history replays the same way once in {2**8}."
SUMS[32] = f"One response in 100 is lost on the way back. At 10,000 payments a day, retrying without an idempotency key charges {10_000 // 100} people twice."
SUMS[33] = f"A two-hour job hangs after a minute. With only a two-hour timeout, you find out {120 - 1} minutes later. With a 30-second heartbeat, in half a minute."
SUMS[34] = f"10,000 workflows asleep until Thursday. If each holds 1 MB of memory, that's {10_000 / 1000:.0f} GB doing nothing. As 200-byte rows in a table: {10_000 * 200 / 1e6:.0f} MB."
SUMS[35] = f"Polling \"is it approved yet?\" every 5 seconds for three days is {3 * 86_400 // 5:,} requests. A signal is one."
SUMS[36] = f"Five bookings, each fine 98% of the time: {pct(1 - 0.98**5, 1)} of trips need something undone. At 1,000 trips a day, rollback isn't a corner case. It's {1000 * (1 - 0.98**5):.0f} jobs."
SUMS[37] = f"Temporal stops a history at 51,200 events and warns at 10,240. At about 8 events an activity, and two activities a step, that's {51_200 // 16:,} steps, with a warning at {10_240 // 16}."
SUMS[38] = f"A 40-step agent inside one activity: a crash at step 40 throws away {40 - 1} finished steps. Make each step its own activity, and you lose one at most, for about {40 * 8} events."

# Part 6
long_files = 2_000_000 * 2 // 100
long_read, short_read = (70_000 * 2 + 1_000 * 10) / 1e6, (8_000 * 2 + 500 * 10) / 1e6  # at $2 and $10 a million tokens
wasted, useful = long_files * 3 * long_read, (2_000_000 - long_files) * short_read
SUMS[39] = f"A file takes 45 seconds to read, the lease is 30, and nobody renews it. After three tries the file is set aside: 3 answers paid for, and none kept. If 2% of 2 million files are that long, that's ${wasted:,.0f} for nothing, and {pct(wasted / (wasted + useful))} of the bill."
short_files = 2_000_000 - long_files  # an ordinary one takes 20 seconds, and a long one 45
weekend = (short_files * 20 + long_files * 45) / 300  # seconds, for 300 workers
tokens_in, tokens_out = short_files * 8_000 + long_files * 70_000, short_files * 500 + long_files * 1_000
once, to_a_person = useful + long_files * long_read, 1 - 0.99**12  # one quote in 100 isn't found, and a file has twelve
low, high = likely(196, 200)
ALSO[39] = [
    f"{long_read * 100:.0f} cents a read",
    f"{3 * long_files:,} of them, and not one crash",
    f"{300 * 600 // 3 // 3:,} of them are dead",  # ten minutes, 300 workers, 3 seconds a try, 3 tries
    f"about {rounded(tokens_out / 5 / weekend):} updates a second",  # one for each 5 tokens
    f"Twelve of them are about {12 * 30} tokens, so they add ${2_000_000 * 12 * 30 * 10 / 1e6:,.0f}",
    f"About {pct(to_a_person)} of them, or {rounded(2_000_000 * to_a_person, 3)} files",
    f"that's {rounded(2_000_000 * to_a_person * 2 / 60)} hours, which is four people for a year",  # at 1,800 hours each
    f"{2_000_000 * 12 // 100:,} fields. At 20 seconds each it's {rounded(2_000_000 * 12 / 100 * 20 / 3600)} hours",
    f"somewhere between {pct(low)} and {pct(high)}",
    f"only {pct(0.98**12)} of the finished files have no mistake in them, and about {rounded(short_files * (1 - 0.98**12))} have at least one",
    f"about ${rounded(once / 2)} instead of ${rounded(once)}",
    f"make {2_000_000 / weekend:.0f} claims a second",
    f"{weekend / 3600:.0f} hours for 300 of them",
    f"{tokens_in / weekend * 60 / 1e6:.0f} million tokens a minute",
    f"{rounded(tokens_in / weekend, 3)} tokens a second",
    f"files finished per hour against the {rounded(2_000_000 / weekend * 3600)}",
    f"only six in every {6 * 2_000_000 // long_files} of those would be big files",
]
one_context = sum(10_000 * i for i in range(1, 21))
SUMS[40] = f"One agent reads 20 reports of 10,000 tokens, and carries each one to the end: {one_context / 1e6:.1f} million tokens. Twenty helpers with a fresh context each, and 500 tokens back from each: {20 * 10_000 + 20 * 500:,} (no cache, and one step a report)."
SUMS[41] = f"One customer queues 1,000 jobs, and then you arrive with one. First come, first served: you're number {1001:,}. One each in turn: you're second."
SUMS[42] = f"If a connection drops once in 100 minutes on average, {pct(1 - 0.99**120)} of two-hour runs lose their viewer at least once."
SUMS[43] = f"Agent A costs 10 cents a run and works half the time. Agent B costs 15 and works 90%. For each job that's done: {10 / 0.5:.0f} cents against {15 / 0.9:.0f}. The cheap one costs more."
SUMS[44] = f"One provider with 99.5% uptime is down {0.005 * 720:.1f} hours a month. Two of them, if they fail independently: {0.005**2 * 720 * 60:.0f} minute."
need = per_arm(0.02, 0.04)
SUMS[45] = f"Failures go from 2% to 4%. To be fairly sure you've seen it takes about {need:,} runs. If 1% of your 5,000 runs a day get the new version, that's {need / 50:.0f} days."

# Part 7
SUMS[46] = f"The agent gets a task right 80% of the time. At least once in three tries: {pct(1 - 0.2**3)}. All three times: {pct(0.8**3)}. Same agent, and both numbers are honest."
SUMS[47] = f"80 out of 100 means \"somewhere from {80 - 196 * math.sqrt(0.8 * 0.2 / 100):.0f} to {80 + 196 * math.sqrt(0.8 * 0.2 / 100):.0f}\". To tell 80% from 84%, you need about {per_arm(0.8, 0.84):,} tries of each."
SUMS[48] = "If 90 answers in 100 are good, a judge that says \"good\" to everything agrees with your expert 90% of the time, and has never found a bad one."
SUMS[49] = f"The right page is retrieved 80% of the time, and used correctly 95% of the time: {pct(0.8 * 0.95)}. However good the model gets, the ceiling is 80%."
SUMS[50] = f"A failure type that makes up only 3% of failures has a {pct(1 - 0.97**100)} chance of turning up if you read 100. In 10, it's {pct(1 - 0.97**10)}."
SUMS[51] = f"10,000 runs, and one user in 200 clicks a thumb: {10_000 // 200} opinions. If 8% quietly ask again in other words, that's {10_000 * 8 // 100} more that nobody was counting."
SUMS[52] = f"200 checks that each pass 99.5% of the time when nothing's wrong: the whole suite is green {pct(0.995**200)} of the time."

# Part 8
SUMS[53] = f"One 4,096 by 4,096 weight matrix is {4096**2 / 1e6:.1f} million numbers. Its two rank-8 LoRA matrices are {2 * 4096 * 8:,}: {pct(2 * 4096 * 8 / 4096**2, 1)} of that."
SUMS[54] = f"A million jobs at 2 cents: ${1_000_000 * 0.02:,.0f}. Send them all to a small model at a tenth of a cent, and pass on the 10% it can't do: ${1_000_000 * 0.001 + 100_000 * 0.02:,.0f}."

# Part 9
SUMS[55] = f"Five rounds, and you'd pass each of them 80% of the time: {pct(0.8**5)}. A rejection doesn't mean that you were bad."
at_once = 10_000 * 40 * 6 / 86_400
SUMS[56] = f"10,000 jobs a day, 40 steps each, 6 seconds a step: {at_once:.0f} model calls in flight on average. At five times that in the peak, {at_once * 5:.0f}. The sum takes a minute, and it draws half the diagram."
SUMS[57] = f"5,000 questions a day, 60% answered without a person, 2% of those wrong: {5000 * 0.6 * 0.02:.0f} wrong answers a day, all of them confident."
work = 400 * 8 / 3600
SUMS[58] = f"A week-long job with 400 steps of 8 seconds works for {work:.1f} hours out of 168. It's asleep {pct(1 - work / 168, 1)} of the time, so design the sleeping."
SUMS[59] = f"1,000 clients are rate-limited in the same second, and all wait exactly 10 seconds: 1,000 come back at once. Spread at random over those 10: {1000 // 10} a second."
SUMS[60] = f"If one application in ten gets an answer, there's a {pct(0.9**8)} chance that 8 of them get none, and {pct(0.9**40, 1)} that 40 do."


if __name__ == "__main__":
    wanted = [int(a) for a in sys.argv[1:]] or sorted(SUMS)
    for number in wanted:
        print(f"{number:>2}. {SUMS[number]}", *(f"    and: {line}" for line in ALSO.get(number, []) if len(wanted) == 1), sep="\n")
