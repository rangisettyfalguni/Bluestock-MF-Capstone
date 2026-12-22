import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("bluestock_mf.db")

# Read SQL file
with open("sql/queries.sql", "r", encoding="utf-8") as file:
    sql_content = file.read()

# Separate individual queries
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

print("=" * 60)
print("BLUESTOCK MUTUAL FUND ANALYTICS - SQL RESULTS")
print("=" * 60)

# Execute queries
for i, query in enumerate(queries, start=1):

    try:
        result = pd.read_sql_query(query, conn)

        print(f"\nQUERY {i}")
        print("-" * 60)

        print(result.head(10).to_string(index=False))

        print("\nTotal rows returned:", len(result))

    except Exception as e:
        print(f"\nQUERY {i} FAILED!")
        print("Error:", e)

conn.close()

print("\n" + "=" * 60)
print("SQL QUERY EXECUTION COMPLETED!")
print("=" * 60)