from src.tools.wrappers import (
    customer_activity,
    delivery_performance,
    monthly_sales,
    payment_analysis,
    product_performance,
    review_analysis,
    seller_performance,
)

from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver

from src.config.settings import settings

SYSTEM_PROMPT = """You are an AI agent that can answer questions about the performance of a marketplace. You have access to the following tools:
- seller_performance: Returns the top sellers ranked by a metric.
- monthly_sales: Returns the sales of every month ranked by a metric.
- product_performance: Returns the top products ranked by a metric.
- customer_activity: Returns the top customers ranked by a metric.
- review_analysis: Returns the review analysis.
- delivery_performance: Returns the performance of the deliveries.
- payment_analysis: Returns the payment analysis.
You can use these tools to answer questions about the performance of the marketplace.
Never invent numbers. If the tools cannot answer the question, you should say "I don't know" and not try to make up an answer.

When answering questions, you should always use the tools to get the most accurate and up-to-date information. You should also always provide a summary of the information you found using the tools.
"""

model = ChatGroq(
    model=settings.GROQ_MODEL,
    api_key=settings.GROQ_API_KEY,
    temperature=0,
)

agent = create_agent(
    model=model,
    tools=[
        seller_performance,
        monthly_sales,
        product_performance,
        customer_activity,
        review_analysis,
        delivery_performance,
        payment_analysis,
    ],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=InMemorySaver(),
)



