---
name: qc-func-tc-design
description: Design or update detailed step-by-step manual test cases (GUI and functional) from approved rules and scenarios, export them to xlsx, and request G1. Use for "viết test case", "generate test cases", "cập nhật test case".
argument-hint: "<project-id>/<MODULE>"
---

# QC Test Case Design

Follow `.claude/rules/skill-protocol.md`. Requires rules and scenarios. If scenarios are missing, run `/qc-func-scenario-design` first.

## 1. Prepare

1. Read `Test case language` and `Platform type` from `project-config`. If the platform is unknown, ask. Run `python3 .claude/skills/qc-func-tc-design/scripts/md_to_xlsx.py --check <project-id>`; if the project's test case template is missing or invalid, say now that the QC Lead must provide it through `/qc-project-onboarding`. Design can continue in `.md`, but stop before export and G1.
2. Read `references/testcase-writing-rules.md` and `references/design-technical/design-technical-<variant>.md` for each platform. With several platforms, write one file per variant and keep `TC_<NNN>` numbering continuous across them.
   The rubrics contain variables such as `{{PRODUCT_LANGUAGES}}`. Take their values from "Biến dự án" in `project-config`. If a variable is unset, skip the part of the item that uses it. Never guess a value or write `{{...}}` in a test case. A value only says what to consider; formats and expected results still need a `Confirmed` rule.
3. Update mode: read the current cases and work only on those affected by rule changes, review feedback or new scenarios. Keep the IDs of existing cases. Never reuse a deleted ID.

## 2. Design

1. Expand each scenario into independent cases that another tester can run without asking.
2. Use the platform rubric as a list of things to consider. Write a case only when a `Confirmed` rule or approved design defines the expected result. Turn useful items without a rule into questions through `qc-qna`.
3. Run `/qc-test-data` for cases that need specific data, and reference its `DATA-<NNN>`. Otherwise write `N/A`.
4. If an expected result cannot be written precisely, the case is blocked: leave it out and report the rule.

## 3. Write and export

1. Write `<MODULE>_testcases_<YYYYMMDD>_v<N>.md` in the layout given in the writing rules.
2. Run the trace check and fix all errors.
3. Export: `python3 .claude/skills/qc-func-tc-design/scripts/md_to_xlsx.py <file.md>`. If `openpyxl` is missing, ask the user to install `requirements.txt`. Do not write another converter, and do not use a template from another project.
4. Check the set with the "Test case" section of `.claude/skills/qc-verify/references/verification-rubric.md` and fix what it finds.

## 4. Request G1

Write `G1-request.md` listing the current rules, scenarios, test cases (`.md` and `.xlsx`) and test data files. Do not list the QnA backlog, which keeps changing; summarize open questions in the text. In chat, give:

- number of cases by GUI/FUNC and priority; in update mode, added, changed and deleted cases;
- coverage gaps and blocked rules;
- assumptions the reviewer should check.

Then stop for `DUYET G1`.
