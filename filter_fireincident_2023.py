import duckdb

duckdb.sql("""
COPY (
  SELECT * FROM read_csv('data/fireincident.txt', delim='^', quote='"', header=true)
  WHERE STATE = 'IA'
) TO 'data/fireincident_ia_2023.parquet' (FORMAT PARQUET);
""")

print("Done. Fireincident Iowa-only file saved.")