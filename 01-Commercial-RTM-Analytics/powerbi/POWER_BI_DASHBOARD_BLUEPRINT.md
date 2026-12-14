# Power BI Dashboard Blueprint (3-Page Executive Commercial & RGM Suite)

Proyek ini sudah dilengkapi **Native Power BI Desktop Project (`.pbip`) siap buka** (TMDL Semantic Model + PBIR 3-Page Report + Custom Theme JSON **Emerald Analytics**) serta panduan blueprint manualnya dari 7 file CSV di folder [`../data/`](../data/) menggunakan library DAX di [`dax_measures.dax`](./dax_measures.dax).

## Quick Start — Buka Langsung di Power BI Desktop (1 Klik — Executive Pro v2)

1. Buka file proyek native: [`FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip`](./FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip) di **Power BI Desktop** (terverifikasi 0 error di Power BI Desktop `2.160.1151.0` + Official Microsoft PBIR & Theme Schema).
2. Saat pertama kali dibuka, klik **Refresh** (Home → Refresh) untuk memuat 7 CSV (`61.2K` baris transaksi) dari parameter `DataFolderPath` — seluruh **11 tabel Star Schema + Bridge (`dim_pvm_bridge`, `dim_pnl_bridge`)**, **13 relasi aktif**, **58 DAX measures**, **kanvas 1440×810**, header full-bleed `#0B1F1A` + **native `pageNavigator`**, **modern `cardVisual` dengan accent bar & live DAX subtitle**, **2 `waterfallChart` (PVM & Gross-to-Net P&L)**, **conditional formatting**, dan **reference lines** langsung aktif.
3. **Jika dipindah ke PC/folder lain:** klik *Transform Data → Edit Parameters → ubah `DataFolderPath`* ke path folder `data/` di komputer kamu → *Close & Apply*.
4. **Simpan jadi 1 file `.pbix` (opsional untuk dibagikan/upload):** *File → Save As → Power BI files (`.pbix`)*.
5. **Tema warna standalone:** [`EmeraldAnalyticsTheme.json`](./EmeraldAnalyticsTheme.json) juga tersedia untuk di-import ulang (*View → Themes → Browse for themes*).

---

## 1. Arsitektur Data Model (Star Schema)

Jangan pernah menggabungkan seluruh tabel menjadi 1 tabel datar (*flat table*)! Gunakan **Star Schema** dengan 3 tabel dimensi terhubung `1-to-Many (*)` ke 4 tabel fakta:

```text
                        ┌──────────────────────┐
                        │     dim_calendar     │
                        │ PK: date (Mark Date) │
                        │ year, month, payday, │
                        │ hijri_ramadan_week   │
                        └──────────┬───────────┘
                                   │ 1:*
        ┌──────────────────────────┼──────────────────────────┐
        ▼                          ▼                          ▼
┌───────────────────┐   ┌──────────────────────┐   ┌──────────────────────┐
│ fact_primary_sales│   │ fact_secondary_sales │   │  fact_market_audit   │
│ sale_date, sku_id │   │ sale_date, outlet_id │   │ audit_month, sku_id  │
│ region, cartons   │   │ sku_id, qty, nsv     │   │ region, channel, wd  │
└─────────┬─────────┘   └───────┬────────┬─────┘   └──────────┬───────────┘
          │ *:1                 │ *:1    │ *:1                │ *:1
          └──────────────┬──────┘        └──────────┐         │
                         ▼                          ▼         │
              ┌────────────────────┐      ┌────────────────────┐
              │      dim_sku       │      │     dim_outlet     │
              │ PK: sku_id         │      │ PK: outlet_id      │
              │ category, pack_tier│      │ channel, region    │
              └──────────▲─────────┘      └────────────────────┘
                         │ *:1
              ┌──────────┴──────────────────┐
              │ fact_distributor_inventory  │
              │ snapshot_month, region, sku │
              └─────────────────────────────┘
```

### Langkah Setup Cepat di Power BI Desktop (10 Menit)
1. **Get Data → Text/CSV:** Import seluruh 7 CSV di `data/`.
2. **Power Query Hygiene:**
   - Tambahkan kolom `MonthStartDate` (`Date.FromText([snapshot_month] & "-01")`) pada `fact_distributor_inventory` dan `fact_market_audit` agar bisa terhubung rapi ke `dim_calendar[date]`.
   - Buat tabel helper kecil `dim_region` (berisi 7 nilai unik `region`) sebagai *bridge dimension* jika ingin satu slicer `Region` mengontrol `fact_primary_sales`, `dim_outlet`, `fact_distributor_inventory`, dan `fact_market_audit` sekaligus tanpa ambiguitas!
3. **Mark as Date Table:** Klik kanan `dim_calendar` → *Mark as date table* (`date`).
4. **Buat Tabel `_Measures`:** Klik *Enter Data* → buat tabel kosong `_Measures`, lalu copy-paste seluruh rumus dari [`dax_measures.dax`](./dax_measures.dax) dan kelompokkan ke *Display Folders* (`01 P&L`, `02 Stock Health`, `03 Sales Force`, `04 NielsenIQ`, `05 RGM`).

---

## 2. Tata Letak 3 Halaman Dashboard (Standar Monthly Business Review MNC)

Gunakan tema warna **Emerald Analytics** (`Canvas #F3F8F6`, `Header #0B1F1A`, `Primary Teal #0D9488`, `Positive Emerald #10B981`, `Alert Rose #D92D46`).

### Halaman 1 — Executive Commercial Overview & Ramadan Alignment
*Audience: Commercial Director, CFO, GM*
- **Top KPI Cards (5 Kartu):**
  1. `Secondary NSV (IDR)` (`Rp57.89 M`, `+16.1% YoY`)
  2. `Gross Margin %` (`50.9%`)
  3. `TTS % of GSV` (`8.9%`)
  4. `NSV MAT 12M` (`Rp57.89 M`)
  5. `Return Rate %` (`1.47%`)
- **Visual Utama Kiri (60%):** **Waterfall Chart — PVM Bridge (`2024 → 2025`)** menampilkan `Volume Effect (+Rp4.18 M)`, `Mix Effect (+Rp1.43 M)`, dan `Price Effect (+Rp2.41 M)` yang cocok 100% ke `Delta NSV (+Rp8.02 M)`.
- **Visual Utama Kanan (40%):** **Stacked Bar / Donut — Channel Mix & Gross Margin %** (Modern Trade `41.3%`, E-Commerce `30.0%`, General Trade `28.7%`).
- **Visual Bawah (Full Width + Bookmark Toggle):** **Line Chart — Ramadan Alignment** dengan 2 tombol bookmark:
  - *View A: Kalender Masehi* (memperlihatkan jebakan Maret `+18.7%` vs April `-12.9%`)
  - *View B: Hijriah-Aligned Week (`R-2` s/d `L+2`)* (memperlihatkan pertumbuhan riil `+17.7%` s/d `+36.1%`).

### Halaman 2 — RTM, Distribution (ND/WD/SIH) & Stock Health Alert
*Audience: Sales Director, Area Sales Manager (ASM), Supply Chain / S&OP*
- **Top Alert Strip (Conditional Formatting):** Jumlah Region `HIGH RISK: CHANNEL STUFFING` (`2`: Jatim & Jabar) dan `HIGH RISK: OOS` (`1`: Kalimantan).
- **Visual Kiri (50%):** **Horizontal Bar Chart + Target Band — Distributor DOH & P/S Ratio per Region** (warna Rose untuk `DOH > 30 hr`, Amber untuk `DOH < 12 hr`, Teal untuk `Healthy`).
- **Visual Kanan (50%):** **Scatter Plot — Weighted Distribution (WD %) vs Share in Handlers (SIH %)** dengan garis referensi kuadran (`WD = 62%`, `SIH = 28%`) yang menyoroti **Zona Ekspansi Emas (Sumatera & Sulawesi)** vs **Zona Defend Price (Jatim & Jateng GT, Price Index ~119)**.
- **Tabel Bawah (Full Width):** **Sales Force Productivity Scorecard** per `Sub-Channel`: `AO`, `EC`, `Order Freq`, `LPB`, `Drop Size (IDR)`, dan `NSV per AO`.

### Halaman 3 — RGM & Trade Promotion Effectiveness
*Audience: RGM Lead, Key Account Manager (Alfamart/Indomaret), Finance Business Partner*
- **Visual Kiri Atas:** **Clustered Column + Line Combo — Promo Gross Lift % vs Promo ROI per Channel** (menunjukkan jelas Modern Trade `Lift +18.0%` tetapi **`ROI 0.38x`** akibat TTS `27.0%`, vs GT `1.72x` dan E-Commerce `1.55x`).
- **Visual Kanan Atas:** **Gross-to-Net Waterfall per Channel** (`GSV → (-) TTS → NSV → (-) COGS → Gross Profit`).
- **Visual Bawah:** **Interactive What-If Parameter (RGM Simulator)** — slider `MT Promo TTS Cap (15%–27%)` dan `Target WD Sumatera/Sulawesi (50%–75%)` yang langsung menghitung estimasi tambahan Gross Profit dalam Rp Miliar!

---

## 3. Checklist Validasi Sebelum Publish ke GitHub / LinkedIn
- [ ] Pastikan angka total di Power BI **100% identik** dengan file CSV di [`../outputs/tables/`](../outputs/tables/).
- [ ] Tambahkan 1 kotak *Executive Insight Callout* di sudut kanan atas tiap halaman agar stakeholder langsung membaca *So What?* dalam 5 detik.
- [ ] Export screenshot resolusi tinggi (1920×1080) tiap halaman dan taruh di README GitHub bersama link PDF [Executive Deck 3 Slide](../deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM.pdf).
