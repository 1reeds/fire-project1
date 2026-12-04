import duckdb

duckdb.sql("""
COPY (
  SELECT * FROM read_csv('data/basicincident.txt', delim='^', quote='"', header=true)
  WHERE STATE = 'IA'
) TO 'data/basicincident_ia_2023.parquet' (FORMAT PARQUET);
""")

print("Done. Iowa-only file saved.")