# Chapter 07 — Power Query and Power Pivot

**Excel for Healthcare Analytics | Urmi K. Doshi | OmKrust Press**

**STAR cases:** 14, 15  
**AI prompts:** 7 | **Guided practices:** 3 | **Illustrations:** 4

## 1. Open the Excel workbook

- [MegaStar_V4_Part_II_Solutions.xlsx](../../workbooks/II/MegaStar_V4_Part_II_Solutions.xlsx)
- [MegaStar_V4_Part_II_Starter.xlsx](../../workbooks/II/MegaStar_V4_Part_II_Starter.xlsx)

**Use these tabs for this chapter:** `C14_Append, C15_Join`. See the workbook instructions and Checks sheet. Start with the starter, save a working copy, and consult the solution after the exercise. The complete Part workbook is provided unchanged because other tabs can contain dependencies.

## 2. Chapter-specific files

- [STAR case map](STAR_cases.csv)
- [AI starter prompts](AI_prompts.csv) — keep the reviewer reference separate from a blind AI run.
- [Guided-practice register](Guided_practice.csv) — enter the mini-examples from the book by hand.
- [Independent guided-practice reference checks](Guided_practice_reference_checks.csv)
- [Knowledge-check answers](Knowledge_check_answers.md)
- [Figure register](Figure_register.csv)

## 3. Synthetic data files

The practice files are from the linked 100-member cohort. Finance is enterprise-wide even when located under `practice/`; do not mix enterprise cost with practice exposure. Raw files contain planted defects; do not append them to clean records. Files retain their original folder paths. Import CSV identifiers as text.

- [practice/Medical_Claims.csv](../../data/extracted/practice/Medical_Claims.csv)
- [practice/Members.csv](../../data/extracted/practice/Members.csv)
- [practice/Providers.csv](../../data/extracted/practice/Providers.csv)
- [practice/Eligibility.csv](../../data/extracted/practice/Eligibility.csv)
- [data/Medical_Claims.csv](../../data/extracted/data/Medical_Claims.csv)
- [data/Members.csv](../../data/extracted/data/Members.csv)
- [data/Providers.csv](../../data/extracted/data/Providers.csv)
- [monthly_claims/claims_2025_01.csv](../../data/extracted/monthly_claims/claims_2025_01.csv)
- [monthly_claims/claims_2025_02.csv](../../data/extracted/monthly_claims/claims_2025_02.csv)
- [monthly_claims/claims_2025_03.csv](../../data/extracted/monthly_claims/claims_2025_03.csv)
- [monthly_claims/claims_2025_04.csv](../../data/extracted/monthly_claims/claims_2025_04.csv)
- [monthly_claims/claims_2025_05.csv](../../data/extracted/monthly_claims/claims_2025_05.csv)
- [monthly_claims/claims_2025_06.csv](../../data/extracted/monthly_claims/claims_2025_06.csv)
- [monthly_claims/claims_2025_07.csv](../../data/extracted/monthly_claims/claims_2025_07.csv)
- [monthly_claims/claims_2025_08.csv](../../data/extracted/monthly_claims/claims_2025_08.csv)
- [monthly_claims/claims_2025_09.csv](../../data/extracted/monthly_claims/claims_2025_09.csv)
- [monthly_claims/claims_2025_10.csv](../../data/extracted/monthly_claims/claims_2025_10.csv)
- [monthly_claims/claims_2025_11.csv](../../data/extracted/monthly_claims/claims_2025_11.csv)
- [monthly_claims/claims_2025_12.csv](../../data/extracted/monthly_claims/claims_2025_12.csv)

## 4. Chapter illustrations

- [Figure_7.1.png](../../figures/Figure_7.1.png)
- [Figure_7.2.png](../../figures/Figure_7.2.png)
- [Figure_7.3.png](../../figures/Figure_7.3.png)
- [Figure_7.4.png](../../figures/Figure_7.4.png)

## 5. Shared reference resources

- [README.md](../../data/extracted/README.md)
- [data_dictionary.csv](../../data/extracted/data_dictionary.csv)
- [control_totals.csv](../../data/extracted/control_totals.csv)
- [record_counts.csv](../../data/extracted/record_counts.csv)
- [Essential_Excel_skill_groups.csv](../../reference/Essential_Excel_skill_groups.csv)
- [Excel_formula_reference.csv](../../reference/Excel_formula_reference.csv)
- [Healthcare_KPI_reference.csv](../../reference/Healthcare_KPI_reference.csv)
- [Validation_and_privacy_checklists.csv](../../reference/Validation_and_privacy_checklists.csv)


## Important limitations

Synthetic data only; never use actual patient information. Educational KPI definitions are not official regulatory calculations. Native Excel and comparative AI execution remain pending. Native PivotTables and Power Query/Power Pivot operations are reader-built where instructed. This package is a chapter navigation aid, not a replacement for the book. See [publisher usage notice](../../USAGE_NOTICE.md).
