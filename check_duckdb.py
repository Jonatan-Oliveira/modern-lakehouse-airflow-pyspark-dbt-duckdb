import duckdb
import pandas as pd

con = duckdb.connect(database='c:/Users/Windows 11/Documents/moderno_datalakehouse/data/lakehouse.duckdb', read_only=True)

print("--- Tables in main schema ---")
print(con.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'main'").fetchall())

print("\n--- Rows in stg_vendas ---")
try:
    print(con.execute("SELECT count(*) FROM stg_vendas").fetchone())
except Exception as e:
    print(f"Error reading stg_vendas: {e}")

print("\n--- Rows in datasmart_vendas_performance ---")
try:
    print(con.execute("SELECT count(*) FROM datasmart_vendas_performance").fetchone())
    print("\n--- Sample data from datasmart_vendas_performance ---")
    print(con.execute("SELECT * FROM datasmart_vendas_performance LIMIT 5").fetchdf())
except Exception as e:
    print(f"Error reading gold table: {e}")

con.close()
