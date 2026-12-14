"""
Generator Dataset Sintetis FMCG Indonesia (2024-2025) - Standar MNC.
Menghasilkan file CSV siap pakai (Excel / Power BI / Pandas) DAN database SQLite (`data/fmcg_indonesia.db`)
dengan skenario bisnis nyata yang sengaja ditanam untuk bahan latihan analisis:
  1. Channel Stuffing di Q4 2025 (Primary melonjak di Jawa Barat & Jawa Timur, DOH > 35 hari).
  2. OOS Risk di Kalimantan (DOH < 12 hari).
  3. Pergeseran Ramadan Hijriah (Lebaran 2024: 10 Apr 2024 vs Lebaran 2025: 31 Mar 2025).
  4. Promo ROI Positif di GT/E-Commerce vs Promo ROI Negatif (Over-discount) di MT untuk SKU tertentu.
  5. Peluang Ekspansi Distribusi (SIH tinggi, WD masih rendah di Sumatera & Sulawesi).
"""

from __future__ import annotations

import csv
import datetime as dt
import math
import random
import sqlite3
from pathlib import Path

SEED = 42
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "fmcg_indonesia.db"

SKUS = [
    # (sku_id, sku_name, brand, category, pack_tier, uom_pcs_per_carton, volume_ml_or_g, list_price_per_carton, cogs_per_carton)
    ("SKU-001", "CleanMax Liquid Detergent Sachet 22ml", "CleanMax", "Home Care", "Entry Sachet", 144, 22, 128000, 74000),
    ("SKU-002", "CleanMax Liquid Detergent Pouch 750ml", "CleanMax", "Home Care", "Core Refill", 12, 750, 218000, 122000),
    ("SKU-003", "CleanMax Concentrated Bottle 1.5L", "CleanMax", "Home Care", "Premium Bottle", 6, 1500, 295000, 148000),
    ("SKU-004", "SilkGlow Shampoo Sachet 10ml", "SilkGlow", "Personal Care", "Entry Sachet", 288, 10, 240000, 125000),
    ("SKU-005", "SilkGlow Shampoo Bottle 340ml", "SilkGlow", "Personal Care", "Core Bottle", 12, 340, 420000, 195000),
    ("SKU-006", "SilkGlow Repair Serum 100ml", "SilkGlow", "Personal Care", "Premium Beauty", 12, 100, 780000, 285000),
    ("SKU-007", "SegarTea Ready-to-Drink 350ml", "SegarTea", "Beverage", "Impulse Single", 24, 350, 96000, 56000),
    ("SKU-008", "SegarTea Family Pack 1L", "SegarTea", "Beverage", "Family Pack", 12, 1000, 132000, 72000),
]

REGIONS = [
    ("Jabodetabek", "DIST-JKT-01", 1.35),
    ("West Java", "DIST-JBR-01", 1.15),
    ("Central Java", "DIST-JTG-01", 1.00),
    ("East Java", "DIST-JTM-01", 1.15),
    ("Sumatera", "DIST-SUM-01", 0.90),
    ("Kalimantan", "DIST-KAL-01", 0.65),
    ("Sulawesi", "DIST-SUL-01", 0.60),
]

CHANNEL_TEMPLATES = [
    # (channel, sub_channel, count_per_region, potential_range_idr, base_freq)
    ("General Trade", "Warung", 12, (8_000_000, 22_000_000), 0.14),
    ("General Trade", "Grosir", 3, (90_000_000, 240_000_000), 0.24),
    ("Modern Trade", "Minimarket (Alfamart/Indomaret)", 6, (45_000_000, 110_000_000), 0.22),
    ("Modern Trade", "Supermarket", 2, (120_000_000, 280_000_000), 0.18),
    ("E-Commerce", "Official Store (Shopee/TikTok)", 1, (180_000_000, 420_000_000), 0.45),
]


def hijri_ramadan_label(d: dt.date) -> str:
    """
    Pemetaan minggu Ramadan & Lebaran Hijriah untuk 2024 vs 2025:
      - Idul Fitri 2024: 10 April 2024
      - Idul Fitri 2025: 31 Maret 2025 (maju ~10-11 hari!)
    """
    lebaran_dates = {2024: dt.date(2024, 4, 10), 2025: dt.date(2025, 3, 31)}
    lebaran = lebaran_dates.get(d.year)
    if not lebaran:
        return "NORMAL"
    delta = (d - lebaran).days
    if -56 <= delta <= -50:
        return "R-4"
    if -49 <= delta <= -43:
        return "R-3"
    if -42 <= delta <= -36:
        return "R-2"
    if -35 <= delta <= -29:
        return "R-1"
    if -28 <= delta <= -22:
        return "RAMADAN_W1"
    if -21 <= delta <= -15:
        return "RAMADAN_W2"
    if -14 <= delta <= -8:
        return "RAMADAN_W3"
    if -7 <= delta <= -1:
        return "RAMADAN_W4"
    if 0 <= delta <= 6:
        return "LEBARAN_W"
    if 7 <= delta <= 13:
        return "L+1"
    if 14 <= delta <= 20:
        return "L+2"
    return "NORMAL"


def write_csv(path: Path, headers: list[str], rows: list[tuple]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def generate() -> None:
    rng = random.Random(SEED)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # 1. dim_sku
    sku_headers = [
        "sku_id", "sku_name", "brand", "category", "pack_tier",
        "uom_pcs_per_carton", "volume_ml_or_g", "list_price_per_carton", "cogs_per_carton",
    ]
    write_csv(DATA_DIR / "dim_sku.csv", sku_headers, SKUS)
    sku_map = {row[0]: row for row in SKUS}

    # 2. dim_outlet
    outlet_headers = [
        "outlet_id", "outlet_name", "channel", "sub_channel",
        "region", "distributor_id", "monthly_category_potential_idr",
    ]
    outlets = []
    oid = 1
    for region, dist_id, reg_mult in REGIONS:
        for channel, sub_ch, count, (p_lo, p_hi), _ in CHANNEL_TEMPLATES:
            for idx in range(1, count + 1):
                outlet_id = f"OUT-{oid:04d}"
                prefix = {
                    "Warung": "Warung",
                    "Grosir": "Grosir",
                    "Minimarket (Alfamart/Indomaret)": "MTI Store",
                    "Supermarket": "Supermarket",
                    "Official Store (Shopee/TikTok)": "Official Store",
                }[sub_ch]
                name = f"{prefix} {region[:4].upper()}-{idx:02d}"
                potential = int(rng.uniform(p_lo, p_hi) * reg_mult)
                outlets.append((outlet_id, name, channel, sub_ch, region, dist_id, potential))
                oid += 1
    write_csv(DATA_DIR / "dim_outlet.csv", outlet_headers, outlets)

    # 3. dim_calendar (2024-01-01 to 2025-12-31)
    cal_headers = ["date", "year", "month", "week_num", "is_payday", "is_double_date", "hijri_ramadan_week"]
    cal_rows = []
    cur = dt.date(2024, 1, 1)
    end = dt.date(2025, 12, 31)
    cal_lookup = {}
    while cur <= end:
        is_payday = 1 if (cur.day >= 25 or cur.day <= 5) else 0
        is_double = 1 if (cur.day == cur.month and cur.month >= 9) else 0
        h_label = hijri_ramadan_label(cur)
        row = (cur.isoformat(), cur.year, cur.month, cur.isocalendar()[1], is_payday, is_double, h_label)
        cal_rows.append(row)
        cal_lookup[cur] = (is_payday, is_double, h_label)
        cur += dt.timedelta(days=1)
    write_csv(DATA_DIR / "dim_calendar.csv", cal_headers, cal_rows)

    # 4. fact_secondary_sales (Sell-through Distributor -> Outlet)
    sec_headers = [
        "invoice_id", "sale_date", "outlet_id", "distributor_id", "sku_id",
        "qty_cartons", "gsv_idr", "promo_flag", "trade_spend_idr", "nsv_idr", "is_returned",
    ]
    sec_rows = []
    # Aggregate monthly secondary cartons by (ym, distributor_id, region, sku_id) to derive realistic primary & inventory
    sec_monthly_cartons: dict[tuple[str, str, str, str], float] = {}

    freq_by_sub = {t[1]: t[4] for t in CHANNEL_TEMPLATES}
    reg_mult_map = {r[0]: r[2] for r in REGIONS}

    # Ramadan uplift factors by Hijri week
    ramadan_mult = {
        "R-4": 1.10, "R-3": 1.18, "R-2": 1.28, "R-1": 1.38,
        "RAMADAN_W1": 1.35, "RAMADAN_W2": 1.45, "RAMADAN_W3": 1.68, "RAMADAN_W4": 1.52,
        "LEBARAN_W": 0.62, "L+1": 0.72, "L+2": 0.88, "NORMAL": 1.00,
    }

    inv_counter = 1
    cur = dt.date(2024, 1, 1)
    while cur <= end:
        ym = f"{cur.year}-{cur.month:02d}"
        is_payday, is_double, h_label = cal_lookup[cur]
        r_mult = ramadan_mult[h_label]
        # 2025 baseline growth + inflation price increase (+4.5% headline price in 2025)
        yr_vol_mult = 1.05 if cur.year == 2025 else 1.00
        yr_price_mult = 1.045 if cur.year == 2025 else 1.00

        # Periodic trade promo windows (mid-month 10-16 in odd months, plus payday promo in MT/Ecomm)
        is_promo_window = (10 <= cur.day <= 16 and cur.month in (2, 5, 7, 9, 11)) or (is_double == 1)

        for o in outlets:
            outlet_id, _, channel, sub_ch, region, dist_id, _ = o
            visit_prob = freq_by_sub[sub_ch]
            if is_payday and channel in ("Modern Trade", "E-Commerce"):
                visit_prob *= 1.18
            if is_double and channel == "E-Commerce":
                visit_prob = 0.95
            if rng.random() > visit_prob:
                continue

            invoice_id = f"INV-{cur.strftime('%y%m%d')}-{inv_counter:06d}"
            inv_counter += 1

            # Choose 1-4 SKUs per invoice (LPB varies by channel)
            if sub_ch == "Warung":
                candidate_skus = ["SKU-001", "SKU-002", "SKU-004", "SKU-007"]
                n_lines = rng.choices([1, 2, 3], weights=[0.45, 0.40, 0.15])[0]
            elif sub_ch == "Grosir":
                candidate_skus = ["SKU-001", "SKU-002", "SKU-004", "SKU-005", "SKU-007", "SKU-008"]
                n_lines = rng.choices([2, 3, 4], weights=[0.30, 0.45, 0.25])[0]
            elif channel == "Modern Trade":
                candidate_skus = ["SKU-002", "SKU-003", "SKU-005", "SKU-006", "SKU-007", "SKU-008"]
                n_lines = rng.choices([2, 3, 4], weights=[0.25, 0.45, 0.30])[0]
            else:
                # E-Commerce leans heavily into Premium Beauty & Core Refill
                candidate_skus = ["SKU-002", "SKU-003", "SKU-005", "SKU-006", "SKU-008"]
                n_lines = rng.choices([2, 3, 4], weights=[0.20, 0.40, 0.40])[0]

            chosen = rng.sample(candidate_skus, k=min(n_lines, len(candidate_skus)))
            for sku_id in chosen:
                sku = sku_map[sku_id]
                list_price = sku[7] * yr_price_mult

                # Base carton quantity by sub_channel
                base_qty = {
                    "Warung": rng.uniform(1.0, 3.5),
                    "Grosir": rng.uniform(12.0, 35.0),
                    "Minimarket (Alfamart/Indomaret)": rng.uniform(4.0, 10.0),
                    "Supermarket": rng.uniform(8.0, 20.0),
                    "Official Store (Shopee/TikTok)": rng.uniform(10.0, 26.0),
                }[sub_ch]

                # 2025 Mix shift toward Premium Beauty & Core Refill in E-comm/MT
                mix_mult = 1.14 if (cur.year == 2025 and sku[4] in ("Premium Beauty", "Premium Bottle")) else 1.00

                # Promo logic: intentionally make MT deep-discount promo low-ROI (over-discounting!),
                # while GT & E-Commerce promos have healthy lift & positive ROI
                promo_flag = 1 if (is_promo_window and rng.random() < 0.72) else 0
                if promo_flag == 1:
                    if channel == "Modern Trade":
                        promo_lift = rng.uniform(1.16, 1.28)  # modest lift
                        tts_rate = rng.uniform(0.24, 0.30)    # heavy MT trade spend -> negative/weak ROI!
                    elif channel == "E-Commerce":
                        promo_lift = rng.uniform(1.55, 1.95)
                        tts_rate = rng.uniform(0.16, 0.22)
                    else:
                        promo_lift = rng.uniform(1.38, 1.62)
                        tts_rate = rng.uniform(0.10, 0.14)
                else:
                    promo_lift = 1.00
                    tts_rate = {
                        "General Trade": rng.uniform(0.03, 0.06),
                        "Modern Trade": rng.uniform(0.08, 0.12),
                        "E-Commerce": rng.uniform(0.05, 0.09),
                    }[channel]

                double_boost = 1.65 if (is_double and channel == "E-Commerce") else 1.00
                payday_boost = 1.12 if (is_payday and channel != "General Trade") else 1.00

                qty = max(1, int(round(base_qty * r_mult * yr_vol_mult * mix_mult * promo_lift * double_boost * payday_boost * reg_mult_map[region] * 0.55)))
                gsv = int(round(qty * list_price))
                trade_spend = int(round(gsv * tts_rate))
                nsv = gsv - trade_spend
                is_returned = 1 if rng.random() < 0.015 else 0

                sec_rows.append((
                    invoice_id, cur.isoformat(), outlet_id, dist_id, sku_id,
                    qty, gsv, promo_flag, trade_spend, nsv, is_returned,
                ))
                if is_returned == 0:
                    key = (ym, dist_id, region, sku_id)
                    sec_monthly_cartons[key] = sec_monthly_cartons.get(key, 0.0) + qty

        cur += dt.timedelta(days=1)

    write_csv(DATA_DIR / "fact_secondary_sales.csv", sec_headers, sec_rows)

    # 5. fact_primary_sales & 6. fact_distributor_inventory
    prim_headers = ["sale_date", "distributor_id", "region", "sku_id", "cartons_sold", "gsv_idr", "trade_spend_idr", "nsv_idr"]
    inv_headers = ["snapshot_month", "distributor_id", "region", "sku_id", "ending_stock_cartons", "near_expiry_cartons"]
    prim_rows = []
    inv_rows = []

    months = [f"{y}-{m:02d}" for y in (2024, 2025) for m in range(1, 13)]
    for region, dist_id, _ in REGIONS:
        for sku in SKUS:
            sku_id = sku[0]
            # Start with ~20 days stock
            first_sec = sec_monthly_cartons.get(("2024-01", dist_id, region, sku_id), 60.0)
            stock = first_sec * (24.0 / 30.0 if region in ("Sumatera", "Kalimantan", "Sulawesi") else 18.0 / 30.0)

            for ym in months:
                yr = int(ym[:4])
                mo = int(ym[5:7])
                sec_qty = sec_monthly_cartons.get((ym, dist_id, region, sku_id), 30.0)
                target_doh = 28.0 if region in ("Sumatera", "Kalimantan", "Sulawesi") else 19.0

                # Plant realistic business anomalies in Q4 2025!
                if ym in ("2025-11", "2025-12") and region in ("West Java", "East Java"):
                    # CHANNEL STUFFING: Sales push forces Primary 32%-42% above Secondary!
                    ps_factor = rng.uniform(1.32, 1.44)
                    prim_qty = int(round(sec_qty * ps_factor))
                elif ym in ("2025-10", "2025-11", "2025-12") and region == "Kalimantan":
                    # SUPPLY CHAIN / OOS RISK: Under-shipment to Kalimantan -> DOH drops below 10 days!
                    ps_factor = rng.uniform(0.68, 0.80)
                    prim_qty = int(round(sec_qty * ps_factor))
                else:
                    desired_stock = sec_qty * (target_doh / 30.0)
                    raw_prim = sec_qty + (desired_stock - stock) * 0.65
                    prim_qty = max(5, int(round(raw_prim * rng.uniform(0.95, 1.06))))

                stock = max(2.0, stock + prim_qty - sec_qty)

                # Split primary shipments into 2 dates (mid-month and end-of-month hockey stick)
                yr_price_mult = 1.045 if yr == 2025 else 1.00
                list_price = sku[7] * yr_price_mult
                for part, day_num in ((0.42, 12), (0.58, 27)):
                    q_part = max(1, int(round(prim_qty * part)))
                    gsv = int(round(q_part * list_price))
                    tts = int(round(gsv * rng.uniform(0.08, 0.13)))
                    nsv = gsv - tts
                    prim_rows.append((f"{yr}-{mo:02d}-{day_num:02d}", dist_id, region, sku_id, q_part, gsv, tts, nsv))

                # Near-expiry / SLOB spikes where DOH > 32 days
                doh_now = stock / max(sec_qty / 30.0, 0.5)
                slob_rate = rng.uniform(0.11, 0.18) if doh_now > 32 else rng.uniform(0.01, 0.04)
                near_exp = int(round(stock * slob_rate))
                inv_rows.append((ym, dist_id, region, sku_id, int(round(stock)), near_exp))

    write_csv(DATA_DIR / "fact_primary_sales.csv", prim_headers, prim_rows)
    write_csv(DATA_DIR / "fact_distributor_inventory.csv", inv_headers, inv_rows)

    # 7. fact_market_audit (Simulasi NielsenIQ Retail Audit per bulan, region, channel, sku)
    audit_headers = [
        "audit_month", "region", "channel", "sku_id",
        "brand_sales_idr", "category_sales_idr",
        "stores_handling", "total_universe_stores",
        "handling_store_cat_sales_idr",
        "brand_avg_price_per_unit", "category_avg_price_per_unit",
    ]
    audit_rows = []
    # Aggregate secondary NSV by (ym, region, channel, sku_id) as base proxy for offtake
    out_meta = {o[0]: (o[2], o[4]) for o in outlets}  # outlet_id -> (channel, region)
    sec_by_audit: dict[tuple[str, str, str, str], float] = {}
    for row in sec_rows:
        if row[10] == 1:
            continue
        ym = row[1][:7]
        ch, reg = out_meta[row[2]]
        k = (ym, reg, ch, row[4])
        sec_by_audit[k] = sec_by_audit.get(k, 0.0) + row[9]

    for ym in months:
        for region, _, _ in REGIONS:
            for channel in ("General Trade", "Modern Trade"):
                total_univ = 18000 if channel == "General Trade" else 2200
                if region in ("Kalimantan", "Sulawesi"):
                    total_univ = int(total_univ * 0.35)
                elif region == "Jabodetabek":
                    total_univ = int(total_univ * 1.25)

                for sku in SKUS:
                    sku_id = sku[0]
                    brand_sales = sec_by_audit.get((ym, region, channel, sku_id), 25_000_000.0) * rng.uniform(1.05, 1.18)

                    # Plant clear ND/WD vs SIH opportunity:
                    # Sumatera & Sulawesi have high Share-in-Handlers (~32%) but low WD (~48%-56%)!
                    if region in ("Sumatera", "Sulawesi"):
                        nd = rng.uniform(0.28, 0.38)
                        wd = rng.uniform(0.46, 0.58)
                        sih = rng.uniform(0.29, 0.36)
                    elif channel == "Modern Trade":
                        nd = rng.uniform(0.68, 0.84)
                        wd = rng.uniform(0.78, 0.92)
                        sih = rng.uniform(0.22, 0.28)
                    else:
                        nd = rng.uniform(0.42, 0.58)
                        wd = rng.uniform(0.64, 0.78)
                        sih = rng.uniform(0.20, 0.27)

                    # Slight share erosion in East/Central Java GT in late 2025 due to local competitor price war
                    price_idx = rng.uniform(1.06, 1.14)
                    if ym >= "2025-07" and region in ("Central Java", "East Java") and channel == "General Trade":
                        sih *= 0.86
                        price_idx = rng.uniform(1.15, 1.23)

                    value_share = wd * sih
                    category_sales = brand_sales / max(value_share, 0.05)
                    handling_cat_sales = category_sales * wd
                    stores_handling = int(round(total_univ * nd))
                    brand_unit_price = round(sku[7] / sku[5], 1)
                    cat_unit_price = round(brand_unit_price / price_idx, 1)

                    audit_rows.append((
                        ym, region, channel, sku_id,
                        int(round(brand_sales)), int(round(category_sales)),
                        stores_handling, total_univ, int(round(handling_cat_sales)),
                        brand_unit_price, cat_unit_price,
                    ))

    write_csv(DATA_DIR / "fact_market_audit.csv", audit_headers, audit_rows)

    # 8. Build SQLite Database (`data/fmcg_indonesia.db`)
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(DB_PATH)
    cur_db = conn.cursor()

    cur_db.executescript("""
    CREATE TABLE dim_sku (
        sku_id TEXT PRIMARY KEY,
        sku_name TEXT,
        brand TEXT,
        category TEXT,
        pack_tier TEXT,
        uom_pcs_per_carton INTEGER,
        volume_ml_or_g INTEGER,
        list_price_per_carton REAL,
        cogs_per_carton REAL
    );
    CREATE TABLE dim_outlet (
        outlet_id TEXT PRIMARY KEY,
        outlet_name TEXT,
        channel TEXT,
        sub_channel TEXT,
        region TEXT,
        distributor_id TEXT,
        monthly_category_potential_idr REAL
    );
    CREATE TABLE dim_calendar (
        date TEXT PRIMARY KEY,
        year INTEGER,
        month INTEGER,
        week_num INTEGER,
        is_payday INTEGER,
        is_double_date INTEGER,
        hijri_ramadan_week TEXT
    );
    CREATE TABLE fact_primary_sales (
        sale_date TEXT,
        distributor_id TEXT,
        region TEXT,
        sku_id TEXT,
        cartons_sold INTEGER,
        gsv_idr REAL,
        trade_spend_idr REAL,
        nsv_idr REAL
    );
    CREATE TABLE fact_secondary_sales (
        invoice_id TEXT,
        sale_date TEXT,
        outlet_id TEXT,
        distributor_id TEXT,
        sku_id TEXT,
        qty_cartons INTEGER,
        gsv_idr REAL,
        promo_flag INTEGER,
        trade_spend_idr REAL,
        nsv_idr REAL,
        is_returned INTEGER
    );
    CREATE TABLE fact_distributor_inventory (
        snapshot_month TEXT,
        distributor_id TEXT,
        region TEXT,
        sku_id TEXT,
        ending_stock_cartons INTEGER,
        near_expiry_cartons INTEGER
    );
    CREATE TABLE fact_market_audit (
        audit_month TEXT,
        region TEXT,
        channel TEXT,
        sku_id TEXT,
        brand_sales_idr REAL,
        category_sales_idr REAL,
        stores_handling INTEGER,
        total_universe_stores INTEGER,
        handling_store_cat_sales_idr REAL,
        brand_avg_price_per_unit REAL,
        category_avg_price_per_unit REAL
    );
    """)

    cur_db.executemany("INSERT INTO dim_sku VALUES (?,?,?,?,?,?,?,?,?)", SKUS)
    cur_db.executemany("INSERT INTO dim_outlet VALUES (?,?,?,?,?,?,?)", outlets)
    cur_db.executemany("INSERT INTO dim_calendar VALUES (?,?,?,?,?,?,?)", cal_rows)
    cur_db.executemany("INSERT INTO fact_primary_sales VALUES (?,?,?,?,?,?,?,?)", prim_rows)
    cur_db.executemany("INSERT INTO fact_secondary_sales VALUES (?,?,?,?,?,?,?,?,?,?,?)", sec_rows)
    cur_db.executemany("INSERT INTO fact_distributor_inventory VALUES (?,?,?,?,?,?)", inv_rows)
    cur_db.executemany("INSERT INTO fact_market_audit VALUES (?,?,?,?,?,?,?,?,?,?,?)", audit_rows)

    cur_db.executescript("""
    CREATE INDEX idx_sec_date ON fact_secondary_sales(sale_date);
    CREATE INDEX idx_sec_outlet ON fact_secondary_sales(outlet_id);
    CREATE INDEX idx_sec_sku ON fact_secondary_sales(sku_id);
    CREATE INDEX idx_prim_date ON fact_primary_sales(sale_date);
    CREATE INDEX idx_audit_month ON fact_market_audit(audit_month);
    """)
    conn.commit()
    conn.close()

    print(f"[OK] Dataset FMCG Indonesia berhasil dibuat di: {DATA_DIR}")
    print(f"     - dim_sku:                    {len(SKUS):,} baris")
    print(f"     - dim_outlet:                 {len(outlets):,} baris")
    print(f"     - dim_calendar:               {len(cal_rows):,} baris")
    print(f"     - fact_primary_sales:         {len(prim_rows):,} baris")
    print(f"     - fact_secondary_sales:       {len(sec_rows):,} baris")
    print(f"     - fact_distributor_inventory: {len(inv_rows):,} baris")
    print(f"     - fact_market_audit:          {len(audit_rows):,} baris")
    print(f"     - SQLite DB:                  {DB_PATH}")


if __name__ == "__main__":
    generate()
