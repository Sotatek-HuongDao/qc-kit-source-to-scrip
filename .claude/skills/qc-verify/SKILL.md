---
name: qc-verify
description: Independently review a QC Kit artifact (rules, QnA, scenarios, test cases, defects, reports) against its sources before approval. Use when the user asks to review, verify or double-check QC output.
argument-hint: "<project-id>/<MODULE> <artifact>"
---

# QC Verify

Follow `.claude/rules/skill-protocol.md`.

1. Run the trace check. It covers IDs, statuses and links, so spend the review on meaning.
2. Go back to the cited source for each important claim: every rule behind a High priority case, and a sample of the rest. State the sample size.
3. Review with `references/verification-rubric.md`. Look first for:
   - an expected result that says more than its rule or source;
   - an assumption written as a fact;
   - a rule marked `Confirmed` without a decision;
   - missing boundary, state or permission cases on high-risk rules;
   - duplicate cases, or steps another tester could not run.
4. Report findings in chat:

   | Mức | Vị trí | Vấn đề | Bằng chứng | Đề xuất |
   |---|---|---|---|---|

   Levels: `Critical` (wrong business result), `Major`, `Minor`, `Note`.
5. Give a verdict: `Đạt`, `Đạt có ghi chú`, `Không đạt`, or `Chưa đủ căn cứ`, and what was not checked.

Do not edit the artifact unless the user asks. A verdict here does not replace G1 or G4.
