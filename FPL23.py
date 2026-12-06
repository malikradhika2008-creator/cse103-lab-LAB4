import pandas as pd

# Read number of students
n = int(input())
records = []

for _ in range(n):
    parts = input().split()
    name = parts[0]
    mark1 = float(parts[1]) if '.' in parts[1] else int(parts[1])
    mark2 = float(parts[2]) if '.' in parts[2] else int(parts[2])
    mark3 = float(parts[3]) if '.' in parts[3] else int(parts[3])
    attendance = float(parts[4]) if '.' in parts[4] else int(parts[4])
    records.append({
        "name": name,
        "mark1": mark1,
        "mark2": mark2,
        "mark3": mark3,
        "attendance": attendance
    })

df = pd.DataFrame(records)

# Calculate unrounded average for each student
df["average"] = df[["mark1", "mark2", "mark3"]].mean(axis=1)

# Determine Pass/Fail (every mark >= 40 and attendance >= 75)
passed_mask = (
    (df["mark1"] >= 40) &
    (df["mark2"] >= 40) &
    (df["mark3"] >= 40) &
    (df["attendance"] >= 75)
)
df["result"] = passed_mask.map({True: "Pass", False: "Fail"})

# Calculate class average and identify topper (first student wins on tie)
class_avg = df["average"].mean()
top_idx = df["average"].idxmax()
topper_name = df.loc[top_idx, "name"]
topper_avg = df.loc[top_idx, "average"]

# Count passed students and get failed student names in original input order
pass_count = int(passed_mask.sum())
failed_names = df.loc[~passed_mask, "name"].tolist()
failed_str = ", ".join(failed_names) if failed_names else "None"

# Display formatted results
print(f"Class Average: {class_avg:.2f}")
print(f"Highest Average: {topper_name} ({topper_avg:.2f})")
print(f"Students Passed: {pass_count}")
print(f"Failed Students: {failed_str}")

# Save full report with averages rounded to 2 decimal places in CSV
report_df = df.copy()
report_df["average"] = report_df["average"].round(2)
report_df.to_csv("student_report.csv", index=False)
