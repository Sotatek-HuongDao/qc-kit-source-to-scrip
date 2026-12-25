# Test Case Writing Rules

Write in the project's `Test case language`. Table headers stay in English. Keep Vietnamese diacritics and quoted UI text exactly as in the source.

## Layout

```markdown
# Test Cases: WALLET

#### Summary

Total: 1 (GUI: 0, FUNC: 1). Rules: v2. Scenarios: v1. Platform: web-responsive.

## I. Screen: Transfer

### I.1. UI/UX verification: Transfer

### I.2. Functional verification: Transfer

| TC ID | Title | Pre-conditions | Test Steps | Expected Result | Priority | Rule ID | Source | Risk | Scenario | Test Data |
|---|---|---|---|---|---|---|---|---|---|---|
| TC_001 | Verify that a transfer above the limit is rejected | 1. Log in as a user with role "Sender".<br>2. Open the "Transfer" screen. | 1. Enter "1001" into the "Amount" textbox.<br>2. Click the "Send" button. | 1. "1001" is shown in the "Amount" textbox.<br>2. The message "Amount exceeds the limit" is shown below "Amount". No transfer is created. | High | RULE-004 | SRC-001 §2.3 | RISK-002 | TS_WALLET_003 | DATA-005 |
```

This example is illustrative. Do not reuse its rules or messages.

- `##` is only for screens and `###` only for GUI/FUNC sections; both are exported to xlsx. Use `#` or `####` for everything else.
- Vietnamese headings: `I. Màn hình: …`, `I.1. Kiểm tra UI/UX của màn hình: …`, `I.2. Kiểm tra FUNC của màn hình: …`.
- GUI order: initialization, item interactions, common browser/keyboard behavior, visual match with the design.
- FUNC order: happy path, validation, errors and exceptions.

## Content

| Field | Rule |
|---|---|
| Title | Starts with "Verify"/"Confirm" (`Kiểm tra`/`Xác nhận`), states condition and outcome. Exploratory cases start with `[EXPLORATORY]` |
| Pre-conditions | Actions and state needed before step 1: role, data, screen. Test accounts by name, never a password |
| Test Steps | One numbered action per step, imperative verb, concrete values. UI elements and input values in double quotes |
| Expected Result | Numbered to match the steps. Observable: exact message, field state, data or status change. Never "works correctly" |
| Priority | `High`, `Medium`, `Low`, following the scenario's risk |
| Source | `SRC-<NNN>` and position |

- One case verifies one rule or one goal with one verdict. Do not combine several invalid inputs in one case.
- Each case can run on its own, without results from another case.
- Split partitions and boundaries into separate cases when the expected results differ.
- Do not invent messages, limits, roles or default values.
