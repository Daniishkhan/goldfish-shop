"""The helper. It finds your next exercise, runs it, and tells you how it went.

You don't need to read or change this file, but you can. It's only Python.
"""

import json
import os
import re
import signal
import subprocess
import sys
import threading
from pathlib import Path

LIMIT = 60  # seconds, and then an exercise is stopped

HELP = """\
uv run goldfish               your next exercise
uv run goldfish 5.2           exercise 5.2
uv run goldfish hint 5.2      a hint
uv run goldfish answer 5.2    where to find an answer
uv run goldfish list          all of them, and how far you've got"""


def find_home() -> Path:
    """The nearest folder, from here upwards, that has the build's list in it."""
    here = Path.cwd()
    for folder in (here, *here.parents):
        if (folder / "runner" / "list.json").is_file():
            return folder
    return Path(__file__).resolve().parent.parent


class Runner:
    def __init__(self, home: Path, limit: float = LIMIT):
        self.home = home
        self.limit = limit
        self.progress = home / "progress.txt"
        self.exercises = json.loads((home / "runner" / "list.json").read_text(encoding="utf-8"))

    def find(self, id: str) -> dict | None:
        return next((e for e in self.exercises if e["id"] == id), None)

    def finished(self) -> list[str]:
        """The ids of the finished exercises, one on each line of progress.txt."""
        if not self.progress.exists():
            return []
        return [line.strip() for line in self.progress.read_text(encoding="utf-8").splitlines() if line.strip()]

    def finish(self, e: dict) -> None:
        done = self.finished()
        if e["id"] in done:
            return
        try:
            self.progress.write_text("\n".join([*done, e["id"]]) + "\n", encoding="utf-8")
        except OSError as why:
            print(f"(I couldn't save your progress: {why})")

    def next(self) -> bool:
        """Runs the first unfinished exercise. When it passes, goes straight on to the one after."""
        done = self.finished()
        for e in self.exercises:
            if e["id"] not in done and not self.run(e):
                return False
        print(f"\nThat's all {len(self.exercises)} of them. Well done. Now go and build something.")
        return True

    def list_all(self) -> None:
        done, chapter = self.finished(), ""
        for e in self.exercises:
            if e["chapter"] != chapter:
                chapter = e["chapter"]
                print(f"\n{chapter}")
            print(f"  [{'x' if e['id'] in done else ' '}] {e['id']:<5} {e['title']}")
        print(f"\n{sum(e['id'] in done for e in self.exercises)} of {len(self.exercises)} done")

    def run(self, e: dict) -> bool:
        """Runs one exercise, and says whether it's finished."""
        print(f"\n{e['id']}  {e['title']}\n{e['file']}\n", flush=True)
        if not (self.home / e["file"]).is_file():
            print("That file isn't there. To get it back: node book/build.mjs")
            return False

        status, printed = self.start(self.home / e["file"])
        failed = re.search(r"^not yet", printed, re.M)
        if status == 0 and not failed and re.search(r"^ok\b", printed, re.M):
            print(f"\nDone! {e['done']}")
            self.finish(e)
            return True

        if status is None:
            print(f"\nIt ran for {self.limit:g} seconds and hadn't finished, so I stopped it.")
        elif status == 0 and not failed:
            print("\nIt ran, and nothing was checked. The checks at the bottom of the file have to stay there.")
        elif re.search(r"No module named '(langgraph|temporalio)", printed):
            print("\nThis one needs the real thing. Type this once: uv sync --group frameworks")
        print(f"\nNot yet. Change {e['file']} and run this again.")
        print(f"Stuck? uv run goldfish hint {e['id']}")
        return False

    def start(self, file: Path) -> tuple[int | None, str]:
        """Runs a program, and shows each line as it's printed. The status is None if it took too long."""
        # A group of its own, so that whatever the program starts is stopped along with it
        program = subprocess.Popen(
            [sys.executable, str(file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            stdin=subprocess.DEVNULL,
            env={**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"},
            start_new_session=True,
        )
        too_long = threading.Event()

        def stop() -> None:
            try:
                os.killpg(program.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass  # it finished by itself, just now

        def time_is_up() -> None:
            too_long.set()
            stop()

        timer = threading.Timer(self.limit, time_is_up)
        timer.start()
        lines = []
        try:
            for raw in program.stdout:
                line = raw.decode("utf-8", errors="replace")
                lines.append(line)
                print(line, end="", flush=True)
            status = program.wait()
        except BaseException:  # Ctrl+C, most likely
            stop()
            program.wait()
            raise
        finally:
            timer.cancel()
            program.stdout.close()
        return (None if too_long.is_set() else status), "".join(lines)


def main(words: list[str] | None = None) -> int:
    """0 if all is well, 1 if the exercise isn't finished, 2 if I didn't understand."""
    words = sys.argv[1:] if words is None else words
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # so that "goldfish list | head" ends quietly
    if words in (["help"], ["-h"], ["--help"]):
        print(HELP)
        return 0

    try:
        runner = Runner(find_home())
    except (OSError, ValueError):
        print("I can't read runner/list.json. To make it again: node book/build.mjs")
        return 2
    if not runner.exercises and words in ([], ["list"]):
        print("There are no exercises yet. They come with the first chapters.")
        return 0

    match words:
        case []:
            act = runner.next
        case ["list"]:
            runner.list_all()
            return 0
        case ["hint" | "answer"]:
            print(HELP)
            return 2
        case [id] | ["hint" | "answer", id]:
            e = runner.find(id)
            if e is None:
                print(f"There's no exercise '{id}'. They look like 5.2: chapter 5, number 2.")
                return 2
            if words[0] == "hint":
                print(e["hint"])
                return 0
            if words[0] == "answer":
                print(f"One answer is in {e['solution']}")
                return 0
            act = lambda: runner.run(e)
        case _:
            print(HELP)
            return 2
    try:
        return 0 if act() else 1
    except KeyboardInterrupt:
        print("\nStopped.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
