import duckdb

# How many Iowa incidents in 2023?
result = duckdb.sql("""
SELECT COUNT(*) AS total_rows
FROM '/Users/smith/Documents/fire-project1/data/basicincident_ia_2023.parquet';
""").fetchall()
print("Total Iowa incidents in 2023:", result)

# What is the date range?
result = duckdb.sql("""
SELECT MIN(INC_DATE) AS earliest_date, MAX(INC_DATE) AS latest_date
FROM '/Users/smith/Documents/fire-project1/data/basicincident_ia_2023.parquet';
""").fetchall()
print("Date range:", result)

# How many incidents by type?
result = duckdb.sql("""
SELECT INC_TYPE, COUNT(*) AS count
FROM '/Users/smith/Documents/fire-project1/data/basicincident_ia_2023.parquet'
GROUP BY INC_TYPE
ORDER BY count DESC;
""").fetchall()
print("Incidents by type:")
for row in result:
    print(row)