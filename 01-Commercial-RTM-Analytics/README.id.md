<div align="center">

# Proyek #1 — Audit Commercial, RTM & RGM FMCG Indonesia (Standar MNC)

**Mendiagnosis *Channel Stuffing* Jawa vs Risiko OOS Kalimantan, Promo Modern Trade yang Merugi (`ROI 0,38x`), Peluang Ekspansi Distribusi (`ND/WD/SIH`), serta Distorsi Kalender Ramadan Hijriah Lintas General Trade, Modern Trade & E-Commerce Indonesia (2024–2025).**

[![Live Demo Dashboard](https://img.shields.io/badge/Live%20Demo-Dashboard%20Interaktif%20Power%20BI-10B981?style=flat-square&logo=powerbi&logoColor=white)](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html)
[![SQL](https://img.shields.io/badge/SQL-6%20Modul%20CTE%20Siap%20Jalan-0D9488?style=flat-square)](./sql/)
[![Python](https://img.shields.io/badge/Python-3.12%2B%20%7C%20Matplotlib-0B1F1A?style=flat-square)](./scripts/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Native%20.pbip%20%2B%2058%20DAX-10B981?style=flat-square)](./powerbi/)
[![Executive Deck](https://img.shields.io/badge/Slide%20Deck-EN%20%7C%20ID%20%7C%20Non--Teknis%20PDF-D92D46?style=flat-square)](./deck/)

**Bahasa:** [🇬🇧 English](./README.md) · 🇮🇩 **Bahasa Indonesia (Aktif)** · [← Kembali ke Indeks Portofolio](../README.id.md)

</div>

---

## 1. Ringkasan Eksekutif (Answer-First — Pyramid Principle)

Secara permukaan, perusahaan FMCG Indonesia ini mencetak kinerja kuat di tahun 2025: **Net Sales Value (NSV) tumbuh `+16,1% YoY` (`Rp49,87 M → Rp57,89 M`, atau `+Rp8,02 M`)** dengan komposisi sehat menurut **Price-Volume-Mix (PVM) Bridge** (`Volume +Rp4,18 M [52%]`, `Price +Rp2,41 M [30%]`, `Mix +Rp1,43 M [18%]`, rekonsiliasi tepat `Rp0`).

Namun, audit mendalam lintas **3-Tier Sales (SAP Primary vs DMS Secondary vs NielsenIQ Audit)** mengungkap **4 kebocoran & peluang bernilai miliaran rupiah** yang luput dari dashboard permukaan:

| # | Temuan Kritis (Terverifikasi SQL) | Bukti Angka Aktual | Estimasi Dampak Finansial | Rekomendasi Aksi Prioritas |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Channel Stuffing di Jawa & Risiko OOS di Kalimantan** *(Des 2025)* | Jatim `P/S 1,39 · DOH 44,6 hr · SLOB 15,8%`; Jabar `P/S 1,38 · DOH 41,2 hr · SLOB 13,8%`; Kalimantan `DOH 6,8 hr` (kritis OOS). | **`Rp173,1 Jt`** COGS stok *near-expired* (SLOB) terancam *write-off* + potensi *lost sales* Kalimantan. | Tahan push Primary di Jatim/Jabar 30 hari, geser insentif sales ke Secondary/AO, & percepat pengiriman kontainer ke Kalimantan. |
| **2** | **Promo Modern Trade Value-Destroying** *(Clean Non-Ramadan Baseline)* | MT promo TTS rata-rata **`27,0%`** hanya menghasilkan Gross Lift `+18,0%` → **Promo ROI `0,38x`** (vs GT `1,72x` & E-Comm `1,55x`). | **Rugi bersih `Rp215,1 Jt`** (Inc GP `Rp132,8 Jt` vs Inc Spend `Rp347,9 Jt`). | Pangkas diskon dalam single-SKU MT; ubah ke *capped TTS ≤ 18%* + *cross-SKU bundle* (Hero + Trial) untuk naikkan basket size. |
| **3** | **Peluang Ekspansi WD Sumatera & Sulawesi + Erosi Harga GT Jawa** | Sumatera & Sulawesi punya **SIH tertinggi (`31,9%–34,4%`)** tapi **WD baru `49,8%–53,7%`**. Sebaliknya, Jatim & Jateng GT punya `Price Index 118,8–119,3` (SIH turun ke `19,6%–20,8%`). | **`+Rp0,38 M/bulan` (`~+Rp4,56 M/tahun`)** potensi upside omzet jika WD Sumatera & Sulawesi naik ke `70%`. | Fokuskan akuisisi listing MT & beat plan GT ke Sumatera/Sulawesi; luncurkan taktikal *value-pack/gramasi* di GT Jateng–Jatim. |
| **4** | **Distorsi Kalender Ramadan (Masehi vs Hijriah)** | Secara Masehi mentah, April terlihat anjlok **`-12,9% YoY`** (Maret `+18,7%`) karena Lebaran maju 10 hari (`10 Apr → 31 Mar`). | Mencegah keputusan panik (*over-discounting* pasca-Lebaran). | Standarkan laporan MBR ke **Hijriah-Aligned Week (`R-1 +36,1%`, `W1 +25,4%`, `W4 +17,7%`)** & **YTD Jan–Apr (`+13,3%`)**. |

> **3 Versi Slide Deck Presentasi (16:9 Vector PDF):**
> - **Executive Deck Bahasa Indonesia (3 Slide):** [`deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM_ID.pdf`](./deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM_ID.pdf)
> - **Executive Deck English (3 Slide):** [`deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM.pdf`](./deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM.pdf)
> - **Presentasi Khusus Non-Teknis (4 Slide + Analogi & Kamus):** [`deck/PRESENTASI_NONTEKNIS_P1_PENJUALAN_DISTRIBUSI.pdf`](./deck/PRESENTASI_NONTEKNIS_P1_PENJUALAN_DISTRIBUSI.pdf)

---

## 2. Dashboard Power BI Interaktif (Executive Pro `.pbip`)

👉 **[Coba Live Dashboard Power BI Interaktif 3 Halaman (GitHub Pages)](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html)**

| Halaman 1 · Exec Commercial & Ramadan | Halaman 2 · RTM Stok & ND/WD/SIH | Halaman 3 · RGM Promo ROI & What-If |
| :---: | :---: | :---: |
| ![Halaman 1](./powerbi/previews/pbi-page-01-exec-commercial.png) | ![Halaman 2](./powerbi/previews/pbi-page-02-rtm-stock-health.png) | ![Halaman 3](./powerbi/previews/pbi-page-03-rgm-promo-whatif.png) |

- **File Native Power BI Desktop:** [`powerbi/FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip`](./powerbi/FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip) (`11` tabel Star Schema TMDL, `13` relasi aktif, `58` DAX measures terverifikasi `msmdsrv` & `TmdlSerializer`, widescreen `1440×810` + tema kustom `EmeraldAnalyticsTheme.json`).
- **Setup 1 Langkah di Power BI Desktop:** Buka file `.pbip` → **Home → Transform Data → Edit Parameters → `DataFolderPath`** → arahkan ke folder `...\01-Commercial-RTM-Analytics\data` di PC kamu → klik **Apply Changes / Refresh**.

---

## 3. Temuan Visual Utama (100% Dihasilkan dari SQLite Database)

### A. 3-Tier Sales Alignment: Channel Stuffing Jawa vs Risiko OOS Kalimantan
![Audit Kesehatan Stok Distributor](outputs/charts/01_stock_health_doh_ps_ratio.png)

### B. Revenue Growth Management: Price-Volume-Mix (PVM) Bridge (`2024 → 2025`, Selisih Rp0)
![PVM Bridge Waterfall](outputs/charts/02_pvm_bridge_waterfall.png)

### C. NielsenIQ Retail Audit: Peluang Ekspansi Distribusi (WD vs Share in Handlers)
![Matriks Distribusi WD vs SIH](outputs/charts/03_distribution_wd_vs_sih_matrix.png)

### D. Indonesia Seasonality: Jebakan Kalender Masehi vs Solusi Hijriah-Aligned
![Ramadan Masehi vs Hijriah](outputs/charts/04_ramadan_masehi_vs_hijriah.png)

---

## 4. Highlight Data Hygiene & Metodologi Senior Analyst

1. **Sanitasi Retur / Bad Goods (`is_returned = 0`):** Menyaring `453` baris retur (`1,47%` transaksi, `Rp0,891 M` NSV) agar Net Sales dan Effective Call tidak menggelembung palsu ([`sql/01_data_quality_and_uom_audit.sql`](./sql/01_data_quality_and_uom_audit.sql)).
2. **Normalisasi Satuan (UOM):** Mengonversi volume lintas SKU dari `Cartons` → `Base Unit (Pcs)` → `Equalized Volume (Ton / Kiloliter)` (`1.435,4 Ton/KL` total volume 2025).
3. **Clean Unimpacted Baseline pada Trade Promo ROI:** Mengisolasi periode `hijri_ramadan_week = 'NORMAL'` **dan** menggunakan basis *per-invoice-line* (`COUNT(*)`) agar baseline non-promo bebas bias Ramadan dan hari promo campuran ([`sql/05_pvm_bridge_and_promo_roi.sql`](./sql/05_pvm_bridge_and_promo_roi.sql)).
4. **Star Schema Power BI + Library DAX:** Model TMDL siap buka + dokumentasi lengkap ([`powerbi/POWER_BI_DASHBOARD_BLUEPRINT.md`](./powerbi/POWER_BI_DASHBOARD_BLUEPRINT.md) & [`powerbi/dax_measures.dax`](./powerbi/dax_measures.dax)).

---

## 5. Cara Menjalankan Ulang Secara Lokal

```bash
# 1. Generate ulang Star Schema CSV & SQLite Database (Seed=42)
python scripts/01_generate_dataset.py

# 2. Jalankan seluruh 6 modul SQL, export CSV, & render 4 grafik eksekutif 300 DPI
python scripts/02_run_analytics_and_charts.py

# 3. Render ulang ketiga Executive Deck Vector PDF (EN, ID, Non-Teknis)
python scripts/03_render_executive_deck.py
python scripts/06_render_executive_deck_id.py
python scripts/07_render_nontech_deck_id.py
```

---

## 6. Cara Mempresentasikan Proyek Ini Saat Interview FMCG MNC (3-Minute Pitch)

1. **Mulai dari Dampak Bisnis (30 detik):** *"Saya membangun proyek Commercial & RGM Audit FMCG Indonesia dengan 61 ribu transaksi 2024–2025. Meskipun NSV tumbuh +16,1%, saya menemukan Rp173 Jt stok SLOB akibat channel stuffing di Jatim/Jabar, rugi Rp215 Jt dari promo MT yang ROI-nya 0,38x, dan peluang ekspansi distribusi Rp4,56 M/tahun di Sumatera & Sulawesi."*
2. **Tunjukkan Rigor Data Quality (45 detik):** Ceritakan cara menyaring `is_returned = 0`, mengonversi UOM `Cartons → Pcs → Ton/KL`, menangkap jebakan denominator pada Promo ROI (per-invoice-line + non-Ramadan baseline), dan menangani shift 10 hari Kalender Hijriah.
3. **Tutup dengan Action Plan 90 Hari (45 detik):** Jelaskan siapa melakukan apa — Tim Sales (tahan push Primary Jatim/Jabar, fokus listing Sumatera/Sulawesi), Tim Supply Chain (re-route stok ke Kalimantan), dan Tim KAM/RGM (ubah mekanisme promo MT dari diskon dalam 27% menjadi bundle terukur).
