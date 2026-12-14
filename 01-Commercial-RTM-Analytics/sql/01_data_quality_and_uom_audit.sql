-- =============================================================================
-- 01. DATA QUALITY AUDIT, UOM NORMALIZATION & CHANNEL MIX (INDONESIA 2025)
-- Domain: Commercial Analytics / Data Hygiene (Standar Top MNC FMCG)
-- Tujuan:
--   1) Memastikan transaksi retur/batal (is_returned = 1) terdeteksi & disaring.
--   2) Mengonversi satuan Cartons -> Base Units (Pcs) & Equalized Volume (Liter/Kg).
--   3) Memetakan kontribusi Channel Mix & P&L Gross-to-Net (GSV -> TTS -> NSV -> GP).
-- =============================================================================

-- Query 1A: Audit Dampak Retur / Bad Goods (2025)
SELECT
    CASE is_returned WHEN 1 THEN 'Returned / Bad Goods' ELSE 'Valid Net Transaction' END AS tx_status,
    COUNT(*) AS line_items,
    COUNT(DISTINCT invoice_id) AS unique_invoices,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS pct_lines,
    ROUND(SUM(gsv_idr) / 1e9, 3) AS gsv_bio_idr,
    ROUND(SUM(nsv_idr) / 1e9, 3) AS nsv_bio_idr
FROM fact_secondary_sales
WHERE strftime('%Y', sale_date) = '2025'
GROUP BY is_returned;

-- Query 1B: Channel & Sub-Channel Mix + Gross-to-Net P&L + UOM Normalization (2025)
WITH clean_2025 AS (
    SELECT
        o.channel,
        o.sub_channel,
        s.qty_cartons,
        s.qty_cartons * k.uom_pcs_per_carton AS qty_pcs,
        (s.qty_cartons * k.uom_pcs_per_carton * k.volume_ml_or_g) / 1000.0 AS eq_volume_l_or_kg,
        s.gsv_idr,
        s.trade_spend_idr,
        s.nsv_idr,
        s.qty_cartons * k.cogs_per_carton AS cogs_idr
    FROM fact_secondary_sales s
    JOIN dim_outlet o ON s.outlet_id = o.outlet_id
    JOIN dim_sku k ON s.sku_id = k.sku_id
    WHERE s.is_returned = 0
      AND strftime('%Y', s.sale_date) = '2025'
)
SELECT
    channel,
    sub_channel,
    SUM(qty_cartons) AS total_cartons,
    SUM(qty_pcs) AS total_pcs,
    ROUND(SUM(eq_volume_l_or_kg) / 1000.0, 1) AS eq_vol_tons_or_kl,
    ROUND(SUM(gsv_idr) / 1e9, 2) AS gsv_bio_idr,
    ROUND(100.0 * SUM(trade_spend_idr) / NULLIF(SUM(gsv_idr), 0), 1) AS tts_pct_of_gsv,
    ROUND(SUM(nsv_idr) / 1e9, 2) AS nsv_bio_idr,
    ROUND(100.0 * SUM(nsv_idr) / SUM(SUM(nsv_idr)) OVER (), 1) AS nsv_share_pct,
    ROUND(100.0 * (SUM(nsv_idr) - SUM(cogs_idr)) / NULLIF(SUM(nsv_idr), 0), 1) AS gross_margin_pct
FROM clean_2025
GROUP BY channel, sub_channel
ORDER BY nsv_bio_idr DESC;
