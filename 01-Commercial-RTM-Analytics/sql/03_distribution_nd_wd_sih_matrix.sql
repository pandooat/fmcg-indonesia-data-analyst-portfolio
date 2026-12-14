-- =============================================================================
-- 03. NIELSENIQ RETAIL AUDIT: ND vs WD, SHARE IN HANDLERS (SIH) & PRICE INDEX
-- Domain: Route-to-Market (RTM) & Consumer/Market Insights (CMI)
-- Tujuan:
--   Mengidentifikasi kombinasi Region x Channel dengan SIH tinggi (>30%)
--   tetapi WD rendah (<55%) sebagai prioritas ekspansi distribusi ROI tertinggi,
--   sekaligus mendeteksi erosi share akibat Price Index tinggi di Jawa.
-- =============================================================================

SELECT
    region,
    channel,
    ROUND(100.0 * SUM(brand_sales_idr) / NULLIF(SUM(category_sales_idr), 0), 2) AS value_share_pct,
    ROUND(100.0 * SUM(stores_handling) / NULLIF(SUM(total_universe_stores), 0), 1) AS nd_pct,
    ROUND(100.0 * SUM(handling_store_cat_sales_idr) / NULLIF(SUM(category_sales_idr), 0), 1) AS wd_pct,
    ROUND(100.0 * SUM(brand_sales_idr) / NULLIF(SUM(handling_store_cat_sales_idr), 0), 1) AS sih_pct,
    ROUND(100.0 * AVG(brand_avg_price_per_unit / NULLIF(category_avg_price_per_unit, 0)), 1) AS price_index,
    ROUND(
        (SUM(category_sales_idr) * 0.70 * (SUM(brand_sales_idr) * 1.0 / NULLIF(SUM(handling_store_cat_sales_idr), 0)) - SUM(brand_sales_idr)) / 1e9,
        2
    ) AS monthly_upside_if_wd_70_bio_idr,
    CASE
        WHEN (100.0 * SUM(brand_sales_idr) / NULLIF(SUM(handling_store_cat_sales_idr), 0)) >= 30.0
             AND (100.0 * SUM(handling_store_cat_sales_idr) / NULLIF(SUM(category_sales_idr), 0)) < 60.0
        THEN 'PRIORITY EXPAND WD'
        WHEN (100.0 * AVG(brand_avg_price_per_unit / NULLIF(category_avg_price_per_unit, 0))) >= 115.0
        THEN 'DEFEND PRICE / PROMO'
        ELSE 'MAINTAIN & OPTIMIZE ROS'
    END AS strategic_action
FROM fact_market_audit
WHERE audit_month = '2025-12'
GROUP BY region, channel
ORDER BY sih_pct DESC, wd_pct ASC;
