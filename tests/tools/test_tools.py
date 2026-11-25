from src.tools.wrappers import seller_performance

def test_seller_performance():
    rows = seller_performance.invoke({"limit": 5,"ascending":True})
    assert len(rows) == 5

