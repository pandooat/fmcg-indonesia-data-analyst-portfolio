<div align="center">

# Project #1 — Indonesia FMCG Commercial, RTM & RGM Analytics

**Diagnosing Java Channel Stuffing vs Kalimantan OOS Risk, Value-Destroying Modern Trade Promos (`0.38x ROI`), Distribution Expansion (`ND/WD/SIH`), and Hijriah Ramadan Calendar Distortion Across GT, MT & E-Commerce Indonesia (2024–2025).**

[![Live Interactive Dashboard](https://img.shields.io/badge/Live%20Demo-Interactive%20Power%20BI-10B981?style=flat-square&logo=powerbi&logoColor=white)](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html)
[![SQL](https://img.shields.io/badge/SQL-6%20Modular%20CTE%20Scripts-0D9488?style=flat-square)](./sql/)
[![Python](https://img.shields.io/badge/Python-3.12%2B%20%7C%20Matplotlib-0B1F1A?style=flat-square)](./scripts/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Native%20.pbip%20%2B%2058%20DAX-10B981?style=flat-square)](./powerbi/)
[![Executive Deck](https://img.shields.io/badge/Executive%20Deck-EN%20%7C%20ID%20%7C%20Non--Tech%20PDF-D92D46?style=flat-square)](./deck/)

**Language:** 🇬🇧 **English (Current)** · [🇮🇩 Bahasa Indonesia](./README.id.md) · [← Back to Portfolio Root](../README.md)

</div>

---

## 1. Executive Summary (Answer-First — Pyramid Principle)

On the surface, this Indonesian FMCG business delivered strong 2025 topline growth: **Net Sales Value (NSV) grew `+16.1% YoY` (`Rp49.87 B → Rp57.89 B`, `+Rp8.02 B`)** with a healthy **Price-Volume-Mix (PVM) Bridge** (`Volume +Rp4.18 B [52%]`, `Price +Rp2.41 B [30%]`, `Premium Mix +Rp1.43 B [18%]`, exact `Rp0` reconciliation gap).

However, cross-auditing **3-Tier Sales (SAP Primary Sell-In vs DMS Secondary Sell-Through vs NielsenIQ Retail Audit)** uncovered **4 multi-billion-Rupiah profit leaks and growth opportunities** hidden behind standard summary dashboards:

| # | Critical Finding (SQL-Verified) | Audited Evidence | Financial Impact | Priority Commercial Action |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Java Channel Stuffing vs Kalimantan OOS Risk** *(Dec 2025)* | East Java `P/S 1.39 · DOH 44.6d · SLOB 15.8%`; West Java `P/S 1.38 · DOH 41.2d · SLOB 13.8%`; Kalimantan `DOH 6.8d` (critical OOS). | **`Rp173.1 M`** near-expired SLOB COGS at write-off risk + Kalimantan lost sales. | Freeze Primary push into East/West Java for 30 days, shift sales bonus to Secondary/AO, & expedite sea-freight replenishment to Kalimantan. |
| **2** | **Value-Destroying Modern Trade Promos** *(Clean Non-Ramadan Baseline)* | MT promos spend **`27.0%` TTS** for only `+18.0%` Gross Lift → **Promo ROI `0.38x`** (vs GT `1.72x` & E-Comm `1.55x`). | **`-Rp215.1 M` net loss** (Inc GP `Rp132.8 M` vs Inc Spend `Rp347.9 M`). | Cap single-SKU MT discounts (`TTS ≤ 18%`) & convert deep price-offs into cross-SKU Hero + Trial bundles to lift basket size. |
| **3** | **Sumatera & Sulawesi WD Upside + Java GT Price Erosion** | Sumatera & Sulawesi post highest **SIH (`31.9%–34.4%`)** yet low **WD (`49.8%–53.7%`)**. Meanwhile, East/Central Java GT hits `Price Index 118.8–119.3` (SIH drops to `19.6%–20.8%`). | **`+Rp0.38 B/month` (`~+Rp4.56 B/yr`)** revenue upside lifting Sumatera/Sulawesi WD to `70%`. | Focus MT listings & GT beat plans on Sumatera/Sulawesi; launch tactical value-pack/grammage defense in Central–East Java GT. |
| **4** | **Ramadan Calendar Distortion (Gregorian vs Hijriah)** | Raw Gregorian April looks like a **`-12.9% YoY` collapse** (March `+18.7%`) solely because Eid shifted 10 days earlier (`10 Apr → 31 Mar`). | Prevents knee-jerk post-Eid over-discounting. | Standardize MBR reporting to **Hijriah-Aligned Weeks (`R-1 +36.1%`, `W1 +25.4%`, `W4 +17.7%`)** & **YTD Jan–Apr (`+13.3%`)**. |

> **Presentation Decks (16:9 Vector PDF):**
> - **English Technical Executive Deck (3 Slides):** [`deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM.pdf`](./deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM.pdf)
> - **Indonesian Technical Executive Deck (3 Slides):** [`deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM_ID.pdf`](./deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM_ID.pdf)
> - **Indonesian Non-Technical Deck (4 Slides + Analogies & Glossary):** [`deck/PRESENTASI_NONTEKNIS_P1_PENJUALAN_DISTRIBUSI.pdf`](./deck/PRESENTASI_NONTEKNIS_P1_PENJUALAN_DISTRIBUSI.pdf)

---

## 2. Interactive Power BI Dashboard (Executive Pro `.pbip`)

👉 **[Launch Live Clickable 3-Page Dashboard (GitHub Pages)](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html)**

| Page 1 · Exec Commercial & Ramadan | Page 2 · RTM Stock Health & ND/WD/SIH | Page 3 · RGM Promo ROI & What-If |
| :---: | :---: | :---: |
| ![Page 1](./powerbi/previews/pbi-page-01-exec-commercial.png) | ![Page 2](./powerbi/previews/pbi-page-02-rtm-stock-health.png) | ![Page 3](./powerbi/previews/pbi-page-03-rgm-promo-whatif.png) |

- **Native Power BI Desktop Project:** [`powerbi/FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip`](./powerbi/FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip) (`11` Star Schema TMDL tables, `13` active relationships, `58` compiled DAX measures verified via `msmdsrv` & `TmdlSerializer`, `1440×810` widescreen `CY26SU11` canvas + custom `EmeraldAnalyticsTheme.json`).
- **1-Step Local Setup in Power BI Desktop:** Open the `.pbip` file → **Home → Transform Data → Edit Parameters → `DataFolderPath`** → set to your local `...\01-Commercial-RTM-Analytics\data` path → **Apply Changes / Refresh**.

---

## 3. Core Analytical Visuals (Generated Directly from SQLite)

### A. 3-Tier Sales Alignment: Java Channel Stuffing vs Kalimantan OOS Risk
![Distributor Stock Health Audit](outputs/charts/01_stock_health_doh_ps_ratio.png)

### B. Revenue Growth Management: Exact Price-Volume-Mix (PVM) Bridge (`2024 → 2025`, Rp0 Variance)
![PVM Bridge Waterfall](outputs/charts/02_pvm_bridge_waterfall.png)

### C. NielsenIQ Retail Audit: Distribution Expansion Matrix (WD vs Share in Handlers)
![WD vs SIH Distribution Matrix](outputs/charts/03_distribution_wd_vs_sih_matrix.png)

### D. Indonesian Seasonality: Gregorian Calendar Trap vs Hijriah-Aligned Solution
![Gregorian vs Hijriah Ramadan Alignment](outputs/charts/04_ramadan_masehi_vs_hijriah.png)

---

## 4. Senior Analyst Data Hygiene & Methodology Highlights

1. **Returns & Bad-Goods Sanitization (`is_returned = 0`):** Filters `453` return rows (`1.47%` of transactions, `Rp0.891 B` NSV) so Net Sales and Effective Call never inflate artificially ([`sql/01_data_quality_and_uom_audit.sql`](./sql/01_data_quality_and_uom_audit.sql)).
2. **Unit-of-Measure (UOM) Normalization:** Harmonizes cross-SKU volume from `Cartons` → `Base Units (Pcs)` → `Equalized Volume (Ton / Kiloliter)` (`1,435.4 Ton/KL` in 2025).
3. **Clean Unimpacted Baseline for Trade Promo ROI:** Isolates `hijri_ramadan_week = 'NORMAL'` **and** computes baseline on a *per-invoice-line* (`COUNT(*)`) denominator so non-promo baselines are never distorted by Ramadan surges or mixed promo days ([`sql/05_pvm_bridge_and_promo_roi.sql`](./sql/05_pvm_bridge_and_promo_roi.sql)).
4. **Enterprise Power BI Star Schema + DAX Library:** Full TMDL semantic model + standalone blueprint ([`powerbi/POWER_BI_DASHBOARD_BLUEPRINT.md`](./powerbi/POWER_BI_DASHBOARD_BLUEPRINT.md) & [`powerbi/dax_measures.dax`](./powerbi/dax_measures.dax)).

---

## 5. Folder Structure

```text
01-Commercial-RTM-Analytics/
├── README.md / README.id.md                          # Bilingual EN & ID project documentation
├── data/                                             # 7 Star Schema CSVs + SQLite DB (61.2K rows)
├── sql/                                              # 6 modular CTE SQL audit scripts
│   ├── 01_data_quality_and_uom_audit.sql             # Returns audit, UOM conversion, Channel P&L
│   ├── 02_channel_stuffing_and_doh_alert.sql         # P/S Ratio, Java vs Outer-Island DOH, SLOB %
│   ├── 03_distribution_nd_wd_sih_matrix.sql          # NielsenIQ ND, WD, SIH, Price Index, Rp Upside
│   ├── 04_sales_force_productivity.sql               # AO, EC, Order Freq, LPB, Drop Size
│   ├── 05_pvm_bridge_and_promo_roi.sql               # Exact PVM Bridge (diff Rp0) & Clean Promo ROI
│   └── 06_ramadan_hijriah_alignment.sql              # Gregorian vs YTD Jan-Apr vs Hijriah-Aligned Week
├── scripts/                                          # Reproducible Python pipeline (Seed=42)
├── powerbi/
│   ├── FMCG_Commercial_RTM/                          # Native Power BI Desktop Project (.pbip)
│   ├── powerbi_interactive_mockup.html               # Standalone clickable 3-page HTML dashboard
│   ├── EmeraldAnalyticsTheme.json                    # Custom Power BI Executive theme
│   ├── dax_measures.dax                              # Standalone DAX reference library
│   ├── POWER_BI_DASHBOARD_BLUEPRINT.md               # Star Schema & visual architecture guide
│   └── previews/                                     # 3 HD 2× screenshots
├── deck/
│   ├── EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM.pdf        # 3-Slide English Technical Deck (16:9 Vector)
│   ├── EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM_ID.pdf     # 3-Slide Indonesian Technical Deck
│   └── PRESENTASI_NONTEKNIS_P1_PENJUALAN_DISTRIBUSI.pdf # 4-Slide Non-Technical Deck (ID)
└── outputs/
    ├── tables/                                       # 8 audited SQL CSV exports
    ├── charts/                                       # 4 publication-grade 300 DPI charts
    └── executive_metrics.json                        # Cross-audit metric snapshot
```

---

## 6. Reproduce Locally

```bash
# 1. Regenerate Star Schema CSVs & SQLite database (deterministic Seed=42)
python scripts/01_generate_dataset.py

# 2. Run all 6 SQL audit modules, export tables, and render 4 charts (300 DPI)
python scripts/02_run_analytics_and_charts.py

# 3. Re-render Vector PDF Executive Decks (EN, ID, Non-Technical)
python scripts/03_render_executive_deck.py
python scripts/06_render_executive_deck_id.py
python scripts/07_render_nontech_deck_id.py
```

---

## 7. 3-Minute MNC Interview Pitch

1. **Lead with Rupiah Impact (30s):** *"I audited 61.2K 2024–2025 Indonesian FMCG transactions across Primary, Secondary, and NielsenIQ tiers. Even though NSV grew +16.1%, I uncovered Rp173M in near-expired SLOB from East/West Java channel stuffing, a Rp215M net loss from value-destroying Modern Trade promos (0.38x ROI), and a Rp4.56B/yr distribution expansion opportunity in Sumatera & Sulawesi."*
2. **Prove Data Engineering & Analytical Rigor (45s):** Walk through filtering `is_returned = 0`, harmonizing UOM `Cartons → Pcs → Ton/KL`, avoiding denominator bias in Promo ROI (per-invoice-line + non-Ramadan baseline), and correcting the 10-day Hijriah Ramadan shift.
3. **Close with a 90-Day Action Plan (45s):** Assign clear owners — Sales (freeze Java Primary push, focus Sumatera/Sulawesi listings), Supply Chain (re-route fresh stock to Kalimantan), and KAM/RGM (cap MT TTS ≤ 18% and shift deep single-SKU discounts into bundles).
