"""A model that costs nothing, needs no key, and says exactly what you told it to.

Give it a script, one item for each time it'll be asked:

    model = FakeModel(call("read_file", path="log.txt"), "The build failed.")
    model.ask([{"role": "user", "content": "What does the log say?"}])
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ToolCall:
    name: str
    input: dict
    id: str = ""


@dataclass(frozen=True)
class Reply:
    text: str = ""
    tool_calls: tuple[ToolCall, ...] = ()
    stop_reason: str = "end_turn"
    tokens_in: int = 0
    tokens_out: int = 0


def call(name: str, **arguments) -> ToolCall:
    """Something for the script: the model asks for a tool."""
    return ToolCall(name, arguments)


def tokens(text: str) -> int:
    """A rough count: about four letters to a token. Real models count for themselves."""
    return max(1, round(len(text) / 4))


class FakeModel:
    def __init__(self, *script):
        self.script = list(script)
        self.asked = []  # everything it's been shown, one item for each call

    def ask(self, messages: list[dict], tools: tuple = ()) -> Reply:
        """The next line of the script. An exception in the script is raised, like a call that fails."""
        if not self.script:
            raise RuntimeError("the fake model has nothing left to say: its script is too short")
        self.asked.append(list(messages))
        line = self.script.pop(0)
        if isinstance(line, Exception):
            raise line
        cost = sum(tokens(str(m["content"])) for m in messages) + sum(tokens(str(t)) for t in tools)
        if isinstance(line, ToolCall):
            wants = ToolCall(line.name, line.input, line.id or f"call_{len(self.asked)}")
            return Reply("", (wants,), "tool_use", cost, tokens(repr(line.input)))
        return Reply(line, (), "end_turn", cost, tokens(line))
