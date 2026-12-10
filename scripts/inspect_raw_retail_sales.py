import duckdb

with duckdb.connect("data/electricity.duckdb", read_only=True) as connection:
    connection.sql("DESCRIBE raw.eia_retail_sales").show(max_width=250)

    connection.sql("""
        SELECT sectorid, sectorName, COUNT(*) AS row_count
        FROM raw.eia_retail_sales
        GROUP BY sectorid, sectorName
        ORDER BY sectorid
    """).show(max_width=250)

    connection.sql("""
        SELECT
            sectorid,
            COUNT(*) FILTER (WHERE price IS NULL) AS missing_price,
            COUNT(*) FILTER (WHERE sales IS NULL) AS missing_sales,
            COUNT(*) FILTER (WHERE price IS NOT NULL AND TRY_CAST(price AS DOUBLE) IS NULL) AS non_numeric_price,
            COUNT(*) FILTER (WHERE sales IS NOT NULL AND TRY_CAST(sales AS DOUBLE) IS NULL) AS non_numeric_sales
        FROM raw.eia_retail_sales
        GROUP BY sectorid
        ORDER BY sectorid
    """).show(max_width=250)