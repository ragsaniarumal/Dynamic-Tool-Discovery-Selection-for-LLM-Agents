from toolweaver.diagnosis import FailureClass
from toolweaver.discovery import DynamicToolDiscoverer
from toolweaver.fixtures import demo_catalog
from toolweaver.replanner import CriticReplanner
from toolweaver.trace import Step, ToolCall, Trajectory


def test_replanner_fills_missing_required_field():
    catalog = demo_catalog()
    r = CriticReplanner(catalog, DynamicToolDiscoverer(catalog))
    traj = Trajectory("x", "cancel order", "cancel_order", [Step(ToolCall("cancel_order", {"order_id": "1"}))])
    plan = r.make_plan(traj, FailureClass.MISSING_ARGUMENT)
    assert "reason" in plan.retry_call.arguments


def test_replanner_rediscover_correct_tool():
    catalog = demo_catalog()
    r = CriticReplanner(catalog, DynamicToolDiscoverer(catalog))
    traj = Trajectory("x", "cancel order", "cancel_order", [Step(ToolCall("get_order", {"order_id": "1"}))])
    plan = r.make_plan(traj, FailureClass.TOOL_SELECTION)
    assert plan.retry_call.tool_name == "cancel_order"
