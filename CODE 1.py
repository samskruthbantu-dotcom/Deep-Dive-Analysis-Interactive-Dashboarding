import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../data/processed/cleaneddata.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Cohort table
def get_period(x): return x.dt.to_period("M")

df["order_period"] = get_period(df["order_date"])
df["period_number"] = (df["order_period"] - df["cohort_month"].astype(str).apply(pd.Period)).apply(attrgetter("n"))

cohort_data = df.groupby(["cohort_month", "period_number"])["customer_id"].nunique().reset_index()
cohort_counts = cohort_data.pivot(index="cohort_month", columns="period_number", values="customer_id")
cohort_sizes = cohort_counts.iloc[:, 0]
retention = cohort_counts.divide(cohort_sizes, axis=0)

plt.figure(figsize=(12, 6))
sns.heatmap(retention, annot=True, fmt=".0%", cmap="YlGnBu")
plt.title("Cohort Retention Heatmap")
plt.ylabel("Cohort Month")
plt.show()
