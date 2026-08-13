import sqlite3
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# ---------------------------------------------------------
# Step 1: SQL Database Se Data Connect Aur Load Karna
# ---------------------------------------------------------
conn = sqlite3.connect("supermarket.db")

# Load schema script if database is empty
with open("schema.sql", "r") as f:
  schema_script = f.read()

conn.executescript(schema_script)

# SQL Query using JOIN to fetch aggregated sales data
query = """
SELECT 
    s.transaction_id, 
    s.product_name, 
    c.category_name, 
    s.price, 
    s.quantity_sold, 
    s.sale_date
FROM sales s
JOIN categories c ON s.category_id = c.category_id;
"""

df = pd.read_sql_query(query, conn)

# ---------------------------------------------------------
# Step 2: Data Cleaning & Analysis (Pandas & NumPy)
# ---------------------------------------------------------
# Calculate Total Revenue per product using NumPy vectorization
df["Total_Revenue"] = np.multiply(df["price"], df["quantity_sold"])

# Category-wise sales aggregation
category_sales = (
    df.groupby("category_name")["Total_Revenue"]
    .sum()
    .reset_index()
    .sort_values(by="Total_Revenue", ascending=False)
)

print("--- Category Revenue Summary ---")
print(category_sales)

# ---------------------------------------------------------
# Step 3: Data Visualizations (Seaborn & Matplotlib)
# ---------------------------------------------------------
sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 5))

# Plot 1: Revenue by Category
plt.subplot(1, 2, 1)
sns.barplot(
    data=category_sales, x="category_name", y="Total_Revenue", palette="Blues_d"
)
plt.title("Total Revenue by Product Category", fontweight="bold")
plt.xlabel("Category")
plt.ylabel("Revenue (₹)")

# Plot 2: Price vs Quantity Sold Scatter Plot
plt.subplot(1, 2, 2)
sns.scatterplot(
    data=df,
    x="price",
    y="quantity_sold",
    hue="category_name",
    s=100,
    style="category_name",
)
plt.title("Product Price vs Quantity Sold", fontweight="bold")
plt.xlabel("Unit Price (₹)")
plt.ylabel("Quantity Sold")

plt.tight_layout()
plt.savefig("sales_summary_chart.png")
print("\nChart saved successfully as 'sales_summary_chart.png'")

conn.close()
