"""Answers to chapter 37's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 37 tries them all."""

# ---- Exercise 1
for calls in (0, 1, 30, 60, 66, 82, 100, 224, 600):
    wrong(1, f"{calls} calls", ("CALLS = 75", f"CALLS = {calls}"))
for calls in (67, 70, 81):
    right(1, f"{calls} calls", ("CALLS = 75", f"CALLS = {calls}"))

# ---- Exercise 2
MARK = '    db.execute("UPDATE messages SET read = 1 WHERE job = ?",\n               (job,))\n'
JOBS = '    db.execute(\n        "UPDATE jobs SET run = ?, state = ? WHERE id = ?",\n        (run + 1, json.dumps(state), job))'
NOTES = '    state["notes"] = write_notes(job)  # takes eight seconds\n'
TAKE = '''    rows = db.execute("SELECT id, text FROM messages WHERE job = ? AND read = 0 ORDER BY id", (job,)).fetchall()
    state["asked"] += [text for _, text in rows]
'''
EACH = '    db.executemany("UPDATE messages SET read = 1 WHERE id = ?", [(id,) for id, _ in rows])\n'
wrong(2, "marks them after the jobs row", (JOBS, JOBS + "\n" + MARK.rstrip()))
wrong(2, "marks them before the notes", (NOTES, MARK + NOTES))
wrong(2, "takes them before the notes, marks all", (NOTES, TAKE + NOTES + MARK))
wrong(2, "takes them after the notes, marks all, no transaction", (NOTES, NOTES + TAKE + MARK))
wrong(2, "takes them, and marks nothing", (NOTES, NOTES + TAKE))
wrong(2, "takes and marks its own, no transaction", (NOTES, NOTES + TAKE + EACH))
wrong(2, "takes and marks its own after the jobs row, no transaction", (NOTES, NOTES + TAKE), (JOBS, JOBS + "\n" + EACH.replace("executemany", "executemany").rstrip()))
wrong(2, "deletes them", (NOTES, NOTES + '    db.execute("DELETE FROM messages WHERE job = ?", (job,))\n'))
wrong(2, "forgets the notes", (NOTES, ""))
wrong(2, "forgets the run", ("run + 1", "run"))
wrong(2, "moves every job", ("SET run = ?, state = ? WHERE id = ?", "SET run = ?, state = ? WHERE id != '' OR id = ?"))
wrong(2, "takes other jobs' messages", (JOBS, '    state["asked"] += [text for text, in db.execute("SELECT text FROM messages WHERE read = 0 ORDER BY id")]\n' + JOBS))
wrong(2, "does nothing", whole="def hand_over(db, job, write_notes):\n    return None\n")
right(2, "takes and marks in one transaction", (NOTES, NOTES + '    db.execute("BEGIN IMMEDIATE")\n' + TAKE + '    for id, _ in rows:\n        db.execute("UPDATE messages SET read = 1 WHERE id = ?", (id,))\n'), (JOBS, JOBS + '\n    db.commit()'))
right(2, "adds to the run in SQL", ("SET run = ?, state = ?", "SET run = run + 1, state = ?"), ("(run + 1, json.dumps(state), job)", "(json.dumps(state), job)"))
right(2, "writes the notes first", (NOTES, ""), ("    run, state = db.execute(", "    notes = write_notes(job)\n    run, state = db.execute("), ("    state = json.loads(state)\n", '    state = json.loads(state) | {"notes": notes}\n'))

# ---- Exercise 3
PART = '''            patch = args[0]
            if patch not in told:
                note = ("patched", patch)
                if at == len(history):
                    history.append(note)
                told[patch] = history[at] == note
                at += told[patch]
            result = told[patch]
'''
wrong(3, "always new", (PART, "            result = True\n"))
wrong(3, "always old", (PART, "            result = False\n"))
wrong(3, "new if live, and no note", (PART, "            result = at == len(history)\n"))
wrong(3, "doesn't remember", ("if patch not in told:", "if True:"))
wrong(3, "only remembers a yes", ("if patch not in told:", "if not told.get(patch):"))
wrong(3, "only remembers a no", ("if patch not in told:", "if told.get(patch, True):"))
wrong(3, "never goes on", ("                at += told[patch]\n", ""))
wrong(3, "always goes on", ("at += told[patch]", "at += 1"))
wrong(3, "looks anywhere in the history", (PART, '''            note = ("patched", args[0])
            if note not in history and at == len(history):
                history.append(note)
            result = note in history
            if at < len(history) and history[at] == note:
                at += 1
'''))
wrong(3, "one answer for all names", ("            patch = args[0]\n", "            patch = \"any\"\n"))
wrong(3, "any note will do", ("told[patch] = history[at] == note", 'told[patch] = history[at][0] == "patched"'))
wrong(3, "writes a note for a no", ("told[patch] = history[at] == note", "told[patch] = history[at] == note\n                if not told[patch]:\n                    history.insert(at, (\"patched\", patch))"))
wrong(3, "looks at the job's age", ("if at == len(history):", "if not history:"))
right(3, "with setdefault", (PART, '''            note = ("patched", args[0])
            if args[0] not in told and history[at:at + 1] in ([], [note]):
                history[at:at + 1] = [note]
                told[args[0]] = True
                at += 1
            result = told.setdefault(args[0], False)
'''))
right(3, "in three branches", (PART, '''            if args[0] in told:
                result = told[args[0]]
                continue
            if at >= len(history):
                history.append((name, args[0]))
                result = True
            else:
                result = history[at] == (name, args[0])
            if result:
                at = at + 1
            told[args[0]] = result
'''))
right(3, "remembers in two sets", (PART, '''            patch = args[0]
            yes = told.setdefault("yes", set())
            no = told.setdefault("no", set())
            if patch not in yes | no:
                if at == len(history):
                    history.append(("patched", patch))
                if history[at] == ("patched", patch):
                    yes.add(patch)
                    at += 1
                else:
                    no.add(patch)
            result = patch in yes
'''))

# ---- Exercise 4: first each fault put back, one at a time
wrong(4, "fault: one name for the question", ('f"still-wanted-{week}"', '"still-wanted"'))
wrong(4, "fault: the risk has no patch", ('        risk = 0\n        if (yield "patched", f"score-risk-{week}"):\n            risk = yield "score_risk", job\n', '        risk = yield "score_risk", job\n'))
wrong(4, "fault: the state has no firm_after", ('state.get("firm_after", 3)', 'state["firm_after"]'))
wrong(4, "fault: the box is emptied", ('    notes = yield', '    yield "messages", job\n    notes = yield'))
wrong(4, "fault: half isn't handed over", (', "half": half})', '})'))
wrong(4, "one name for the risk", ('f"score-risk-{week}"', '"score-risk"'))
wrong(4, "firm_after isn't handed over", ('"firm_after": firm_after, ', ''))
wrong(4, "the default is 5", ('"firm_after", 3', '"firm_after", 5'))
wrong(4, "the default only", ('state.get("firm_after", 3)', '3'))
wrong(4, "the risk is asked and not used", ("if risk > 70:", "if risk > 100:"))
wrong(4, "the risk from 70 on", ("if risk > 70:", "if risk >= 70:"))
wrong(4, "no question at all", ('        if (yield "patched", f"still-wanted-{week}"):\n            if not (yield "still_wanted", job):\n                return "cancelled"\n', ''))
wrong(4, "both unguarded", ('if (yield "patched", f"still-wanted-{week}"):', 'if True:'))
wrong(4, "the letters start again", ('"letters": letters', '"letters": 0'))
wrong(4, "one name shared by both, for the whole job", ('f"still-wanted-{week}"', '"march"'), ('f"score-risk-{week}"', '"march"'))
wrong(4, "the reminder loses its tone", ('"remind", job, firm', '"remind", job'))
right(4, "one name a week for both", ('f"still-wanted-{week}"', 'f"march-{week}"'), ('f"score-risk-{week}"', 'f"march-{week}"'))
right(4, "carries the whole state", ('Again({"notes": notes, "letters": letters,\n                  "firm_after": firm_after, "half": half})', 'Again({**state, "notes": notes, "letters": letters,\n                  "firm_after": firm_after, "half": half})'))
right(4, "keeps the last messages, and uses them", ('    notes = yield', '    if (yield "patched", "last-look"):\n        if "only half" in (yield "messages", job):\n            half = True\n    notes = yield'))
right(4, "a while loop, and names by the letters", ("for week in range(1, 5):", "for week in range(4):"))

# ---- Exercise 5
wrong(5, "only looks at the next step", ("for _ in range(more):", "for _ in range(1):"))
wrong(5, "ignores more", ("for _ in range(more):", "for _ in range(10):"))
wrong(5, "one step too many", ("for _ in range(more):", "for _ in range(more + 1):"))
wrong(5, "one step too few", ("for _ in range(more):", "for _ in range(more - 1):"))
wrong(5, "looks for it in the history", ('        group = "old way"\n', '        group = "old way"\n        if any(name == wanted for name, _ in history):\n            groups["fixed"].append(job)\n            continue\n'))
wrong(5, "every job that goes on is fixed", ('group = "old way"\n        for', 'group = "fixed"\n        for'))
wrong(5, "leaves the stopped ones out of the share", ("/ len(histories)", "/ max(1, len(histories) - len(groups['stops']))"))
wrong(5, "a stopped job is on the old way", ('groups["stops"].append(job)', 'groups["old way"].append(job)'))
wrong(5, "no jobs is 0", ("reached = None", "reached = 0.0"))
wrong(5, "no jobs is 1", ("reached = None", "reached = 1.0"))
wrong(5, "not sorted", ("sorted(histories.items())", "histories.items()"))
wrong(5, "rounds to 1", ("round(share, 2)", "round(share, 1)"))
wrong(5, "ignores a job that ends", ("            if rerun.asks in (wanted, None):", "            if rerun.asks == wanted:"))
wrong(5, "doesn't catch the mismatch", ("except Mismatch:", "except KeyError:"))
right(5, "a while, and lists by hand", whole='''def deploy_report(workflow, histories, pretend, wanted, more=10):
    def group(job):
        try:
            rerun = Rerun(workflow, job, histories[job])
        except Mismatch:
            return "stops"
        left = more
        while left and rerun.asks is not None:
            if rerun.asks == wanted:
                return "fixed"
            rerun.answer(pretend[rerun.asks])
            left -= 1
        return "old way"

    of = {job: group(job) for job in histories}
    report = {g: sorted(j for j in of if of[j] == g) for g in ("stops", "fixed", "old way")}
    report["reached"] = round(len(report["fixed"]) / len(of), 2) if of else None
    return report
''')
right(5, "catches everything around the lot", ("except Mismatch:", "except Exception:"))
right(5, "sorts at the end", ("sorted(histories.items())", "histories.items()"), ("return {**groups,", "return {**{g: sorted(jobs) for g, jobs in groups.items()},"))
