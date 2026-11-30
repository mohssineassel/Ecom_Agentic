from langchain_core.tools import tool
from src.database.queries import get_monthly_sales , get_product_performance , get_seller_performance , get_customer_activity , get_payment_analysis , get_delivery_performance , get_review_analysis

@tool
def seller_performance(limit: int = 10, order_by: str = "product_sales",ascending: bool = False) -> list[dict]:
    """Return the top sellers ranked by a metric.
    order_by: one of product_sales (revenue), total_orders, items_sold, freight_sales.
    limit: number of sellers to return (max 50).
    Use for questions about best or worst performing sellers."""
    return get_seller_performance(limit=limit, order_by=order_by,ascending=ascending)

@tool
def monthly_sales(limit: int = 10, order_by: str = "sales_month",ascending: bool = True) -> list[dict]:
    """
    Return the sales of every month ranked by a metric.
    order_by: one of product_sales, total_orders, sales_month, freight_sales and total_sales.
    limit: number of months to return (max 50).
    Use for questions about number of sales of every month.
    """
    return get_monthly_sales(limit=limit, order_by=order_by,ascending=ascending)

@tool
def product_performance(limit: int = 10, order_by: str = "total_orders",ascending: bool = False) -> list[dict]:
    """
    Return the top products ranked by a metric.
    order_by: one of product_sales , total_orders, items_sold, freight_sales.
    limit: number of products to return (max 50).
    Use for questions about best or worst performing products.
    """
    return get_product_performance(limit=limit, order_by=order_by,ascending=ascending)

@tool
def customer_activity(limit: int = 6, order_by: str = "total_orders",ascending: bool = False) -> list[dict]:
    """
    Return the top customers ranked by a metric.
    order_by: one of product_sales , total_orders, first_order_date, freight_sales , last_order_date and total_sales.
    limit: number of products to return (max 50).
    Use for questions about the activity for the customers.
    """
    return get_customer_activity(limit=limit, order_by=order_by,ascending=ascending)

@tool
def review_analysis(limit: int = 6, order_by: str = "review_score",ascending: bool = False) -> list[dict]:
    """
    Return the review analysis.
    order_by: one of review_score , total_reviews, average_score.
    limit: number of reviews to return (max 50).
    Use for questions about the reviews.
    """
    return get_review_analysis(limit=limit, order_by=order_by,ascending=ascending)

@tool
def delivery_performance(limit: int = 6) -> list[dict]:
    """
    Return the performance of the deliveries.
    limit: number of delivery statues to return (max 50).
    Use for questions about the performance of the delivery.
    """
    return get_delivery_performance(limit=limit)

@tool
def payment_analysis(limit: int = 6, order_by: str = "total_payment_records",ascending: bool = False) -> list[dict]:
    """
    Return the payment analysis.
    order_by: one of total_payment_records , total_orders, total_payment_value, average_installments.
    limit: number of orders to return (max 50).
    Use for questions about the payment.
    """
    return get_payment_analysis(limit=limit, order_by=order_by,ascending=ascending)