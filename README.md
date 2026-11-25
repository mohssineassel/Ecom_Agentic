# Ecom-Agentic — Agentic Business Intelligence & Predictive Analytics

**An AI-powered business intelligence platform built on e-commerce data, designed to evolve into an agentic analytics system.**


## Overview

Ecom-Agentic aims to help business users investigate business performance using natural language.

The long-term goal is to allow users to ask questions such as:

- Why did sales decrease during a particular month?
- Which sellers generate the most sales?
- How is delivery performance evolving?
- What factors might explain a change in customer activity?
- What could sales look like next month?

The platform will combine database querying, analytical reasoning, and predictive models to generate evidence-based answers.


## Architecture

```text
Olist E-commerce Dataset
          |
          v
   PostgreSQL Database
          |
     +----+----+
     |         |
    raw     analytics
               |
        Analytical Views
               |
        SQLAlchemy Layer
               |
         Database Tools
               |
       LangChain Integration
               |
       Future Agentic Workflow
               |
       Business Insights
```

## Technology Stack

| Area | Technologies |
|---|---|
| Language | Python |
| Database | PostgreSQL 17 |
| Database infrastructure | Docker, Docker Compose |
| Database access | SQLAlchemy, Psycopg |
| Configuration | Pydantic Settings |
| AI integration | LangChain |
| Agent orchestration | LangGraph |
| Data processing | Pandas |
| Testing | Pytest |
| Package management | uv |

## Dataset

This project uses the Brazilian E-Commerce Public Dataset by Olist.

The dataset contains information about:

- Customers
- Orders
- Products
- Sellers
- Order items
- Payments
- Reviews
- Geolocation
- Product category translations

Source: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

## Database Design

The database separates source data from analytical structures.

### Raw schema

Contains the original imported Olist dataset tables.

### Analytics schema

Contains four fact tables:

- `fact_orders`
- `fact_order_items`
- `fact_payments`
- `fact_reviews`

And four dimension tables:

- `dim_customers`
- `dim_products`
- `dim_sellers`
- `dim_date`

### Analytical views

The project currently includes:

- `vw_monthly_sales`
- `vw_product_performance`
- `vw_seller_performance`
- `vw_customer_activity`
- `vw_payment_analysis`
- `vw_delivery_performance`
- `vw_review_analysis`

These views provide reusable business-level queries for the application.


## Getting Started

### Prerequisites

- Python 3.14 or compatible with the project's configured Python requirement
- Docker Desktop
- uv

### 1. Clone the repository

```bash
git clone https://github.com/mohssineassel/Ecom_Agentic.git
cd Ecom_Agentic
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Copy `.env.example` to `.env` and configure:

```env
POSTGRES_DB=ecom_agentic
POSTGRES_USER=your_database_user
POSTGRES_PASSWORD=your_secure_password
DATABASE_URL=postgresql+psycopg://your_database_user:your_secure_password@localhost:5432/ecom_agentic
```

Use your own credentials.

### 4. Start PostgreSQL

```bash
docker compose up -d
```

### 5. Run the current test

```bash
uv run pytest
```

The database must be initialized and populated before running database-dependent tests.





