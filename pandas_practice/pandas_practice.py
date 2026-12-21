import pandas as pd
import numpy as np

print("1. PANDAS BASICS")

# Series & DataFrame
s = pd.Series([10, 20, 30, 40], index=["a", "b", "c", "d"])
print("\n--- Series ---")
print(s)

simple_df = pd.DataFrame({
    "product": ["Apple", "Banana", "Cherry"],
    "price": [1.2, 0.5, 2.5],
    "qty": [10, 25, 15]
})
print("\n--- Simple DataFrame ---")
print(simple_df)

# Reading from CSV
df = pd.read_csv("employees.csv")

# Writing to CSV, Excel, and JSON
df.to_csv("output_employees.csv", index=False)
df.to_json("output_employees.json", orient="records", indent=2)
# Uncomment the line below if openpyxl is installed:
# df.to_excel("output_employees.xlsx", index=False)

# Inspecting Data
print("\n--- head() ---")
print(df.head(3))

print("\n--- tail() ---")
print(df.tail(2))

print("\n--- shape, columns, dtypes ---")
print("Shape:", df.shape)
print("Columns:", list(df.columns))
print("Dtypes:\n", df.dtypes)

print("\n--- info() ---")
df.info()

print("\n--- describe() ---")
print(df.describe())

print("2. SELECTION & FILTERING")

# Selecting columns
print("\n--- Single column ---")
print(df["name"].head(3))

print("\n--- Multiple columns ---")
print(df[["name", "dept", "salary"]].head(3))

# loc (label-based) and iloc (position-based)
print("\n--- loc (rows 0 to 2, specific columns) ---")
print(df.loc[0:2, ["name", "dept"]])

print("\n--- iloc (first 3 rows, first 3 columns) ---")
print(df.iloc[0:3, 0:3])

# Boolean conditions
it_high_earners = df[(df["dept"] == "IT") & (df["salary"] > 76000)]
print("\n--- Boolean Filter (IT & salary > 76000) ---")
print(it_high_earners)

# query()
print("\n--- query() (dept == 'HR' or salary > 85000) ---")
print(df.query("dept == 'HR' or salary > 85000"))

# Dropping columns and rows
df_dropped = df.drop(columns=["rating"])
df_dropped_row = df.drop(index=0)
print("\n--- After dropping 'rating' column ---")
print(df_dropped.head(2))


print("\n" + "=" * 50)
print("3. MISSING DATA & CLEANING")
print("=" * 50)

# Detecting nulls
print("\n--- Null counts (isna().sum()) ---")
print(df.isna().sum())

# Handling duplicates
print("\nDuplicate rows count:", df.duplicated().sum())
df = df.drop_duplicates().copy()

# Filling missing values (fillna)
df["salary"] = df["salary"].fillna(df["salary"].median())
df["city"] = df["city"].fillna("Unknown")
df["rating"] = df["rating"].fillna(df["rating"].mean().round(1))

# Example of dropna (on a copy so we keep our rows)
df_no_nulls_example = pd.read_csv("employees.csv").dropna()
print("Rows left after dropna() on raw CSV:", len(df_no_nulls_example))

# Renaming columns
df = df.rename(columns={"emp_id": "id", "dept": "department"})

# Fixing data types (astype, pd.to_datetime)
df["salary"] = df["salary"].astype(int)
df["hire_date"] = pd.to_datetime(df["hire_date"])
print("\n--- Cleaned Dtypes ---")
print(df.dtypes)


print("\n" + "=" * 50)
print("4. TRANSFORMATIONS & FEATURE PREP")
print("=" * 50)

# String operations (.str)
df["name"] = df["name"].str.strip().str.title()
df["city_upper"] = df["city"].str.upper()

# Creating new derived columns
df["annual_bonus"] = df["salary"] * 0.10
df["hire_year"] = df["hire_date"].dt.year

# apply()
df["salary_band"] = df["salary"].apply(
    lambda x: "High" if x >= 80000 else ("Mid" if x >= 65000 else "Base")
)

# map()
dept_code_map = {"IT": "TECH", "HR": "PEOPLE", "Finance": "FIN", "Marketing": "MKT"}
df["dept_code"] = df["department"].map(dept_code_map)

# replace()
df["city"] = df["city"].replace({"New York": "NYC", "San Francisco": "SF"})

print("\n--- Transformed DataFrame ---")
print(df[["name", "department", "dept_code", "city", "salary", "salary_band", "annual_bonus"]].head())


print("\n" + "=" * 50)
print("5. GROUPING, AGGREGATIONS & JOINS")
print("=" * 50)

# value_counts()
print("\n--- value_counts() on department ---")
print(df["department"].value_counts())

# sort_values()
print("\n--- Top 3 highest paid ---")
print(df.sort_values(by="salary", ascending=False)[["name", "department", "salary"]].head(3))

# groupby() with agg()
dept_summary = df.groupby("department").agg(
    emp_count=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
    avg_rating=("rating", "mean")
).round(2)
print("\n--- Groupby Department Summary ---")
print(dept_summary)

# pivot_table()
pivot = pd.pivot_table(
    df,
    values="salary",
    index="department",
    columns="salary_band",
    aggfunc="mean",
    fill_value=0
)
print("\n--- Pivot Table (Avg Salary by Dept & Band) ---")
print(pivot)

# Combining datasets: merge, concat, join
dept_info = pd.DataFrame({
    "department": ["IT", "HR", "Finance", "Marketing"],
    "floor": [4, 2, 5, 3]
})

# merge()
merged_df = pd.merge(df[["id", "name", "department", "salary"]], dept_info, on="department", how="left")
print("\n--- merge() ---")
print(merged_df.head(3))

# concat()
extra_emp = pd.DataFrame({
    "id": [110],
    "name": ["Jack Sparrow"],
    "department": ["IT"],
    "salary": [88000]
})
concated_df = pd.concat([df[["id", "name", "department", "salary"]], extra_emp], ignore_index=True)
print("\n--- concat() tail ---")
print(concated_df.tail(2))

# join() (joins on index by default)
df_idx = df.set_index("department")[["name", "salary"]]
dept_idx = dept_info.set_index("department")
joined_df = df_idx.join(dept_idx)
print("\n--- join() ---")
print(joined_df.head(3))
