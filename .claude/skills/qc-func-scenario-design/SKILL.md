---
name: qc-func-scenario-design
description: Build the risk matrix, coverage and test scenarios of a module from its Confirmed rules. Use for "thiết kế test scenario", risk or coverage planning, or when rules are ready for test design.
argument-hint: "<project-id>/<MODULE>"
---

# QC Scenario Design

Follow `.claude/rules/skill-protocol.md`. Requires a rule register with at least one `Confirmed` rule.

## Steps

1. Read the latest rules and QnA, plus `project-context-master` and `qc-site-map` when present.
2. **Scope.** Take `Confirmed` rules. List the rest under blocked scope with their QnA. Include `Observed` or `Assumption` rules only if the user asks for exploratory coverage; those titles start with `[EXPLORATORY]`.
3. **Risk.** Score with `references/risk-prioritization.md`, giving evidence or marking the score as an assumption.
4. **Design.** Choose techniques by the kind of rule:

   | Rule | Technique |
   |---|---|
   | Input ranges, lengths, formats | Equivalence partitions, boundary (below, at, above) |
   | Several conditions together | Decision table |
   | Status or lifecycle | State transition, valid and invalid |
   | Role or permission | Role × action matrix |
   | End-to-end flow | Use case: main, alternative, exception |
   | Integration, retry, concurrency | Failure and timing cases, only where a rule defines the outcome |

   One scenario is one distinct intent. Depth follows risk; do not add scenarios to reach a number.
5. A "what if" with no rule behind it is a question, not a scenario. Send it to `qc-qna`.
6. Review coverage: each in-scope rule has a scenario or a stated reason for deferring.

## Output

`<MODULE>_scenarios_<YYYYMMDD>_v<N>.md`:

1. Scope, blocked rules, deferred items with reason and who accepted them.
2. Risks: `ID | Rule | Mô tả | Khả năng xảy ra | Tác động | Mức ưu tiên`
3. Scenarios: `ID | Tiêu đề | Rule | Rủi ro | Loại test | Trọng tâm`
4. Out of scope: performance, load and security testing beyond functional permissions.

The internal file keeps scenario IDs for traceability. When the user wants a table to share or paste into Sheets, give only Module Name, Test Scenario Name, Description, with points separated by `•`.

For a complex module, ask the user to review coverage before detailed test cases. Next step: `/qc-func-tc-design`.
