"""ToolWeaver: dynamic tool discovery and recovery for tool-using agents."""

from .agent import SelfHealingAgent
from .catalog import ToolCatalog, ToolSpec
from .diagnosis import FailureClass, FailureDiagnoser

__all__ = ["SelfHealingAgent", "ToolCatalog", "ToolSpec", "FailureClass", "FailureDiagnoser"]
