import pandas as pd

# Read total number of student records
n = int(input().strip())

records = []
for _ in range(n):
    name, marks, attendance = input().strip().split()
    records.append({
        "Name": name,
        "Marks": float(marks),
        "Attendance": float(attendance)
    })

# Store records in a Pandas DataFrame
df = pd.DataFrame(records, columns=["Name", "Marks", "Attendance"])

# Filter eligible students (Marks >= 60 and Attendance >= 75)
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

if eligible.empty:
    print("No Eligible Students")
else:
    # Sort by Marks descending, and by Name alphabetically for ties
    eligible_sorted = eligible.sort_values(
        by=["Marks", "Name"],
        ascending=[False, True]
    ).reset_index(drop=True)

    print("Eligible Students:")
    print(eligible_sorted.to_string(index=False))
    print(f"Total Eligible Count: {len(eligible_sorted)}")
