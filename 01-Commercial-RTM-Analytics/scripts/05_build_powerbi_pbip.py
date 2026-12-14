"""
Native Power BI Desktop Project (.pbip) Generator — Emerald Analytics Executive Pro
===================================================================================
Membangun proyek Power BI Desktop kelas Principal BI Architect / MNC Executive
(TMDL Semantic Model + PBIR 3-Page 1440x810 Report + CY26SU11 + Emerald Analytics Pro Theme):

  - 11 Tabel Star Schema + Bridge Tables:
      dim_calendar (Time + Hijriah sort), dim_sku, dim_outlet, dim_region,
      dim_pvm_bridge (PVM Waterfall), dim_pnl_bridge (Gross-to-Net Waterfall),
      fact_primary_sales, fact_secondary_sales, fact_distributor_inventory,
      fact_market_audit, _Measures
  - Power Query Parameter `DataFolderPath` (portabel antar PC / GitHub)
  - 51 DAX Measures (Commercial P&L, Stock Health, Sales Force, NielsenIQ, RGM,
    KPI Display Rp M/Jt, Dynamic YoY Subtitles, & Conditional Formatting Colors)
  - 3 Halaman Executive Widescreen (1440x810, 16:9 FitToPage):
      1. Exec Commercial  (PVM Waterfall Bridge, Sub-Channel NSV, Ramadan Hijriah, Pack Tier)
      2. RTM & Stock Health (DOH Alert Bars + 30d/12d Ref Lines, NielsenIQ Quadrant Matrix, SFA Scorecard)
      3. RGM & Promo ROI  (Gross-to-Net Waterfall, Promo ROI + 1.0x Breakeven Line, Margin vs TTS, SKU Matrix)
  - Full-Bleed Deep Forest Header Bar + Native Page Navigator Pill Tabs + Styled Dropdown Slicers
  - Modern New Card (`cardVisual`) KPI Strip dengan Accent Bars & Dynamic DAX Benchmark Subtitles

Buka langsung di Power BI Desktop:
  powerbi/FMCG_Commercial_RTM/FMCG_Commercial_RTM.pbip
"""

from __future__ import annotations

import json
import shutil
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = (ROOT / "data").resolve()
PBI_ROOT = ROOT / "powerbi"
PROJ_DIR = PBI_ROOT / "FMCG_Commercial_RTM"
SM_DIR = PROJ_DIR / "FMCG_Commercial_RTM.SemanticModel"
RPT_DIR = PROJ_DIR / "FMCG_Commercial_RTM.Report"

NAMESPACE = uuid.UUID("7f3b9a10-2c4d-4e5f-8a6b-1c2d3e4f5a6b")
VISUAL_SCHEMA = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json"

# Palette — Emerald Analytics Executive Pro (IBCS / McKinsey Disciplined Tokens)
C_FOREST = "#0B1F1A"
C_FOREST_2 = "#132E27"
C_FOREST_3 = "#1B3F36"
C_TEAL = "#0D9488"
C_EMERALD = "#10B981"
C_MINT_SOFT = "#E6F4F0"
C_CANVAS = "#EEF4F2"
C_CARD = "#FFFFFF"
C_BORDER = "#D6E5E0"
C_DIVIDER = "#E6F0EC"
C_TEXT = "#0F2620"
C_MUTED = "#557068"
C_SLATE = "#94A3B8"
C_ROSE = "#D92D46"
C_AMBER = "#D97706"
C_GRID = "#E2ECE8"


def stable_guid(key: str) -> str:
    return str(uuid.uuid5(NAMESPACE, key))


def stable_id(key: str) -> str:
    return uuid.uuid5(NAMESPACE, key).hex[:20]


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def write_json(path: Path, obj: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


# Literal / Expression Helpers for PBIR
def lit(val: str) -> dict:
    return {"expr": {"Literal": {"Value": val}}}


def solid_color(hex_code: str) -> dict:
    return {"solid": {"color": lit(f"'{hex_code}'")}}


def msr_expr(prop: str, entity: str = "_Measures") -> dict:
    return {
        "expr": {
            "Measure": {
                "Expression": {"SourceRef": {"Entity": entity}},
                "Property": prop,
            }
        }
    }


def msr_color(prop: str, entity: str = "_Measures") -> dict:
    return {"solid": {"color": msr_expr(prop, entity)}}


# =============================================================================
# 1. EMERALD ANALYTICS EXECUTIVE PRO — POWER BI CUSTOM THEME JSON
# =============================================================================
def build_theme() -> dict:
    return {
        "name": "Emerald Analytics Pro — FMCG Executive",
        "dataColors": [
            C_TEAL,
            C_EMERALD,
            C_FOREST,
            C_ROSE,
            C_AMBER,
            "#14B8A6",
            "#476059",
            "#6EE7B7",
        ],
        "background": C_CARD,
        "foreground": C_TEXT,
        "foregroundNeutralSecondary": C_MUTED,
        "foregroundNeutralTertiary": C_SLATE,
        "backgroundLight": C_MINT_SOFT,
        "backgroundNeutral": C_BORDER,
        "tableAccent": C_TEAL,
        "good": C_EMERALD,
        "neutral": C_AMBER,
        "bad": C_ROSE,
        "maximum": C_TEAL,
        "center": "#6EE7B7",
        "minimum": C_ROSE,
        "textClasses": {
            "callout": {"fontSize": 22, "fontFace": "Segoe UI Bold", "color": C_TEXT},
            "title": {"fontSize": 12, "fontFace": "Segoe UI Bold", "color": C_TEXT},
            "header": {"fontSize": 10, "fontFace": "Segoe UI Semibold", "color": "#1E352F"},
            "label": {"fontSize": 9, "fontFace": "Segoe UI", "color": C_MUTED},
        },
        "visualStyles": {
            "*": {
                "*": {
                    "background": [{"show": True, "color": {"solid": {"color": C_CARD}}, "transparency": 0}],
                    "border": [
                        {
                            "show": True,
                            "color": {"solid": {"color": C_BORDER}},
                            "width": 1,
                            "radius": 10,
                        }
                    ],
                    "dropShadow": [
                        {
                            "show": True,
                            "position": "Outer",
                            "preset": "Custom",
                            "color": {"solid": {"color": C_FOREST}},
                            "shadowBlur": 12,
                            "shadowSpread": 0,
                            "shadowDistance": 3,
                            "angle": 90,
                            "transparency": 90,
                        }
                    ],
                    "title": [
                        {
                            "show": True,
                            "fontColor": {"solid": {"color": C_TEXT}},
                            "fontFamily": "Segoe UI Bold",
                            "fontSize": 11.5,
                            "titleWrap": True,
                        }
                    ],
                    "subTitle": [
                        {
                            "show": False,
                            "fontColor": {"solid": {"color": C_MUTED}},
                            "fontFamily": "Segoe UI",
                            "fontSize": 9,
                            "titleWrap": True,
                        }
                    ],
                    "divider": [
                        {
                            "show": False,
                            "color": {"solid": {"color": C_DIVIDER}},
                            "style": "solid",
                            "width": 1,
                        }
                    ],
                    "spacing": [
                        {
                            "spaceAboveSubtitle": 2,
                            "spaceAboveDivider": 6,
                            "spaceAbovePlotArea": 8,
                        }
                    ],
                    "categoryAxis": [
                        {
                            "showAxisTitle": False,
                            "labelColor": {"solid": {"color": C_MUTED}},
                            "fontFamily": "Segoe UI",
                            "fontSize": 9,
                            "gridlineShow": False,
                            "concatenateLabels": False,
                        }
                    ],
                    "valueAxis": [
                        {
                            "showAxisTitle": False,
                            "labelColor": {"solid": {"color": C_MUTED}},
                            "fontFamily": "Segoe UI",
                            "fontSize": 9,
                            "gridlineShow": True,
                            "gridlineStyle": "dotted",
                            "gridlineColor": {"solid": {"color": C_GRID}},
                            "gridlineThickness": 1,
                        }
                    ],
                    "legend": [
                        {
                            "show": True,
                            "position": "TopRight",
                            "showTitle": False,
                            "labelColor": {"solid": {"color": C_MUTED}},
                            "fontFamily": "Segoe UI Semibold",
                            "fontSize": 9,
                        }
                    ],
                    "visualHeader": [
                        {
                            "background": {"solid": {"color": C_CARD}},
                            "border": {"solid": {"color": C_BORDER}},
                            "foreground": {"solid": {"color": C_MUTED}},
                            "transparency": 0,
                        }
                    ],
                }
            },
            "page": {
                "*": {
                    "background": [{"color": {"solid": {"color": C_CANVAS}}, "transparency": 0}],
                    "outspace": [{"color": {"solid": {"color": "#E2ECE9"}}, "transparency": 0}],
                }
            },
            "cardVisual": {
                "*": {
                    "layout": [
                        {
                            "$id": "default",
                            "cellPadding": 0,
                            "paddingIndividual": True,
                            "topMargin": 4,
                            "bottomMargin": 4,
                            "leftMargin": 12,
                            "rightMargin": 10,
                            "backgroundShow": False,
                        }
                    ],
                    "fillCustom": [
                        {
                            "$id": "default",
                            "show": False,
                        }
                    ],
                    "outline": [
                        {
                            "$id": "default",
                            "show": False,
                        }
                    ],
                    "shadowCustom": [
                        {
                            "$id": "default",
                            "show": False,
                        }
                    ],
                    "value": [
                        {
                            "$id": "default",
                            "fontFamily": "Segoe UI Bold",
                            "fontSize": 22,
                            "bold": True,
                            "fontColor": {"solid": {"color": C_TEXT}},
                            "horizontalAlignment": "left",
                            "labelDisplayUnits": 1,
                        }
                    ],
                    "label": [
                        {
                            "$id": "default",
                            "show": False,
                        }
                    ],
                }
            },
            "waterfallChart": {
                "*": {
                    "sentimentColors": [
                        {
                            "increaseFill": {"solid": {"color": C_EMERALD}},
                            "decreaseFill": {"solid": {"color": C_ROSE}},
                            "totalFill": {"solid": {"color": C_FOREST}},
                            "otherFill": {"solid": {"color": C_TEAL}},
                        }
                    ],
                    "labels": [
                        {
                            "show": True,
                            "color": {"solid": {"color": C_TEXT}},
                            "fontFamily": "Segoe UI Semibold",
                            "fontSize": 9,
                            "bold": True,
                            "labelDisplayUnits": 1,
                        }
                    ],
                }
            },
            "clusteredBarChart": {
                "*": {
                    "labels": [
                        {
                            "show": True,
                            "color": {"solid": {"color": C_TEXT}},
                            "fontFamily": "Segoe UI Semibold",
                            "fontSize": 9,
                            "bold": True,
                        }
                    ],
                }
            },
            "clusteredColumnChart": {
                "*": {
                    "labels": [
                        {
                            "show": True,
                            "color": {"solid": {"color": C_TEXT}},
                            "fontFamily": "Segoe UI Semibold",
                            "fontSize": 9,
                            "bold": True,
                        }
                    ],
                }
            },
            "lineChart": {
                "*": {
                    "lineStyles": [
                        {
                            "strokeWidth": 3,
                            "lineChartType": "smooth",
                            "showMarker": True,
                            "markerSize": 4,
                        }
                    ],
                    "labels": [
                        {
                            "show": False,
                        }
                    ],
                    "seriesLabels": [
                        {
                            "show": True,
                            "enableBackground": True,
                            "seriesMatchColor": True,
                            "bold": True,
                            "textSize": 9,
                        }
                    ],
                }
            },
            "scatterChart": {
                "*": {
                    "categoryLabels": [
                        {
                            "show": True,
                            "color": {"solid": {"color": C_TEXT}},
                            "fontFamily": "Segoe UI Semibold",
                            "fontSize": 9,
                            "bold": True,
                        }
                    ],
                    "fillPoint": [{"show": True}],
                }
            },
            "slicer": {
                "*": {
                    "background": [{"show": True, "color": {"solid": {"color": C_FOREST_2}}, "transparency": 0}],
                    "border": [
                        {
                            "show": True,
                            "color": {"solid": {"color": "#265246"}},
                            "width": 1,
                            "radius": 6,
                        }
                    ],
                    "dropShadow": [{"show": False}],
                    "title": [
                        {
                            "show": True,
                            "fontColor": {"solid": {"color": "#8CC4B3"}},
                            "fontFamily": "Segoe UI Semibold",
                            "fontSize": 8.5,
                        }
                    ],
                    "header": [{"show": False}],
                    "dropdown": [
                        {
                            "borderColor": {"solid": {"color": "#2E6153"}},
                            "accentBarShow": True,
                            "borderRadius": 4,
                        }
                    ],
                    "items": [
                        {
                            "fontColor": {"solid": {"color": "#FFFFFF"}},
                            "background": {"solid": {"color": C_FOREST_3}},
                            "fontSize": 9.5,
                            "padding": 3,
                        }
                    ],
                }
            },
            "tableEx": {
                "*": {
                    "columnHeaders": [
                        {
                            "fontColor": {"solid": {"color": "#FFFFFF"}},
                            "backColor": {"solid": {"color": C_FOREST}},
                            "fontSize": 9.5,
                            "fontFamily": "Segoe UI Semibold",
                            "bold": True,
                            "wordWrap": True,
                        }
                    ],
                    "values": [
                        {
                            "fontColorPrimary": {"solid": {"color": C_TEXT}},
                            "backColorPrimary": {"solid": {"color": C_CARD}},
                            "fontColorSecondary": {"solid": {"color": "#1E352F"}},
                            "backColorSecondary": {"solid": {"color": "#F5FAF8"}},
                            "fontSize": 9.5,
                            "fontFamily": "Segoe UI",
                        }
                    ],
                    "total": [
                        {
                            "totals": True,
                            "fontColor": {"solid": {"color": C_FOREST}},
                            "backColor": {"solid": {"color": C_MINT_SOFT}},
                            "fontFamily": "Segoe UI Bold",
                            "fontSize": 9.5,
                            "bold": True,
                        }
                    ],
                    "grid": [
                        {
                            "gridHorizontal": True,
                            "gridHorizontalColor": {"solid": {"color": "#DFECE7"}},
                            "gridHorizontalWeight": 1,
                            "gridVertical": False,
                            "rowPadding": 5,
                            "textSize": 9.5,
                            "outlineColor": {"solid": {"color": C_TEAL}},
                            "outlineWeight": 1,
                        }
                    ],
                }
            },
            "shape": {
                "*": {
                    "background": [{"show": False}],
                    "border": [{"show": False}],
                    "dropShadow": [{"show": False}],
                    "visualHeader": [{"show": False}],
                }
            },
            "pageNavigator": {
                "*": {
                    "background": [{"show": False}],
                    "border": [{"show": False}],
                    "dropShadow": [{"show": False}],
                    "visualHeader": [{"show": False}],
                }
            },
        },
    }


# =============================================================================
# 2. TMDL SEMANTIC MODEL BUILDERS (11 TABLES + 51 EXECUTIVE DAX MEASURES)
# =============================================================================
def build_semantic_model() -> None:
    def_dir = SM_DIR / "definition"
    tables_dir = def_dir / "tables"

    write_json(
        SM_DIR / "definition.pbism",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json",
            "version": "4.2",
            "settings": {},
        },
    )

    write_text(def_dir / "database.tmdl", "database\n\tcompatibilityLevel: 1567\n")

    write_text(
        def_dir / "model.tmdl",
        "\n".join(
            [
                "model Model",
                "\tculture: en-US",
                "\tdefaultPowerBIDataSourceVersion: powerBI_V3",
                "\tsourceQueryCulture: en-US",
                "\tdataAccessOptions",
                "\t\tlegacyRedirects",
                "\t\treturnErrorValuesAsNull",
                "",
                "ref table dim_calendar",
                "ref table dim_sku",
                "ref table dim_outlet",
                "ref table dim_region",
                "ref table dim_pvm_bridge",
                "ref table dim_pnl_bridge",
                "ref table fact_primary_sales",
                "ref table fact_secondary_sales",
                "ref table fact_distributor_inventory",
                "ref table fact_market_audit",
                "ref table _Measures",
                "",
                "ref cultureInfo en-US",
                "",
            ]
        ),
    )

    write_text(def_dir / "cultures" / "en-US.tmdl", "cultureInfo en-US\n")

    data_path_str = str(DATA_DIR).replace('"', '""')
    write_text(
        def_dir / "expressions.tmdl",
        "\n".join(
            [
                f'expression DataFolderPath = "{data_path_str}" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]',
                f"\tlineageTag: {stable_guid('param:DataFolderPath')}",
                "",
            ]
        ),
    )

    # Clean Star Schema Relationships (13 active, zero ambiguity)
    rels = [
        ("fact_secondary_sales", "sale_date", "dim_calendar", "date"),
        ("fact_secondary_sales", "sku_id", "dim_sku", "sku_id"),
        ("fact_secondary_sales", "outlet_id", "dim_outlet", "outlet_id"),
        ("dim_outlet", "region", "dim_region", "region"),
        ("fact_primary_sales", "sale_date", "dim_calendar", "date"),
        ("fact_primary_sales", "sku_id", "dim_sku", "sku_id"),
        ("fact_primary_sales", "region", "dim_region", "region"),
        ("fact_distributor_inventory", "month_start_date", "dim_calendar", "date"),
        ("fact_distributor_inventory", "sku_id", "dim_sku", "sku_id"),
        ("fact_distributor_inventory", "region", "dim_region", "region"),
        ("fact_market_audit", "month_start_date", "dim_calendar", "date"),
        ("fact_market_audit", "sku_id", "dim_sku", "sku_id"),
        ("fact_market_audit", "region", "dim_region", "region"),
    ]
    rel_lines: list[str] = []
    for ft, fc, tt, tc in rels:
        rid = stable_guid(f"rel:{ft}.{fc}->{tt}.{tc}")
        rel_lines.extend([f"relationship {rid}", f"\tfromColumn: {ft}.{fc}", f"\ttoColumn: {tt}.{tc}", ""])
    write_text(def_dir / "relationships.tmdl", "\n".join(rel_lines))

    # --- dim_calendar ---
    write_text(
        tables_dir / "dim_calendar.tmdl",
        f"""table dim_calendar
\tlineageTag: {stable_guid('tbl:dim_calendar')}
\tdataCategory: Time

\tcolumn date
\t\tdataType: dateTime
\t\tisKey
\t\tformatString: Short Date
\t\tlineageTag: {stable_guid('col:dim_calendar.date')}
\t\tsummarizeBy: none
\t\tsourceColumn: date

\tcolumn year
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:dim_calendar.year')}
\t\tsummarizeBy: none
\t\tsourceColumn: year

\tcolumn month
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:dim_calendar.month')}
\t\tsummarizeBy: none
\t\tsourceColumn: month

\tcolumn week_num
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:dim_calendar.week_num')}
\t\tsummarizeBy: none
\t\tsourceColumn: week_num

\tcolumn is_payday
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:dim_calendar.is_payday')}
\t\tsummarizeBy: none
\t\tsourceColumn: is_payday

\tcolumn is_double_date
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:dim_calendar.is_double_date')}
\t\tsummarizeBy: none
\t\tsourceColumn: is_double_date

\tcolumn hijri_ramadan_week
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_calendar.hijri_ramadan_week')}
\t\tsummarizeBy: none
\t\tsourceColumn: hijri_ramadan_week
\t\tsortByColumn: hijri_week_order

\tcolumn hijri_week_order
\t\tdataType: int64
\t\tisHidden
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:dim_calendar.hijri_week_order')}
\t\tsummarizeBy: none
\t\tsourceColumn: hijri_week_order

\tpartition dim_calendar = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents(DataFolderPath & "\\dim_calendar.csv"), [Delimiter=",", Columns=7, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {{{{"date", type date}}, {{"year", Int64.Type}}, {{"month", Int64.Type}}, {{"week_num", Int64.Type}}, {{"is_payday", Int64.Type}}, {{"is_double_date", Int64.Type}}, {{"hijri_ramadan_week", type text}}}}),
\t\t\t    AddedOrder = Table.AddColumn(ChangedType, "hijri_week_order", each
\t\t\t        if [hijri_ramadan_week] = "R-4" then 1
\t\t\t        else if [hijri_ramadan_week] = "R-3" then 2
\t\t\t        else if [hijri_ramadan_week] = "R-2" then 3
\t\t\t        else if [hijri_ramadan_week] = "R-1" then 4
\t\t\t        else if [hijri_ramadan_week] = "RAMADAN_W1" then 5
\t\t\t        else if [hijri_ramadan_week] = "RAMADAN_W2" then 6
\t\t\t        else if [hijri_ramadan_week] = "RAMADAN_W3" then 7
\t\t\t        else if [hijri_ramadan_week] = "RAMADAN_W4" then 8
\t\t\t        else if [hijri_ramadan_week] = "LEBARAN_W" then 9
\t\t\t        else if [hijri_ramadan_week] = "L+1" then 10
\t\t\t        else if [hijri_ramadan_week] = "L+2" then 11
\t\t\t        else 99, Int64.Type)
\t\t\tin
\t\t\t    AddedOrder
\t\t\t```
""",
    )

    # --- dim_sku ---
    write_text(
        tables_dir / "dim_sku.tmdl",
        f"""table dim_sku
\tlineageTag: {stable_guid('tbl:dim_sku')}

\tcolumn sku_id
\t\tdataType: string
\t\tisKey
\t\tlineageTag: {stable_guid('col:dim_sku.sku_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: sku_id

\tcolumn sku_name
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_sku.sku_name')}
\t\tsummarizeBy: none
\t\tsourceColumn: sku_name

\tcolumn brand
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_sku.brand')}
\t\tsummarizeBy: none
\t\tsourceColumn: brand

\tcolumn category
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_sku.category')}
\t\tsummarizeBy: none
\t\tsourceColumn: category

\tcolumn pack_tier
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_sku.pack_tier')}
\t\tsummarizeBy: none
\t\tsourceColumn: pack_tier

\tcolumn uom_pcs_per_carton
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:dim_sku.uom_pcs_per_carton')}
\t\tsummarizeBy: none
\t\tsourceColumn: uom_pcs_per_carton

\tcolumn volume_ml_or_g
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:dim_sku.volume_ml_or_g')}
\t\tsummarizeBy: none
\t\tsourceColumn: volume_ml_or_g

\tcolumn list_price_per_carton
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:dim_sku.list_price_per_carton')}
\t\tsummarizeBy: none
\t\tsourceColumn: list_price_per_carton

\tcolumn cogs_per_carton
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:dim_sku.cogs_per_carton')}
\t\tsummarizeBy: none
\t\tsourceColumn: cogs_per_carton

\tpartition dim_sku = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents(DataFolderPath & "\\dim_sku.csv"), [Delimiter=",", Columns=9, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {{{{"sku_id", type text}}, {{"sku_name", type text}}, {{"brand", type text}}, {{"category", type text}}, {{"pack_tier", type text}}, {{"uom_pcs_per_carton", Int64.Type}}, {{"volume_ml_or_g", Int64.Type}}, {{"list_price_per_carton", type number}}, {{"cogs_per_carton", type number}}}})
\t\t\tin
\t\t\t    ChangedType
\t\t\t```
""",
    )

    # --- dim_region ---
    write_text(
        tables_dir / "dim_region.tmdl",
        f"""table dim_region
\tlineageTag: {stable_guid('tbl:dim_region')}

\tcolumn region
\t\tdataType: string
\t\tisKey
\t\tlineageTag: {stable_guid('col:dim_region.region')}
\t\tsummarizeBy: none
\t\tsourceColumn: region

\tcolumn geo_zone
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_region.geo_zone')}
\t\tsummarizeBy: none
\t\tsourceColumn: geo_zone

\tcolumn target_doh_days
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:dim_region.target_doh_days')}
\t\tsummarizeBy: none
\t\tsourceColumn: target_doh_days

\tpartition dim_region = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = #table(
\t\t\t        type table [region = text, geo_zone = text, target_doh_days = Int64.Type],
\t\t\t        {{
\t\t\t            {{"Jabodetabek", "Java (Ideal 14-21d)", 19}},
\t\t\t            {{"West Java", "Java (Ideal 14-21d)", 19}},
\t\t\t            {{"Central Java", "Java (Ideal 14-21d)", 19}},
\t\t\t            {{"East Java", "Java (Ideal 14-21d)", 19}},
\t\t\t            {{"Sumatera", "Outer Java (Ideal 25-35d)", 28}},
\t\t\t            {{"Kalimantan", "Outer Java (Ideal 25-35d)", 28}},
\t\t\t            {{"Sulawesi", "Outer Java (Ideal 25-35d)", 28}}
\t\t\t        }}
\t\t\t    )
\t\t\tin
\t\t\t    Source
\t\t\t```
""",
    )

    # --- dim_pvm_bridge (Disconnected Bridge for PVM Waterfall Chart) ---
    write_text(
        tables_dir / "dim_pvm_bridge.tmdl",
        f"""table dim_pvm_bridge
\tlineageTag: {stable_guid('tbl:dim_pvm_bridge')}

\tcolumn step_order
\t\tdataType: int64
\t\tisHidden
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:dim_pvm_bridge.step_order')}
\t\tsummarizeBy: none
\t\tsourceColumn: step_order

\tcolumn step_label
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_pvm_bridge.step_label')}
\t\tsummarizeBy: none
\t\tsourceColumn: step_label
\t\tsortByColumn: step_order

\tpartition dim_pvm_bridge = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = #table(
\t\t\t        type table [step_order = Int64.Type, step_label = text],
\t\t\t        {{
\t\t\t            {{1, "LY NSV Base"}},
\t\t\t            {{2, "Volume Effect"}},
\t\t\t            {{3, "Mix Effect"}},
\t\t\t            {{4, "Price Effect"}}
\t\t\t        }}
\t\t\t    )
\t\t\tin
\t\t\t    Source
\t\t\t```
""",
    )

    # --- dim_pnl_bridge (Disconnected Bridge for Gross-to-Net P&L Waterfall Chart) ---
    write_text(
        tables_dir / "dim_pnl_bridge.tmdl",
        f"""table dim_pnl_bridge
\tlineageTag: {stable_guid('tbl:dim_pnl_bridge')}

\tcolumn step_order
\t\tdataType: int64
\t\tisHidden
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:dim_pnl_bridge.step_order')}
\t\tsummarizeBy: none
\t\tsourceColumn: step_order

\tcolumn step_label
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_pnl_bridge.step_label')}
\t\tsummarizeBy: none
\t\tsourceColumn: step_label
\t\tsortByColumn: step_order

\tpartition dim_pnl_bridge = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = #table(
\t\t\t        type table [step_order = Int64.Type, step_label = text],
\t\t\t        {{
\t\t\t            {{1, "Gross Sales (GSV)"}},
\t\t\t            {{2, "Trade Spend (-TTS)"}},
\t\t\t            {{3, "COGS (-HPP)"}}
\t\t\t        }}
\t\t\t    )
\t\t\tin
\t\t\t    Source
\t\t\t```
""",
    )

    # --- dim_outlet ---
    write_text(
        tables_dir / "dim_outlet.tmdl",
        f"""table dim_outlet
\tlineageTag: {stable_guid('tbl:dim_outlet')}

\tcolumn outlet_id
\t\tdataType: string
\t\tisKey
\t\tlineageTag: {stable_guid('col:dim_outlet.outlet_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: outlet_id

\tcolumn outlet_name
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_outlet.outlet_name')}
\t\tsummarizeBy: none
\t\tsourceColumn: outlet_name

\tcolumn channel
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_outlet.channel')}
\t\tsummarizeBy: none
\t\tsourceColumn: channel

\tcolumn sub_channel
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_outlet.sub_channel')}
\t\tsummarizeBy: none
\t\tsourceColumn: sub_channel

\tcolumn region
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_outlet.region')}
\t\tsummarizeBy: none
\t\tsourceColumn: region

\tcolumn distributor_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:dim_outlet.distributor_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: distributor_id

\tcolumn monthly_category_potential_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:dim_outlet.monthly_category_potential_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: monthly_category_potential_idr

\tpartition dim_outlet = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents(DataFolderPath & "\\dim_outlet.csv"), [Delimiter=",", Columns=7, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {{{{"outlet_id", type text}}, {{"outlet_name", type text}}, {{"channel", type text}}, {{"sub_channel", type text}}, {{"region", type text}}, {{"distributor_id", type text}}, {{"monthly_category_potential_idr", type number}}}})
\t\t\tin
\t\t\t    ChangedType
\t\t\t```
""",
    )

    # --- fact_primary_sales ---
    write_text(
        tables_dir / "fact_primary_sales.tmdl",
        f"""table fact_primary_sales
\tlineageTag: {stable_guid('tbl:fact_primary_sales')}

\tcolumn sale_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tlineageTag: {stable_guid('col:fact_primary_sales.sale_date')}
\t\tsummarizeBy: none
\t\tsourceColumn: sale_date

\tcolumn distributor_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_primary_sales.distributor_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: distributor_id

\tcolumn region
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_primary_sales.region')}
\t\tsummarizeBy: none
\t\tsourceColumn: region

\tcolumn sku_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_primary_sales.sku_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: sku_id

\tcolumn cartons_sold
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_primary_sales.cartons_sold')}
\t\tsummarizeBy: sum
\t\tsourceColumn: cartons_sold

\tcolumn gsv_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_primary_sales.gsv_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: gsv_idr

\tcolumn trade_spend_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_primary_sales.trade_spend_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: trade_spend_idr

\tcolumn nsv_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_primary_sales.nsv_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: nsv_idr

\tpartition fact_primary_sales = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents(DataFolderPath & "\\fact_primary_sales.csv"), [Delimiter=",", Columns=8, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {{{{"sale_date", type date}}, {{"distributor_id", type text}}, {{"region", type text}}, {{"sku_id", type text}}, {{"cartons_sold", Int64.Type}}, {{"gsv_idr", type number}}, {{"trade_spend_idr", type number}}, {{"nsv_idr", type number}}}})
\t\t\tin
\t\t\t    ChangedType
\t\t\t```
""",
    )

    # --- fact_secondary_sales ---
    write_text(
        tables_dir / "fact_secondary_sales.tmdl",
        f"""table fact_secondary_sales
\tlineageTag: {stable_guid('tbl:fact_secondary_sales')}

\tcolumn invoice_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.invoice_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: invoice_id

\tcolumn sale_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.sale_date')}
\t\tsummarizeBy: none
\t\tsourceColumn: sale_date

\tcolumn outlet_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.outlet_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: outlet_id

\tcolumn distributor_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.distributor_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: distributor_id

\tcolumn sku_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.sku_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: sku_id

\tcolumn qty_cartons
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.qty_cartons')}
\t\tsummarizeBy: sum
\t\tsourceColumn: qty_cartons

\tcolumn gsv_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.gsv_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: gsv_idr

\tcolumn promo_flag
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.promo_flag')}
\t\tsummarizeBy: none
\t\tsourceColumn: promo_flag

\tcolumn trade_spend_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.trade_spend_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: trade_spend_idr

\tcolumn nsv_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.nsv_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: nsv_idr

\tcolumn is_returned
\t\tdataType: int64
\t\tformatString: 0
\t\tlineageTag: {stable_guid('col:fact_secondary_sales.is_returned')}
\t\tsummarizeBy: none
\t\tsourceColumn: is_returned

\tpartition fact_secondary_sales = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents(DataFolderPath & "\\fact_secondary_sales.csv"), [Delimiter=",", Columns=11, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    ChangedType = Table.TransformColumnTypes(PromotedHeaders, {{{{"invoice_id", type text}}, {{"sale_date", type date}}, {{"outlet_id", type text}}, {{"distributor_id", type text}}, {{"sku_id", type text}}, {{"qty_cartons", Int64.Type}}, {{"gsv_idr", type number}}, {{"promo_flag", Int64.Type}}, {{"trade_spend_idr", type number}}, {{"nsv_idr", type number}}, {{"is_returned", Int64.Type}}}})
\t\t\tin
\t\t\t    ChangedType
\t\t\t```
""",
    )

    # --- fact_distributor_inventory ---
    write_text(
        tables_dir / "fact_distributor_inventory.tmdl",
        f"""table fact_distributor_inventory
\tlineageTag: {stable_guid('tbl:fact_distributor_inventory')}

\tcolumn snapshot_month
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_distributor_inventory.snapshot_month')}
\t\tsummarizeBy: none
\t\tsourceColumn: snapshot_month

\tcolumn month_start_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tlineageTag: {stable_guid('col:fact_distributor_inventory.month_start_date')}
\t\tsummarizeBy: none
\t\tsourceColumn: month_start_date

\tcolumn distributor_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_distributor_inventory.distributor_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: distributor_id

\tcolumn region
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_distributor_inventory.region')}
\t\tsummarizeBy: none
\t\tsourceColumn: region

\tcolumn sku_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_distributor_inventory.sku_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: sku_id

\tcolumn ending_stock_cartons
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_distributor_inventory.ending_stock_cartons')}
\t\tsummarizeBy: sum
\t\tsourceColumn: ending_stock_cartons

\tcolumn near_expiry_cartons
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_distributor_inventory.near_expiry_cartons')}
\t\tsummarizeBy: sum
\t\tsourceColumn: near_expiry_cartons

\tpartition fact_distributor_inventory = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents(DataFolderPath & "\\fact_distributor_inventory.csv"), [Delimiter=",", Columns=6, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    AddedDate = Table.AddColumn(PromotedHeaders, "month_start_date", each Date.FromText([snapshot_month] & "-01"), type date),
\t\t\t    ChangedType = Table.TransformColumnTypes(AddedDate, {{{{"snapshot_month", type text}}, {{"distributor_id", type text}}, {{"region", type text}}, {{"sku_id", type text}}, {{"ending_stock_cartons", Int64.Type}}, {{"near_expiry_cartons", Int64.Type}}}})
\t\t\tin
\t\t\t    ChangedType
\t\t\t```
""",
    )

    # --- fact_market_audit ---
    write_text(
        tables_dir / "fact_market_audit.tmdl",
        f"""table fact_market_audit
\tlineageTag: {stable_guid('tbl:fact_market_audit')}

\tcolumn audit_month
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_market_audit.audit_month')}
\t\tsummarizeBy: none
\t\tsourceColumn: audit_month

\tcolumn month_start_date
\t\tdataType: dateTime
\t\tformatString: Short Date
\t\tlineageTag: {stable_guid('col:fact_market_audit.month_start_date')}
\t\tsummarizeBy: none
\t\tsourceColumn: month_start_date

\tcolumn region
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_market_audit.region')}
\t\tsummarizeBy: none
\t\tsourceColumn: region

\tcolumn channel
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_market_audit.channel')}
\t\tsummarizeBy: none
\t\tsourceColumn: channel

\tcolumn sku_id
\t\tdataType: string
\t\tlineageTag: {stable_guid('col:fact_market_audit.sku_id')}
\t\tsummarizeBy: none
\t\tsourceColumn: sku_id

\tcolumn brand_sales_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_market_audit.brand_sales_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: brand_sales_idr

\tcolumn category_sales_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_market_audit.category_sales_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: category_sales_idr

\tcolumn stores_handling
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_market_audit.stores_handling')}
\t\tsummarizeBy: sum
\t\tsourceColumn: stores_handling

\tcolumn total_universe_stores
\t\tdataType: int64
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_market_audit.total_universe_stores')}
\t\tsummarizeBy: sum
\t\tsourceColumn: total_universe_stores

\tcolumn handling_store_cat_sales_idr
\t\tdataType: double
\t\tformatString: #,0
\t\tlineageTag: {stable_guid('col:fact_market_audit.handling_store_cat_sales_idr')}
\t\tsummarizeBy: sum
\t\tsourceColumn: handling_store_cat_sales_idr

\tcolumn brand_avg_price_per_unit
\t\tdataType: double
\t\tformatString: #,0.0
\t\tlineageTag: {stable_guid('col:fact_market_audit.brand_avg_price_per_unit')}
\t\tsummarizeBy: average
\t\tsourceColumn: brand_avg_price_per_unit

\tcolumn category_avg_price_per_unit
\t\tdataType: double
\t\tformatString: #,0.0
\t\tlineageTag: {stable_guid('col:fact_market_audit.category_avg_price_per_unit')}
\t\tsummarizeBy: average
\t\tsourceColumn: category_avg_price_per_unit

\tpartition fact_market_audit = m
\t\tmode: import
\t\tsource = ```
\t\t\tlet
\t\t\t    Source = Csv.Document(File.Contents(DataFolderPath & "\\fact_market_audit.csv"), [Delimiter=",", Columns=11, Encoding=65001, QuoteStyle=QuoteStyle.None]),
\t\t\t    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
\t\t\t    AddedDate = Table.AddColumn(PromotedHeaders, "month_start_date", each Date.FromText([audit_month] & "-01"), type date),
\t\t\t    ChangedType = Table.TransformColumnTypes(AddedDate, {{{{"audit_month", type text}}, {{"region", type text}}, {{"channel", type text}}, {{"sku_id", type text}}, {{"brand_sales_idr", type number}}, {{"category_sales_idr", type number}}, {{"stores_handling", Int64.Type}}, {{"total_universe_stores", Int64.Type}}, {{"handling_store_cat_sales_idr", type number}}, {{"brand_avg_price_per_unit", type number}}, {{"category_avg_price_per_unit", type number}}}})
\t\t\tin
\t\t\t    ChangedType
\t\t\t```
""",
    )

    # --- _Measures (51 Executive DAX Measures across 7 Display Folders) ---
    measures = [
        # 01 Commercial & P&L
        ("Secondary Cartons", "01 Commercial & P&L", "#,0", "CALCULATE(SUM(fact_secondary_sales[qty_cartons]), fact_secondary_sales[is_returned] = 0)"),
        ("Secondary GSV (IDR)", "01 Commercial & P&L", "#,0", "CALCULATE(SUM(fact_secondary_sales[gsv_idr]), fact_secondary_sales[is_returned] = 0)"),
        ("Total Trade Spend (IDR)", "01 Commercial & P&L", "#,0", "CALCULATE(SUM(fact_secondary_sales[trade_spend_idr]), fact_secondary_sales[is_returned] = 0)"),
        ("TTS % of GSV", "01 Commercial & P&L", "0.0%", "DIVIDE([Total Trade Spend (IDR)], [Secondary GSV (IDR)], 0)"),
        ("Secondary NSV (IDR)", "01 Commercial & P&L", "#,0", "CALCULATE(SUM(fact_secondary_sales[nsv_idr]), fact_secondary_sales[is_returned] = 0)"),
        ("Realization Rate", "01 Commercial & P&L", "0.0%", "DIVIDE([Secondary NSV (IDR)], [Secondary GSV (IDR)], 0)"),
        ("Secondary COGS (IDR)", "01 Commercial & P&L", "#,0", "SUMX(FILTER(fact_secondary_sales, fact_secondary_sales[is_returned] = 0), fact_secondary_sales[qty_cartons] * RELATED(dim_sku[cogs_per_carton]))"),
        ("Gross Profit (IDR)", "01 Commercial & P&L", "#,0", "[Secondary NSV (IDR)] - [Secondary COGS (IDR)]"),
        ("Gross Margin %", "01 Commercial & P&L", "0.0%", "DIVIDE([Gross Profit (IDR)], [Secondary NSV (IDR)], 0)"),
        ("Return Rate %", "01 Commercial & P&L", "0.00%", "DIVIDE(CALCULATE(COUNTROWS(fact_secondary_sales), fact_secondary_sales[is_returned] = 1), COUNTROWS(fact_secondary_sales), 0)"),
        # 02 Stock Health & 3-Tier
        ("Primary Cartons", "02 Stock Health", "#,0", "SUM(fact_primary_sales[cartons_sold])"),
        ("P/S Ratio", "02 Stock Health", "0.00", "VAR LatestDt = MAX(fact_distributor_inventory[month_start_date]) VAR PrimM = CALCULATE([Primary Cartons], dim_calendar[year] = YEAR(LatestDt), dim_calendar[month] = MONTH(LatestDt)) VAR SecM = CALCULATE([Secondary Cartons], dim_calendar[year] = YEAR(LatestDt), dim_calendar[month] = MONTH(LatestDt)) RETURN DIVIDE(PrimM, SecM, 0)"),
        ("Ending Stock Cartons", "02 Stock Health", "#,0", "VAR LatestDt = MAX(fact_distributor_inventory[month_start_date]) RETURN CALCULATE(SUM(fact_distributor_inventory[ending_stock_cartons]), fact_distributor_inventory[month_start_date] = LatestDt)"),
        ("SLOB Cartons", "02 Stock Health", "#,0", "VAR LatestDt = MAX(fact_distributor_inventory[month_start_date]) RETURN CALCULATE(SUM(fact_distributor_inventory[near_expiry_cartons]), fact_distributor_inventory[month_start_date] = LatestDt)"),
        ("SLOB %", "02 Stock Health", "0.0%", "DIVIDE([SLOB Cartons], [Ending Stock Cartons], 0)"),
        ("SLOB COGS At-Risk (Rp Jt)", "02 Stock Health", r"\R\p #,0.0\ \J\t", "VAR LatestDt = MAX(fact_distributor_inventory[month_start_date]) RETURN DIVIDE(SUMX(FILTER(fact_distributor_inventory, fact_distributor_inventory[month_start_date] = LatestDt), fact_distributor_inventory[near_expiry_cartons] * RELATED(dim_sku[cogs_per_carton])), 1000000, 0)"),
        ("Distributor DOH (Days)", "02 Stock Health", r"0.0\ \d", "VAR LatestDt = MAX(fact_distributor_inventory[month_start_date]) VAR LatestSec = CALCULATE([Secondary Cartons], dim_calendar[year] = YEAR(LatestDt), dim_calendar[month] = MONTH(LatestDt)) RETURN DIVIDE([Ending Stock Cartons], DIVIDE(LatestSec, 30, 0), 0)"),
        # 03 Sales Force
        ("Active Outlets (AO)", "03 Sales Force", "#,0", "CALCULATE(DISTINCTCOUNT(fact_secondary_sales[outlet_id]), fact_secondary_sales[is_returned] = 0)"),
        ("Effective Calls (EC)", "03 Sales Force", "#,0", "CALCULATE(DISTINCTCOUNT(fact_secondary_sales[invoice_id]), fact_secondary_sales[is_returned] = 0)"),
        ("Order Frequency", "03 Sales Force", "0.0", "DIVIDE([Effective Calls (EC)], [Active Outlets (AO)], 0)"),
        ("Lines Per Bill (LPB)", "03 Sales Force", "0.00", "DIVIDE(CALCULATE(COUNTROWS(fact_secondary_sales), fact_secondary_sales[is_returned] = 0), [Effective Calls (EC)], 0)"),
        ("Drop Size (Rp Jt)", "03 Sales Force", r"\R\p #,0.00\ \J\t", "DIVIDE([Secondary NSV (IDR)], [Effective Calls (EC)] * 1000000, 0)"),
        ("Drop Size (IDR)", "03 Sales Force", "#,0", "DIVIDE([Secondary NSV (IDR)], [Effective Calls (EC)], 0)"),
        # 04 NielsenIQ
        ("Value Share %", "04 NielsenIQ", "0.0%", "DIVIDE(SUM(fact_market_audit[brand_sales_idr]), SUM(fact_market_audit[category_sales_idr]), 0)"),
        ("Numeric Distribution (ND %)", "04 NielsenIQ", "0.0%", "DIVIDE(SUM(fact_market_audit[stores_handling]), SUM(fact_market_audit[total_universe_stores]), 0)"),
        ("Weighted Distribution (WD %)", "04 NielsenIQ", "0.0%", "DIVIDE(SUM(fact_market_audit[handling_store_cat_sales_idr]), SUM(fact_market_audit[category_sales_idr]), 0)"),
        ("Share in Handlers (SIH %)", "04 NielsenIQ", "0.0%", "DIVIDE([Value Share %], [Weighted Distribution (WD %)], 0)"),
        ("Category Sales (Rp M)", "04 NielsenIQ", r"\R\p #,0.0\ \M", "DIVIDE(SUM(fact_market_audit[category_sales_idr]), 1000000000, 0)"),
        # 05 RGM: PVM & Promo ROI
        ("NSV LY (IDR)", "05 RGM", "#,0", "VAR CurYear = MAX(dim_calendar[year]) RETURN CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurYear - 1)"),
        ("Qty LY (Cartons)", "05 RGM", "#,0", "VAR CurYear = MAX(dim_calendar[year]) RETURN CALCULATE([Secondary Cartons], dim_calendar[year] = CurYear - 1)"),
        ("PVM Volume Effect", "05 RGM", "#,0", "VAR CurYear = MAX(dim_calendar[year]) VAR Q1 = CALCULATE([Secondary Cartons], dim_calendar[year] = CurYear) VAR Q0 = CALCULATE([Secondary Cartons], dim_calendar[year] = CurYear - 1) VAR R0 = CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurYear - 1) VAR AvgP0 = DIVIDE(R0, Q0, 0) RETURN IF(Q0 > 0, (Q1 - Q0) * AvgP0, BLANK())"),
        ("PVM Mix Effect", "05 RGM", "#,0", "VAR CurYear = MAX(dim_calendar[year]) VAR Q0Tot = CALCULATE([Secondary Cartons], dim_calendar[year] = CurYear - 1) VAR R0Tot = CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurYear - 1) VAR AvgP0 = DIVIDE(R0Tot, Q0Tot, 0) RETURN IF(Q0Tot > 0, SUMX(VALUES(dim_sku[sku_id]), VAR Q1 = CALCULATE([Secondary Cartons], dim_calendar[year] = CurYear) VAR Q0 = CALCULATE([Secondary Cartons], dim_calendar[year] = CurYear - 1) VAR R0 = CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurYear - 1) VAR P0i = DIVIDE(R0, Q0, 0) RETURN IF(Q1 > 0 && Q0 > 0, Q1 * (P0i - AvgP0), 0)), BLANK())"),
        ("PVM Price Effect", "05 RGM", "#,0", "VAR CurYear = MAX(dim_calendar[year]) VAR Q0Tot = CALCULATE([Secondary Cartons], dim_calendar[year] = CurYear - 1) RETURN IF(Q0Tot > 0, SUMX(VALUES(dim_sku[sku_id]), VAR Q1 = CALCULATE([Secondary Cartons], dim_calendar[year] = CurYear) VAR Q0 = CALCULATE([Secondary Cartons], dim_calendar[year] = CurYear - 1) VAR R1 = CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurYear) VAR R0 = CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurYear - 1) VAR P1i = DIVIDE(R1, Q1, 0) VAR P0i = DIVIDE(R0, Q0, 0) RETURN IF(Q1 > 0 && Q0 > 0, Q1 * (P1i - P0i), 0)), BLANK())"),
        ("Promo Incremental GP", "05 RGM", "#,0", "SUMX(CROSSJOIN(VALUES(dim_outlet[channel]), VALUES(dim_sku[sku_id])), VAR PromoLines = CALCULATE(COUNTROWS(fact_secondary_sales), fact_secondary_sales[is_returned] = 0, fact_secondary_sales[promo_flag] = 1, dim_calendar[hijri_ramadan_week] = \"NORMAL\") VAR PromoCtn = CALCULATE(SUM(fact_secondary_sales[qty_cartons]), fact_secondary_sales[is_returned] = 0, fact_secondary_sales[promo_flag] = 1, dim_calendar[hijri_ramadan_week] = \"NORMAL\") VAR BaseLines = CALCULATE(COUNTROWS(fact_secondary_sales), fact_secondary_sales[is_returned] = 0, fact_secondary_sales[promo_flag] = 0, dim_calendar[hijri_ramadan_week] = \"NORMAL\") VAR BaseCtn = CALCULATE(SUM(fact_secondary_sales[qty_cartons]), fact_secondary_sales[is_returned] = 0, fact_secondary_sales[promo_flag] = 0, dim_calendar[hijri_ramadan_week] = \"NORMAL\") VAR BaseGP = CALCULATE([Gross Profit (IDR)], fact_secondary_sales[promo_flag] = 0, dim_calendar[hijri_ramadan_week] = \"NORMAL\") VAR ExpBase = DIVIDE(BaseCtn, BaseLines, 0) * PromoLines VAR BaseGPUnit = DIVIDE(BaseGP, BaseCtn, 0) RETURN IF(PromoLines > 0 && BaseLines > 0, (PromoCtn - ExpBase) * BaseGPUnit, 0))"),
        ("Promo Incremental Spend", "05 RGM", "#,0", "SUMX(CROSSJOIN(VALUES(dim_outlet[channel]), VALUES(dim_sku[sku_id])), VAR PromoLines = CALCULATE(COUNTROWS(fact_secondary_sales), fact_secondary_sales[is_returned] = 0, fact_secondary_sales[promo_flag] = 1, dim_calendar[hijri_ramadan_week] = \"NORMAL\") VAR PromoTTS = CALCULATE(SUM(fact_secondary_sales[trade_spend_idr]), fact_secondary_sales[is_returned] = 0, fact_secondary_sales[promo_flag] = 1, dim_calendar[hijri_ramadan_week] = \"NORMAL\") VAR BaseLines = CALCULATE(COUNTROWS(fact_secondary_sales), fact_secondary_sales[is_returned] = 0, fact_secondary_sales[promo_flag] = 0, dim_calendar[hijri_ramadan_week] = \"NORMAL\") VAR BaseTTS = CALCULATE(SUM(fact_secondary_sales[trade_spend_idr]), fact_secondary_sales[is_returned] = 0, fact_secondary_sales[promo_flag] = 0, dim_calendar[hijri_ramadan_week] = \"NORMAL\") RETURN IF(PromoLines > 0 && BaseLines > 0, PromoTTS - (DIVIDE(BaseTTS, BaseLines, 0) * PromoLines), 0))"),
        ("Promo ROI", "05 RGM", r"0.00\x", "DIVIDE([Promo Incremental GP], [Promo Incremental Spend], 0)"),
        # 06 Executive Display & Waterfall Bridges (Rp Miliar)
        ("NSV (Rp M)", "06 Executive Display", r"\R\p #,0.00\ \M", "DIVIDE([Secondary NSV (IDR)], 1000000000, 0)"),
        ("GSV (Rp M)", "06 Executive Display", r"\R\p #,0.00\ \M", "DIVIDE([Secondary GSV (IDR)], 1000000000, 0)"),
        ("TTS (Rp M)", "06 Executive Display", r"\R\p #,0.00\ \M", "DIVIDE([Total Trade Spend (IDR)], 1000000000, 0)"),
        ("Gross Profit (Rp M)", "06 Executive Display", r"\R\p #,0.00\ \M", "DIVIDE([Gross Profit (IDR)], 1000000000, 0)"),
        ("PVM Bridge (Rp M)", "06 Executive Display", r"+#,0.00\ \M;-#,0.00\ \M;0.00\ \M", "DIVIDE(SWITCH(SELECTEDVALUE(dim_pvm_bridge[step_order]), 1, [NSV LY (IDR)], 2, [PVM Volume Effect], 3, [PVM Mix Effect], 4, [PVM Price Effect], BLANK()), 1000000000, 0)"),
        ("P&L Waterfall (Rp M)", "06 Executive Display", r"+#,0.00\ \M;-#,0.00\ \M;0.00\ \M", "DIVIDE(SWITCH(SELECTEDVALUE(dim_pnl_bridge[step_order]), 1, [Secondary GSV (IDR)], 2, -[Total Trade Spend (IDR)], 3, -[Secondary COGS (IDR)], BLANK()), 1000000000, 0)"),
        ("NSV YoY %", "06 Executive Display", "+0.0%;-0.0%;0.0%", "VAR CurY = MAX(dim_calendar[year]) VAR R1 = CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurY) VAR R0 = CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurY - 1) RETURN IF(R0 > 0, DIVIDE(R1 - R0, R0, 0), BLANK())"),
        # 07 Dynamic KPI Subtitles & Conditional Formatting
        ("KPI Sub: NSV YoY", "07 Conditional & Labels", None, "VAR CurY = MAX(dim_calendar[year]) VAR R1 = CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurY) VAR R0 = CALCULATE([Secondary NSV (IDR)], dim_calendar[year] = CurY - 1) VAR DiffM = DIVIDE(R1 - R0, 1000000000, 0) VAR Pct = DIVIDE(R1 - R0, R0, 0) RETURN IF(R0 > 0, IF(Pct >= 0, \"▲ +\", \"▼ \") & FORMAT(Pct, \"0.0%\") & \" vs LY (\" & FORMAT(DiffM, \"+0.00;-0.00\") & \" M)\", \"Base Year Selected\")"),
        ("KPI Sub: Gross Margin", "07 Conditional & Labels", None, "\"Gross Profit Rp \" & FORMAT([Gross Profit (Rp M)], \"#,0.00\") & \" M  ·  Target ≥ 50%\""),
        ("KPI Sub: TTS Ratio", "07 Conditional & Labels", None, "\"Trade Spend Rp \" & FORMAT([TTS (Rp M)], \"#,0.00\") & \" M  ·  Guardrail ≤ 10%\""),
        ("KPI Sub: Cartons Vol", "07 Conditional & Labels", None, "\"Active Outlets: \" & FORMAT([Active Outlets (AO)], \"#,0\") & \"  ·  LPB \" & FORMAT([Lines Per Bill (LPB)], \"0.00\")"),
        ("KPI Sub: Returns", "07 Conditional & Labels", None, "\"Sanitized Net of Returns  ·  Guardrail < 2.0%\""),
        ("KPI Sub: Primary", "07 Conditional & Labels", None, "\"Ending Stock: \" & FORMAT([Ending Stock Cartons], \"#,0\") & \" ctn (Latest Mo)\""),
        ("KPI Sub: PS Ratio", "07 Conditional & Labels", None, "\"Latest Month  ·  Healthy Band 0.95 – 1.05\""),
        ("KPI Sub: DOH", "07 Conditional & Labels", None, "\"Java 14–21d  |  Outer Java 25–35d\""),
        ("KPI Sub: SLOB", "07 Conditional & Labels", None, "\"COGS At-Risk: Rp \" & FORMAT([SLOB COGS At-Risk (Rp Jt)], \"#,0.0\") & \" Jt\""),
        ("KPI Sub: GSV", "07 Conditional & Labels", None, "\"Realization Rate: \" & FORMAT([Realization Rate], \"0.0%\") & \" (NSV / GSV)\""),
        ("KPI Sub: Promo ROI", "07 Conditional & Labels", None, "\"Breakeven 1.00x  ·  MT 0.38x Value-Destroying\""),
        ("DOH Alert Color", "07 Conditional & Labels", None, "VAR d = [Distributor DOH (Days)] RETURN SWITCH(TRUE(), d > 30, \"#D92D46\", d < 12, \"#D92D46\", d > 25 || d < 15, \"#D97706\", \"#0D9488\")"),
        ("DOH Alert Status", "07 Conditional & Labels", None, "VAR d = [Distributor DOH (Days)] RETURN SWITCH(TRUE(), d > 30, \"▲ STUFFING\", d < 12, \"▼ OOS RISK\", d > 25 || d < 15, \"● WATCH\", \"✓ HEALTHY\")"),
        ("Promo ROI Color", "07 Conditional & Labels", None, "VAR r = [Promo ROI] RETURN SWITCH(TRUE(), r < 1.0, \"#D92D46\", r < 1.3, \"#D97706\", \"#10B981\")"),
        ("Promo ROI Status", "07 Conditional & Labels", None, "VAR r = [Promo ROI] RETURN SWITCH(TRUE(), r < 1.0, \"▼ AUDIT PROMO\", r < 1.3, \"● MARGINAL\", \"✓ SCALE\")"),
    ]

    m_lines = ["table _Measures", f"\tlineageTag: {stable_guid('tbl:_Measures')}", ""]
    for name, folder, fmt, expr in measures:
        m_lines.append(f"\tmeasure '{name}' = {expr}")
        if fmt:
            m_lines.append(f"\t\tformatString: {fmt}")
        m_lines.extend(
            [
                f"\t\tdisplayFolder: {folder}",
                f"\t\tlineageTag: {stable_guid('msr:' + name)}",
                "",
            ]
        )
    m_lines.extend(
        [
            "\tcolumn _Placeholder",
            "\t\tdataType: string",
            "\t\tisHidden",
            f"\t\tlineageTag: {stable_guid('col:_Measures._Placeholder')}",
            "\t\tsummarizeBy: none",
            "\t\tsourceColumn: _Placeholder",
            "",
            "\tpartition _Measures = m",
            "\t\tmode: import",
            "\t\tsource = ```",
            "\t\t\tlet",
            '\t\t\t    Source = #table({"_Placeholder"}, {})',
            "\t\t\tin",
            "\t\t\t    Source",
            "\t\t\t```",
            "",
        ]
    )
    write_text(tables_dir / "_Measures.tmdl", "\n".join(m_lines))


# =============================================================================
# 3. PBIR EXECUTIVE VISUAL BUILDERS (1440x810 WIDESCREEN)
# =============================================================================
def col_proj(entity: str, prop: str, active: bool = True) -> dict:
    p = {
        "field": {
            "Column": {
                "Expression": {"SourceRef": {"Entity": entity}},
                "Property": prop,
            }
        },
        "queryRef": f"{entity}.{prop}",
        "nativeQueryRef": prop,
    }
    if active:
        p["active"] = True
    return p


def msr_proj(prop: str, entity: str = "_Measures") -> dict:
    return {
        "field": {
            "Measure": {
                "Expression": {"SourceRef": {"Entity": entity}},
                "Property": prop,
            }
        },
        "queryRef": f"{entity}.{prop}",
        "nativeQueryRef": prop,
    }


def make_rect_shape(key: str, x: int, y: int, w: int, h: int, fill_hex: str, z: int = 100, radius: int = 0) -> dict:
    return {
        "$schema": VISUAL_SCHEMA,
        "name": stable_id(key),
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w, "tabOrder": z},
        "visual": {
            "visualType": "shape",
            "objects": {
                "shape": [
                    {
                        "properties": {
                            "tileShape": lit("'rectangle'"),
                            "rectangleRoundedCurve": lit(f"{radius}D"),
                        }
                    }
                ],
                "fill": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "fillColor": solid_color(fill_hex),
                            "transparency": lit("0D"),
                        }
                    }
                ],
                "outline": [{"properties": {"show": lit("false")}}],
            },
            "visualContainerObjects": {
                "background": [{"properties": {"show": lit("false")}}],
                "border": [{"properties": {"show": lit("false")}}],
                "dropShadow": [{"properties": {"show": lit("false")}}],
            },
        },
    }


def make_header_chrome(page_key: str, title: str, subtitle: str, slicers: list[tuple[str, str, str, str]]) -> list[dict]:
    """Full-bleed executive dark header bar + teal accent strip + title + native pageNavigator + dropdown slicers."""
    visuals: list[dict] = [
        # Full-bleed dark forest background bar
        make_rect_shape(f"{page_key}:hdr_bg", 0, 0, 1440, 72, C_FOREST, z=10),
        # Crisp 3px emerald/teal divider bar under header
        make_rect_shape(f"{page_key}:hdr_accent", 0, 72, 1440, 3, C_TEAL, z=20),
        # Brand badge vertical stripe
        make_rect_shape(f"{page_key}:hdr_mark", 20, 14, 5, 44, C_EMERALD, z=30, radius=3),
        # Title & Subtitle Textbox (transparent over dark bar)
        {
            "$schema": VISUAL_SCHEMA,
            "name": stable_id(f"{page_key}:hdr_text"),
            "position": {"x": 34, "y": 11, "z": 40, "height": 52, "width": 470, "tabOrder": 40},
            "visual": {
                "visualType": "textbox",
                "objects": {
                    "general": [
                        {
                            "properties": {
                                "paragraphs": [
                                    {
                                        "textRuns": [
                                            {
                                                "value": title,
                                                "textStyle": {
                                                    "fontFamily": "Segoe UI Bold",
                                                    "fontSize": "15px",
                                                    "color": "#FFFFFF",
                                                },
                                            }
                                        ],
                                        "horizontalTextAlignment": "left",
                                    },
                                    {
                                        "textRuns": [
                                            {
                                                "value": subtitle,
                                                "textStyle": {
                                                    "fontFamily": "Segoe UI",
                                                    "fontSize": "10.5px",
                                                    "color": "#9CC7BA",
                                                },
                                            }
                                        ],
                                        "horizontalTextAlignment": "left",
                                    },
                                ]
                            }
                        }
                    ]
                },
                "visualContainerObjects": {
                    "background": [{"properties": {"show": lit("false")}}],
                    "border": [{"properties": {"show": lit("false")}}],
                    "dropShadow": [{"properties": {"show": lit("false")}}],
                },
            },
        },
        # Native Page Navigator (Pill Tabs directly inside header bar)
        {
            "$schema": VISUAL_SCHEMA,
            "name": stable_id(f"{page_key}:page_nav"),
            "position": {"x": 514, "y": 16, "z": 50, "height": 40, "width": 446, "tabOrder": 50},
            "visual": {
                "visualType": "pageNavigator",
                "objects": {
                    "layout": [
                        {
                            "properties": {
                                "orientation": lit("0L"),
                                "cellPadding": lit("6D"),
                            }
                        }
                    ],
                    "shape": [
                        {
                            "properties": {
                                "tileShape": lit("'rectangleRoundedByPixel'"),
                                "rectangleRoundedCurve": lit("6D"),
                            }
                        }
                    ],
                    "fill": [
                        {
                            "selector": {"id": "default"},
                            "properties": {"show": lit("true"), "fillColor": solid_color(C_FOREST_2), "transparency": lit("0D")},
                        },
                        {
                            "selector": {"id": "hover"},
                            "properties": {"show": lit("true"), "fillColor": solid_color(C_FOREST_3), "transparency": lit("0D")},
                        },
                        {
                            "selector": {"id": "selected"},
                            "properties": {"show": lit("true"), "fillColor": solid_color(C_TEAL), "transparency": lit("0D")},
                        },
                    ],
                    "outline": [
                        {
                            "selector": {"id": "default"},
                            "properties": {"show": lit("true"), "lineColor": solid_color("#254E43"), "weight": lit("1D")},
                        },
                        {
                            "selector": {"id": "selected"},
                            "properties": {"show": lit("false")},
                        },
                    ],
                    "text": [
                        {
                            "selector": {"id": "default"},
                            "properties": {
                                "show": lit("true"),
                                "fontColor": solid_color("#B5D6CB"),
                                "fontFamily": lit("'Segoe UI Semibold'"),
                                "fontSize": lit("9.5D"),
                            },
                        },
                        {
                            "selector": {"id": "selected"},
                            "properties": {
                                "show": lit("true"),
                                "fontColor": solid_color("#FFFFFF"),
                                "fontFamily": lit("'Segoe UI Bold'"),
                                "fontSize": lit("9.5D"),
                                "bold": lit("true"),
                            },
                        },
                    ],
                },
                "visualContainerObjects": {
                    "background": [{"properties": {"show": lit("false")}}],
                    "border": [{"properties": {"show": lit("false")}}],
                    "dropShadow": [{"properties": {"show": lit("false")}}],
                },
            },
        },
    ]

    # Right-aligned compact dropdown slicers inside header bar (x = 976..1420)
    n = len(slicers)
    gap = 10
    total_w = 444
    each_w = (total_w - gap * (n - 1)) // n
    cur_x = 976
    for idx, (skey, entity, prop, label) in enumerate(slicers):
        visuals.append(
            {
                "$schema": VISUAL_SCHEMA,
                "name": stable_id(f"{page_key}:{skey}"),
                "position": {"x": cur_x, "y": 10, "z": 60 + idx, "height": 52, "width": each_w, "tabOrder": 60 + idx},
                "visual": {
                    "visualType": "slicer",
                    "query": {"queryState": {"Values": {"projections": [col_proj(entity, prop)]}}},
                    "objects": {
                        "data": [{"properties": {"mode": lit("'Dropdown'")}}],
                        "header": [{"properties": {"show": lit("false")}}],
                    },
                    "visualContainerObjects": {
                        "title": [
                            {
                                "properties": {
                                    "show": lit("true"),
                                    "text": lit(f"'{label}'"),
                                    "fontColor": solid_color("#8CC4B3"),
                                    "fontSize": lit("8.5D"),
                                }
                            }
                        ],
                    },
                },
            }
        )
        cur_x += each_w + gap

    return visuals


def make_kpi_card(
    key: str,
    x: int,
    y: int,
    w: int,
    h: int,
    title: str,
    value_measure: str,
    subtitle_measure: str,
    accent_hex: str = C_TEAL,
    value_color_hex: str | None = None,
    tab_order: int = 200,
) -> dict:
    """Modern New Card (`cardVisual`) with left accent stripe, uppercase KPI label, bold callout, and live DAX subtitle."""
    val_props: dict = {
        "fontFamily": lit("'Segoe UI Bold'"),
        "fontSize": lit("22D"),
        "bold": lit("true"),
        "horizontalAlignment": lit("'left'"),
        "labelDisplayUnits": lit("1D"),
    }
    if value_color_hex:
        val_props["fontColor"] = solid_color(value_color_hex)

    return {
        "$schema": VISUAL_SCHEMA,
        "name": stable_id(key),
        "position": {"x": x, "y": y, "z": tab_order, "height": h, "width": w, "tabOrder": tab_order},
        "visual": {
            "visualType": "cardVisual",
            "query": {"queryState": {"Data": {"projections": [msr_proj(value_measure)]}}},
            "objects": {
                "accentBar": [
                    {
                        "selector": {"id": "default"},
                        "properties": {
                            "show": lit("true"),
                            "position": lit("'Left'"),
                            "width": lit("4D"),
                            "color": solid_color(accent_hex),
                            "transparency": lit("0D"),
                        },
                    }
                ],
                "value": [{"selector": {"id": "default"}, "properties": val_props}],
                "label": [{"selector": {"id": "default"}, "properties": {"show": lit("false")}}],
            },
            "visualContainerObjects": {
                "title": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "text": lit(f"'{title}'"),
                            "fontColor": solid_color(C_MUTED),
                            "fontFamily": lit("'Segoe UI Bold'"),
                            "fontSize": lit("9D"),
                        }
                    }
                ],
                "subTitle": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "text": msr_expr(subtitle_measure),
                            "fontColor": solid_color(accent_hex if accent_hex == C_ROSE else C_TEAL),
                            "fontFamily": lit("'Segoe UI Semibold'"),
                            "fontSize": lit("8.5D"),
                        }
                    }
                ],
                "divider": [
                    {
                        "properties": {
                            "show": lit("true"),
                            "color": solid_color(C_DIVIDER),
                            "width": lit("1D"),
                        }
                    }
                ],
            },
        },
    }


def make_callout_strip(key: str, x: int, y: int, w: int, h: int, badge: str, text: str, accent_hex: str = C_TEAL, z: int = 190) -> list[dict]:
    """Thin high-signal McKinsey executive takeaway bar."""
    return [
        make_rect_shape(f"{key}:bar", x, y, 5, h, accent_hex, z=z + 2, radius=3),
        {
            "$schema": VISUAL_SCHEMA,
            "name": stable_id(f"{key}:txt"),
            "position": {"x": x, "y": y, "z": z, "height": h, "width": w, "tabOrder": z},
            "visual": {
                "visualType": "textbox",
                "objects": {
                    "general": [
                        {
                            "properties": {
                                "paragraphs": [
                                    {
                                        "textRuns": [
                                            {
                                                "value": f"  {badge}   ",
                                                "textStyle": {
                                                    "fontFamily": "Segoe UI Bold",
                                                    "fontSize": "11px",
                                                    "color": accent_hex,
                                                },
                                            },
                                            {
                                                "value": text,
                                                "textStyle": {
                                                    "fontFamily": "Segoe UI Semibold",
                                                    "fontSize": "11px",
                                                    "color": C_TEXT,
                                                },
                                            },
                                        ],
                                        "horizontalTextAlignment": "left",
                                    }
                                ]
                            }
                        }
                    ]
                },
                "visualContainerObjects": {
                    "background": [{"properties": {"show": lit("true"), "color": solid_color("#F7FBF9")}}],
                    "border": [{"properties": {"show": lit("true"), "color": solid_color(C_BORDER), "radius": lit("8D")}}],
                    "dropShadow": [{"properties": {"show": lit("false")}}],
                },
            },
        },
    ]


def make_chart(
    key: str,
    visual_type: str,
    x: int,
    y: int,
    w: int,
    h: int,
    query_state: dict,
    title: str,
    subtitle: str | None = None,
    tab_order: int = 500,
    objects: dict | None = None,
    filter_config: dict | None = None,
    sort_def: dict | None = None,
) -> dict:
    q: dict = {"queryState": query_state}
    if sort_def:
        q["sortDefinition"] = sort_def

    vco: dict = {
        "title": [
            {
                "properties": {
                    "show": lit("true"),
                    "text": lit(f"'{title}'"),
                    "fontColor": solid_color(C_TEXT),
                    "fontFamily": lit("'Segoe UI Bold'"),
                    "fontSize": lit("11.5D"),
                }
            }
        ],
        "divider": [
            {
                "properties": {
                    "show": lit("true"),
                    "color": solid_color(C_DIVIDER),
                    "width": lit("1D"),
                }
            }
        ],
    }
    if subtitle:
        vco["subTitle"] = [
            {
                "properties": {
                    "show": lit("true"),
                    "text": lit(f"'{subtitle}'"),
                    "fontColor": solid_color(C_MUTED),
                    "fontFamily": lit("'Segoe UI'"),
                    "fontSize": lit("9D"),
                }
            }
        ]

    v: dict = {
        "$schema": VISUAL_SCHEMA,
        "name": stable_id(key),
        "position": {"x": x, "y": y, "z": tab_order, "height": h, "width": w, "tabOrder": tab_order},
        "visual": {
            "visualType": visual_type,
            "query": q,
            "drillFilterOtherVisuals": True,
            "visualContainerObjects": vco,
        },
    }
    if objects:
        v["visual"]["objects"] = objects
    if filter_config:
        v["filterConfig"] = filter_config
    return v


def ref_line(ref_id: str, val: float, label: str, hex_code: str, style: str = "'dashed'") -> dict:
    return {
        "selector": {"id": ref_id},
        "properties": {
            "show": lit("true"),
            "displayName": lit(f"'{label}'"),
            "value": lit(f"{val}D"),
            "lineColor": solid_color(hex_code),
            "style": lit(style),
            "width": lit("2D"),
            "transparency": lit("15D"),
            "dataLabelShow": lit("true"),
            "dataLabelText": lit("'NameAndValue'"),
            "dataLabelColor": solid_color(hex_code),
        },
    }


def sort_by_measure(prop: str, direction: str = "Descending", entity: str = "_Measures") -> dict:
    return {
        "sort": [
            {
                "field": {
                    "Measure": {
                        "Expression": {"SourceRef": {"Entity": entity}},
                        "Property": prop,
                    }
                },
                "direction": direction,
            }
        ]
    }


def find_powerbi_base_theme(theme_name: str) -> Path | None:
    winapps = Path("C:/Program Files/WindowsApps")
    try:
        for pkg in sorted(winapps.iterdir()):
            if pkg.name.startswith("Microsoft.MicrosoftPowerBIDesktop_"):
                cand = pkg / "bin/WebView2Resources/minerva/sharedresources/BaseThemes" / f"{theme_name}.json"
                if cand.exists():
                    return cand
    except PermissionError:
        pass
    # Fallback direct check for known Appx install path
    import subprocess
    res = subprocess.run(
        ["powershell", "-NoProfile", "-Command", "(Get-AppxPackage *PowerBIDesktop*).InstallLocation"],
        capture_output=True,
        text=True,
    )
    loc = res.stdout.strip()
    if loc:
        cand = Path(loc) / "bin/WebView2Resources/minerva/sharedresources/BaseThemes" / f"{theme_name}.json"
        if cand.exists():
            return cand
    return None


def build_report() -> None:
    def_dir = RPT_DIR / "definition"
    pages_dir = def_dir / "pages"
    res_dir = RPT_DIR / "StaticResources" / "RegisteredResources"

    # 1. Custom Theme JSON + Official CY26SU11 BaseTheme
    theme = build_theme()
    write_json(PBI_ROOT / "EmeraldAnalyticsTheme.json", theme)
    write_json(res_dir / "EmeraldAnalyticsTheme.json", theme)

    base_theme_name = "CY26SU11"
    base_theme_src = find_powerbi_base_theme(base_theme_name)
    if not base_theme_src:
        base_theme_name = "CY24SU10"
        base_theme_src = find_powerbi_base_theme(base_theme_name)

    base_theme_dest = RPT_DIR / "StaticResources" / "SharedResources" / "BaseThemes" / f"{base_theme_name}.json"
    base_theme_dest.parent.mkdir(parents=True, exist_ok=True)
    if base_theme_src and base_theme_src.exists():
        shutil.copy2(base_theme_src, base_theme_dest)
    else:
        write_json(base_theme_dest, {"name": base_theme_name})

    # 2. definition.pbir
    write_json(
        RPT_DIR / "definition.pbir",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
            "version": "4.0",
            "datasetReference": {"byPath": {"path": "../FMCG_Commercial_RTM.SemanticModel"}},
        },
    )

    # 3. definition/version.json
    write_json(
        def_dir / "version.json",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/versionMetadata/1.0.0/schema.json",
            "version": "2.0.0",
        },
    )

    # 4. definition/report.json
    write_json(
        def_dir / "report.json",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/3.0.0/schema.json",
            "themeCollection": {
                "baseTheme": {
                    "name": base_theme_name,
                    "reportVersionAtImport": {"visual": "1.8.100", "report": "2.0.100", "page": "1.3.100"},
                    "type": "SharedResources",
                },
                "customTheme": {
                    "name": "EmeraldAnalyticsTheme.json",
                    "reportVersionAtImport": {"visual": "1.8.100", "report": "2.0.100", "page": "1.3.100"},
                    "type": "RegisteredResources",
                },
            },
            "resourcePackages": [
                {
                    "name": "SharedResources",
                    "type": "SharedResources",
                    "items": [{"name": base_theme_name, "path": f"BaseThemes/{base_theme_name}.json", "type": "BaseTheme"}],
                },
                {
                    "name": "RegisteredResources",
                    "type": "RegisteredResources",
                    "items": [{"name": "EmeraldAnalyticsTheme.json", "path": "EmeraldAnalyticsTheme.json", "type": "CustomTheme"}],
                },
            ],
            "settings": {
                "useStylableVisualContainerHeader": True,
                "defaultDrillFilterOtherVisuals": True,
            },
        },
    )

    # 5. Pages (1440 x 810 Widescreen 16:9)
    page_ids = {
        "p1": stable_id("page:ExecCommercial"),
        "p2": stable_id("page:RtmStockHealth"),
        "p3": stable_id("page:RgmPromoRoi"),
    }
    write_json(
        pages_dir / "pages.json",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.0.0/schema.json",
            "pageOrder": [page_ids["p1"], page_ids["p2"], page_ids["p3"]],
            "activePageName": page_ids["p1"],
        },
    )

    def write_page(pid: str, display_name: str, visuals: list[dict]) -> None:
        pdir = pages_dir / pid
        write_json(
            pdir / "page.json",
            {
                "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.0.0/schema.json",
                "name": pid,
                "displayName": display_name,
                "displayOption": "FitToPage",
                "height": 810,
                "width": 1440,
            },
        )
        for v in visuals:
            write_json(pdir / "visuals" / v["name"] / "visual.json", v)

    # =========================================================================
    # PAGE 1 — 1. Exec Commercial (1440 x 810)
    # =========================================================================
    p1_visuals: list[dict] = []
    p1_visuals.extend(
        make_header_chrome(
            "p1",
            "FMCG INDONESIA · EXECUTIVE COMMERCIAL OVERVIEW",
            "Star Schema 2024–2025  |  Net of Returns (is_returned = 0)  |  PVM Bridge & Ramadan Hijriah",
            [
                ("slicer_year", "dim_calendar", "year", "YEAR"),
                ("slicer_ch", "dim_outlet", "channel", "CHANNEL"),
                ("slicer_cat", "dim_sku", "category", "CATEGORY"),
            ],
        )
    )
    # 5 Executive KPI Cards (y=88, h=104, 20px margins, 14px gaps -> 5 * 268.8 ≈ 268px each)
    p1_kpis = [
        ("p1:kpi_nsv", "SECONDARY NSV (NET SALES)", "NSV (Rp M)", "KPI Sub: NSV YoY", C_EMERALD, C_FOREST),
        ("p1:kpi_gm", "GROSS MARGIN %", "Gross Margin %", "KPI Sub: Gross Margin", C_TEAL, C_FOREST),
        ("p1:kpi_tts", "TRADE SPEND (TTS % GSV)", "TTS % of GSV", "KPI Sub: TTS Ratio", C_AMBER, C_FOREST),
        ("p1:kpi_ctn", "NET VOLUME (CARTONS)", "Secondary Cartons", "KPI Sub: Cartons Vol", C_TEAL, C_FOREST),
        ("p1:kpi_ret", "RETURN RATE AUDIT", "Return Rate %", "KPI Sub: Returns", C_FOREST, C_FOREST),
    ]
    for i, (k, ttl, m, sub_m, acc, vcol) in enumerate(p1_kpis):
        p1_visuals.append(make_kpi_card(k, 20 + i * 283, 88, 269, 106, ttl, m, sub_m, acc, vcol, 200 + i * 10))

    # Executive Takeaway Strip (y=204, h=34)
    p1_visuals.extend(
        make_callout_strip(
            "p1:callout",
            20, 204, 1400, 34,
            "KEY TAKEAWAY:",
            "Core NSV grew +16.1% YoY (+Rp 8.02 M) led by Volume (52%), Price (30%) & Premium Mix (18%). Apparent April Masehi drop (-12.9%) is purely Ramadan calendar shift (+13.3% YTD).",
            C_EMERALD,
        )
    )

    # Mid Row (y=248, h=268): Left PVM Waterfall Bridge (700w), Right Sub-Channel NSV Ranked Bar (686w)
    p1_visuals.append(
        make_chart(
            "p1:chart_pvm",
            "waterfallChart",
            20, 248, 700, 268,
            {
                "Category": {"projections": [col_proj("dim_pvm_bridge", "step_label")]},
                "Y": {"projections": [msr_proj("PVM Bridge (Rp M)")]},
            },
            "Price-Volume-Mix (PVM) Bridge — 2024 Base to 2025 NSV (Rp Miliar)",
            "Exact Rp0 reconciliation: Volume +Rp4.18 M (52%) · Price +Rp2.41 M (30%) · Premium Mix +Rp1.43 M (18%)",
            500,
            objects={
                "legend": [{"properties": {"show": lit("true"), "position": lit("'TopRight'")}}],
                "labels": [{"properties": {"show": lit("true"), "bold": lit("true"), "fontSize": lit("9.5D"), "labelDisplayUnits": lit("1D")}}],
                "sentimentColors": [
                    {
                        "properties": {
                            "increaseFill": solid_color(C_EMERALD),
                            "decreaseFill": solid_color(C_ROSE),
                            "totalFill": solid_color(C_FOREST),
                        }
                    }
                ],
            },
        )
    )
    p1_visuals.append(
        make_chart(
            "p1:chart_subch",
            "clusteredBarChart",
            734, 248, 686, 268,
            {
                "Category": {"projections": [col_proj("dim_outlet", "sub_channel")]},
                "Y": {"projections": [msr_proj("NSV (Rp M)")]},
            },
            "Net Sales Value (NSV) by Sub-Channel — Ranked Contribution",
            "General Trade (Warung + Grosir) anchors core volume; Minimarket & E-Commerce drive growth velocity",
            510,
            objects={
                "legend": [{"properties": {"show": lit("false")}}],
                "dataPoint": [{"properties": {"fill": solid_color(C_TEAL)}}],
                "labels": [{"properties": {"show": lit("true"), "bold": lit("true"), "fontSize": lit("9.5D"), "labelDisplayUnits": lit("1D")}}],
            },
            sort_def=sort_by_measure("NSV (Rp M)", "Descending"),
        )
    )

    # Bottom Row (y=528, h=266): Left Ramadan Hijriah Trend (900w), Right Pack Tier Mix (486w)
    p1_visuals.append(
        make_chart(
            "p1:chart_ramadan",
            "lineChart",
            20, 528, 900, 266,
            {
                "Category": {"projections": [col_proj("dim_calendar", "hijri_ramadan_week")]},
                "Series": {"projections": [col_proj("dim_calendar", "year")]},
                "Y": {"projections": [msr_proj("NSV (Rp M)")]},
            },
            "Ramadan Hijriah-Aligned NSV Trend (R-4 to L+2 · 2024 vs 2025)",
            "True apples-to-apples YoY eliminating 11-day Hijriah calendar drift — peak build-up at R-1 (+36%) & W1 (+25%)",
            520,
            objects={
                "legend": [{"properties": {"show": lit("true"), "position": lit("'TopRight'")}}],
                "lineStyles": [
                    {
                        "properties": {
                            "strokeWidth": lit("3D"),
                            "lineChartType": lit("'smooth'"),
                            "showMarker": lit("true"),
                            "markerSize": lit("4D"),
                        }
                    }
                ],
                "seriesLabels": [{"properties": {"show": lit("true"), "bold": lit("true"), "textSize": lit("9D")}}],
            },
            filter_config={
                "filters": [
                    {
                        "name": stable_id("flt:ramadan_exclude_normal"),
                        "field": {
                            "Column": {
                                "Expression": {"SourceRef": {"Entity": "dim_calendar"}},
                                "Property": "hijri_ramadan_week",
                            }
                        },
                        "type": "Categorical",
                        "filter": {
                            "Version": 2,
                            "From": [{"Name": "d", "Entity": "dim_calendar", "Type": 0}],
                            "Where": [
                                {
                                    "Condition": {
                                        "Not": {
                                            "Expression": {
                                                "In": {
                                                    "Expressions": [
                                                        {
                                                            "Column": {
                                                                "Expression": {"SourceRef": {"Source": "d"}},
                                                                "Property": "hijri_ramadan_week",
                                                            }
                                                        }
                                                    ],
                                                    "Values": [[{"Literal": {"Value": "'NORMAL'"}}]],
                                                }
                                            }
                                        }
                                    }
                                }
                            ],
                        },
                    }
                ]
            },
        )
    )
    p1_visuals.append(
        make_chart(
            "p1:chart_packtier",
            "clusteredColumnChart",
            934, 528, 486, 266,
            {
                "Category": {"projections": [col_proj("dim_sku", "pack_tier")]},
                "Y": {"projections": [msr_proj("NSV (Rp M)")]},
            },
            "Pack-Price Architecture (PPA) Mix (NSV Rp M)",
            "Premium & Mainstream packs lift blended realization & gross margin",
            530,
            objects={
                "legend": [{"properties": {"show": lit("false")}}],
                "dataPoint": [{"properties": {"fill": solid_color(C_FOREST)}}],
                "labels": [{"properties": {"show": lit("true"), "bold": lit("true"), "fontSize": lit("9.5D"), "labelDisplayUnits": lit("1D")}}],
            },
            sort_def=sort_by_measure("NSV (Rp M)", "Descending"),
        )
    )
    write_page(page_ids["p1"], "1. Exec Commercial", p1_visuals)

    # =========================================================================
    # PAGE 2 — 2. RTM & Stock Health (1440 x 810)
    # =========================================================================
    p2_visuals: list[dict] = []
    p2_visuals.extend(
        make_header_chrome(
            "p2",
            "RTM, DISTRIBUTION (ND/WD/SIH) & STOCK HEALTH",
            "Channel Stuffing Alert (P/S > 1.15 & DOH > 30d)  |  Kalimantan OOS Risk (< 12d)  |  Outer Java Expansion",
            [
                ("slicer_zone", "dim_region", "geo_zone", "GEO ZONE"),
                ("slicer_reg", "dim_region", "region", "REGION"),
                ("slicer_cat", "dim_sku", "category", "CATEGORY"),
            ],
        )
    )
    # 4 Executive KPI Cards (y=88, h=106 -> 4 * 339px + 3 * 14px = 1398px)
    p2_kpis = [
        ("p2:kpi_prim", "PRIMARY SELL-IN (CARTONS)", "Primary Cartons", "KPI Sub: Primary", C_TEAL, C_FOREST),
        ("p2:kpi_ps", "P/S RATIO (LATEST MONTH)", "P/S Ratio", "KPI Sub: PS Ratio", C_AMBER, C_FOREST),
        ("p2:kpi_doh", "DISTRIBUTOR DOH (DAYS)", "Distributor DOH (Days)", "KPI Sub: DOH", C_TEAL, C_FOREST),
        ("p2:kpi_slob", "SLOB % (NEAR-EXPIRY RISK)", "SLOB %", "KPI Sub: SLOB", C_ROSE, C_ROSE),
    ]
    for i, (k, ttl, m, sub_m, acc, vcol) in enumerate(p2_kpis):
        p2_visuals.append(make_kpi_card(k, 20 + i * 353, 88, 339, 106, ttl, m, sub_m, acc, vcol, 200 + i * 10))

    p2_visuals.extend(
        make_callout_strip(
            "p2:callout",
            20, 204, 1400, 34,
            "STOCK & RTM ALERT:",
            "East Java (44.6d, P/S 1.39) & West Java (41.2d, P/S 1.38) flag Channel Stuffing (Rp 173.1 Jt SLOB). Kalimantan is critical OOS (6.8d). Sumatera & Sulawesi offer +Rp 4.56 M/yr WD upside.",
            C_ROSE,
        )
    )

    # Mid Row (y=248, h=274): Left DOH Conditional Alert Bar Chart (694w), Right NielsenIQ Quadrant Scatter (692w)
    p2_visuals.append(
        make_chart(
            "p2:chart_doh",
            "clusteredBarChart",
            20, 248, 694, 274,
            {
                "Category": {"projections": [col_proj("dim_region", "region")]},
                "Y": {"projections": [msr_proj("Distributor DOH (Days)")]},
            },
            "Distributor Days on Hand (DOH) by Region — Stuffing vs OOS Alert",
            "Red bars breach guardrails (>30d Channel Stuffing or <12d OOS Risk) · Sorted highest to lowest DOH",
            500,
            objects={
                "legend": [{"properties": {"show": lit("false")}}],
                "dataPoint": [{"properties": {"fill": msr_color("DOH Alert Color")}}],
                "labels": [{"properties": {"show": lit("true"), "bold": lit("true"), "fontSize": lit("9.5D")}}],
                "xAxisReferenceLine": [
                    ref_line("ref_stuffing", 30, "Stuffing 30d", C_ROSE, "'dashed'"),
                    ref_line("ref_oos", 12, "OOS Risk 12d", C_AMBER, "'dotted'"),
                ],
            },
            sort_def=sort_by_measure("Distributor DOH (Days)", "Descending"),
        )
    )
    p2_visuals.append(
        make_chart(
            "p2:chart_scatter",
            "scatterChart",
            728, 248, 692, 274,
            {
                "Series": {"projections": [col_proj("dim_region", "region")]},
                "X": {"projections": [msr_proj("Weighted Distribution (WD %)")]},
                "Y": {"projections": [msr_proj("Share in Handlers (SIH %)")]},
                "Size": {"projections": [msr_proj("Category Sales (Rp M)")]},
            },
            "NielsenIQ Growth Matrix: Weighted Dist. (WD %) vs Share in Handlers (SIH %)",
            "Top-Left Quadrant (High SIH > 25%, Low WD < 60%): Sumatera & Sulawesi = highest-ROI distribution expansion",
            510,
            objects={
                "legend": [{"properties": {"show": lit("false")}}],
                "categoryLabels": [{"properties": {"show": lit("true"), "bold": lit("true"), "fontSize": lit("9D")}}],
                "xAxisReferenceLine": [ref_line("ref_wd60", 0.60, "WD 60% Target", C_SLATE, "'dashed'")],
                "y1AxisReferenceLine": [ref_line("ref_sih25", 0.25, "SIH 25% Benchmark", C_SLATE, "'dashed'")],
            },
        )
    )

    # Bottom Row (y=534, h=260): Regional Stock Health + Sales Force Scorecard Table (1400w)
    p2_visuals.append(
        make_chart(
            "p2:tbl_sf",
            "tableEx",
            20, 534, 1400, 260,
            {
                "Values": {
                    "projections": [
                        col_proj("dim_region", "region", False),
                        col_proj("dim_region", "geo_zone", False),
                        msr_proj("P/S Ratio"),
                        msr_proj("Distributor DOH (Days)"),
                        msr_proj("SLOB %"),
                        msr_proj("DOH Alert Status"),
                        msr_proj("Active Outlets (AO)"),
                        msr_proj("Effective Calls (EC)"),
                        msr_proj("Lines Per Bill (LPB)"),
                        msr_proj("Drop Size (Rp Jt)"),
                        msr_proj("NSV (Rp M)"),
                    ]
                }
            },
            "Regional Stock Health & Sales Force Execution Scorecard (DMS / SFA)",
            "Combines distributor inventory risk (P/S, DOH, SLOB) with field execution (AO, EC, LPB, Drop Size) per region",
            520,
            objects={
                "columnFormatting": [
                    {
                        "selector": {"metadata": "_Measures.DOH Alert Status"},
                        "properties": {
                            "fontColor": msr_color("DOH Alert Color"),
                            "styleValues": lit("true"),
                        },
                    },
                    {
                        "selector": {"metadata": "_Measures.Distributor DOH (Days)"},
                        "properties": {
                            "fontColor": msr_color("DOH Alert Color"),
                            "styleValues": lit("true"),
                        },
                    },
                ]
            },
            sort_def=sort_by_measure("Distributor DOH (Days)", "Descending"),
        )
    )
    write_page(page_ids["p2"], "2. RTM & Stock Health", p2_visuals)

    # =========================================================================
    # PAGE 3 — 3. RGM & Promo ROI (1440 x 810)
    # =========================================================================
    p3_visuals: list[dict] = []
    p3_visuals.extend(
        make_header_chrome(
            "p3",
            "REVENUE GROWTH MANAGEMENT (RGM) & PROMO ROI",
            "Gross-to-Net Waterfall (GSV → TTS → NSV → GP)  |  Clean Non-Ramadan Promo ROI  |  PPA Margin Matrix",
            [
                ("slicer_ch", "dim_outlet", "channel", "CHANNEL"),
                ("slicer_cat", "dim_sku", "category", "CATEGORY"),
                ("slicer_tier", "dim_sku", "pack_tier", "PACK TIER"),
            ],
        )
    )
    # 4 Executive KPI Cards
    p3_kpis = [
        ("p3:kpi_gsv", "GROSS SALES VALUE (GSV)", "GSV (Rp M)", "KPI Sub: GSV", C_FOREST, C_FOREST),
        ("p3:kpi_tts", "TOTAL TRADE SPEND (TTS)", "TTS (Rp M)", "KPI Sub: TTS Ratio", C_AMBER, C_FOREST),
        ("p3:kpi_gp", "GROSS PROFIT (GP)", "Gross Profit (Rp M)", "KPI Sub: Gross Margin", C_EMERALD, C_FOREST),
        ("p3:kpi_roi", "CLEAN TRADE PROMO ROI", "Promo ROI", "KPI Sub: Promo ROI", C_TEAL, C_FOREST),
    ]
    for i, (k, ttl, m, sub_m, acc, vcol) in enumerate(p3_kpis):
        p3_visuals.append(make_kpi_card(k, 20 + i * 353, 88, 339, 106, ttl, m, sub_m, acc, vcol, 200 + i * 10))

    p3_visuals.extend(
        make_callout_strip(
            "p3:callout",
            20, 204, 1400, 34,
            "RGM MARGIN ACTION:",
            "Modern Trade deep promo (TTS 27.0%, Lift +18.0%) destroys value at 0.38x ROI (-Rp 215.1 Jt net loss). Cap MT discount ≤15% & reallocate spend to General Trade (1.72x) & E-Commerce (1.55x).",
            C_AMBER,
        )
    )

    # Mid Row (y=248, h=274): Left Gross-to-Net P&L Waterfall (700w), Right Promo ROI Conditional Column + 1.0x Line (686w)
    p3_visuals.append(
        make_chart(
            "p3:chart_pnl_wf",
            "waterfallChart",
            20, 248, 700, 274,
            {
                "Category": {"projections": [col_proj("dim_pnl_bridge", "step_label")]},
                "Y": {"projections": [msr_proj("P&L Waterfall (Rp M)")]},
            },
            "Gross-to-Net P&L Waterfall: GSV → Trade Spend → COGS → Gross Profit",
            "End-to-end commercial value leakage bridge in Rp Miliar (Total bar = Net Gross Profit)",
            500,
            objects={
                "legend": [{"properties": {"show": lit("true"), "position": lit("'TopRight'")}}],
                "labels": [{"properties": {"show": lit("true"), "bold": lit("true"), "fontSize": lit("9.5D"), "labelDisplayUnits": lit("1D")}}],
                "sentimentColors": [
                    {
                        "properties": {
                            "increaseFill": solid_color(C_TEAL),
                            "decreaseFill": solid_color(C_ROSE),
                            "totalFill": solid_color(C_FOREST),
                        }
                    }
                ],
            },
        )
    )
    p3_visuals.append(
        make_chart(
            "p3:chart_roi",
            "clusteredColumnChart",
            734, 248, 686, 274,
            {
                "Category": {"projections": [col_proj("dim_outlet", "channel")]},
                "Y": {"projections": [msr_proj("Promo ROI")]},
            },
            "Clean Trade Promo ROI by Channel (Non-Ramadan Per-Line Baseline)",
            "Green ≥ 1.3x Value-Creating · Red < 1.0x Value-Destroying — Dashed red line marks 1.00x breakeven",
            510,
            objects={
                "legend": [{"properties": {"show": lit("false")}}],
                "dataPoint": [{"properties": {"fill": msr_color("Promo ROI Color")}}],
                "labels": [{"properties": {"show": lit("true"), "bold": lit("true"), "fontSize": lit("10D")}}],
                "y1AxisReferenceLine": [ref_line("ref_breakeven", 1.0, "Breakeven 1.00x", C_ROSE, "'dashed'")],
            },
            sort_def=sort_by_measure("Promo ROI", "Descending"),
        )
    )

    # Bottom Row (y=534, h=260): Left Gross Margin vs TTS by Channel (490w), Right SKU & PPA Profitability Matrix (896w)
    p3_visuals.append(
        make_chart(
            "p3:chart_margin",
            "clusteredBarChart",
            20, 534, 490, 260,
            {
                "Category": {"projections": [col_proj("dim_outlet", "channel")]},
                "Y": {"projections": [msr_proj("Gross Margin %"), msr_proj("TTS % of GSV")]},
            },
            "Gross Margin % vs TTS % of GSV by Channel",
            "Higher TTS investment in Modern Trade erodes net realization",
            520,
            objects={
                "legend": [{"properties": {"show": lit("true"), "position": lit("'TopRight'")}}],
                "labels": [{"properties": {"show": lit("true"), "bold": lit("true"), "fontSize": lit("9D")}}],
            },
        )
    )
    p3_visuals.append(
        make_chart(
            "p3:tbl_sku",
            "tableEx",
            524, 534, 896, 260,
            {
                "Values": {
                    "projections": [
                        col_proj("dim_sku", "category", False),
                        col_proj("dim_sku", "sku_name", False),
                        col_proj("dim_sku", "pack_tier", False),
                        msr_proj("NSV (Rp M)"),
                        msr_proj("TTS % of GSV"),
                        msr_proj("Gross Margin %"),
                        msr_proj("Promo ROI"),
                        msr_proj("Promo ROI Status"),
                    ]
                }
            },
            "SKU & Pack-Price Architecture (PPA) Profitability Matrix",
            "Prioritize hero high-margin SKUs & flag value-destroying promo mechanics for immediate RGM redesign",
            530,
            objects={
                "columnFormatting": [
                    {
                        "selector": {"metadata": "_Measures.Promo ROI"},
                        "properties": {
                            "fontColor": msr_color("Promo ROI Color"),
                            "styleValues": lit("true"),
                        },
                    },
                    {
                        "selector": {"metadata": "_Measures.Promo ROI Status"},
                        "properties": {
                            "fontColor": msr_color("Promo ROI Color"),
                            "styleValues": lit("true"),
                        },
                    },
                ]
            },
            sort_def=sort_by_measure("NSV (Rp M)", "Descending"),
        )
    )
    write_page(page_ids["p3"], "3. RGM & Promo ROI", p3_visuals)


def main() -> None:
    if PROJ_DIR.exists():
        shutil.rmtree(PROJ_DIR)

    write_json(
        PROJ_DIR / "FMCG_Commercial_RTM.pbip",
        {
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json",
            "version": "1.0",
            "artifacts": [{"report": {"path": "FMCG_Commercial_RTM.Report"}}],
            "settings": {"enableAutoRecovery": True},
        },
    )

    build_semantic_model()
    build_report()

    json_files = (
        list(PROJ_DIR.rglob("*.json"))
        + list(PROJ_DIR.rglob("*.pbip"))
        + list(PROJ_DIR.rglob("*.pbir"))
        + list(PROJ_DIR.rglob("*.pbism"))
    )
    for jf in json_files:
        json.loads(jf.read_text(encoding="utf-8"))

    tmdl_files = list(PROJ_DIR.rglob("*.tmdl"))
    print(f"[OK] Executive Pro Power BI Project (.pbip) dibangun di: {PROJ_DIR}")
    print(f"     - Entry file: {PROJ_DIR / 'FMCG_Commercial_RTM.pbip'}")
    print(f"     - Standalone Theme: {PBI_ROOT / 'EmeraldAnalyticsTheme.json'}")
    print(f"     - Validated JSON/PBIR files: {len(json_files)}")
    print(f"     - Generated TMDL files:      {len(tmdl_files)}")


if __name__ == "__main__":
    main()
