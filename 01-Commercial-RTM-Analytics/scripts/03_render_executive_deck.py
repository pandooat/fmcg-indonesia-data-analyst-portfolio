"""Render the 3-Slide Executive Commercial & RGM Deck (16:9 Widescreen 1600x900 px)
into a Vector PDF + crisp PNG previews and verify zero overflow & pypdf vector integrity.
"""

from __future__ import annotations

import sys
from pathlib import Path
from pypdf import PdfReader
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DECK_DIR = ROOT / "deck"
HTML_PATH = DECK_DIR / "executive_deck_3_slides.html"
PDF_PATH = DECK_DIR / "EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM.pdf"
PREV_DIR = DECK_DIR / "previews"


def main() -> int:
    PREV_DIR.mkdir(parents=True, exist_ok=True)
    failures: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1680, "height": 980}, device_scale_factor=2)
        page.goto(HTML_PATH.as_uri(), wait_until="load", timeout=15000)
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
            if row["ox"] > 2 or row["oy"] > 2:
                failures.append(f"{row['id']} overflowX={row['ox']} overflowY={row['oy']}")

        for i in (1, 2, 3):
            out_png = PREV_DIR / f"exec-slide-0{i}.png"
            page.locator(f"#slide-0{i}").screenshot(path=str(out_png))
            print(f"[PNG] {out_png.name} ({out_png.stat().st_size / 1024:.1f} KB)", flush=True)
        page.close()

        pdf_page = browser.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=1)
        pdf_page.goto(HTML_PATH.as_uri(), wait_until="load", timeout=15000)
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
    num_pages = len(reader.pages)
    box = reader.pages[0].mediabox
    w_pt, h_pt = round(float(box.width), 1), round(float(box.height), 1)
    text_len = sum(len((pg.extract_text() or "").strip()) for pg in reader.pages)
    if num_pages != 3:
        failures.append(f"Expected 3 pages, got {num_pages}")
    if text_len < 500:
        failures.append(f"Vector text too short: {text_len}")

    print(f"[PDF] {PDF_PATH.name} | {num_pages}p | {w_pt}x{h_pt}pt | {PDF_PATH.stat().st_size / 1024:.1f} KB | text={text_len} chars")

    if failures:
        print("=== DECK QA FAILURES ===")
        for f in failures:
            print(" -", f)
        return 1

    print("EXECUTIVE DECK 3-SLIDE PDF PASSED 100% QA CHECKS!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
