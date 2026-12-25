---
name: qc-context-master
description: Create or update project-context-master.md, the compact project-level context shared by the QC skills. Use when the user asks to initialize, update or summarize project context.
argument-hint: "<project-id>"
---

# QC Context Master

Follow `.claude/rules/skill-protocol.md`; this skill works on the whole project, so skip the trace check.

## Input

- `project-config` (required and onboarded) and `source-authority`.
- Approved sources of `COMMON`, then of the modules in scope. Sources are optional: with few or none, still produce the file from the config and mark the rest `Missing`.
- The existing `project-context-master`, if any. Preserve content reviewed or edited by the QC Lead.

## Steps

1. Read `references/project-context-master-writing-guide.md` and `templates/project-context-master-template.vi.md`.
2. On update, compare the "Sources consolidated" table with the current `source-register` files. If nothing changed, say so and ask whether to continue.
3. Extract only information that affects more than one function. Cite the source as `<MODULE>/SRC-<NNN>`.
4. Set `Platform type` in section 8.1 from `project-config`. If the sources disagree with the config, report a conflict; do not change the config.
5. Rate each context group in section 9 and write open questions in section 10. Questions that block a rule belong in the module's QnA through `qc-qna`.
6. Write the file in place, in Vietnamese. Set the status to `Draft`; only the QC Lead sets `Reviewed` or `Approved`.

## Boundaries

- Do not invent architecture, integrations, state lifecycles, NFR or compliance constraints.
- Do not copy detailed specs, and do not write scenarios or test cases here.
- Project context orients other skills. It is never the source of an expected result.
