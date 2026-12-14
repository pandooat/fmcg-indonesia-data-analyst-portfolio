"""Render crisp 2x PNG previews of all 3 interactive Power BI mockup pages
and verify zero JavaScript console/page errors via Playwright.
"""

from __future__ import annotations

import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "powerbi" / "powerbi_interactive_mockup.html"
OUT_DIR = ROOT / "powerbi" / "previews"


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    errs: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1180, "height": 980}, device_scale_factor=2)
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(HTML.as_uri(), wait_until="load")
        page.wait_for_timeout(300)

        for pid, fname in (
            ("p1", "pbi-page-01-exec-commercial.png"),
            ("p2", "pbi-page-02-rtm-stock-health.png"),
            ("p3", "pbi-page-03-rgm-promo-whatif.png"),
        ):
            page.locator(f'.pbi-tab[data-page="{pid}"]').click()
            page.wait_for_timeout(200)
            out = OUT_DIR / fname
            page.locator("#pbiApp").screenshot(path=str(out))
            print(f"[PNG] {fname:38s} ({out.stat().st_size / 1024:6.1f} KB)")

        browser.close()

    if errs:
        print("JS PAGE ERRORS:", errs)
        return 1
    print("ALL 3 POWER BI MOCKUP PAGES RENDERED WITH ZERO JS ERRORS!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
