<div align="center">

# Indonesia FMCG Data Analyst Portfolio (MNC Standard)

**End-to-end Commercial, Route-to-Market (RTM), Revenue Growth Management (RGM), Supply Chain S&OP, and E-Commerce Profitability case studies built for Indonesian FMCG MNCs.**

[![Live Interactive Dashboard](https://img.shields.io/badge/Live%20Demo-Interactive%20Power%20BI%20Dashboard-10B981?style=for-the-badge&logo=powerbi&logoColor=white)](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html)
[![Portfolio Hub](https://img.shields.io/badge/GitHub%20Pages-Portfolio%20Hub-0D9488?style=for-the-badge)](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/)
[![License: MIT](https://img.shields.io/badge/License-MIT-0B1F1A?style=for-the-badge)](./LICENSE)

**Language:** 🇬🇧 **English (Current)** · [🇮🇩 Bahasa Indonesia](./README.id.md)

</div>

---

## Why This Portfolio Exists

Most beginner analytics portfolios recycle generic foreign datasets (*Titanic, Superstore US, Olist*). Hiring managers at Indonesian FMCG MNCs (**Unilever, P&G, Nestlé, Danone, Mondelēz, CCEP, L'Oréal, Paragon, Mayora, Wings**) evaluate something very different:

> **Do you understand how physical goods move across Indonesia's archipelago, where margin leaks between SAP Sell-In and Minimarket/Warung Sell-Out, and which commercial decisions move Rupiah profit?**

Every project in this monorepo is built end-to-end with **deterministic SQLite/CSV Star Schemas**, **6 modular CTE SQL audit scripts**, **Python analytics & CFO simulations**, **native Power BI Desktop Executive Pro projects (`.pbip` TMDL + PBIR)**, and **boardroom Vector PDF decks (EN, ID, and Non-Technical editions)**.

---

## Portfolio Case Studies

| # | Project Folder | FMCG Domain & Indonesian Market Focus | Status | Key Deliverables |
| :-: | :--- | :--- | :---: | :--- |
| **01** | **[01-Commercial-RTM-Analytics](./01-Commercial-RTM-Analytics/README.md)** | **Commercial, RTM & RGM Audit:** 3-Tier Sales (SAP Primary vs DMS Secondary vs NielsenIQ), Java Channel Stuffing vs Kalimantan OOS, Clean MT Promo ROI (`0.38x`), ND/WD/SIH expansion (`+Rp4.56 B/yr`), & Hijriah Ramadan shift. | 🟢 **LIVE** | [README (EN)](./01-Commercial-RTM-Analytics/README.md) · [README (ID)](./01-Commercial-RTM-Analytics/README.id.md) · [Live Dashboard](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html) · [Power BI `.pbip`](./01-Commercial-RTM-Analytics/powerbi/FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip) · [Exec Deck PDF](./01-Commercial-RTM-Analytics/deck/EXECUTIVE_DECK_FMCG_COMMERCIAL_RTM.pdf) |
| **02** | `02-RGM-Pricing-Promo-Analytics` | **Revenue Growth Management:** OLS Log-Log price elasticity (Sachet vs Premium), `+10%` COGS inflation defense, Pack-Price Architecture (PPA), & 5-lever CFO margin simulator. | 🔜 *Next Release* | *In preparation for next push* |
| **03** | `03-Supply-Chain-SOP-Control-Tower` | **Archipelago Supply Chain & S&OP:** WAPE vs Forecast Bias across 7 Indonesian DCs, Modern Trade 95% OTIF SLA, `<70%` shelf-life rejection audit, & King's Dynamic Safety Stock. | 🔜 *Next Release* | *In preparation for next push* |
| **04** | `04-Ecommerce-Social-Commerce-Profitability` | **E-Commerce & Live Commerce P&L:** TikTok Shop & Shopee GMV-to-BCM waterfall, Double-Date 11.11 cash-burn audit, Outer-Island COD RTO, & grey-market price erosion defense. | 🔜 *Next Release* | *In preparation for next push* |

---

## Featured Live Preview — Project #1 (Power BI Executive Pro)

> Click any preview or launch the **[Interactive 3-Page Power BI Dashboard](https://pandooat.github.io/fmcg-indonesia-data-analyst-portfolio/01-Commercial-RTM-Analytics/powerbi/powerbi_interactive_mockup.html)** (with working Channel Slicer, Gregorian vs Hijriah Ramadan Bookmark Toggle, Stock Health filters, and live RGM What-If Simulator).

| Page 1 · Exec Commercial & Ramadan | Page 2 · RTM Stock Health & ND/WD/SIH | Page 3 · RGM Promo ROI & What-If |
| :---: | :---: | :---: |
| ![Exec Commercial](./01-Commercial-RTM-Analytics/powerbi/previews/pbi-page-01-exec-commercial.png) | ![RTM Stock Health](./01-Commercial-RTM-Analytics/powerbi/previews/pbi-page-02-rtm-stock-health.png) | ![RGM Promo What-If](./01-Commercial-RTM-Analytics/powerbi/previews/pbi-page-03-rgm-promo-whatif.png) |

---

## Quick Start (Reproduce Locally)

```bash
git clone https://github.com/pandooat/fmcg-indonesia-data-analyst-portfolio.git
cd fmcg-indonesia-data-analyst-portfolio
pip install -r requirements.txt

# Run Project #1 end-to-end (SQLite DB + 6 SQL audits + 4 charts)
cd 01-Commercial-RTM-Analytics
python scripts/01_generate_dataset.py
python scripts/02_run_analytics_and_charts.py
```

**Opening the Native Power BI Project (`.pbip`):**
1. Open `01-Commercial-RTM-Analytics/powerbi/FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip` in **Power BI Desktop**.
2. Go to **Home → Transform Data → Edit Parameters → `DataFolderPath`**, point it to your local `...\01-Commercial-RTM-Analytics\data` folder, and click **Apply Changes / Refresh**.

---

## Author

**Pandu Pramana Atmaja** — Data Analyst & Product Analytics  
GitHub: [@pandooat](https://github.com/pandooat) · Portfolio Website: [pandooat/profile-2026](https://github.com/pandooat/profile-2026) · License: [MIT](./LICENSE)
