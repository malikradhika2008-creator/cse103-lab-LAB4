import pandas as pd

# Read number of students
n = int(input())
records = []

# Read each student record: name, marks, attendance
for _ in range(n):
    parts = input().split()
    name = parts[0]
    marks = float(parts[1]) if '.' in parts[1] else int(parts[1])
    attendance = float(parts[2]) if '.' in parts[2] else int(parts[2])
    records.append({"name": name, "marks": marks, "attendance": attendance})

# Store in a Pandas DataFrame
df = pd.DataFrame(records)

# Filter eligible students (marks >= 60 and attendance >= 75)
eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)]

if eligible.empty:
    print("No Eligible Students")
else:
    # Sort by marks descending, then name alphabetically ascending
    eligible_sorted = eligible.sort_values(
        by=["marks", "name"], ascending=[False, True]
    )
    print(eligible_sorted.to_string(index=False))
    print(f"Total Eligible Count: {len(eligible_sorted)}")
