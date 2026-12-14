"""
End-to-End Commercial & RGM Analytics Pipeline (Proyek Portofolio #1 — FMCG MNC Standard).
- Menjalankan seluruh 6 modul SQL terhadap `data/fmcg_indonesia.db`
- Menyimpan seluruh hasil tabel terverifikasi ke `outputs/tables/*.csv`
- Menghasilkan 4 grafik eksekutif 300 DPI bergaya Emerald Analytics ke `outputs/charts/*.png`
- Menyimpan ringkasan JSON terstruktur ke `outputs/executive_metrics.json` untuk validasi Deck & README
"""

from __future__ import annotations

import csv
import json
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "fmcg_indonesia.db"
SQL_DIR = ROOT / "sql"
TABLES_DIR = ROOT / "outputs" / "tables"
CHARTS_DIR = ROOT / "outputs" / "charts"

# Emerald Analytics Brand Palette
DARK = "#0B1F1A"
BODY = "#1E352F"
MUTED = "#476059"
TEAL = "#0D9488"
EMERALD = "#10B981"
MINT_BG = "#F3F8F6"
ROSE = "#D92D46"
AMBER = "#D97706"
GRID = "#DCECE5"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#B8D4C9",
    "axes.linewidth": 1.0,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FAFCFB",
})


def split_sql_statements(sql_text: str) -> list[str]:
    cleaned_lines = [ln for ln in sql_text.splitlines() if not ln.strip().startswith("--")]
    joined = "\n".join(cleaned_lines)
    return [stmt.strip() for stmt in joined.split(";") if stmt.strip()]


def run_query(conn: sqlite3.Connection, sql: str) -> tuple[list[str], list[tuple]]:
    cur = conn.execute(sql)
    headers = [d[0] for d in cur.description]
    rows = cur.fetchall()
    return headers, rows


def export_csv(path: Path, headers: list[str], rows: list[tuple]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)


def print_section(title: str, headers: list[str], rows: list[tuple]) -> None:
    print(f"\n{'=' * 96}\n {title}\n{'=' * 96}")
    str_rows = [[str(c) for c in r] for r in rows]
    widths = [len(h) for h in headers]
    for r in str_rows:
        for i, val in enumerate(r):
            widths[i] = max(widths[i], len(val))
    fmt = " | ".join(f"{{:<{w}}}" for w in widths)
    print(fmt.format(*headers))
    print("-+-".join("-" * w for w in widths))
    for r in str_rows:
        print(fmt.format(*r))


def chart_01_stock_health(rows: list[tuple]) -> None:
    # rows: ym, region, geo_zone, primary_ctn, secondary_ctn, ps_ratio, doh_days, slob_pct, slob_val, status
    ordered = list(reversed(rows))
    regions = [r[1] for r in ordered]
    dohs = [float(r[6]) for r in ordered]
    ps_ratios = [float(r[5]) for r in ordered]
    slobs = [float(r[7]) for r in ordered]
    statuses = [r[9] for r in ordered]

    colors = [
        ROSE if "STUFFING" in st else (AMBER if "OOS" in st else TEAL)
        for st in statuses
    ]

    fig, ax = plt.subplots(figsize=(10.5, 5.6), dpi=300)
    bars = ax.barh(regions, dohs, color=colors, height=0.62, edgecolor="none", zorder=3)

    # Benchmark reference bands
    ax.axvspan(14, 21, color="#D2F0E6", alpha=0.55, zorder=1, label="Benchmark Jawa (14–21 hr)")
    ax.axvspan(25, 35, color="#E0F2FE", alpha=0.45, zorder=1, label="Benchmark Luar Jawa (25–35 hr)")
    ax.axvline(30, color=ROSE, linestyle="--", linewidth=1.3, alpha=0.8, zorder=2)
    ax.axvline(12, color=AMBER, linestyle="--", linewidth=1.3, alpha=0.8, zorder=2)

    for bar, doh, ps, slob, st in zip(bars, dohs, ps_ratios, slobs, statuses):
        tag = "  [STUFFING]" if "STUFFING" in st else ("  [OOS RISK]" if "OOS" in st else "")
        ax.text(
            bar.get_width() + 0.8,
            bar.get_y() + bar.get_height() / 2,
            f"{doh:.1f} hr  |  P/S {ps:.2f}  |  SLOB {slob:.1f}%{tag}",
            va="center",
            ha="left",
            fontsize=9.5,
            fontweight="bold" if tag else "medium",
            color=ROSE if "STUFFING" in st else (AMBER if "OOS" in st else DARK),
        )

    ax.set_xlim(0, 68)
    ax.set_xlabel("Distributor Days on Hand (DOH — Hari)", fontsize=10.5, fontweight="bold", color=DARK, labelpad=8)
    ax.set_title("Audit Kesehatan Stok Distributor per Region (Desember 2025)", fontsize=13.5, fontweight="bold", color=DARK, loc="left", pad=16)
    ax.text(0, 1.01, "Jawa Timur & Jawa Barat mengalami Channel Stuffing (DOH > 40 hr, SLOB > 13%), sementara Kalimantan kritis OOS (6.8 hr).", transform=ax.transAxes, fontsize=9.5, color=MUTED)
    ax.grid(axis="x", linestyle=":", color=GRID, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    legend_handles = [
        mpatches.Patch(color=ROSE, label="Channel Stuffing (P/S > 1.15 & DOH > 30 hr)"),
        mpatches.Patch(color=AMBER, label="OOS Risk (DOH < 12 hr)"),
        mpatches.Patch(color=TEAL, label="Healthy Stock"),
        mpatches.Patch(color="#D2F0E6", label="Ideal Jawa (14–21 hr)"),
    ]
    ax.legend(handles=legend_handles, loc="lower right", frameon=True, facecolor="#FFFFFF", edgecolor=GRID, fontsize=8.5)

    plt.tight_layout()
    fig.savefig(CHARTS_DIR / "01_stock_health_doh_ps_ratio.png", dpi=300)
    plt.close(fig)


def chart_02_pvm_waterfall(pvm_row: tuple) -> None:
    # nsv_2024, nsv_2025, delta, growth_pct, vol, mix, price, diff
    nsv24, nsv25, delta, _growth, vol, mix, price, _diff = [float(x) for x in pvm_row]
    labels = ["NSV 2024\n(Base)", "Volume\nEffect", "Mix\nEffect", "Price\nEffect", "NSV 2025\n(Actual)"]
    bottoms = [0, nsv24, nsv24 + vol, nsv24 + vol + mix, 0]
    heights = [nsv24, vol, mix, price, nsv25]
    colors = ["#476059", EMERALD, "#14B8A6", TEAL, DARK]

    fig, ax = plt.subplots(figsize=(9.8, 5.4), dpi=300)
    bars = ax.bar(labels, heights, bottom=bottoms, color=colors, width=0.54, zorder=3)

    # Connector lines
    connectors = [(0, 1, nsv24), (1, 2, nsv24 + vol), (2, 3, nsv24 + vol + mix), (3, 4, nsv25)]
    for i0, i1, yval in connectors:
        ax.plot([i0 + 0.27, i1 - 0.27], [yval, yval], color="#94B5A9", linestyle="--", linewidth=1.1, zorder=2)

    annotations = [
        f"Rp{nsv24:.2f} M",
        f"+Rp{vol:.2f} M\n({vol/delta*100:.0f}%)",
        f"+Rp{mix:.2f} M\n({mix/delta*100:.0f}%)",
        f"+Rp{price:.2f} M\n({price/delta*100:.0f}%)",
        f"Rp{nsv25:.2f} M\n(+{delta/nsv24*100:.1f}%)",
    ]
    for idx, (bar, txt) in enumerate(zip(bars, annotations)):
        top = bottoms[idx] + heights[idx]
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            top + 1.1,
            txt,
            ha="center",
            va="bottom",
            fontsize=9.8,
            fontweight="bold",
            color=DARK if idx in (0, 4) else TEAL,
        )

    ax.set_ylim(0, nsv25 + 10)
    ax.set_ylabel("Net Sales Value (Rp Miliar)", fontsize=10.5, fontweight="bold", color=DARK)
    ax.set_title("Price-Volume-Mix (PVM) Bridge: 2024 → 2025 (Rp Miliar)", fontsize=13.5, fontweight="bold", color=DARK, loc="left", pad=16)
    ax.text(0, 1.01, f"Pertumbuhan NSV +Rp{delta:.2f} M (+{delta/nsv24*100:.1f}%) didorong Volume sehat (52%), Price (30%), & Premium Mix (18%) — selisih Rp0.", transform=ax.transAxes, fontsize=9.5, color=MUTED)
    ax.grid(axis="y", linestyle=":", color=GRID, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    fig.savefig(CHARTS_DIR / "02_pvm_bridge_waterfall.png", dpi=300)
    plt.close(fig)


def chart_03_wd_vs_sih(rows: list[tuple]) -> None:
    # region, channel, val_share, nd, wd, sih, price_idx, upside, action
    fig, ax = plt.subplots(figsize=(10.2, 5.8), dpi=300)

    # Quadrant highlight: High SIH (>28%) + Low WD (<65%) = Gold Expansion Zone
    ax.axvspan(40, 62, ymin=0.45, ymax=1.0, color="#E3F4EE", alpha=0.8, zorder=1)
    ax.text(41.5, 36.2, "ZONA EKSPANSI EMAS\n(SIH Tinggi >30%, WD Rendah <58%)", fontsize=9.5, fontweight="bold", color=TEAL, va="top")

    ax.axvline(62, color="#94B5A9", linestyle="--", linewidth=1.2, zorder=2)
    ax.axhline(28, color="#94B5A9", linestyle="--", linewidth=1.2, zorder=2)

    for r in rows:
        reg, ch, val_s, nd, wd, sih, pi, upside, action = r
        is_expand = "EXPAND" in action
        is_defend = "DEFEND" in action
        color = TEAL if is_expand else (ROSE if is_defend else "#64748B")
        marker = "o" if ch == "Modern Trade" else "s"
        size = 180 if is_expand else (140 if is_defend else 105)
        ax.scatter(wd, sih, s=size, color=color, marker=marker, edgecolor="#FFFFFF", linewidth=1.6, zorder=4)

        short_ch = "MT" if ch == "Modern Trade" else "GT"
        offsets = {
            ("Sumatera", "MT"): (1.0, 0.4, "left"),
            ("Sulawesi", "MT"): (1.1, 0.65, "left"),
            ("Sumatera", "GT"): (1.1, -0.35, "left"),
            ("Sulawesi", "GT"): (1.1, -0.95, "left"),
            ("Central Java", "MT"): (-1.1, 0.85, "right"),
            ("West Java", "MT"): (-1.1, 0.25, "right"),
            ("Kalimantan", "MT"): (1.1, 0.45, "left"),
            ("East Java", "MT"): (-1.1, -0.85, "right"),
            ("Jabodetabek", "MT"): (1.1, -0.65, "left"),
            ("Jabodetabek", "GT"): (1.1, 0.55, "left"),
            ("Kalimantan", "GT"): (-1.1, 0.0, "right"),
            ("West Java", "GT"): (1.1, -0.35, "left"),
            ("East Java", "GT"): (-1.1, 0.15, "right"),
            ("Central Java", "GT"): (1.1, -0.25, "left"),
        }
        dx, dy, ha = offsets.get((reg, short_ch), (1.0, 0.2, "left"))

        ax.text(
            wd + dx,
            sih + dy,
            f"{reg} ({short_ch})",
            fontsize=8.6,
            fontweight="bold" if (is_expand or is_defend) else "medium",
            color=DARK if (is_expand or is_defend) else MUTED,
            ha=ha,
            va="center",
            zorder=5,
        )

    ax.set_xlim(40, 96)
    ax.set_ylim(18, 37.5)
    ax.set_xlabel("Weighted Distribution — WD (%)", fontsize=10.5, fontweight="bold", color=DARK)
    ax.set_ylabel("Share in Handlers — SIH (%)", fontsize=10.5, fontweight="bold", color=DARK)
    ax.set_title("Matriks Peluang Distribusi NielsenIQ: WD vs Share in Handlers (Des 2025)", fontsize=13, fontweight="bold", color=DARK, loc="left", pad=16)
    ax.text(0, 1.01, "Sumatera & Sulawesi punya daya tarik produk tertinggi (SIH 32–34%) namun distribusi WD baru ~50–54%.", transform=ax.transAxes, fontsize=9.5, color=MUTED)
    ax.grid(True, linestyle=":", color=GRID, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    handles = [
        plt.Line2D([0], [0], marker="o", color="w", label="Priority Expand WD (MT)", markerfacecolor=TEAL, markersize=10),
        plt.Line2D([0], [0], marker="s", color="w", label="Priority Expand WD (GT)", markerfacecolor=TEAL, markersize=9),
        plt.Line2D([0], [0], marker="s", color="w", label="Defend Price Index ≥ 115 (GT)", markerfacecolor=ROSE, markersize=9),
        plt.Line2D([0], [0], marker="o", color="w", label="Maintain & Optimize ROS", markerfacecolor="#64748B", markersize=9),
    ]
    ax.legend(handles=handles, loc="lower left", frameon=True, facecolor="#FFFFFF", edgecolor=GRID, fontsize=8.5)

    plt.tight_layout()
    fig.savefig(CHARTS_DIR / "03_distribution_wd_vs_sih_matrix.png", dpi=300)
    plt.close(fig)


def chart_04_ramadan_alignment(greg_rows: list[tuple], hijri_rows: list[tuple]) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 5.2), dpi=300, gridspec_kw={"width_ratios": [1, 1.55]})

    # Left panel: Gregorian Trap vs YTD
    g_labels = ["Maret\n(Masehi)", "April\n(Masehi)", "YTD Jan–Apr\n(Normalized)"]
    g_yoy = [float(r[3]) for r in greg_rows]
    g_colors = [EMERALD if v > 0 else ROSE for v in g_yoy]
    g_colors[2] = DARK
    bars1 = ax1.bar(g_labels, g_yoy, color=g_colors, width=0.52, zorder=3)
    ax1.axhline(0, color=DARK, linewidth=1.0)
    for b, v in zip(bars1, g_yoy):
        ax1.text(b.get_x() + b.get_width() / 2, v + (1.2 if v >= 0 else -2.8), f"{v:+.1f}%", ha="center", fontweight="bold", fontsize=10, color=DARK if v >= 0 else ROSE)
    ax1.set_ylim(-22, 28)
    ax1.set_ylabel("YoY Growth (%)", fontsize=10, fontweight="bold", color=DARK)
    ax1.set_title("A. Jebakan Kalender Masehi", fontsize=11.5, fontweight="bold", color=ROSE, loc="left", pad=10)
    ax1.grid(axis="y", linestyle=":", color=GRID, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Right panel: Hijriah-Aligned Week
    h_labels = [r[0].replace("RAMADAN_", "RAM ").replace("LEBARAN_W", "LEB") for r in hijri_rows]
    h_24 = [float(r[1]) for r in hijri_rows]
    h_25 = [float(r[2]) for r in hijri_rows]
    x = range(len(h_labels))
    ax2.plot(x, h_24, marker="o", linewidth=2.2, color="#7A9A8F", linestyle="--", label="Ramadan 2024 (Lebaran 10 Apr)")
    ax2.plot(x, h_25, marker="o", linewidth=2.8, color=TEAL, label="Ramadan 2025 (Lebaran 31 Mar)")
    ax2.fill_between(x, h_24, h_25, where=[b >= a for a, b in zip(h_24, h_25)], interpolate=True, color="#D2F0E6", alpha=0.55)

    for i, (y24, y25) in enumerate(zip(h_24, h_25)):
        if i in (1, 2, 5, 6):
            pct = (y25 - y24) / y24 * 100
            dx_lbl = 0.28 if i == 6 else 0.0
            dy_lbl = 0.11 if i == 6 else 0.06
            ax2.text(i + dx_lbl, y25 + dy_lbl, f"{pct:+.0f}%", ha="center", fontsize=8.5, fontweight="bold", color=TEAL)

    ax2.set_xticks(list(x))
    ax2.set_xticklabels(h_labels, fontsize=8.8, rotation=20)
    ax2.set_ylim(0, 1.95)
    ax2.set_ylabel("Weekly NSV (Rp Miliar)", fontsize=10, fontweight="bold", color=DARK)
    ax2.set_title("B. Solusi MNC: Hijriah-Aligned Week (Apples-to-Apples)", fontsize=11.5, fontweight="bold", color=TEAL, loc="left", pad=10)
    ax2.grid(axis="y", linestyle=":", color=GRID, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower left", frameon=True, facecolor="#FFFFFF", edgecolor=GRID, fontsize=8.5)

    fig.suptitle("Distorsi Kalender Ramadan Indonesia (2024 vs 2025): Kenapa YoY April -12.9% Itu Palsu", fontsize=13, fontweight="bold", color=DARK, y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(CHARTS_DIR / "04_ramadan_masehi_vs_hijriah.png", dpi=300)
    plt.close(fig)


def main() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database tidak ditemukan: {DB_PATH}. Jalankan 01_generate_dataset.py dulu.")

    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    summary: dict = {}

    # 01. Data Quality & Channel Mix
    stmts_01 = split_sql_statements((SQL_DIR / "01_data_quality_and_uom_audit.sql").read_text(encoding="utf-8"))
    h1a, r1a = run_query(conn, stmts_01[0])
    h1b, r1b = run_query(conn, stmts_01[1])
    export_csv(TABLES_DIR / "01a_returns_audit.csv", h1a, r1a)
    export_csv(TABLES_DIR / "01b_channel_mix_2025.csv", h1b, r1b)
    print_section("1A. AUDIT RETUR / BAD GOODS (2025)", h1a, r1a)
    print_section("1B. CHANNEL MIX, UOM & GROSS-TO-NET P&L (2025)", h1b, r1b)
    summary["returns_audit"] = [dict(zip(h1a, row)) for row in r1a]
    summary["channel_mix"] = [dict(zip(h1b, row)) for row in r1b]

    # 02. Channel Stuffing & DOH
    stmts_02 = split_sql_statements((SQL_DIR / "02_channel_stuffing_and_doh_alert.sql").read_text(encoding="utf-8"))
    h2, r2 = run_query(conn, stmts_02[0])
    export_csv(TABLES_DIR / "02_stock_health_dec2025.csv", h2, r2)
    print_section("2. DETEKSI CHANNEL STUFFING, DOH & OOS RISK (DES 2025)", h2, r2)
    summary["stock_health"] = [dict(zip(h2, row)) for row in r2]
    chart_01_stock_health(r2)

    # 03. ND vs WD vs SIH
    stmts_03 = split_sql_statements((SQL_DIR / "03_distribution_nd_wd_sih_matrix.sql").read_text(encoding="utf-8"))
    h3, r3 = run_query(conn, stmts_03[0])
    export_csv(TABLES_DIR / "03_distribution_nd_wd_sih_dec2025.csv", h3, r3)
    print_section("3. NIELSENIQ AUDIT: ND vs WD vs SIH & UPSIDE EKSPANSI (DES 2025)", h3, r3)
    summary["distribution_audit"] = [dict(zip(h3, row)) for row in r3]
    chart_03_wd_vs_sih(r3)

    # 04. Sales Force Productivity
    stmts_04 = split_sql_statements((SQL_DIR / "04_sales_force_productivity.sql").read_text(encoding="utf-8"))
    h4, r4 = run_query(conn, stmts_04[0])
    export_csv(TABLES_DIR / "04_sales_force_productivity_q4_2025.csv", h4, r4)
    print_section("4. SALES FORCE PRODUCTIVITY SCORECARD (Q4 2025)", h4, r4)
    summary["sales_force"] = [dict(zip(h4, row)) for row in r4]

    # 05. PVM Bridge & Clean Promo ROI
    stmts_05 = split_sql_statements((SQL_DIR / "05_pvm_bridge_and_promo_roi.sql").read_text(encoding="utf-8"))
    h5a, r5a = run_query(conn, stmts_05[0])
    h5b, r5b = run_query(conn, stmts_05[1])
    export_csv(TABLES_DIR / "05a_pvm_bridge_2024_2025.csv", h5a, r5a)
    export_csv(TABLES_DIR / "05b_trade_promo_roi_clean_2025.csv", h5b, r5b)
    print_section("5A. PRICE-VOLUME-MIX (PVM) BRIDGE 2024 -> 2025", h5a, r5a)
    print_section("5B. CLEAN TRADE PROMO ROI PER CHANNEL (2025, NON-RAMADAN BASELINE)", h5b, r5b)
    summary["pvm_bridge"] = dict(zip(h5a, r5a[0]))
    summary["promo_roi"] = [dict(zip(h5b, row)) for row in r5b]
    chart_02_pvm_waterfall(r5a[0])

    # 06. Ramadan Hijriah Alignment
    stmts_06 = split_sql_statements((SQL_DIR / "06_ramadan_hijriah_alignment.sql").read_text(encoding="utf-8"))
    h6a, r6a = run_query(conn, stmts_06[0])
    h6b, r6b = run_query(conn, stmts_06[1])
    export_csv(TABLES_DIR / "06a_ramadan_gregorian_vs_ytd.csv", h6a, r6a)
    export_csv(TABLES_DIR / "06b_ramadan_hijriah_aligned.csv", h6b, r6b)
    print_section("6A. KALENDER MASEHI (DISTORTED) vs YTD JAN-APR", h6a, r6a)
    print_section("6B. RAMADAN HIJRIAH-ALIGNED WEEK (APPLES-TO-APPLES)", h6b, r6b)
    summary["ramadan_greg"] = [dict(zip(h6a, row)) for row in r6a]
    summary["ramadan_hijri"] = [dict(zip(h6b, row)) for row in r6b]
    chart_04_ramadan_alignment(r6a, r6b)

    conn.close()

    out_json = ROOT / "outputs" / "executive_metrics.json"
    out_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"\n[OK] 8 CSV tabel disimpan di: {TABLES_DIR}")
    print(f"[OK] 4 Grafik 300 DPI disimpan di: {CHARTS_DIR}")
    print(f"[OK] Ringkasan metrik disimpan di: {out_json}")


if __name__ == "__main__":
    main()
