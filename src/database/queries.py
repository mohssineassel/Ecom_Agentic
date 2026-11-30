from sqlalchemy import text

from src.database.session import SessionLocal


def get_monthly_sales(limit:int, order_by:str, ascending: bool = False):
    limit = max(1, min(limit, 50))
    direction = "ASC" if ascending else "DESC"
    ALLOWED = {"sales_month", "total_orders", "product_sales", "freight_sales","total_sales"}
    if order_by not in ALLOWED:
        raise ValueError(f"order_by must be one of {ALLOWED}")
    with SessionLocal() as db:
        result = db.execute(
            text(f"""
                SELECT *
                FROM analytics.vw_monthly_sales
                ORDER BY {order_by} {direction}
                LIMIT :limit
            """),{"limit" : limit}
        )

        return [dict(row) for row in result.mappings().all()]


def get_product_performance(limit:int, order_by:str, ascending: bool = False):
    limit = max(1, min(limit, 50))
    direction = "ASC" if ascending else "DESC"
    ALLOWED = {"product_sales", "total_orders", "items_sold", "freight_sales"}
    if order_by not in ALLOWED:
        raise ValueError(f"order_by must be one of {ALLOWED}")
    with SessionLocal() as db:
        result = db.execute(
            text(f"""
                SELECT *
                FROM analytics.vw_product_performance
                ORDER BY {order_by} {direction}
                LIMIT :limit
            """),{"limit" : limit}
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


def get_customer_activity(limit:int, order_by:str, ascending: bool = False):
    limit = max(1, min(limit, 50))
    direction = "ASC" if ascending else "DESC"
    ALLOWED = {"first_order_date", "total_orders", "product_sales", "freight_sales","last_order_date" , "total_sales"}
    if order_by not in ALLOWED:
            raise ValueError(f"order_by must be one of {ALLOWED}")
    with SessionLocal() as db:
        result = db.execute(
            text(f"""
                SELECT *
                FROM analytics.vw_customer_activity
                ORDER BY {order_by} {direction}
                LIMIT :limit
            """),{"limit" : limit}
        )
        return [dict(row) for row in result.mappings().all()]

  
def get_payment_analysis(limit:int, order_by:str, ascending: bool = False):
    limit = max(1, min(limit, 50))
    direction = "ASC" if ascending else "DESC"
    ALLOWED = {"total_payment_records", "total_orders", "total_payment_value", "average_installments"}
    if order_by not in ALLOWED:
        raise ValueError(f"order_by must be one of {ALLOWED}")
    with SessionLocal() as db:
        result = db.execute(
            text(f"""
                SELECT *
                FROM analytics.vw_payment_analysis
                ORDER BY {order_by} {direction}
                LIMIT :limit
            """),{"limit" : limit}
        )

        return [dict(row) for row in result.mappings().all()]

   
def get_delivery_performance(limit:int):
    limit = max(1, min(limit, 50))
    with SessionLocal() as db:
        result = db.execute(
            text("""
                SELECT
                    delivery_status,
                    COUNT(*) AS total_orders,
                    ROUND(AVG(delivery_days)::numeric, 2) AS average_delivery_days
                FROM analytics.vw_delivery_performance
                GROUP BY delivery_status
                LIMIT :limit
            """),{"limit" : limit}
        )
        return [dict(row) for row in result.mappings().all()]


def get_review_analysis(limit:int, order_by:str, ascending: bool = False):
    limit = max(1, min(limit, 50))
    direction = "ASC" if ascending else "DESC"
    ALLOWED = {"review_score", "total_reviews", "average_score"}
    if order_by not in ALLOWED:
        raise ValueError(f"order_by must be one of {ALLOWED}")
    with SessionLocal() as db:
        result = db.execute(
            text(f"""
                SELECT *
                FROM analytics.vw_review_analysis
                ORDER BY {order_by} {direction}
                LIMIT :limit;
            """),{"limit" : limit}
        )

        return [dict(row) for row in result.mappings().all()]