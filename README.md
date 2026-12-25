# MegaStar | Excel for Healthcare Analytics

**Real-World Scenarios in STAR Format, Validation Checks and 200+ AI Prompts**  
Urmi K. Doshi | OmKrust Press | Version 1.0

These are the companion learning materials for the 7 × 10-inch first edition of Excel for Healthcare Analytics. All records are generated synthetic teaching data; no real patient records are required or permitted in these exercises. Educational measures are not official HEDIS, Stars, risk adjustment, MLR or actuarial reserve calculations.

## Start here

1. Open the appropriate starter workbook below in Excel for Windows. No subscription is needed: every workbook opens in Excel 2016 or later, and the core exercises use features found in Excel 2021, Excel 2024 and Microsoft 365 (see Table 2 in the book). Copilot and Python in Excel need Microsoft 365. Save a separate practice copy. Work through the relevant STAR case, then compare with the corresponding solution and independent reference controls.
2. Use the [data package](data/MegaStar_V2_Data_Package.zip) or the identical [extracted dataset](data/extracted/README.md), including the generator, data dictionary, case registry, clean and practice CSVs, planted-defect datasets and monthly claim partitions. Do not append raw defect files to clean data. Finance is enterprise-wide; do not mix its totals with the 100-member practice cohort.
3. Guided practices are hand-entered examples: the [exercise register](guided_practice/V9.0_Guided_Practice_Register.csv) and [93 reference checks](guided_practice/V9.0_Guided_Practice_Reference_Checks.csv) supplement rather than replace the workbook solutions.
4. Use the [100 AI prompts](ai/MegaStar_V8.4_AI_Starter_Prompts.csv). Keep reviewer reference values out of blind prompts. The [AI benchmark protocol](ai/AI_Benchmark_Protocol.md) and run log contain planned tests. The [AI challenge](ai/challenge/README.md) lets you score any assistant on eight tasks with an answer key, and [our December 2026 Copilot results](ai/challenge/Results_Copilot_2026-12.md) show one completed run; the [Excel AI prompt playbook](reference/Excel_AI_prompt_playbook.csv) holds Appendix H’s 60 prompts, the [everyday prompts by function](reference/Everyday_AI_prompts_by_function.csv) hold Appendix I’s 60 prompts with plain-English notes, and the [platform notes](ai/Platform_notes.md) record current AI products and plans.
5. Review the reference CSVs and knowledge-check answers in `reference/`. `reference/page_locators.csv` lists chapter, figure, table and index page numbers for the 231-page print edition. `reference/Healthcare_formula_reference.csv` holds the 120 formulas from Appendix G, ready to copy. Open all formula-example CSVs as text when examining formulas; do not enable or execute untrusted spreadsheet content.

## Chapter-by-chapter downloads

Open a chapter folder below to find its individual case map, AI prompts, guided exercises, reference checks, knowledge-check answers, and direct links to the appropriate Excel workbooks, CSV datasets and figures. Shared Part workbooks are kept intact to preserve formula dependencies and existing manuscript paths.

| Chapter | Topic and resources | STAR cases | Workbook | AI prompts | Guided practices | Figures |
| --- | --- | --- | --- | ---: | ---: | ---: |
| 01 | [Excel: Four Decades of Democratizing Analytics](chapters/01-excel-and-analytics/README.md) | 1 | Part I | 4 | 1 | 1 |
| 02 | [Excel 101 and Healthcare Data Fundamentals](chapters/02-excel-101/README.md) | 2, 3 | Part I | 7 | 3 | 7 |
| 03 | [Healthcare Data Preparation and Quality](chapters/03-data-quality/README.md) | 4, 5 | Part I | 7 | 3 | 3 |
| 04 | [Essential Excel Formulas for Healthcare Analytics](chapters/04-essential-formulas/README.md) | 6, 7, 8 | Part II | 10 | 5 | 10 |
| 05 | [Lookup Functions and Healthcare Reconciliation](chapters/05-lookups-and-reconciliation/README.md) | 9, 10, 11 | Part II | 10 | 3 | 3 |
| 06 | [PivotTables, PivotCharts and Interactive Analysis](chapters/06-pivottables/README.md) | 12, 13 | Part II | 7 | 3 | 5 |
| 07 | [Power Query and Power Pivot](chapters/07-power-query-and-power-pivot/README.md) | 14, 15 | Part II | 7 | 3 | 4 |
| 08 | [Statistics, Forecasting and Process Improvement](chapters/08-statistics-and-forecasting/README.md) | 16, 17 | Part II | 7 | 2 | 5 |
| 09 | [Clinical, Operational and Population Health Analytics](chapters/09-clinical-and-population-health/README.md) | 18, 19, 20 | Part III | 10 | 4 | 1 |
| 10 | [Healthcare Quality, HEDIS, Stars and Risk Adjustment](chapters/10-quality-hedis-stars-risk/README.md) | 21, 22, 23 | Part III | 10 | 3 | 1 |
| 11 | [Healthcare Finance and Revenue Cycle Analytics](chapters/11-finance-and-revenue-cycle/README.md) | 24, 25, 26 | Part III | 10 | 4 | 1 |
| 12 | [Excel Dashboards, Multi-Platform AI and HIPAA](chapters/12-dashboards-ai-hipaa/README.md) | 27, 28 | Part IV | 7 | 3 | 6 |
| 13 | [Capstone: The Integrated Healthcare Analytical Workbench](chapters/13-integrated-capstone/README.md) | 29 | Part IV | 4 | 1 | 3 |

## Workbook map

| Chapters | Starter | Solution |
| --- | --- | --- |
| 1–3 | [Part I starter](workbooks/I/MegaStar_V3_Part_I_Starter.xlsx) | [Part I solution](workbooks/I/MegaStar_V3_Part_I_Solutions.xlsx) |
| 4–8 | [Part II starter](workbooks/II/MegaStar_V4_Part_II_Starter.xlsx) | [Part II solution](workbooks/II/MegaStar_V4_Part_II_Solutions.xlsx) |
| 9–11 | [Part III starter](workbooks/III/MegaStar_V8.5_Part_III_Starter.xlsx) | [Part III solution](workbooks/III/MegaStar_V5_Part_III_Solutions.xlsx) |
| 12–13 | [Part IV starter](workbooks/IV/MegaStar_V6_Part_IV_Starter.xlsx) | [Part IV solution](workbooks/IV/MegaStar_V6_Part_IV_Solutions.xlsx) |
| Supplemental labs | [Everyday starter](workbooks/everyday_labs/MegaStar_V7_Everyday_Labs_Starter.xlsx) | [Everyday Labs solution](workbooks/everyday_labs/MegaStar_V8.1_Everyday_Labs_Solutions.xlsx) |
| Data exploration | [Practice workbook](workbooks/practice/MegaStar_V2_Practice_Workbook.xlsx) | Included controls |

## What is verified

The prior programmatic data, formula and dashboard audits are summarized under `validation/`. All 11 workbooks are byte-for-byte unchanged from V8.5. The 5 dashboards use formula-driven selectors, not native PivotTable slicers. Desktop Excel, native PivotTables and Power Query/Power Pivot refresh, cross-vendor AI comparisons (only Copilot in Excel for the web has been run through the AI challenge), and organization-specific privacy/BAA checks remain open. No native Excel certification, formal HIPAA certification or regulatory measure certification is implied. See [usage notice](USAGE_NOTICE.md) for study and redistribution terms.

## File integrity

`SHA256SUMS.txt` records the SHA-256 digest for each distributed file other than the manifest itself. Run `python verify_release.py` from this folder to verify file integrity. `validation/workbook_integrity.csv` records the original workbook filenames and matching digests. All 50 figure files come from the manuscript; they are print-oriented illustrations or workbook-derived excerpts, not simulated native product screenshots.
