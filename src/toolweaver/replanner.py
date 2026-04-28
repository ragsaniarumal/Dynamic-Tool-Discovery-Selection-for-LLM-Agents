from dataclasses import dataclass

from .catalog import ToolCatalog
from .diagnosis import FailureClass
from .discovery import DynamicToolDiscoverer
from .trace import ToolCall, Trajectory


@dataclass(frozen=True)
class RecoveryPlan:
    failure: FailureClass
    candidate_tools: tuple[str, ...]
    retry_call: ToolCall | None
    rationale: str


class CriticReplanner:
    def __init__(self, catalog: ToolCatalog, discoverer: DynamicToolDiscoverer):
        self.catalog = catalog
        self.discoverer = discoverer

    def make_plan(self, traj: Trajectory, failure: FailureClass, k: int = 4) -> RecoveryPlan:
        candidates = self.discoverer.discover(traj.user_request, k=k)
        names = tuple(t.name for t in candidates)
        last_call = traj.steps[-1].call if traj.steps else None

        if failure == FailureClass.TOOL_SELECTION:
            tool = self.catalog.get(traj.expected_tool)
            args = dict(last_call.arguments) if last_call else {}
            retry = ToolCall(tool.name, args)
            return RecoveryPlan(failure, names, retry, "rediscover relevant tool schema")

        if failure == FailureClass.MISSING_ARGUMENT and last_call:
            spec = self.catalog.get(last_call.tool_name)
            args = dict(last_call.arguments)
            for key, typ in spec.required.items():
                if key not in args:
                    args[key] = self._placeholder(typ)
            return RecoveryPlan(failure, names, ToolCall(last_call.tool_name, args), "fill required schema fields")

        if failure == FailureClass.WRONG_ARGUMENT_TYPE and last_call:
            spec = self.catalog.get(last_call.tool_name)
            args = dict(last_call.arguments)
            for key, typ in spec.required.items():
                if key in args and not isinstance(args[key], typ):
                    args[key] = self._coerce(args[key], typ)
            return RecoveryPlan(failure, names, ToolCall(last_call.tool_name, args), "coerce schema-invalid argument")

        if failure == FailureClass.EXECUTION_ERROR and last_call:
            return RecoveryPlan(failure, names, last_call, "retry transient execution failure")

        if failure == FailureClass.PREMATURE_TERMINATION:
            tool = self.catalog.get(traj.expected_tool)
            args = {k: self._placeholder(t) for k, t in tool.required.items()}
            return RecoveryPlan(failure, names, ToolCall(tool.name, args), "continue with required tool call")

        return RecoveryPlan(failure, names, None, "no deterministic plan")

    @staticmethod
    def _placeholder(typ: type):
        return {str: "unknown", int: 0, float: 0.0, bool: False}.get(typ, None)

    @staticmethod
    def _coerce(value, typ: type):
        try:
            return typ(value)
        except Exception:
            return CriticReplanner._placeholder(typ)
