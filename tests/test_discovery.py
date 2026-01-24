from toolweaver.discovery import DynamicToolDiscoverer
from toolweaver.fixtures import demo_catalog


def test_dynamic_discovery_routes_order_cancellation():
    d = DynamicToolDiscoverer(demo_catalog())
    names = [t.name for t in d.discover("cancel my order", k=3)]
    assert "cancel_order" in names


def test_dynamic_discovery_routes_shipping_tracking():
    d = DynamicToolDiscoverer(demo_catalog())
    names = [t.name for t in d.discover("track shipment with tracking number", k=3)]
    assert "track_shipment" in names
