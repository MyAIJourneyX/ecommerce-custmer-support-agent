from dataclasses import dataclass

from langchain.tools import ToolRuntime, tool

from app import knowledge, services


@dataclass
class Customer:
    """Comes from authentication, never from the model."""
    customer_id: str


@tool
def search_policies(question: str) -> str:
    """Search store policies on returns, refunds and shipping."""
    return knowledge.search(question)


@tool
def get_order_status(order_id: str, runtime: ToolRuntime[Customer]) -> str:
    """Look up the status and total of the customer's order."""
    return services.order_status(runtime.context.customer_id, order_id)


@tool
def refund_order(order_id: str, runtime: ToolRuntime[Customer]) -> str:
    """Request a full refund. Staff approval is required."""
    return services.refund(runtime.context.customer_id, order_id)


@tool
def create_case(summary: str, runtime: ToolRuntime[Customer]) -> str:
    """Open a support case so a person can help."""
    return services.open_case(runtime.context.customer_id, summary)


TOOLS = [search_policies, get_order_status, refund_order, create_case]
