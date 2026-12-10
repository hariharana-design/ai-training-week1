"""
Week 1 - Day 4: Matplotlib charts
Copy the Day 3 employees.csv file into this folder, then run:
    python charts.py

Expected CSV columns: employee ID, department, and salary.
Column names are matched without case sensitivity.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = Path("employees.csv")
OUTPUT_DIR = Path("charts")
OUTPUT_DIR.mkdir(exist_ok=True)

if not DATA_FILE.exists():
    raise FileNotFoundError(
        "employees.csv was not found. Copy the Day 3 employees.csv file "
        "into this folder and run the script again."
    )

df = pd.read_csv(DATA_FILE)
columns = {str(c).strip().lower().replace(" ", "_"): c for c in df.columns}

def find_column(*names):
    for name in names:
        key = name.lower().replace(" ", "_")
        if key in columns:
            return columns[key]
    raise ValueError(
        f"Missing expected column. Available columns: {', '.join(map(str, df.columns))}"
    )

id_col = find_column("id", "employee_id", "employeeid")
department_col = find_column("department", "dept")
salary_col = find_column("salary", "monthly_salary")

df[salary_col] = pd.to_numeric(df[salary_col], errors="coerce")
df = df.dropna(subset=[id_col, department_col, salary_col])

# 1. Average salary by department
average_salary = df.groupby(department_col)[salary_col].mean().sort_values()
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(average_salary.index.astype(str), average_salary.values)
ax.set(title="Average Salary by Department", xlabel="Department", ylabel="Average Salary")
ax.bar_label(bars, fmt="%.0f", padding=3)
plt.xticks(rotation=25, ha="right")
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "average_salary_by_department.png", dpi=150)
plt.close(fig)

# 2. Salary distribution using 5 bins
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df[salary_col], bins=5, edgecolor="black")
ax.set(title="Salary Distribution", xlabel="Salary", ylabel="Number of Employees")
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "salary_histogram.png", dpi=150)
plt.close(fig)

# 3. Employee ID vs salary, with a different colour for each department
fig, ax = plt.subplots(figsize=(9, 5))
for department, group in df.groupby(department_col):
    ax.scatter(group[id_col], group[salary_col], label=str(department), alpha=0.8)
ax.set(title="Employee ID vs Salary by Department", xlabel="Employee ID", ylabel="Salary")
ax.legend(title="Department")
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "employee_id_vs_salary.png", dpi=150)
plt.close(fig)

# 4. Monthly sales from January to June
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(months, sales, marker="o", linewidth=2)
ax.set(title="Monthly Sales (January to June)", xlabel="Month", ylabel="Sales")
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig(OUTPUT_DIR / "monthly_sales.png", dpi=150)
plt.close(fig)

print("Done! Four chart images have been saved in the charts folder.")
