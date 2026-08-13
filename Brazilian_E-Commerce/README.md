# Brazilian E-Commerce Data Pipeline

## Overview

This project focuses on building a data pipeline for the Brazilian E-Commerce dataset.
The main goal of the first stage is to download, organize, load, and store the raw data into a structured SQLite database to prepare it for further analysis and machine learning tasks.

The project follows a modular structure to separate data downloading, loading, database creation, and future ML workflows.

## Project Context

This project was developed as part of the Qafza MLOps Training Track.
It represents a practical task focused on building a data pipeline for the Brazilian E-Commerce dataset.

## Dataset

The project uses the **Brazilian E-Commerce Public Dataset by Olist**.

The dataset contains information about orders, customers, products, sellers, payments, reviews, and geolocation data from an e-commerce platform.

Main entities:

- Customers
- Orders
- Order Items
- Products
- Sellers
- Payments
- Reviews
- Geolocation
- Product Category Translation

---

## Problem Definition

The main objective of this project is to build a machine learning solution that predicts whether an order will be delivered **late or on time**.

The target is determined by comparing:

- `order_delivered_customer_date`
- `order_estimated_delivery_date`

An order is considered:

- **Late** → actual delivery date is later than the estimated delivery date.
- **On-time** → actual delivery date is on or before the estimated delivery date.

Orders without the required delivery dates cannot be assigned a target and will be handled in later data preparation stages.

---

## Database Relationships

The main relationships between the dataset tables are based on the following identifiers:

```text
customers
    |
    | customer_id
    v
orders
    |
    | order_id
    v
order_items
   /       \
  /         \
 /           \
product_id  seller_id
 |            |
 v            v
products     sellers
```
---
## Project Structure

```text
Brazilian_E-Commerce/
│
├── datasets/
│   ├── raw/
│   └── processed/
│
├── database/
│   └── olist.db
│
├── notebooks/
│   ├── 01_EDA.ipynb
│   └── 02_database.ipynb
│
├── src/
|   ├── __init__.py
│   │
│   ├── main.py
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   └── paths.py
│   │
│   ├── data/
│   │   ├── __init__.py
│   │   ├── download_data.py
│   │   ├── data_loader.py
│   │   └── database.py
│   │
│   └── pipelines/
│       └── __init__.py
│
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

---

# Current Pipeline

The current implemented workflow:

```text
Kaggle Dataset
      |
      v
datasets/raw
      |
      v
DataLoader
      |
      v
Pandas DataFrames
      |
      v
SQLite Database
      |
      v
database/olist.db
```

---

# Implemented Components

## Data Download

[download_data.py](src/data/download_data.py)
Responsible for downloading the dataset from Kaggle and storing the raw files inside:

```
datasets/raw/
```

---

## Data Loading

[data_loader.py](src/data/data_loader.py)

The `DataLoader` class:

- Reads CSV files from the raw data directory.
- Automatically generates table names.
- Removes dataset naming patterns.
- Returns a dictionary of pandas DataFrames.

Example:

```python
{
    "customers": DataFrame,
    "orders": DataFrame,
    "products": DataFrame
}
```

---

## Database Creation

[database.py](src/data/database.py)

The `SQLiteDatabase` class converts the loaded DataFrames into SQLite tables.

The generated database:

```
database/olist.db
```

contains the following tables:

- customers
- sellers
- products
- orders
- order_items
- order_payments
- order_reviews
- geolocation
- product_category_name_translation
---
## Database Verification
The SQLite database was verified in [02_database.ipynb](notebooks/02_database.ipynb)

The verification process coverd :
- Checking all database tables.
- Inspecting table schemas.
- Checking row counts.
- Previewing table contents.
- Verifying key columns and their uniqueness.
- Checking relationships using orphan-record queries.
- Testing SQL joins between related tables.
- Inspecting delivery-related fields and the prediction target.
- Considering potential data leakage.
---

# How to Run

## 1. Create Environment

```bash
conda create -n new_env python=3.10
conda activate new_env
```

---

## 2. Install Requirements

```bash
pip install -r requirements.txt
```

---

## 3. Run Data Pipeline

From the project root:

```bash
python -m src.main
```

The pipeline will:

1. Download the dataset (if not available).
2. Load CSV files.
3. Create the SQLite database.

---

# Next Steps

The next stages of the project will include:

- Exploratory Data Analysis (EDA)
- Data Cleaning
- Data Validation
- Feature Engineering
- Machine Learning Modeling
- Model Evaluation
- ML Pipeline Automation

---

# Technologies Used

- Python
- Pandas
- SQLite
- KaggleHub
- Jupyter Notebook
- Conda