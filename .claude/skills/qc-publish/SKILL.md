---
name: qc-publish
description: Publish approved QC artifacts (defects, QnA, test cases, reports) to Jira or Google Sheets through MCP, after G3 approval. Use when the user asks to push, sync, or log QC results to Jira or Sheets. This is the only skill that writes to these tools.
argument-hint: "<project-id>/<MODULE> <what to publish>"
---

# QC Publish

Follow `.claude/rules/skill-protocol.md`.

## 1. Prepare

1. Read the target (Jira project, issue type, spreadsheet, sheet) from `project-config`. If it is `Chưa xác định`, ask. Never guess a target.
2. Check that the MCP tools are available. If Jira tools are missing, ask the user to authenticate `atlassian` with `/mcp`. If Sheets tools are missing, ask them to connect Google Sheets in claude.ai connectors. Then stop.
3. Read `approvals/publish-log.jsonl` to find items already published. An item with a known issue key or row is an update, not a create.
4. Inspect the target with read tools: required fields and allowed values in Jira, header row and current values in Sheets. For defects, search for likely duplicates and show the candidates.

What may be published:

| Artifact | Condition |
|---|---|
| QnA | Any QnA with status `Open` |
| Test cases | G1 in force for that version |
| Defect | Linked to a run with verdict `Fail` and evidence |
| Completed report | The signed `COMPLETED-*` file, G4 in force |

## 2. Write the publish file

Write `09-publish/PUB-<NNN>.json`: an array of the exact MCP calls, using the tool name without the `mcp__<server>__` prefix.

```json
[{"tool": "createJiraIssue", "args": {"...": "exact arguments from the tool schema"}}]
```

- Put the kit ID (for example `WALLET/BUG-002`) in the issue summary or a sheet column so the item can be found again.
- Remove secrets and PII. Do not include evidence that contains them.
- A call that needs the result of another call (such as linking a new issue) goes into a later PUB file.
- When exporting scenarios as a table, use only the columns Module Name, Test Scenario Name, Description. Leave out the scenario ID and separate points in Description with `•`.
- Sheets writes target an explicit range. Never clear or overwrite cells outside it.

## 3. Request G3

Write `approvals/G3-request.md` per `gate-policy.md`, listing the PUB file. In chat, show for each call: action, target, content, and for updates the old and new value. Then stop and wait for `DUYET G3 <project-id>/<MODULE>`.

## 4. Publish

1. For updates, re-read the target. If it changed since step 1, stop, show the difference, and prepare a new PUB file.
2. Run each call with exactly the arguments in the PUB file, one at a time. The hook blocks anything else and anything already published.
3. If a call fails or times out, search the target for the kit ID before retrying. The write may have succeeded.
4. Read the target back and compare it with the PUB file.

## 5. Report

List each item with its kit ID, link or range, and status. Add the Jira key to the local artifact when it is not versioned (defects); for versioned files the mapping stays in `publish-log.jsonl`.
