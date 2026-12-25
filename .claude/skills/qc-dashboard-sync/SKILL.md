---
name: qc-dashboard-sync
description: Rebuild and explain qc-dashboard.md - gate validity, rule and QnA status, scenario and test case counts, latest verdicts and defects per module. Use for "cập nhật dashboard", "tiến độ QC", "trạng thái module".
argument-hint: "<project-id>"
---

# QC Dashboard Sync

1. Run `python3 .claude/scripts/dashboard.py <project-id>`. The file is generated from artifacts on disk; do not edit it by hand except under `## Ghi chú`.
2. Read the result and answer in Vietnamese:
   - modules with blocking questions, and who owns them;
   - gates that lapsed because an approved file changed;
   - modules with `Confirmed` rules but no scenarios or test cases;
   - modules marked `Chưa khai báo`, which need `/qc-project-onboarding`.

Report `Test-ready` only when G1 is in force and `Completed` only when G4 is in force. A design without runs is `Not Run`, not finished.
