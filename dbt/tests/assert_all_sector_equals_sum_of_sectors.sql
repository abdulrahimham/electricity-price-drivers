WITH sector_totals AS (
    SELECT
        month_start,
        state_code,
        MAX(sales_million_kwh) FILTER (WHERE sector_code = 'ALL') AS all_sector_sales,
        SUM(sales_million_kwh) FILTER (WHERE sector_code <> 'ALL') AS sum_of_sectors,
        COUNT(sales_million_kwh) FILTER (WHERE sector_code <> 'ALL') AS sectors_reported
    FROM {{ ref('stg_eia__retail_sales') }}
    GROUP BY month_start, state_code
)

SELECT *
FROM sector_totals
WHERE sectors_reported = 5
    AND ABS(all_sector_sales - sum_of_sectors) > 0.001 * all_sector_sales