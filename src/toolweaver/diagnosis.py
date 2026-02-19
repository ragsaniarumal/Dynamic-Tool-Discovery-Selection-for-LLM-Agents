from enum import Enum

from .catalog import ToolCatalog
from .trace import Trajectory
from .validation import SchemaValidator


class FailureClass(str, Enum):
    TOOL_SELECTION = "tool_selection"
    MISSING_ARGUMENT = "missing_argument"
    WRONG_ARGUMENT_TYPE = "wrong_argument_type"
    EXECUTION_ERROR = "execution_error"
    PREMATURE_TERMINATION = "premature_termination"


class FailureDiagnoser:
    def __init__(self, catalog: ToolCatalog):
        self.catalog = catalog
        self.validator = SchemaValidator(catalog)

    def diagnose(self, traj: Trajectory) -> FailureClass:
        if not traj.steps:
            return FailureClass.PREMATURE_TERMINATION

        last = traj.steps[-1]
        if last.call is None:
            return FailureClass.PREMATURE_TERMINATION

        if last.call.tool_name != traj.expected_tool:
            return FailureClass.TOOL_SELECTION

        validation = self.validator.validate(last.call)
        if not validation.ok:
            if validation.error_type == "missing_argument":
                return FailureClass.MISSING_ARGUMENT
            if validation.error_type in {"wrong_argument_type", "unexpected_argument"}:
                return FailureClass.WRONG_ARGUMENT_TYPE
            return FailureClass.TOOL_SELECTION

        if last.error:
            return FailureClass.EXECUTION_ERROR

        if last.terminated and not traj.completed:
            return FailureClass.PREMATURE_TERMINATION

        # The default is deliberately conservative: a semantically wrong but schema-valid
        # call is localized as tool selection rather than inventing a sixth class.
        return FailureClass.TOOL_SELECTION
