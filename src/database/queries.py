from sqlalchemy import text

from src.database.session import SessionLocal


def get_monthly_sales():
    with SessionLocal() as db:
        result = db.execute(
            text("""
                SELECT *
                FROM analytics.vw_monthly_sales
                ORDER BY sales_month
            """)
        )

        return [dict(row) for row in result.mappings().all()]


def get_product_performance():
    with SessionLocal() as db:
        result = db.execute(
            text("""
                SELECT *
                FROM analytics.vw_product_performance
                ORDER BY product_sales DESC
            """)
        )
        return [dict(row) for row in result.mappings().all()]


def get_seller_performance(limit:int, order_by:str, ascending: bool = False):
    limit = max(1, min(limit, 50))
    direction = "ASC" if ascending else "DESC"
    ALLOWED = {"product_sales", "total_orders", "items_sold", "freight_sales"}
    if order_by not in ALLOWED:
         raise ValueError(f"order_by must be one of {ALLOWED}")
    with SessionLocal() as db:
        result = db.execute(
            text(f"""
                SELECT *
                FROM analytics.vw_seller_performance
                ORDER BY {order_by} {direction}
                LIMIT :limit
            """),{"limit" : limit}
        )

        return [dict(row) for row in result.mappings().all()]


def get_customer_activity():
    with SessionLocal() as db:
        result = db.execute(
            text("""
                SELECT *
                FROM analytics.vw_customer_activity
                ORDER BY total_sales DESC
            """)
        )

        return [dict(row) for row in result.mappings().all()]

  
def get_payment_analysis():
    with SessionLocal() as db:
        result = db.execute(
            text("""
                SELECT *
                FROM analytics.vw_payment_analysis
                ORDER BY total_payment_value DESC;
            """)
        )

        return [dict(row) for row in result.mappings().all()]

   
def get_delivery_performance():
    with SessionLocal() as db:
        result = db.execute(
            text("""
                SELECT
                    delivery_status,
                    COUNT(*) AS total_orders,
                    ROUND(AVG(delivery_days)::numeric, 2) AS average_delivery_days
                FROM analytics.vw_delivery_performance
                GROUP BY delivery_status;
            """)
        )

        return [dict(row) for row in result.mappings().all()]


def get_review_analysis():
    with SessionLocal() as db:
        result = db.execute(
            text("""
                SELECT *
                FROM analytics.vw_review_analysis
                ORDER BY review_score;
            """)
        )

        return [dict(row) for row in result.mappings().all()]