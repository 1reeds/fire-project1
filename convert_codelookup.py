import duckdb

duckdb.sql("""
COPY (
  SELECT * FROM read_csv('/Users/smith/Documents/fire-project1/data/codelookup.txt', delim='^', quote='"', header=true)
) TO '/Users/smith/Documents/fire-project1/data/codelookup.parquet' (FORMAT PARQUET);
""")

print("Done. Codelookup Parquet file saved.")