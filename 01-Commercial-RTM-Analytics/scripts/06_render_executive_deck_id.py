"""Render Executive Deck Versi Bahasa Indonesia untuk Portfolio Project #1
(Commercial, RTM & RGM Analytics — FMCG Indonesia).
Output: deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM_ID.pdf + deck/previews_id/
"""

from __future__ import annotations

import sys
from pathlib import Path
from pypdf import PdfReader
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DECK_DIR = ROOT / "deck"
SRC_HTML = DECK_DIR / "executive_deck_3_slides.html"
ID_HTML = DECK_DIR / "executive_deck_3_slides_id.html"
PDF_PATH = DECK_DIR / "EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM_ID.pdf"
PREV_DIR = DECK_DIR / "previews_id"


def build_indonesian_html() -> str:
    html = SRC_HTML.read_text(encoding="utf-8")
    replacements = [
        ("Executive Commercial &amp; RGM Review — Indonesia FMCG (2024–2025)", "Tinjauan Eksekutif Komersial &amp; RGM — FMCG Indonesia (2024–2025)"),
        ("Monthly Business Review · Commercial, RTM &amp; RGM Audit (FY 2024–2025)", "Tinjauan Bisnis Bulanan (MBR) · Audit Komersial, RTM &amp; RGM (FY 2024–2025)"),
        ("Commercial Data Analytics Portfolio · Slide 1 / 3", "Portofolio Data Analyst FMCG · Slide 1 / 3"),
        ("Commercial Data Analytics Portfolio · Slide 2 / 3", "Portofolio Data Analyst FMCG · Slide 2 / 3"),
        ("Commercial Data Analytics Portfolio · Slide 3 / 3", "Portofolio Data Analyst FMCG · Slide 3 / 3"),
        ("2025 Net Sales Value (NSV)", "Net Sales Value (NSV) 2025"),
        ("Clean Retur", "Bersih Retur"),
        ("SLOB Risk (Channel Stuffing)", "Risiko SLOB (Channel Stuffing)"),
        ("MT Trade Promo Net Loss", "Rugi Bersih Promo Modern Trade"),
        ("WD Expansion Upside (70%)", "Potensi Ekspansi WD (70%)"),
        ("Reconciliation Diff: Rp0", "Selisih Rekonsiliasi: Rp0"),
        ("Executive Synthesis (SCQA Framework)", "Sintesis Eksekutif (Kerangka SCQA)"),
        ("3 Immediate Decisions", "3 Keputusan Segera"),
        ("1. Situation — Pertumbuhan Inti Sehat", "1. Situasi — Pertumbuhan Inti Sehat"),
        ("2. Complication — 3 Kebocoran Tersembunyi", "2. Komplikasi — 3 Kebocoran Tersembunyi"),
        ("3. Answer — Prioritas Keputusan Direksi", "3. Rekomendasi — Prioritas Keputusan Direksi"),
        ("4. Hygiene Note — Ramadan Hijriah Shift", "4. Catatan Data — Pergeseran Ramadan Hijriah"),
        ("Slide 1 of 3 · Executive Summary", "Slide 1 dari 3 · Ringkasan Eksekutif"),
        ("Diagnostic Deep Dive · 3-Tier Sales, NielsenIQ Audit, RGM Promo ROI &amp; Seasonality", "Bedah Diagnostik · Penjualan 3-Tier, Audit NielsenIQ, Promo ROI &amp; Musiman"),
        ("1. Stock Health: Channel Stuffing Jawa vs OOS Kalimantan", "1. Kesehatan Stok: Channel Stuffing Jawa vs OOS Kalimantan"),
        ("2. NielsenIQ Matrix: Peluang Ekspansi Sumatera &amp; Sulawesi", "2. Matriks NielsenIQ: Peluang Ekspansi Sumatera &amp; Sulawesi"),
        ("3. Clean Trade Promo ROI per Channel (Non-Ramadan Baseline)", "3. Promo ROI Bersih per Channel (Baseline Non-Ramadan)"),
        ("<th>Verdict</th>", "<th>Status</th>"),
        ("PROFITABLE", "MENGUNTUNGKAN"),
        ("VALUE DESTROYING", "MERUGIKAN"),
        ("4. Seasonality Audit: Kenapa April -12.9% YoY Itu Palsu", "4. Audit Musiman: Mengapa Penurunan April -12.9% YoY Semu"),
        ("Slide 2 of 3 · Diagnostic Deep Dive", "Slide 2 dari 3 · Bedah Diagnostik"),
        ("Prioritized Commercial &amp; Supply Chain Action Plan · Next 90 Days", "Rencana Aksi Prioritas Komersial &amp; Supply Chain · 90 Hari Ke Depan"),
        ("Track 01 · Urgent", "Jalur 01 · Mendesak"),
        ("Track 02 · Profit", "Jalur 02 · Profit"),
        ("Track 03 · Growth", "Jalur 03 · Pertumbuhan"),
        ("Owner:", "Penanggung Jawab:"),
        ("Save Rp173.1 Jt SLOB", "Hemat Rp173.1 Jt SLOB"),
        ("Potensi Upside NSV", "Potensi Tambahan NSV"),
        ("Power BI Automated<br/>S&amp;OP Guardrails", "Pagar Otomatis S&amp;OP<br/>di Power BI"),
        ("Trigger re-alokasi stok Jawa ↔ Luar Jawa", "Pemicu realokasi stok Jawa ↔ Luar Jawa"),
        ("Standar pelaporan Ramadan (R-4 s/d L+2)", "Standar laporan Ramadan (R-4 s/d L+2)"),
        ("Deliverable Portofolio #1 · Siap dipresentasikan dalam <strong>3 Menit</strong> saat User Interview Commercial / RGM Data Analyst FMCG MNC", "Artefak Portofolio #1 · Siap dipresentasikan dalam <strong>3 Menit</strong> pada Wawancara Data Analyst Komersial / RGM FMCG MNC"),
        ("Slide 3 of 3 · 90-Day Action Plan", "Slide 3 dari 3 · Rencana Aksi 90 Hari"),
        ("Net of Returns", "Bersih Retur"),
    ]
    for old, new in replacements:
        html = html.replace(old, new)
    return html


def main() -> int:
    PREV_DIR.mkdir(parents=True, exist_ok=True)
    ID_HTML.write_text(build_indonesian_html(), encoding="utf-8")
    failures: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1680, "height": 980}, device_scale_factor=2)
        page.goto(ID_HTML.as_uri(), wait_until="load", timeout=15000)
        page.evaluate("() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 4000))])")
        page.wait_for_timeout(400)

        audit = page.evaluate("""
        () => Array.from(document.querySelectorAll('.slide')).map(el => ({
          id: el.id,
          w: Math.round(el.getBoundingClientRect().width),
          h: Math.round(el.getBoundingClientRect().height),
          ox: el.scrollWidth - el.clientWidth,
          oy: el.scrollHeight - el.clientHeight
        }))
        """)
        for row in audit:
            print(f"[P1-ID {row['id']}] {row['w']}x{row['h']} | ox={row['ox']} oy={row['oy']}")
            if row["ox"] > 2 or row["oy"] > 2:
                failures.append(f"{row['id']} overflowX={row['ox']} overflowY={row['oy']}")

        for i in (1, 2, 3):
            out_png = PREV_DIR / f"slide_0{i}_id.png"
            page.locator(f"#slide-0{i}").screenshot(path=str(out_png))
        page.close()

        pdf_page = browser.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=1)
        pdf_page.goto(ID_HTML.as_uri(), wait_until="load", timeout=15000)
        pdf_page.evaluate("() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 4000))])")
        pdf_page.wait_for_timeout(300)
        pdf_page.emulate_media(media="print")
        pdf_page.pdf(
            path=str(PDF_PATH),
            width="1600px",
            height="900px",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
        )
        pdf_page.close()
        browser.close()

    reader = PdfReader(str(PDF_PATH))
    box = reader.pages[0].mediabox
    txt_len = sum(len((pg.extract_text() or "").strip()) for pg in reader.pages)
    print(f"[PDF P1-ID] {PDF_PATH.name} | {len(reader.pages)}p | {float(box.width):.1f}x{float(box.height):.1f}pt | vector_chars={txt_len}")
    if failures:
        raise RuntimeError(f"QA failures: {failures}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
