import sqlite3

# Connect to the project database
connection = sqlite3.connect("bluestock_mf.db")

# Read SQL queries from queries.sql
with open("sql/queries.sql", "r") as file:
    sql_content = file.read()

# Split the queries
queries = [q.strip() for q in sql_content.split(";") if q.strip()]

# Execute each query
for i, query in enumerate(queries, start=1):
    print(f"\n========== QUERY {i} RESULTS ==========")

    try:
        cursor = connection.execute(query)
        rows = cursor.fetchall()

        for row in rows:
            print(row)

        print(f"Total rows: {len(rows)}")

    except Exception as error:
        print("Error:", error)

connection.close()

print("\nSQL query testing completed!")