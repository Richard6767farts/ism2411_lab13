"""
ISM2411 - Module 13 Lab: First DataFrame - Retail Sales Explorer

Run from the repo root:
    python explore.py

=====================================================================
REFLECTION
=====================================================================
1. What does a boolean filter do, in plain English?
   It asks a yes/no question about every row, like "Is this order from
   the South?", and keeps only the rows where the answer is yes. Pandas
   builds a column of True/False values and uses it as a sieve on the
   table.

2. df["revenue"] vs df[["revenue"]]?
   Single brackets return a Series: one column of values, like a list
   with an index. Double brackets return a DataFrame: a table that
   happens to have one column. It matters when the next step needs a
   table instead of a list. Examples are selecting several columns
   (df[["region", "revenue"]]), saving with column headers, or passing
   the data to a function that expects a DataFrame. Series methods
   like .mean() return one number, while the DataFrame version returns
   one result per column.

3. Why pandas instead of Excel?
   It's repeatable. Every step is written down in code, so when next
   month's 5,000 (or 500,000) rows arrive I rerun one command and get
   the same filters, columns and output with no clicking and no
   copy-paste mistakes. Anyone can read the script to see exactly
   what was done.
=====================================================================
"""

import os
import pandas as pd


def section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# Exercise 1 - Load the data
section("Exercise 1: Load the data")
base_dir = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(base_dir, "retail_sales.csv"))
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.dtypes)

# Exercise 2 - Filter by region
section("Exercise 2: Filter by region (South)")
south = df[df['region'] == 'South']
print("South orders:", len(south))
print(south.head())

# Exercise 3 - Top 5 by revenue
section("Exercise 3: Top 5 orders by revenue")
# The index is not reset, so the row labels show where each order sat
# in the original data.
print(df.sort_values('revenue', ascending=False).head(5))

# Exercise 4 - Two-condition filter
section("Exercise 4: South orders with revenue > 1000")
# Each condition needs its own parentheses, and they're joined with &
# (not "and") because pandas compares them row by row.
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print("Big South orders:", len(big_south))
print(big_south.head())

# Exercise 5 - New column
section("Exercise 5: New column per_unit")
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print("Mean per_unit:", df['per_unit'].mean())

# Exercise 6 - Unique values
section("Exercise 6: Unique regions")
# Any blank region shows up as nan in unique(). value_counts() leaves
# blanks out unless dropna=False is passed.
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7 - Select columns
section("Exercise 7: Select columns")
sales_summary = df[['region', 'product', 'revenue']]
print("Shape:", sales_summary.shape)
print(sales_summary.head())

# Exercise 8 - Save
section("Exercise 8: Save")
out_csv = os.path.join(base_dir, 'explored.csv')
df.to_csv(out_csv, index=False)
print("Saved explored.csv:", os.path.exists(out_csv))
with open(out_csv) as f:
    print("Header row:", f.readline().strip())