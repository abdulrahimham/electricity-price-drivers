import duckdb

with duckdb.connect("data/electricity.duckdb", read_only=True) as connection:
    connection.sql("""
        SELECT
            period,
            stateid,
            SUM(TRY_CAST(sales AS DOUBLE)) FILTER (WHERE sectorid = 'ALL') AS all_sector_sales,
            SUM(TRY_CAST(sales AS DOUBLE)) FILTER (WHERE sectorid <> 'ALL') AS sum_of_other_sectors
        FROM raw.eia_retail_sales
        WHERE stateid = 'CA' AND period IN ('2001-01', '2015-06', '2026-09')
        GROUP BY period, stateid
        ORDER BY period
    """).show(max_width=250)

    connection.sql("""
        SELECT period, stateid, sectorid, price, sales
        FROM raw.eia_retail_sales
        WHERE price IS NULL OR sales IS NULL
        ORDER BY sectorid, stateid, period
    """).show(max_width=250)