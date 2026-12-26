"""Checks the exercise runner, in throwaway folders, so your own progress isn't touched.

    uv run python tools/check_runner.py

First every command, on three tiny exercises. Then every real exercise, twice: as you find
it, when it has to fail with "not yet", and with the answer in it, when it has to pass.
The sample's exercises are included if the sample has been built.
"""

import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from runner.cli import Runner  # noqa: E402

problems = 0


def want(what: str, ok: bool, saw: str = "") -> None:
    global problems
    if not ok:
        problems += 1
        print(f"not yet  {what}\n" + "\n".join("           " + line for line in saw.splitlines()[-15:]))


def goldfish(home: Path, *words: str) -> tuple[int, str]:
    command = [sys.executable, str(ROOT / "runner" / "cli.py"), *words]
    r = subprocess.run(command, cwd=home, capture_output=True, text=True, timeout=90)
    return r.returncode, r.stdout + r.stderr


CHECK = 'def check(got, wanted):\n    print("ok" if got == wanted else "not yet")\n    raise SystemExit(got != wanted)\n'


def tiny(home: Path) -> Path:
    """Three exercises. The answer to each is 2."""
    (home / "runner").mkdir(parents=True)
    (home / "exercises").mkdir()
    exercises = []
    for n in (1, 2, 3):
        file = f"exercises/{n}.py"
        (home / file).write_text(f"x = 1\n{CHECK}check(x, 2)\n")
        exercises.append({"id": f"1.{n}", "chapter": "1. Tiny", "title": f"Title {n}", "file": file,
                          "solution": f"solutions/{n}.py", "hint": f"Hint {n}", "done": f"Lesson {n}"})
    (home / "runner" / "list.json").write_text(json.dumps(exercises))
    return home


def commands(home: Path) -> None:
    one, two, three = (home / f"exercises/{n}.py" for n in (1, 2, 3))
    progress = home / "progress.txt"
    solve = lambda file: file.write_text(file.read_text().replace("x = 1", "x = 2"))

    code, said = goldfish(home)
    want("next stops at the first one", code == 1 and "Title 1" in said and "Title 2" not in said and "hint 1.1" in said, said)
    want("nothing is saved for a failure", not progress.exists())
    code, said = goldfish(home, "hint", "1.2")
    want("hint", code == 0 and said == "Hint 2\n", said)
    code, said = goldfish(home, "answer", "1.2")
    want("answer says where, and doesn't show it", code == 0 and said == "One answer is in solutions/2.py\n", said)

    solve(two)
    code, said = goldfish(home, "1.2")
    want("one by its number", code == 0 and "Done! Lesson 2" in said and progress.read_text() == "1.2\n", said)
    goldfish(home, "1.2")
    want("doing it twice saves it once", progress.read_text() == "1.2\n", progress.read_text())
    solve(one)
    code, said = goldfish(home)
    want("next goes on, and skips what's done", code == 1 and "Lesson 1" in said and "Title 2" not in said and "Title 3" in said, said)
    code, said = goldfish(home, "list")
    want("list", code == 0 and "[x] 1.1" in said and "[x] 1.2" in said and "[ ] 1.3" in said and "2 of 3 done" in said, said)
    code, said = goldfish(home / "exercises", "list")
    want("it works from a folder further down", "2 of 3 done" in said, said)
    solve(three)
    code, said = goldfish(home)
    want("the last one", code == 0 and "That's all 3" in said, said)

    progress.write_text("1.1\n\n 9.9 \n1.2")  # by hand: a gap, an old exercise, no last line ending
    code, said = goldfish(home, "list")
    want("only counts exercises that exist", "2 of 3 done" in said, said)
    goldfish(home)
    want("keeps what was there", progress.read_text() == "1.1\n9.9\n1.2\n1.3\n", progress.read_text())
    progress.unlink()
    want("deleting progress.txt starts again", "0 of 3 done" in goldfish(home, "list")[1])

    for words in (["7.7"], ["hint", "7.7"], ["hint"], ["answer"], ["a", "b", "c"], ["show", "1.1"]):
        code, said = goldfish(home, *words)
        want(f"says so when it doesn't understand {words}", code == 2 and "Traceback" not in said and len(said) > 20, said)
    want("help", goldfish(home, "help")[0] == 0)


def bad_files(home: Path) -> None:
    one = home / "exercises/1.py"
    one.write_text('print("hello")\n')
    code, said = goldfish(home, "1.1")
    want("no checks isn't a pass", code == 1 and "nothing was checked" in said and not (home / "progress.txt").exists(), said)
    one.write_text('print("ok   first")\nraise ValueError("tide")\n')
    code, said = goldfish(home, "1.1")
    want("an error after an ok isn't a pass", code == 1 and "ValueError: tide" in said, said)
    one.write_text('print("ok   first")\nprint("not yet  second")\n')
    want("a not yet isn't a pass, even if it ends well", goldfish(home, "1.1")[0] == 1)
    one.write_text("def f(:\n")
    code, said = goldfish(home, "1.1")
    want("a slip in the writing shows", code == 1 and "SyntaxError" in said, said)
    one.write_text("import temporalio_nothing\n")
    code, said = goldfish(home, "1.1")
    want("says how to get the real thing", "uv sync --group frameworks" in said, said)
    one.write_text('print("ok   café 🐟")\n')
    want("letters of every kind", "café 🐟" in goldfish(home, "1.1")[1])
    one.unlink()
    code, said = goldfish(home, "1.1")
    want("a missing file", code == 1 and "isn't there" in said and "Traceback" not in said, said)
    (home / "runner/list.json").write_text("[]")
    want("an empty book", goldfish(home)[0] == 0 and "no exercises yet" in goldfish(home)[1])
    (home / "runner/list.json").write_text("{broken")
    code, said = goldfish(home)
    want("a broken list", code == 2 and "build.mjs" in said and "Traceback" not in said, said)


def endless(home: Path) -> None:
    """A loop with a child of its own, stopped by the clock and then by Ctrl+C.

    To the runner it looks endless, but it gives up after 20 seconds, so that this check can't hang.
    """
    pid = home / "pid"
    loop = f'import subprocess, sys, pathlib, time\np = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(20)"])\npathlib.Path({str(pid)!r}).write_text(str(p.pid))\nend = time.time() + 20\nwhile time.time() < end:\n    pass\n'
    (home / "exercises/1.py").write_text(loop)

    def child_is_gone() -> bool:
        for _ in range(40):
            try:
                os.kill(int(pid.read_text()), 0)
            except ProcessLookupError:
                return True
            time.sleep(0.05)
        return False

    runner = Runner(home, limit=2)
    status, _ = runner.start(home / "exercises/1.py")
    want("an endless loop is stopped", status is None and pid.exists())
    want("and so is what it started", child_is_gone())
    pid.unlink()

    # A shell makes "command &" ignore Ctrl+C, and its children would too, so put that back first
    listen = lambda: signal.signal(signal.SIGINT, signal.SIG_DFL)
    p = subprocess.Popen([sys.executable, str(ROOT / "runner/cli.py")], cwd=home, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, preexec_fn=listen)
    while not pid.exists() or not pid.read_text():
        time.sleep(0.05)
    p.send_signal(signal.SIGINT)
    said = p.communicate(timeout=30)[0]
    want("Ctrl+C stops it, without a mess", p.returncode == 130 and said.endswith("Stopped.\n") and "Traceback" not in said, said)
    want("and what it started", child_is_gone())


def real(home: Path, name: str, scratch: Path) -> int:
    """Every exercise that the build has made, unsolved and solved."""
    if not (home / "runner/list.json").exists():
        return 0
    exercises = json.loads((home / "runner/list.json").read_text())

    def both(e: dict) -> None:
        copy = scratch / f"{name}-{e['id']}"
        folder = Path(e["file"]).parent
        shutil.copytree(home / "solutions" / folder.name, copy / folder)
        (copy / "runner").mkdir()
        shutil.copy(home / "runner/list.json", copy / "runner/list.json")
        code, said = goldfish(copy, e["id"])
        want(f"{name} {e['id']}: the answer passes", code == 0 and f"Done! {e['done']}" in said, said)
        # Whatever a reader has done to their own file, the unsolved one is what the build remembers
        file = home / e["file"]
        if file.exists():
            if hashlib.sha256(file.read_bytes()).hexdigest()[:16] != e["made"]:
                print(f"         {name} {e['id']}: you've been working in it, so I only tried the answer")
                return
            shutil.copy(file, copy / e["file"])
            code, said = goldfish(copy, e["id"])
            want(f"{name} {e['id']}: unsolved, it says not yet", code == 1 and "\nnot yet" in said, said)
        else:
            want(f"{name} {e['id']}: its file is there", False)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(both, exercises))
    return len(exercises)


def main() -> int:
    with tempfile.TemporaryDirectory() as folder:
        scratch = Path(folder).resolve()
        jobs = [commands, bad_files, endless]
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(lambda job: job(tiny(scratch / job.__name__)), jobs))
        book = real(ROOT, "book", scratch)
        sample = real(ROOT / "dist-sample/repo", "sample", scratch)
    if problems:
        print(f"\n{problems} not right yet")
        return 1
    print(f"ok       every command, {book} exercises in the book, {sample} in the sample")
    return 0


if __name__ == "__main__":
    sys.exit(main())
