import duckdb

duckdb.sql("""
COPY (
  SELECT * FROM read_csv('data/codelookup.txt', delim='^', quote='"', header=true)
) TO 'data/codelookup.parquet' (FORMAT PARQUET);
""")

print("Done. Codelookup Parquet file saved.")