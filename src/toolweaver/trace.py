from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolCall:
    tool_name: str
    arguments: dict[str, Any]


@dataclass
class Step:
    call: ToolCall | None = None
    observation: Any = None
    error: str | None = None
    terminated: bool = False


@dataclass
class Trajectory:
    task_id: str
    user_request: str
    expected_tool: str
    steps: list[Step] = field(default_factory=list)
    completed: bool = False
    ground_truth_failure: str | None = None
