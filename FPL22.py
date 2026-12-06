import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read number of sales records
n = int(input())
records = []

for _ in range(n):
    label, sales = input().split()
    records.append({"label": label, "sales": float(sales)})

df = pd.DataFrame(records)

# 1. Create a Matplotlib line chart preserving input order
plt.figure(figsize=(8, 5))
plt.plot(df["label"], df["sales"], marker="o", linestyle="-", color="blue")
plt.title("Sales Trend Across Labels")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# 2. Create a Seaborn bar chart preserving input order
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="label", y="sales", order=df["label"])
plt.title("Sales Comparison by Label")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

# Calculate total sales and highest sales record (first record wins on tie)
total_sales = df["sales"].sum()
max_idx = df["sales"].idxmax()
highest_label = df.loc[max_idx, "label"]
highest_sales = df.loc[max_idx, "sales"]

# Display results formatted to two decimal places
print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales: {highest_label} ({highest_sales:.2f})")
