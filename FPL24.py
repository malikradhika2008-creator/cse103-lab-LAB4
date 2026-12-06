import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read number of sales records
n = int(input())
records = []

for _ in range(n):
    parts = input().split()
    product = parts[0]
    category = parts[1]
    quantity = int(parts[2])
    unit_price = float(parts[3])
    records.append({
        "product": product,
        "category": category,
        "quantity": quantity,
        "unit_price": unit_price
    })

df = pd.DataFrame(records)

# Calculate revenue for each record
df["revenue"] = df["quantity"] * df["unit_price"]

# Total revenue
total_revenue = df["revenue"].sum()

# Group by product and identify highest total revenue (alphabetical tie-breaker)
prod_rev = df.groupby("product")["revenue"].sum().reset_index()
prod_rev_sorted = prod_rev.sort_values(by=["revenue", "product"], ascending=[False, True])
top_product = prod_rev_sorted.iloc[0]["product"]
top_product_rev = prod_rev_sorted.iloc[0]["revenue"]

# Category-wise revenue in alphabetical category order
cat_rev = df.groupby("category", as_index=False)["revenue"].sum().sort_values(by="category", ascending=True)

# Display results formatted to two decimal places
print(f"Total Revenue: {total_revenue:.2f}")
print(f"Highest Revenue Product: {top_product} ({top_product_rev:.2f})")
print("Category Revenue:")
for _, row in cat_rev.iterrows():
    print(f"{row['category']}: {row['revenue']:.2f}")

# Save category summary as category_report.csv
cat_report = cat_rev.copy()
cat_report["revenue"] = cat_report["revenue"].round(2)
cat_report.to_csv("category_report.csv", index=False)

# Create Seaborn bar chart of category revenue and save as category_sales.png
plt.figure(figsize=(8, 5))
sns.barplot(data=cat_rev, x="category", y="revenue")
plt.title("Category-wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()
