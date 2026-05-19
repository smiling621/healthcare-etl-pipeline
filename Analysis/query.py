import pandas as pd
import sqlite3

# --- Correct path ---
conn = sqlite3.connect(r"C:\Users\dell\Desktop\Healthcare etl pipeline\Data\final\healthcare.db")

# --- Read and parse the SQL file ---
with open("Analysis/query.sql", "r") as f:
    raw_sql = f.read()

queries = [q.strip() for q in raw_sql.split(";") if q.strip()]

# --- Run each query ---
for i, query in enumerate(queries, start=1):
    try:
        df = pd.read_sql(query, conn)
        print(f"\n--- Query {i} Result ---")
        print(df.to_string(index=False))
    except Exception as e:
        print(f"\n--- Query {i} Failed ---")
        print(f"Error: {e}")

conn.close()