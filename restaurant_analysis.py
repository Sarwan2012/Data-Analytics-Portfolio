# Restaurant Sales & Performance Analytics
# Run from the project root. Requires pandas, numpy, matplotlib, seaborn, openpyxl.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Dataset/restaurant_orders_raw.csv")

# Data quality checks
print("Rows and columns:", df.shape)
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate order IDs:", df["Order_ID"].duplicated().sum())

# Clean data
df = df.drop_duplicates(subset="Order_ID").copy()
df["Customer_Rating"] = df["Customer_Rating"].fillna(df["Customer_Rating"].median())
df["Branch"] = df["Branch"].fillna("Unknown")
df["Payment_Method"] = df["Payment_Method"].fillna("Unknown")
df = df[df["Quantity"] > 0].copy()
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Profit_Estimate_PKR"] = df["Net_Sales_PKR"] - df["Estimated_Cost_PKR"]

completed = df[df["Order_Status"] == "Completed"].copy()

# KPIs
print("Completed order lines:", len(completed))
print("Net revenue (PKR):", round(completed["Net_Sales_PKR"].sum(), 2))
print("Estimated profit (PKR):", round(completed["Profit_Estimate_PKR"].sum(), 2))
print("Average rating:", round(completed["Customer_Rating"].mean(), 2))

# Revenue by category
category_sales = completed.groupby("Category")["Net_Sales_PKR"].sum().sort_values(ascending=False)
print("\nRevenue by category:\n", category_sales)

plt.figure(figsize=(9, 5))
sns.barplot(x=category_sales.values, y=category_sales.index)
plt.title("Restaurant Revenue by Category")
plt.xlabel("Revenue (PKR)")
plt.ylabel("Category")
plt.tight_layout()
plt.show()

# Monthly revenue trend
monthly = completed.groupby(completed["Order_Date"].dt.to_period("M"))["Net_Sales_PKR"].sum()
plt.figure(figsize=(9, 5))
monthly.plot(marker="o")
plt.title("Monthly Net Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (PKR)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()

# Export cleaned data for Power BI
df.to_csv("PowerBI/restaurant_orders_cleaned.csv", index=False)
print("\nCleaned file exported to PowerBI/restaurant_orders_cleaned.csv")
