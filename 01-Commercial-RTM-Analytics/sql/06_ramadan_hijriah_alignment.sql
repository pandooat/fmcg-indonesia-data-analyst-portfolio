-- =============================================================================
-- 06. RAMADAN HIJRIAH ALIGNMENT vs JEBAKAN KALENDER MASEHI (2024 vs 2025)
-- Domain: Indonesia Seasonality Analytics
-- Konteks:
--   Idul Fitri 2024 = 10 April 2024 | Idul Fitri 2025 = 31 Maret 2025 (maju 10 hari)
--   Membandingkan Maret/April Masehi mentah menghasilkan sinyal YoY palsu!
-- =============================================================================

-- Query 6A: Perbandingan Kalender Masehi Mentah (Distorted) + Cumulative YTD Jan-Apr
SELECT
    CASE
        WHEN c.month = 3 THEN '1. Maret (Masehi)'
        WHEN c.month = 4 THEN '2. April (Masehi)'
    END AS periode,
    ROUND(SUM(CASE WHEN c.year = 2024 THEN s.nsv_idr ELSE 0 END) / 1e9, 2) AS nsv_2024_bio,
    ROUND(SUM(CASE WHEN c.year = 2025 THEN s.nsv_idr ELSE 0 END) / 1e9, 2) AS nsv_2025_bio,
    ROUND(
        100.0 * (
            SUM(CASE WHEN c.year = 2025 THEN s.nsv_idr ELSE 0 END)
            - SUM(CASE WHEN c.year = 2024 THEN s.nsv_idr ELSE 0 END)
        ) / NULLIF(SUM(CASE WHEN c.year = 2024 THEN s.nsv_idr ELSE 0 END), 0),
        1
    ) AS yoy_growth_pct
FROM fact_secondary_sales s
JOIN dim_calendar c ON s.sale_date = c.date
WHERE s.is_returned = 0 AND c.month IN (3, 4)
GROUP BY c.month

UNION ALL

SELECT
    '3. YTD Jan-Apr (Normalized)' AS periode,
    ROUND(SUM(CASE WHEN c.year = 2024 THEN s.nsv_idr ELSE 0 END) / 1e9, 2) AS nsv_2024_bio,
    ROUND(SUM(CASE WHEN c.year = 2025 THEN s.nsv_idr ELSE 0 END) / 1e9, 2) AS nsv_2025_bio,
    ROUND(
        100.0 * (
            SUM(CASE WHEN c.year = 2025 THEN s.nsv_idr ELSE 0 END)
            - SUM(CASE WHEN c.year = 2024 THEN s.nsv_idr ELSE 0 END)
        ) / NULLIF(SUM(CASE WHEN c.year = 2024 THEN s.nsv_idr ELSE 0 END), 0),
        1
    ) AS yoy_growth_pct
FROM fact_secondary_sales s
JOIN dim_calendar c ON s.sale_date = c.date
WHERE s.is_returned = 0 AND c.month BETWEEN 1 AND 4
ORDER BY periode;

-- Query 6B: Solusi Standar MNC — Hijriah-Aligned Week (R-2 s/d L+2)
SELECT
    c.hijri_ramadan_week,
    ROUND(SUM(CASE WHEN c.year = 2024 THEN s.nsv_idr ELSE 0 END) / 1e9, 2) AS nsv_2024_bio,
    ROUND(SUM(CASE WHEN c.year = 2025 THEN s.nsv_idr ELSE 0 END) / 1e9, 2) AS nsv_2025_bio,
    ROUND(
        100.0 * (
            SUM(CASE WHEN c.year = 2025 THEN s.nsv_idr ELSE 0 END)
            - SUM(CASE WHEN c.year = 2024 THEN s.nsv_idr ELSE 0 END)
        ) / NULLIF(SUM(CASE WHEN c.year = 2024 THEN s.nsv_idr ELSE 0 END), 0),
        1
    ) AS hijri_yoy_pct
FROM fact_secondary_sales s
JOIN dim_calendar c ON s.sale_date = c.date
WHERE s.is_returned = 0
  AND c.hijri_ramadan_week IN ('R-2', 'R-1', 'RAMADAN_W1', 'RAMADAN_W2', 'RAMADAN_W3', 'RAMADAN_W4', 'LEBARAN_W', 'L+1', 'L+2')
GROUP BY c.hijri_ramadan_week
ORDER BY
    CASE c.hijri_ramadan_week
        WHEN 'R-2' THEN 1 WHEN 'R-1' THEN 2 WHEN 'RAMADAN_W1' THEN 3 WHEN 'RAMADAN_W2' THEN 4
        WHEN 'RAMADAN_W3' THEN 5 WHEN 'RAMADAN_W4' THEN 6 WHEN 'LEBARAN_W' THEN 7
        WHEN 'L+1' THEN 8 WHEN 'L+2' THEN 9
    END;
