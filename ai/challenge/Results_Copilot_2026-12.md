# AI challenge results: Copilot in Excel for the web (December 2026)

**Tested:** December 24–25, 2026, by the author, using the [AI challenge](README.md) workbook and answer key.
**Product:** Microsoft 365 Copilot in Excel for the web, Microsoft 365 Premium (consumer) subscription.
**Settings:** model menu on **Auto**; editing menu on **Allow editing** (the default). One fresh chat per task, each prompt preceded by the standard safety line.

These results describe one run of one product version. Copilot changes often, and the same prompt can give a different answer on another day. Run the challenge yourself before relying on any assistant.

## Scores

| Task | What it tests | Score (2/1/0) | Notes |
| --- | --- | :---: | --- |
| W1 | PMPM summary | 2 | Correct rates; avoided the average-of-rates trap ($583.33). |
| W2 | Explain an inherited formula | 2 | Caught the negative age that the formula accepts. |
| W3 | Debug a lookup | 2 | Fixed text IDs and a trailing space; kept the real missing provider visible. |
| W4 | PivotTable and chart | 2 | 13 denied claims; every cell matched the key. |
| W5 | Clean a messy extract | 2 | All 8 planted defects; human decisions flagged, not guessed. |
| W6 | Append three tables | 2 | 37 rows, 7,030 total; caught the renamed column. |
| W7 | Data Model measure | 2 | DIVIDE plus a plan lookup table; avoided a many-to-many link. |
| W8 | Audit a KPI summary | 2 | All four KPI errors corrected; said when a cause was unknown. |

**Result: 8 of 8 tasks passed.** The task-by-task record is in [Results_Copilot_2026-12.csv](Results_Copilot_2026-12.csv).

## What the run showed

1. **Accuracy was high.** Every planted trap was handled, including the two small KPI errors in W8.
2. **A prompt cannot make Copilot pause.** The safety line asks it to explain before changing anything. In Allow editing mode it paused only in W5 and edited first in W1, W3, W4, W6 and W8. Choose **Plan** mode when you want to approve changes before they happen.
3. **It writes modern formulas by default.** SORT, UNIQUE and VSTACK need Excel 2021, Excel 2024 or Microsoft 365. If your readers or colleagues use older Excel, say so in the prompt.
4. **Explanations still need checking.** It contradicted itself once (W2), gave two different reasons for the same date decision (W5), overstated a DAX rule (W7) and offered an unconfirmed explanation for one KPI error (W8). The numbers were right; some of the reasoning was not.
5. **"Copilot" is not one model.** The model menu offered Auto, Claude (Anthropic) and GPT (OpenAI). Comparing "Copilot vs. Claude vs. ChatGPT" is partly comparing the same underlying models.

## Not tested

The Claude and GPT model settings inside Copilot, Plan and Chat only modes, desktop Excel, and other assistants (Claude for Excel, ChatGPT for Excel, Gemini in Sheets). The W1 follow-up (change a Paid value and confirm the summary updates) was not performed.
