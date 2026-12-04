import duckdb

duckdb.sql("""
COPY (
  SELECT * FROM read_csv('/Users/smith/Documents/fire-project1/data/basicincident.txt', delim='^', quote='"', header=true)
  WHERE STATE = 'IA'
) TO '/Users/smith/Documents/fire-project1/data/basicincident_ia_2023.parquet' (FORMAT PARQUET);
""")

print("Done. Iowa-only file saved.")