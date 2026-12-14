-- =============================================================================
-- 04. SALES FORCE & CHANNEL PRODUCTIVITY SCORECARD (Q4 2025)
-- Domain: Sales Force Automation (SFA) / Distributor Management System (DMS)
-- Metrik:
--   - Active Outlet (AO): Toko unik yang bertransaksi
--   - Effective Call (EC): Jumlah faktur transaksi valid (is_returned = 0)
--   - Order Frequency: EC / AO
--   - Lines Per Bill (LPB): Rata-rata variasi SKU per faktur
--   - Drop Size: Rata-rata nilai NSV per faktur (EC)
-- =============================================================================

SELECT
    o.channel,
    o.sub_channel,
    COUNT(DISTINCT s.outlet_id) AS active_outlets_ao,
    COUNT(DISTINCT s.invoice_id) AS effective_calls_ec,
    ROUND(1.0 * COUNT(DISTINCT s.invoice_id) / NULLIF(COUNT(DISTINCT s.outlet_id), 0), 1) AS order_freq_per_ao,
    ROUND(1.0 * COUNT(*) / NULLIF(COUNT(DISTINCT s.invoice_id), 0), 2) AS lines_per_bill_lpb,
    ROUND(SUM(s.nsv_idr) / NULLIF(COUNT(DISTINCT s.invoice_id), 0) / 1e6, 2) AS drop_size_mio_idr,
    ROUND(SUM(s.nsv_idr) / NULLIF(COUNT(DISTINCT s.outlet_id), 0) / 1e6, 2) AS nsv_per_ao_mio_idr,
    ROUND(SUM(s.nsv_idr) / 1e9, 2) AS q4_nsv_bio_idr
FROM fact_secondary_sales s
JOIN dim_outlet o ON s.outlet_id = o.outlet_id
WHERE s.is_returned = 0
  AND s.sale_date >= '2025-10-01'
  AND s.sale_date <= '2025-12-31'
GROUP BY o.channel, o.sub_channel
ORDER BY drop_size_mio_idr DESC;
