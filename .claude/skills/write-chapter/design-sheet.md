# The design sheet

Fill in every row before you write. Chapter 39's answers are on the right, to show how much is enough.

## The pattern

| | This chapter | Chapter 39 |
| --- | --- | --- |
| **The title, as a claim** | | Lend the job, don't give it away |
| **The problem,** without naming any technology | | You hand out work, and some workers never come back. A dead one and a slow one look the same |
| **The idea,** in three short sentences | | Lend the work for a limited time. If the worker goes quiet, it comes back by itself. If the worker turns up late, its answer is refused |
| **The sign that you need it** | | One thing at a time may hold something, and the holder can die |
| **When you don't need it** | | Short, harmless work. Or a person who can ask again |
| **Where the reader has met it** | | SQS, Temporal, Kubernetes, office Wi-Fi |

## The opener

| | This chapter | Chapter 39 |
| --- | --- | --- |
| **What happened,** with a number | | A 98% accurate report, and the biggest claims aren't in it. Each was paid for three times and thrown away |
| **The question it raises** | | How does a healthy queue pay three times and keep nothing? |

## The chain

Each failure is left over from the fix before it. Try swapping two rows. If the story still works, it isn't a chain. Three to six rows is about right, and the last one leads to the hole.

| What goes wrong | The smallest fix | What that still leaves |
| --- | --- | --- |
| *39: two workers take the same file* | *find it and take it in one query* | *a worker that dies keeps it for ever* |
| *39: a worker dies* | *a lease that runs out* | *a slow worker isn't dead, and saves late* |
| *39: a late worker saves* | *number the claims* | *a file that kills every worker goes round for ever* |
| *39: a killer file* | *count the tries, and stop at three* | *the hole* |
| | | |
| | | |
| | | |
| | | |

## The hole

| | This chapter | Chapter 39 |
| --- | --- | --- |
| **Which sensible pieces, or decisions, go wrong together** | | The lease, the token and the limit throw away every file that takes longer than the lease |
| **Who gets hurt** | | The longest files, which are the biggest claims |
| **The sum that surprises,** with everything that's needed to redo it | | 2% of the files, $18,000, 30% of the bill, and no answers. 120 pages, 70,000 tokens in, 1,000 out, $2 and $10 a million |
| **How you'd see it coming:** the number to watch | | Refused saves. Each one is an answer that you paid for and threw away |
| **The dull fix,** and when you'd stop there | | A time limit of five minutes on the call, and a lease of six. For a weekend's work, that's enough |
| **The clever one, and the line to remember** | | For long work, renew while there's progress. Then a lease is how long a silence you'll put up with |
| **What the reader finds out with a slider** | | At what length the lease starts to lose files, and what a longer one costs after a crash |

## After the hole

The same chain goes on, up to three rows more. These come from the world outside: long work, other people's outages, other systems.

| What goes wrong | The smallest fix | What that still leaves |
| --- | --- | --- |
| *39: the work takes hours, so a crash costs hours* | *renew the lease while there's progress* | *an outage that isn't the file's fault* |
| *39: ten bad minutes at the provider kill 20,000 healthy files* | *ask whether another try would help, and hand the file back* | *the answers have to get to another system* |
| *39: a late answer reaches the claims system* | *save first, and then send what was saved* | *done isn't right* |
| | | |
| | | |
| | | |

## Is it right?

If checking answers is what the whole chapter is about, use this part for the number that leaves the building: who reads it, and what it leaves out.

| | This chapter | Chapter 39 |
| --- | --- | --- |
| **How the model can be wrong here** | | It makes up an amount |
| **A check that runs on every answer.** Does it catch your own bad example? | | The quote has to be in the file, and the value in the quote |
| **What that check can't catch** | | A real quote that means something else. A bad scan, because the model and the check read the same text. A file that lies |
| **What goes to a person, and how many people that is** | | One field in a hundred. As whole files it's four people for a year, so send fields, and the biggest amounts first |
| **The number that a manager sees, and what it leaves out** | | 98% of the files that finished |

## When to reach for it

| | This chapter | Chapter 39 |
| --- | --- | --- |
| **The question that decides it** | | What happens to the work when the thing that's doing it dies? |
| **The opening story: is this the best way to solve it?** If not, what is, and what stays true | | The batch API is half the price. The row for each file, the checks, the sending and the report all stay |
| **The options,** and "nothing" is one of them | | A table, a managed queue, the batch API, a workflow engine, no queue |
| **Four to six situations,** with at least three different right answers | | Claims over a weekend, uploads in an app, a contract on the screen, a mortgage, eight teams, nightly embeddings |

## Reading code

| | This chapter | Chapter 39 |
| --- | --- | --- |
| **The pull request:** who wrote it, and what has it survived? | | A colleague's worker. A hundred files a day, no trouble. On Friday, 2 million |
| **Its faults,** ranked. They're the chain again, dressed as reasonable code | | Seven to fix, one that can wait, one that's fine |
| **What looks wrong and is fine** | | It asks again every second |
| **If there's only time to fix two, which two?** | | What can't be undone: it sends first, with a new key. Then the race |
| **Real code,** at a fixed commit, and the questions that send the reader into it | | Procrastinate's claim and finish. What does the finish check, and what does it leave out? |

## The interview

| | This chapter | Chapter 39 |
| --- | --- | --- |
| **The pattern in under a minute,** starting with the problem | | "When a worker goes quiet, I can't tell whether it's dead or slow. So I never give it a file, I lend it one" |
| **The design question** | | 2 million scanned files, twelve fields each, and we'll run it again |
| **The follow-ups,** in order, and what each one checks | | What do you ask first? How big is it? Why build it, if the batch is half the price? It dies halfway. It sent and didn't record it. The provider is down. Are the answers right? How many people is that? When would you have known? It was wrong since March. Is the new prompt better? Nothing may leave our network. The writers want money. Why not Kafka? |
| **Where that comes from:** research, a link, or your opinion | | |

## The rest

| | This chapter | Chapter 39 |
| --- | --- | --- |
| **Two to four words from earlier chapters** that this one leans on | | worker, heartbeat, idempotency key |
| **New words,** each with what it saves you from | | lease, fencing token, dead-letter queue, outbox, polling |
| **Four to six exercises,** with their minutes | | 5, 10, 20, 30, 30 |
| **The problem that the next chapter solves** | | An agent with 20 reports pays for the first one 20 times |
