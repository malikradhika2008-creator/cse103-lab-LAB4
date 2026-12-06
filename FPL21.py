import pandas as pd

# Read number of records
n = int(input())
records = []

for _ in range(n):
    category, value = input().split()
    records.append({"category": category, "value": value})

df = pd.DataFrame(records)

# Convert value column to numeric (turning 'NA' into NaN)
df["value"] = pd.to_numeric(df["value"], errors="coerce")

# Count how many missing values exist before filling
missing_count = int(df["value"].isna().sum())

# Replace each missing value with the mean of available values in its category
df["value"] = df["value"].fillna(df.groupby("category")["value"].transform("mean"))

# Display number of missing values filled
print(f"Missing Values Filled: {missing_count}")

# Display final average for each category in alphabetical order (2 decimal places)
print("Category Averages:")
category_means = df.groupby("category")["value"].mean().sort_index()
for cat, avg in category_means.items():
    print(f"{cat}: {avg:.2f}")

# Save the cleaned records as cleaned_data.csv
df.to_csv("cleaned_data.csv", index=False)
