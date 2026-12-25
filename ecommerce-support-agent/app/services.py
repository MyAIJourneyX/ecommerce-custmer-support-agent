"""Business rules. Replace the in-memory data with real integrations."""
import logging
import uuid

from app.config import MAX_REFUND

log = logging.getLogger("support")


def sample_orders():
    return {
        "A100": {"customer": "cust-1", "status": "delivered", "total": 80.0, "refunded": False},
        "A200": {"customer": "cust-2", "status": "processing", "total": 450.0, "refunded": False},
        "A300": {"customer": "cust-1", "status": "delivered", "total": 350.0, "refunded": False},
    }


ORDERS = sample_orders()  # TODO: PostgreSQL / ERP


def find_order(customer_id, order_id):
    order = ORDERS.get(order_id.strip().upper())
    return order if order and order["customer"] == customer_id else None


def order_status(customer_id, order_id):
    order = find_order(customer_id, order_id)
    if not order:
        return "No such order on this account."
    return f"Order {order_id.upper()}: {order['status']}, total ${order['total']:.2f}"


def refund(customer_id, order_id):
    order = find_order(customer_id, order_id)
    if not order:
        return "No such order on this account."
    if order["refunded"]:
        return "This order has already been refunded."
    if order["total"] > MAX_REFUND:
        return "This is over the refund limit. Open a support case."
    order["refunded"] = True  # TODO: Stripe refund with an idempotency key
    log.info("refund order=%s amount=%.2f", order_id, order["total"])
    return f"Refund of ${order['total']:.2f} submitted."


def open_case(customer_id, summary):
    case_id = uuid.uuid4().hex[:8]  # TODO: create a Salesforce Case with the summary
    log.info("case=%s customer=%s", case_id, customer_id)
    return f"Case {case_id} opened. A person will follow up."
