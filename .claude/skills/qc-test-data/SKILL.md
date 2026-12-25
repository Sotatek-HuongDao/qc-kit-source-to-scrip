---
name: qc-test-data
description: Design synthetic test data for a module in the QC Kit - positive, negative, boundary and edge datasets linked to rules and test cases. Use when test cases need specific data or the user asks for test data.
argument-hint: "<project-id>/<MODULE>"
---

# QC Test Data

Follow `.claude/rules/skill-protocol.md`.

1. Take constraints from rules: type, required, range, enum, uniqueness, relations. A missing constraint is a question for `qc-qna`, not a guess.
2. Choose categories with `references/data-categories.md`. Each negative dataset breaks exactly one rule.
3. Apply `references/privacy-determinism.md`: synthetic values only, reproducible, isolated.
4. State the expected outcome from the rule. If the rule does not define the message or status, say only what it defines.
5. For data that changes system state, describe how to create it and clean it up.

Output `<MODULE>_testdata_<YYYYMMDD>_v<N>.md`:

| ID | Rule | Phân loại | Giá trị | Kết quả mong đợi | Cách tạo/dọn |
|---|---|---|---|---|---|

Keep dataset IDs across versions. When data used by an approved test case changes, G1 must be requested again.
