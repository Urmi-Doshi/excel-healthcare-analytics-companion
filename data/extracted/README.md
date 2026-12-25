# MegaStar V2.0 — Excel for Healthcare Analytics
Urmi K. Doshi | OmKrust Press | Development release

All records are fictional, generated from a fixed seed without any patient source data. IDs, organizations, dates and costs are invented. This is not a clinical, actuarial, HEDIS, Stars, CMS-HCC, regulatory MLR or IBNR calculation system. No real PHI should be added to these files or uploaded to an unapproved AI tool.

## Start here
- `practice/`: a linked 100-member subset with all their 2025 records, all 250 providers and 50 facilities. `Finance` is **enterprise-wide** in both scopes; do not divide its costs by the practice cohort member months. `Reference` is shared.
- `data/`: the full 5,000-member clean ecosystem plus two intentionally corrupted exercise files. Use clean data for calculations unless a case explicitly specifies a raw file.
- `monthly_claims/`: 12 partitions of the full clean claims file; append, never append these to the already-complete Medical_Claims table.
- `record_counts.csv`, `control_totals.csv`, `validation_checks.csv`: expected row counts, independently calculated controls, and integrity results. Rates stored as proportions, money in USD. Match the scope before comparing totals.
- `data_dictionary.csv`: field definitions, types and table grain. `case_registry.csv`: planned case-to-dataset mapping (not completed case solutions).
- `generate.py`: reproducible generator (Python 3.8+ standard library). Run from an extracted folder to regenerate CSVs; the generator overwrites generated CSV files. No network access required.

## Analytical conventions
2025 service year; all members enrolled for 12 months; finance 2023–2025 (2023–24 aggregate history generated separately); denial review date 2026-01-31. One row per claim (not claim line), one row per hospital stay, one row per member/month, one row per member/measure/year. IDs are text; dates are ISO YYYY-MM-DD in CSVs. In Excel use Power Query with explicit types, dates as dates and IDs as text. Flags are 0/1. Blank Encounter_ID on non-inpatient claims means not applicable. No need to infer that a service was covered based on enrollment alone.

Medical paid PMPM = paid medical claims / member months; pharmacy paid is separate. Denial rate = denied claims / all claims. LOS = discharge date minus admission date. Educational readmission = index discharge with at least one subsequent unplanned admission for the same member within 1–30 days; use index discharges through December 1 (30 days of follow-up through Dec 31). This is not an official readmission measure. No-show rate = no-shows / completed plus no-show appointments. Demo quality denominator = eligible minus excluded; numerator = completed among denominator; report by measure rather than treating combined rate as a regulatory score. Demo risk = sum of invented weights, no CMS coefficients. Demo MLR = (medical paid + pharmacy paid)/premium; actual regulatory MLR requires additional adjustments. Finance Demo_IBNR is a fixed teaching assumption, not a reserve estimate. PDC practice requires counting unique covered days, clipping to the measurement year and specifying overlap handling; no official adherence specification is implied.

## Planted defects
Providers_Raw: one duplicate Provider_ID, one blank specialty, one padded uppercase name. Claims_Raw: one duplicate Claim_ID, one unmatched Provider_ID (P_BAD), one blank service date. Do not guess missing values; flag, compare to canonical teaching file, and document repairs. Clean files contain no intentional defects. No actual patient names, contact details, identifiers or clinical notes are used.

## Scope limitations
The full dataset is intentionally simplified: continuous eligibility, single claim-grain records, no claim-line adjustments, no actual CPT/ICD code sets, no exact regulatory specifications, and synthetic financial history. Cases and dashboards in the registry are planned; the present release is the data foundation, not the completed book. Validate actual Excel and AI platform behavior during subsequent development.
