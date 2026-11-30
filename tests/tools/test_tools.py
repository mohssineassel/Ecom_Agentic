import pytest

from src.tools.wrappers import (
    customer_activity,
    delivery_performance,
    monthly_sales,
    payment_analysis,
    product_performance,
    review_analysis,
    seller_performance,
)

ALL_TOOLS = [
    seller_performance,
    monthly_sales,
    product_performance,
    customer_activity,
    review_analysis,
    delivery_performance,
    payment_analysis,
]

SORTABLE_TOOLS = [
    (seller_performance, "product_sales"),
    (monthly_sales, "total_orders"),
    (product_performance, "total_orders"),
    (customer_activity, "total_sales"),
    (review_analysis, "total_reviews"),
    (payment_analysis, "total_payment_value"),
]


@pytest.mark.parametrize("tool", ALL_TOOLS, ids=lambda t: t.name)
def test_tool_works_with_defaults(tool):
    rows = tool.invoke({})
    assert isinstance(rows, list)
    assert len(rows) > 0
    assert all(isinstance(row, dict) for row in rows)


@pytest.mark.parametrize("tool", ALL_TOOLS, ids=lambda t: t.name)
def test_tool_respects_limit(tool):
    rows = tool.invoke({"limit": 2})
    assert len(rows) == 2


@pytest.mark.parametrize("tool", ALL_TOOLS, ids=lambda t: t.name)
def test_tool_caps_limit_at_50(tool):
    rows = tool.invoke({"limit": 1000})
    assert len(rows) <= 50


@pytest.mark.parametrize("tool", ALL_TOOLS, ids=lambda t: t.name)
def test_tool_raises_limit_to_at_least_1(tool):
    rows = tool.invoke({"limit": 0})
    assert len(rows) == 1


@pytest.mark.parametrize("tool, column", SORTABLE_TOOLS, ids=lambda x: getattr(x, "name", x))
def test_tool_sorts_descending(tool, column):
    rows = tool.invoke({"limit": 5, "order_by": column, "ascending": False})
    values = [row[column] for row in rows]
    assert values == sorted(values, reverse=True)


@pytest.mark.parametrize("tool, column", SORTABLE_TOOLS, ids=lambda x: getattr(x, "name", x))
def test_tool_sorts_ascending(tool, column):
    rows = tool.invoke({"limit": 5, "order_by": column, "ascending": True})
    values = [row[column] for row in rows]
    assert values == sorted(values)


@pytest.mark.parametrize("tool, _", SORTABLE_TOOLS, ids=lambda x: getattr(x, "name", x))
def test_tool_rejects_unknown_order_by(tool, _):
    with pytest.raises(ValueError):
        tool.invoke({"order_by": "1; DROP TABLE analytics.fact_orders"})


def test_delivery_performance_returns_each_status_once():
    rows = delivery_performance.invoke({})
    statuses = [row["delivery_status"] for row in rows]
    assert len(statuses) == len(set(statuses))
    assert {"Late", "On time"} <= set(statuses)
