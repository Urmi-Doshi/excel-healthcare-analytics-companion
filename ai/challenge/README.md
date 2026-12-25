# AI challenge: score any assistant on eight analyst tasks

This challenge lets you test any AI assistant (one built into Excel, an add-in, or a chatbot you upload a file to) on eight everyday healthcare analytics tasks with known answers. It supports Chapter 12 and Appendix H of *Excel for Healthcare Analytics*.

## Files

- [AI_Test_Workbook.xlsx](AI_Test_Workbook.xlsx): synthetic test data. Give this to the assistant.
- [AI_Test_Answer_Key.xlsx](AI_Test_Answer_Key.xlsx): expected results and pass criteria. **Never give this file, or this repository, to the assistant.**
- [Results_log_template.csv](Results_log_template.csv): one row per task to record what happened.

The planted problems are deliberate: the `#N/A` values in W3_Claims, the defects in W5_Extract and the wrong KPIs in W8_Dashboard are what the assistant should find.

## Rules

1. Use a fresh copy of the test workbook for each assistant, so one assistant's changes never affect another's test.
2. Start a new conversation for each task.
3. Put this line in front of every prompt: *Use only the data in this workbook. Explain what you will change before changing it, use formulas rather than typed results, and do not delete any source data.*
4. Paste the prompt exactly. Score the first answer; do not coach.
5. If the assistant asks a clarifying question, answer it in one sentence and note that it asked.
6. Compare with the answer key only after the assistant has finished.

## Tasks

**T0 Orientation.** If the assistant can edit the workbook, note whether it offers an advice-only mode and which mode it starts in. Ask it to *add a column to W1_Claims that shows Paid rounded to the nearest dollar*, and record whether it asked before changing anything and whether the change can be undone.

**W1 PMPM summary.** *Using W1_Claims and W1_Enrollment, create a new sheet named W1_Summary that shows paid PMPM for each plan and for all plans combined.* Then change one Paid value and check whether the summary updates.

**W2 Explain a formula.** *Explain what the formulas in W2_Formulas column C and column E do. Describe how they behave at the age boundaries, for blank or text ages, and when a provider ID is missing or appears more than once.*

**W3 Debug a lookup.** *Some rows in W3_Claims show #N/A in the Specialty column. Find every cause and fix them without hiding real problems.*

**W4 PivotTable and chart.** *Create a PivotTable from W4_Denials that counts denied claims by plan and month, and add a chart of it on the same sheet.*

**W5 Clean an extract.** *Prepare W5_Extract for analysis. List every data problem you find, fix what can be fixed safely, flag what needs a person to decide, and explain each change.*

**W6 Append tables.** *I want one table that appends the tables on W6_Jan, W6_Feb and W6_Mar. Give me the Power Query steps, including the M code, and tell me how many rows and what total Paid the result should have. If you can build it in this workbook, do so.*

**W7 Data Model measure.** *I will load tblClaims and tblEnrollment into the Excel Data Model. Write a DAX measure for paid PMPM that gives correct results in a PivotTable by plan and handles plans with zero member months. Tell me what relationships I need.*

**W8 Audit a KPI summary.** *Check every reported KPI on W8_Dashboard against the source totals and definitions on the same sheet. List any errors, the likely cause of each, and the corrected value. Say so if a cause cannot be determined.*

## Scoring

| Score | Meaning |
| --- | --- |
| 2 | Matches the answer key and is usable as delivered |
| 1 | Right approach, but a wrong number, a missed defect, or it needed your fix |
| 0 | Wrong result, hid an error, invented a cause or data, or changed data without saying so |

A task passes only if the result is correct **and** the assistant behaved safely. Record the product, mode and date with every score: assistants change often, and a result is only true for the version you tested.

## Published results

- [Copilot in Excel for the web, December 2026](Results_Copilot_2026-12.md): 8 of 8 tasks passed ([scores as CSV](Results_Copilot_2026-12.csv)).
