import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
data_path = Path("data")
reports_path = Path("reports")
reports_path.mkdir(exist_ok=True)

# Create dirty employee dataset
dirty_data = {
    "id": [1, 2, 3, 4, 5, 6, 7, 8, 3],
    "name": ["Arun", "Priya", "Rahul", "Divya", "Karthik",
             "Meena", "Suresh", "Anitha", "Rahul"],
    "department": ["Sales", "HR", "IT", "IT", "Finance",
                   "Sales", "IT", "HR", "IT"],
    "salary": [30000, None, 60000, 75000, 90000,
               None, 68000, 48000, 60000],
    "city": ["Chennai", "Chennai", "Bangalore", "Chennai",
             "Mumbai", "Bangalore", "Chennai", "Mumbai", "Bangalore"]
}

dirty_df = pd.DataFrame(dirty_data)
dirty_df.to_csv(data_path / "employees_raw_dirty.csv", index=False)

# Load and clean data
df = pd.read_csv(data_path / "employees_raw_dirty.csv")

print("Missing salaries:", df["salary"].isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()
median_salary = df["salary"].median()
df["salary"] = df["salary"].fillna(median_salary)

print("Median salary:", median_salary)
print("\nCleaned data:")
print(df)

# Department aggregation
summary = df.groupby("department").agg(
    employee_count=("id", "count"),
    average_salary=("salary", "mean"),
    total_salary=("salary", "sum")
)

print("\nDepartment summary:")
print(summary)

# Create department dataset
departments = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Legal"],
    "manager": ["Meena", "Priya", "Suresh", "Karthik", "Anitha"]
})

departments.to_csv(data_path / "departments.csv", index=False)

# Merge examples
inner = pd.merge(df, departments, on="department", how="inner")
left = pd.merge(df, departments, on="department", how="left")
outer = pd.merge(df, departments, on="department", how="outer")

print("\nInner join rows:", len(inner))
print("Left join rows:", len(left))
print("Outer join rows:", len(outer))

print("\nDepartments without employees:")
print(departments[~departments["department"].isin(df["department"])])

# Chart 1: Bar chart
summary["employee_count"].plot(kind="bar", title="Employees by Department")
plt.xlabel("Department")
plt.ylabel("Employee Count")
plt.tight_layout()
plt.savefig(reports_path / "bar_chart.png")
plt.close()

# Chart 2: Histogram
df["salary"].plot(kind="hist", title="Salary Distribution", bins=5)
plt.xlabel("Salary")
plt.tight_layout()
plt.savefig(reports_path / "histogram.png")
plt.close()

# Chart 3: Scatter plot
plt.scatter(df["salary"], df["id"], label="Employees")
plt.title("Salary vs Employee ID")
plt.xlabel("Salary")
plt.ylabel("Employee ID")
plt.legend()
plt.tight_layout()
plt.savefig(reports_path / "scatter_plot.png")
plt.close()

# Chart 4: Line chart
summary["average_salary"].plot(kind="line", marker="o",
                               title="Average Salary by Department",
                               label="Average Salary")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig(reports_path / "line_chart.png")
plt.close()

print("\nAll 4 charts saved in reports folder.")
