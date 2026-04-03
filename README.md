# Bank Analytics Data Platform

## Overview

This project simulates a real-world Data Engineering pipeline for a banking environment.
It generates, processes, models, and visualizes transactional data to support business insights.
The solution demonstrates end-to-end capabilities including ETL, data modeling, data quality, and BI reporting.

------------------------------------------------------------------------

## Architecture

The pipeline follows a layered architecture:

1.  **Data Generation**
    -   Synthetic transactions using Faker
    -   Simulates real banking operations
2.  **Data Quality**
    -   Validation rules
    -   Invalid data filtering
3.  **Data Modeling**
    -   Star Schema:
        -   Fact: transactions
        -   Dimensions: date, account, transaction type
4.  **Analytics**
    -   KPI calculations
    -   Aggregations
5.  **Visualization**
    -   Power BI dashboard

------------------------------------------------------------------------

## Project Structure

    bank-analytics-dataplatform/
    │
    ├── data/
    │   ├── raw/
    │   ├── clean/
    │   └── business/
    │
    ├── src/
    │   ├── data_generation/
    │   ├── data_quality/
    │   ├── modeling/
    │   ├── transformation/
    │   └── utils/
    │
    ├── dashboards/
    ├── notebooks/
    ├── logs/
    ├── main.py
    ├── requirements.txt
    └── README.md

------------------------------------------------------------------------

## Technologies Used

-   Python
-   Pandas
-   Faker
-   Power BI
-   SQL concepts (star schema)
-   Git / GitHub

------------------------------------------------------------------------

## Data Model

### Fact Table

-   fact_transactions
    -   transaction_id
    -   account_id
    -   timestamp
    -   date
    -   amount
    -   description
    -   status

### Dimension Tables

-   dim_date
-   dim_account
-   dim_transaction_type

------------------------------------------------------------------------

## KPIs

-   Total Income
-   Total Expense
-   Balance
-   Total Transactions

------------------------------------------------------------------------

## Dashboard

The Power BI dashboard includes:

-   KPI cards
-   Income vs Expenses comparison
-   Transaction trend over time
-   Transactions by type
-   Top accounts by transaction volume

------------------------------------------------------------------------

## Dashboard Preview

The Power BI dashboard is available in:
/dashboards/bank_analytics_dashboard.pbix
![Dashboard](dashboards/images/dashboard.png)

------------------------------------------------------------------------

## Key Learnings

-   Building ETL pipelines
-   Handling data quality issues
-   Designing star schema models
-   Managing date dimensions correctly
-   Integrating Python with Power BI
-   Troubleshooting data relationships

------------------------------------------------------------------------

## How to Run

1.  Create virtual environment
    python -m venv venv
    source venv/Scripts/activate

2.  Install dependencies
    pip install -r requirements.txt

3.  Run pipeline
    python main.py

4.  Open Power BI and refresh data

------------------------------------------------------------------------

## Author

Edison Gomez MSc.
Senior Software Engineer | Data Engineering

------------------------------------------------------------------------

## Future Improvements

-   Add incremental loads
-   Implement logging framework
-   Integrate cloud storage (Azure / AWS)
-   Use PySpark for scalability
