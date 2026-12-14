-- =============================================================================
-- 02. DETEKSI CHANNEL STUFFING, DISTRIBUTOR DOH, SLOB % & OOS RISK (Q4 2025)
-- Domain: 3-Tier Sales Alignment & Supply Chain Stock Health
-- Benchmark Indonesia:
--   - P/S Ratio ideal: 0.95 - 1.05 (> 1.15 indikasi Channel Stuffing)
--   - DOH ideal: Jawa 14-21 hari | Luar Jawa 25-35 hari (lead time kapal laut)
--   - SLOB % alert: > 10% (risiko near-expired / write-off)
-- =============================================================================

WITH primary_m AS (
    SELECT
        strftime('%Y-%m', sale_date) AS ym,
        region,
        SUM(cartons_sold) AS primary_ctn,
        SUM(nsv_idr) AS primary_nsv
    FROM fact_primary_sales
    GROUP BY 1, 2
),
secondary_m AS (
    SELECT
        strftime('%Y-%m', s.sale_date) AS ym,
        o.region,
        SUM(s.qty_cartons) AS secondary_ctn,
        SUM(s.nsv_idr) AS secondary_nsv
    FROM fact_secondary_sales s
    JOIN dim_outlet o ON s.outlet_id = o.outlet_id
    WHERE s.is_returned = 0
    GROUP BY 1, 2
),
inv_m AS (
    SELECT
        i.snapshot_month AS ym,
        i.region,
        SUM(i.ending_stock_cartons) AS ending_ctn,
        SUM(i.near_expiry_cartons) AS slob_ctn,
        SUM(i.near_expiry_cartons * k.cogs_per_carton) AS slob_cogs_at_risk_idr
    FROM fact_distributor_inventory i
    JOIN dim_sku k ON i.sku_id = k.sku_id
    GROUP BY 1, 2
)
SELECT
    p.ym,
    p.region,
    CASE WHEN p.region IN ('Sumatera', 'Kalimantan', 'Sulawesi') THEN 'Outer Java (25-35d)' ELSE 'Java (14-21d)' END AS geo_zone,
    CAST(p.primary_ctn AS INT) AS primary_ctn,
    CAST(s.secondary_ctn AS INT) AS secondary_ctn,
    ROUND(1.0 * p.primary_ctn / NULLIF(s.secondary_ctn, 0), 2) AS ps_ratio,
    ROUND(i.ending_ctn / NULLIF(s.secondary_ctn / 30.0, 0), 1) AS doh_days,
    ROUND(100.0 * i.slob_ctn / NULLIF(i.ending_ctn, 0), 1) AS slob_pct,
    ROUND(i.slob_cogs_at_risk_idr / 1e6, 1) AS slob_value_mio_idr,
    CASE
        WHEN (1.0 * p.primary_ctn / NULLIF(s.secondary_ctn, 0)) > 1.15
             AND (i.ending_ctn / NULLIF(s.secondary_ctn / 30.0, 0)) > 30
        THEN 'HIGH RISK: CHANNEL STUFFING'
        WHEN (i.ending_ctn / NULLIF(s.secondary_ctn / 30.0, 0)) < 12
        THEN 'HIGH RISK: OOS'
        ELSE 'HEALTHY'
    END AS stock_health_status
FROM primary_m p
JOIN secondary_m s ON p.ym = s.ym AND p.region = s.region
JOIN inv_m i ON p.ym = i.ym AND p.region = i.region
WHERE p.ym = '2025-12'
ORDER BY doh_days DESC;
