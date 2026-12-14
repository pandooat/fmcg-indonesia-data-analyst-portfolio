-- =============================================================================
-- 05. REVENUE GROWTH MANAGEMENT (RGM): PVM BRIDGE & CLEAN TRADE PROMO ROI
-- Domain: RGM / NRM & Finance Business Partnering
-- Catatan Metodologi Senior Analyst:
--   - PVM Bridge: Volume Effect + Mix Effect + Price Effect == Delta NSV (selisih Rp0).
--   - Trade Promo ROI: Isolasi periode NORMAL (hijri_ramadan_week = 'NORMAL') agar
--     baseline non-promo TIDAK terdistorsi lonjakan musiman Ramadan!
-- =============================================================================

-- Query 5A: Price-Volume-Mix (PVM) Bridge 2024 -> 2025 (Nasional & per Kategori)
WITH sku_yr AS (
    SELECT
        k.category,
        s.sku_id,
        SUM(CASE WHEN strftime('%Y', s.sale_date) = '2024' THEN s.qty_cartons ELSE 0 END) AS q0,
        SUM(CASE WHEN strftime('%Y', s.sale_date) = '2024' THEN s.nsv_idr ELSE 0 END) AS rev0,
        SUM(CASE WHEN strftime('%Y', s.sale_date) = '2025' THEN s.qty_cartons ELSE 0 END) AS q1,
        SUM(CASE WHEN strftime('%Y', s.sale_date) = '2025' THEN s.nsv_idr ELSE 0 END) AS rev1
    FROM fact_secondary_sales s
    JOIN dim_sku k ON s.sku_id = k.sku_id
    WHERE s.is_returned = 0
    GROUP BY k.category, s.sku_id
),
base AS (
    SELECT
        SUM(rev0) * 1.0 / NULLIF(SUM(q0), 0) AS avg_p0,
        SUM(rev0) AS total_rev0,
        SUM(rev1) AS total_rev1
    FROM sku_yr
),
sku_effects AS (
    SELECT
        s.category,
        s.sku_id,
        (s.q1 - s.q0) * b.avg_p0 AS vol_eff,
        s.q1 * ((s.rev0 * 1.0 / NULLIF(s.q0, 0)) - b.avg_p0) AS mix_eff,
        s.q1 * ((s.rev1 * 1.0 / NULLIF(s.q1, 0)) - (s.rev0 * 1.0 / NULLIF(s.q0, 0))) AS price_eff
    FROM sku_yr s
    CROSS JOIN base b
)
SELECT
    ROUND(b.total_rev0 / 1e9, 2) AS nsv_2024_bio_idr,
    ROUND(b.total_rev1 / 1e9, 2) AS nsv_2025_bio_idr,
    ROUND((b.total_rev1 - b.total_rev0) / 1e9, 2) AS delta_nsv_bio_idr,
    ROUND(100.0 * (b.total_rev1 - b.total_rev0) / NULLIF(b.total_rev0, 0), 1) AS nsv_growth_pct,
    ROUND(SUM(e.vol_eff) / 1e9, 2) AS volume_effect_bio_idr,
    ROUND(SUM(e.mix_eff) / 1e9, 2) AS mix_effect_bio_idr,
    ROUND(SUM(e.price_eff) / 1e9, 2) AS price_effect_bio_idr,
    ROUND(((b.total_rev1 - b.total_rev0) - (SUM(e.vol_eff) + SUM(e.mix_eff) + SUM(e.price_eff))) / 1e6, 4) AS reconciliation_diff_mio
FROM sku_effects e
CROSS JOIN base b;

-- Query 5B: Clean Trade Promo ROI per Channel (2025, Non-Ramadan Clean Baseline)
-- Catatan Data Hygiene: Karena promo berlaku per transaksi/outlet (sehingga pada hari
-- yang sama ada faktur promo & non-promo), baseline dihitung per invoice line (COUNT(*))
-- agar perbandingan apples-to-apples tanpa bias denominator jumlah hari!
WITH line_sku AS (
    SELECT
        o.channel,
        s.sku_id,
        s.promo_flag,
        COUNT(*) AS tx_lines,
        SUM(s.qty_cartons) AS cartons,
        SUM(s.gsv_idr) AS gsv,
        SUM(s.trade_spend_idr) AS tts,
        SUM(s.nsv_idr) AS nsv,
        SUM(s.qty_cartons * k.cogs_per_carton) AS cogs
    FROM fact_secondary_sales s
    JOIN dim_outlet o ON s.outlet_id = o.outlet_id
    JOIN dim_sku k ON s.sku_id = k.sku_id
    JOIN dim_calendar c ON s.sale_date = c.date
    WHERE s.is_returned = 0
      AND c.year = 2025
      AND c.hijri_ramadan_week = 'NORMAL'
    GROUP BY o.channel, s.sku_id, s.promo_flag
),
paired AS (
    SELECT
        p.channel,
        p.sku_id,
        p.cartons AS promo_ctn,
        (b.cartons * 1.0 / NULLIF(b.tx_lines, 0)) * p.tx_lines AS base_ctn,
        (b.nsv - b.cogs) * 1.0 / NULLIF(b.cartons, 0) AS base_gp_per_ctn,
        p.tts - ((b.tts * 1.0 / NULLIF(b.tx_lines, 0)) * p.tx_lines) AS inc_promo_spend,
        100.0 * p.tts / NULLIF(p.gsv, 0) AS promo_tts_pct
    FROM line_sku p
    JOIN line_sku b
      ON p.channel = b.channel
     AND p.sku_id = b.sku_id
     AND p.promo_flag = 1
     AND b.promo_flag = 0
)
SELECT
    channel,
    ROUND(AVG(promo_tts_pct), 1) AS avg_promo_tts_pct,
    ROUND(100.0 * (SUM(promo_ctn) - SUM(base_ctn)) / NULLIF(SUM(base_ctn), 0), 1) AS gross_lift_pct,
    ROUND(SUM((promo_ctn - base_ctn) * base_gp_per_ctn) / 1e6, 1) AS inc_gp_mio_idr,
    ROUND(SUM(inc_promo_spend) / 1e6, 1) AS inc_spend_mio_idr,
    ROUND(
        SUM((promo_ctn - base_ctn) * base_gp_per_ctn) / NULLIF(SUM(inc_promo_spend), 0),
        2
    ) AS promo_roi,
    CASE
        WHEN SUM((promo_ctn - base_ctn) * base_gp_per_ctn) / NULLIF(SUM(inc_promo_spend), 0) >= 1.0
        THEN 'PROFITABLE'
        ELSE 'VALUE DESTROYING'
    END AS rgm_verdict
FROM paired
GROUP BY channel
ORDER BY promo_roi DESC;
