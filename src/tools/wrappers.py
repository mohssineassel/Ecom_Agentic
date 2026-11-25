from langchain_core.tools import tool
from src.database.queries import get_seller_performance

@tool
def seller_performance(limit: int = 10, order_by: str = "product_sales",ascending: bool = False) -> list[dict]:
    """Return the top sellers ranked by a metric.
    order_by: one of product_sales (revenue), total_orders, items_sold, freight_sales.
    limit: number of sellers to return (max 50).
    Use for questions about best or worst performing sellers."""
    return get_seller_performance(limit=limit, order_by=order_by,ascending=ascending)