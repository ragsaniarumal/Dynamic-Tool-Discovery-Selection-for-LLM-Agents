from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    required: dict[str, type]
    optional: dict[str, type] | None = None
    handler: Callable[..., Any] | None = None

    @property
    def searchable_text(self) -> str:
        args = " ".join(self.required) + " " + " ".join((self.optional or {}).keys())
        return f"{self.name} {self.description} {args}".lower()


class ToolCatalog:
    def __init__(self, tools: list[ToolSpec]):
        self._tools = {tool.name: tool for tool in tools}

    def get(self, name: str) -> ToolSpec:
        return self._tools[name]

    def all(self) -> list[ToolSpec]:
        return list(self._tools.values())

    def __len__(self) -> int:
        return len(self._tools)
