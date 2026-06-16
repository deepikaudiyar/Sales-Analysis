import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales.data.csv")

# Display first rows
print("Dataset Preview:")
print(df.head())

# Create Revenue Column
df["Revenue"] = df["Quantity"] * df["Price"]

# Convert Order_Date to datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Extract Month
df["Month"] = df["Order_Date"].dt.month_name()

# -----------------------------
# KPI Calculations
# -----------------------------

total_revenue = df["Revenue"].sum()
average_order_value = df["Revenue"].mean()
top_region = df.groupby("Region")["Revenue"].sum().idxmax()
top_product = df.groupby("Product")["Revenue"].sum().idxmax()

print("\n--- KPI RESULTS ---")
print(f"Total Revenue: ₹{total_revenue}")
print(f"Average Order Value: ₹{average_order_value:.2f}")
print(f"Top Region: {top_region}")
print(f"Top Product: {top_product}")

# -----------------------------
# Monthly Sales Trend
# -----------------------------

monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(8,5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.savefig("monthly_sales_trend.png")
plt.show()

# -----------------------------
# Top Products
# -----------------------------

top_products = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)

plt.figure(figsize=(10,5))
top_products.plot(kind="bar")
plt.title("Top Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.savefig("top_products.png")
plt.show()

# -----------------------------
# Regional Sales
# -----------------------------

regional_sales = df.groupby("Region")["Revenue"].sum()

plt.figure(figsize=(6,6))
regional_sales.plot(kind="pie", autopct='%1.1f%%')
plt.title("Regional Revenue Share")
plt.ylabel("")
plt.savefig("regional_sales.png")
plt.show()

# -----------------------------
# Category Analysis
# -----------------------------

category_sales = df.groupby("Category")["Revenue"].sum()

plt.figure(figsize=(7,5))
category_sales.plot(kind="bar")
plt.title("Category Wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.savefig("category_sales.png")
plt.show()

# -----------------------------
# Recommendations
# -----------------------------

print("\n--- BUSINESS RECOMMENDATIONS ---")
print("1. Focus more on high revenue products like Laptops and Phones.")
print("2. Increase marketing in top-performing regions.")
print("3. Improve inventory for Electronics category.")
print("4. Introduce discounts on low-performing products.")

# -----------------------------
# Export Summary
# -----------------------------

summary = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Average Order Value",
        "Top Region",
        "Top Product"
    ],
    "Value": [
        total_revenue,
        average_order_value,
        top_region,
        top_product
    ]
})

summary.to_csv("sales_summary.csv", index=False)

print("\nSummary file exported successfully!")