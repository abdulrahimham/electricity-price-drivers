SELECT
    CAST(period || '-01' AS DATE) AS month_start,
    stateid AS state_code,
    stateDescription AS state_name,
    sectorid AS sector_code,
    sectorName AS sector_name,
    CAST(price AS DOUBLE) AS price_cents_per_kwh,
    CAST(sales AS DOUBLE) AS sales_million_kwh,
    loaded_at
FROM {{ source('raw', 'eia_retail_sales') }}