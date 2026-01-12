from .catalog import ToolCatalog, ToolSpec


def demo_catalog() -> ToolCatalog:
    tools = [
        ToolSpec("search_orders", "find customer orders by email", {"email": str}),
        ToolSpec("get_order", "retrieve one order by order id", {"order_id": str}),
        ToolSpec("cancel_order", "cancel an eligible order", {"order_id": str, "reason": str}),
        ToolSpec("refund_order", "issue a refund for a completed order", {"order_id": str, "amount": float}),
        ToolSpec("update_address", "change shipping address", {"order_id": str, "address": str}),
        ToolSpec("search_products", "search catalog by query", {"query": str}),
        ToolSpec("get_product", "retrieve product details", {"product_id": str}),
        ToolSpec("create_ticket", "open a support ticket", {"topic": str, "message": str}),
        ToolSpec("lookup_policy", "retrieve policy guidance", {"policy": str}),
        ToolSpec("check_inventory", "check stock for a product", {"product_id": str}),
        ToolSpec("reserve_inventory", "reserve units of a product", {"product_id": str, "quantity": int}),
        ToolSpec("quote_shipping", "estimate shipping price", {"postal_code": str, "weight": float}),
        ToolSpec("track_shipment", "track parcel by tracking number", {"tracking_no": str}),
        ToolSpec("send_email", "send an email notification", {"to": str, "subject": str, "body": str}),
        ToolSpec("update_customer", "update customer profile", {"customer_id": str, "field": str, "value": str}),
    ]
    return ToolCatalog(tools)
