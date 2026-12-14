<div align="center">

# Portofolio Data Analyst FMCG Indonesia (Standar MNC)

**Studi kasus end-to-end Commercial, Route-to-Market (RTM), Revenue Growth Management (RGM), Supply Chain S&OP, dan Profitabilitas E-Commerce yang dirancang khusus untuk pasar FMCG Indonesia.**

[![Live Demo Dashboard](https://img.shields.io/badge/Live%20Demo-Dashboard%20Interaktif%20Power%20BI-10B981?style=for-the-badge&logo=powerbi&logoColor=white)](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html)
[![Portfolio Hub](https://img.shields.io/badge/GitHub%20Pages-Halaman%20Portofolio-0D9488?style=for-the-badge)](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/)
[![License: MIT](https://img.shields.io/badge/License-MIT-0B1F1A?style=for-the-badge)](./LICENSE)

**Bahasa:** [🇬🇧 English](./README.md) · 🇮🇩 **Bahasa Indonesia (Aktif)**

</div>

---

## Mengapa Portofolio Ini Dibangun?

Sebagian besar portofolio pemula masih memakai dataset luar negeri generik (*Titanic, Superstore AS, Olist*). Padahal hiring manager di FMCG MNC Indonesia (**Unilever, P&G, Nestlé, Danone, Mondelēz, CCEP, L'Oréal, Paragon, Mayora, Wings**) menilai hal yang sangat spesifik:

> **Apakah kamu paham bagaimana produk fisik bergerak melintasi kepulauan Indonesia, di mana margin bocor antara Primary Sales (SAP) dan Secondary/Tertiary Sales (Distributor → Warung/Minimarket), serta keputusan komersial apa yang menyelamatkan laba Rupiah?**

Setiap proyek di monorepo ini dibangun secara lengkap dengan **Star Schema SQLite/CSV deterministik**, **6 modul SQL CTE terstruktur**, **pipeline Python & simulasi CFO**, **file Power BI Desktop Executive Pro native (`.pbip` TMDL + PBIR)**, serta **3 versi Slide Deck Vector PDF (EN, ID, dan Presentasi Non-Teknis)**.

---

## Daftar Studi Kasus Portofolio

| # | Folder Proyek | Fokus Domain FMCG Indonesia | Status | Artefak Utama |
| :-: | :--- | :--- | :---: | :--- |
| **01** | **[01-Commercial-RTM-Analytics](./01-Commercial-RTM-Analytics/README.id.md)** | **Audit Commercial, RTM & RGM:** 3-Tier Sales (SAP Primary vs DMS Secondary vs NielsenIQ), *Channel Stuffing* Jawa vs OOS Kalimantan, Promo ROI MT (`0,38x`), ekspansi distribusi ND/WD/SIH (`+Rp4,56 M/thn`), & distorsi kalender Ramadan Hijriah. | 🟢 **LIVE** | [README (ID)](./01-Commercial-RTM-Analytics/README.id.md) · [README (EN)](./01-Commercial-RTM-Analytics/README.md) · [Live Dashboard](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html) · [Power BI `.pbip`](./01-Commercial-RTM-Analytics/powerbi/FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip) · [Deck ID PDF](./01-Commercial-RTM-Analytics/deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM_ID.pdf) · [Deck Non-Teknis](./01-Commercial-RTM-Analytics/deck/PRESENTASI_NONTEKNIS_P1_PENJUALAN_DISTRIBUSI.pdf) |
| **02** | `02-RGM-Pricing-Promo-Analytics` | **Revenue Growth Management:** Elastisitas harga OLS Log-Log (Sachet vs Premium), strategi hadapi inflasi COGS `+10%`, Pack-Price Architecture (PPA), & simulator CFO 5-tuas. | 🔜 *Rilis Berikutnya* | *Disiapkan untuk push berikutnya* |
| **03** | `03-Supply-Chain-SOP-Control-Tower` | **Archipelago Supply Chain & S&OP:** Audit WAPE vs Forecast Bias 7 DC Nusantara, SLA OTIF 95% Modern Trade, penolakan umur simpan `<70%`, & King's Dynamic Safety Stock. | 🔜 *Rilis Berikutnya* | *Disiapkan untuk push berikutnya* |
| **04** | `04-Ecommerce-Social-Commerce-Profitability` | **Profitabilitas E-Commerce & Live Commerce:** Waterfall GMV→NMV→BCM TikTok Shop & Shopee, bakar kas 11.11, COD RTO Luar Jawa, & erosi harga *grey market*. | 🔜 *Rilis Berikutnya* | *Disiapkan untuk push berikutnya* |

---

## Pratinjau Langsung — Proyek #1 (Power BI Executive Pro)

> Klik tombol **[Buka Dashboard Power BI Interaktif (3 Halaman)](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html)** untuk mencoba langsung *Channel Slicer*, toggle *Ramadan Masehi vs Hijriah*, filter kesehatan stok, dan simulator *What-If RGM*.

| Halaman 1 · Exec Commercial & Ramadan | Halaman 2 · RTM Stok & ND/WD/SIH | Halaman 3 · RGM Promo ROI & What-If |
| :---: | :---: | :---: |
| ![Exec Commercial](./01-Commercial-RTM-Analytics/powerbi/previews/pbi-page-01-exec-commercial.png) | ![RTM Stock Health](./01-Commercial-RTM-Analytics/powerbi/previews/pbi-page-02-rtm-stock-health.png) | ![RGM Promo What-If](./01-Commercial-RTM-Analytics/powerbi/previews/pbi-page-03-rgm-promo-whatif.png) |

---

## Cara Menjalankan Secara Lokal

```bash
git clone https://github.com/pandooat/fmcg-indonesia-data-analyst-portfolio.git
cd fmcg-indonesia-data-analyst-portfolio
pip install -r requirements.txt

# Jalankan Proyek #1 secara menyeluruh (SQLite DB + 6 modul SQL + 4 grafik)
cd 01-Commercial-RTM-Analytics
python scripts/01_generate_dataset.py
python scripts/02_run_analytics_and_charts.py
```

**Cara Membuka Proyek Power BI Native (`.pbip`):**
1. Buka `01-Commercial-RTM-Analytics/powerbi/FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip` di **Power BI Desktop**.
2. Pilih **Home → Transform Data → Edit Parameters → `DataFolderPath`**, arahkan ke folder lokal `...\01-Commercial-RTM-Analytics\data`, lalu klik **Apply Changes / Refresh**.

---

## Penulis

**Pandu Pramana Atmaja** — Data Analyst & Product Analytics  
GitHub: [@pandooat](https://github.com/pandooat) · Portofolio Utama: [pandooat/profile-2026](https://github.com/pandooat/profile-2026) · Lisensi: [MIT](./LICENSE)
