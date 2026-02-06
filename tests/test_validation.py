from toolweaver.fixtures import demo_catalog
from toolweaver.trace import ToolCall
from toolweaver.validation import SchemaValidator


def test_missing_argument_is_detected():
    v = SchemaValidator(demo_catalog()).validate(ToolCall("cancel_order", {"order_id": "A"}))
    assert not v.ok and v.error_type == "missing_argument"


def test_wrong_type_is_detected():
    v = SchemaValidator(demo_catalog()).validate(
        ToolCall("refund_order", {"order_id": "A", "amount": "12.5"})
    )
    assert not v.ok and v.error_type == "wrong_argument_type"
