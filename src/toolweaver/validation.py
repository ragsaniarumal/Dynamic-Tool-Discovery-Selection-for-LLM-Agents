from dataclasses import dataclass

from .catalog import ToolCatalog
from .trace import ToolCall


@dataclass(frozen=True)
class ValidationResult:
    ok: bool
    error_type: str | None = None
    detail: str | None = None


class SchemaValidator:
    def __init__(self, catalog: ToolCatalog):
        self.catalog = catalog

    def validate(self, call: ToolCall) -> ValidationResult:
        try:
            spec = self.catalog.get(call.tool_name)
        except KeyError:
            return ValidationResult(False, "tool_selection", "unknown tool")

        for key, typ in spec.required.items():
            if key not in call.arguments:
                return ValidationResult(False, "missing_argument", key)
            if not isinstance(call.arguments[key], typ):
                return ValidationResult(False, "wrong_argument_type", key)

        allowed = set(spec.required) | set((spec.optional or {}).keys())
        extras = set(call.arguments) - allowed
        if extras:
            return ValidationResult(False, "unexpected_argument", sorted(extras)[0])
        return ValidationResult(True)
