---
name: qc-get-work-log
description: Combine the per-device work logs of a project into agent-work-log.md. Use for "tổng hợp work log", "sync work log", or after pulling teammates' changes.
argument-hint: "<project-id>"
---

# QC Get Work Log

1. Run `python3 .claude/scripts/worklog.py collect <project-id>`. It rebuilds `agent-work-log.md` from the files in `agent-work-log.local/`, so those files must be kept.
2. Report the number of runs per device, runs still `Running` from an earlier session, and skills that were `Stopped`.

Do not edit the JSONL files or the combined log by hand.
