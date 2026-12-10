SELECT
    month_start,
    state_code,
    sector_code,
    COUNT(*) AS row_count
FROM {{ ref('stg_eia__retail_sales') }}
GROUP BY month_start, state_code, sector_code
HAVING COUNT(*) > 1