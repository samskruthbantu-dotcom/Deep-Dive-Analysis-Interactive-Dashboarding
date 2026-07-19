"""
Data Cleaning Pipeline — E-Commerce Analytics
Output: cleaneddata.csv ready for analysis and dashboard import
"""

import pandas as pd
import numpy as np
from datetime import datetime

# Load raw files
orders = pd.read_csv("data/raw/orders.csv")
customers = pd.read_csv("data/raw/customers.csv")
products = pd.read_csv("data/raw/products.csv")
returns = pd.read_csv("data/raw/returns.csv")

# Standardize column names
for df in [orders, customers, products, returns]:
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Drop exact duplicates
orders.drop_duplicates(inplace=True)
customers.drop_duplicates(subset=["customer_id"], inplace=True)

# Handle nulls
orders["discount"].fillna(0, inplace=True)
orders["coupon_code"].fillna("NONE", inplace=True)
customers["phone"].fillna("UNKNOWN", inplace=True)

# Type conversions
orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
customers["signup_date"] = pd.to_datetime(customers["signup_date"], errors="coerce")
orders["quantity"] = orders["quantity"].astype(int)
orders["unit_price"] = orders["unit_price"].astype(float)

# Derived columns
orders["revenue"] = orders["quantity"] * orders["unit_price"] * (1 - orders["discount"])
orders["year_month"] = orders["order_date"].dt.to_period("M").astype(str)

# Flag returned orders
orders["returned"] = orders["order_id"].isin(returns["order_id"]).astype(int)
orders.loc[orders["returned"] == 1, "revenue"] = 0  # Net revenue excludes returns

# Merge customer attributes
df = orders.merge(customers, on="customer_id", how="left")
df = df.merge(products, on="product_id", how="left")

# Cohort assignment: first purchase month per customer
first_purchase = df.groupby("customer_id")["order_date"].min().reset_index()
first_purchase.columns = ["customer_id", "first_purchase_date"]
first_purchase["cohort_month"] = first_purchase["first_purchase_date"].dt.to_period("M").astype(str)
df = df.merge(first_purchase[["customer_id", "cohort_month"]], on="customer_id", how="left")

# Recency & frequency features for RFM
snapshot_date = df["order_date"].max() + pd.Timedelta(days=1)
rfm = df.groupby("customer_id").agg(
    recency=("order_date", lambda x: (snapshot_date - x.max()).days),
    frequency=("order_id", "nunique"),
    monetary=("revenue", "sum")
).reset_index()

# Quartile scoring (1-4)
for col in ["recency", "frequency", "monetary"]:
    rfm[f"{col}_score"] = pd.qcut(rfm[col], 4, labels=[1,2,3,4] if col=="recency" else [4,3,2,1])

rfm["rfm_segment"] = rfm["recency_score"].astype(str) + rfm["frequency_score"].astype(str) + rfm["monetary_score"].astype(str)
rfm["customer_tier"] = rfm.apply(lambda x: 
    "Champions" if x["rfm_segment"] in ["444","443","434"] else
    "At Risk" if int(x["recency_score"]) >= 3 else
    "Loyal" if int(x["frequency_score"]) >= 3 else
    "New" if int(x["recency_score"]) == 1 else
    "Regular", axis=1)

df = df.merge(rfm[["customer_id", "customer_tier"]], on="customer_id", how="left")

# Export
df.to_csv("data/processed/cleaneddata.csv", index=False)
print(f"Cleaned data exported: {len(df):,} rows, {df.shape[1]} columns")
