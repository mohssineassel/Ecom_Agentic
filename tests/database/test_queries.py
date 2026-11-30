from src.database.queries import get_monthly_sales , get_product_performance , get_seller_performance , get_customer_activity , get_payment_analysis , get_delivery_performance , get_review_analysis
def test_get_monthly_sales():
    rows = get_monthly_sales(5,"total_orders")
    assert len(rows) == 5

def test_get_product_performace():
    rows = get_product_performance(10,"total_orders")
    assert len(rows) == 10

def test_get_seller_performance():
    rows = get_seller_performance(10,"product_sales")
    assert len(rows) == 10

def test_get_customer_activity():
    rows = get_customer_activity(6,"product_sales")
    assert len(rows) == 6

def test_get_payment_analysis():
    rows = get_payment_analysis(4,"total_orders")
    assert len(rows) == 4

def test_get_delivery_performance():
    rows = get_delivery_performance(3)
    assert len(rows) == 3

def test_get_review_analysis():
    rows = get_review_analysis(3,"review_score")
    assert len(rows) == 3



