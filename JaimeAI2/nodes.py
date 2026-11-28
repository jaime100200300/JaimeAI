# nodes.py

from dataclasses import dataclass

# ===== BASE NODE =====

@dataclass
class Node:
    """Base class for all AST nodes."""
    pass


@dataclass
class StopChantingWhoNode(Node):
    pass

@dataclass
class ThinkNode(Node):
    pass

@dataclass
class WaitSecondsNode(Node):
    secs: float | int
@dataclass
class MakeProjectNode(Node):
    subject: str | None = None

@dataclass
class ByeNode(Node):
    pass



@dataclass
class HelloNode(Node):
    pass


@dataclass
class MakeWhatNode(Node):
    pass



# ===== COMMAND NODES =====

@dataclass
class ThankNode(Node):
    pass

@dataclass
class SolveNode(Node):
    expr: list  # list of tokens or strings

@dataclass
class WhoIsNode(Node):
    thing: str | None


@dataclass
class RunCommandNode(Node):
    command: str | list[str]



@dataclass
class UnknownNode(Node):
    text: str