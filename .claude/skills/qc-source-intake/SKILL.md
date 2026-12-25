---
name: qc-source-intake
description: Collect and register the sources of one module (tickets, chat, QnA, Figma, documents, old test cases) before analysis, and request G0. Use when starting a module, adding sources, or when a source has a new version.
argument-hint: "<project-id>/<MODULE>"
---

# QC Source Intake

Follow `.claude/rules/skill-protocol.md`.

## 1. Request G0

1. List `raw-sources` and `ba-baseline` with `ls` (contents are locked until G0). Ask for Jira keys, spreadsheet IDs or Drive file IDs to include.
2. Write `G0-request.md`: goal, scope, expected output, and every file and link to read. When extending an existing G0, keep the entries that are still needed.
3. Show the list in chat, point out sources whose names suggest secrets, PII or another project, then stop for approval.

## 2. Capture (after G0)

- Local files stay where they are. Never edit them.
- For Jira, Sheets and Drive, read through MCP and save the content to `source-snapshots` as `SRC-<NNN>_<YYYYMMDD>_v<N>.md`, with a header giving the link, retrieval time and the source's own version or updated time. Include comments and changelog for Jira tickets.
- Replace secrets and personal data in snapshots with `[REDACTED]`.
- If a source cannot be opened, register it with the note `Không truy cập được`. Do not guess its content.

## 3. Register

Write `source-register.md`:

| ID | Loại | File/Link | Phiên bản | Ngày hiệu lực | Owner | Thẩm quyền | Ghi chú |
|---|---|---|---|---|---|---|---|

- `Thẩm quyền` is `Quyết định` or `Bằng chứng`, taken from `source-authority`. If that file does not settle it, use `Bằng chứng` and tell the user.
- Exact duplicates share one ID. A new version of a known source keeps its ID; note the previous version.
- Unknown version, date or owner is `Chưa xác định`.

When a source changed, list the rules citing it so `qc-rule-analysis` can re-check them.

Next step: `/qc-rule-analysis`.
