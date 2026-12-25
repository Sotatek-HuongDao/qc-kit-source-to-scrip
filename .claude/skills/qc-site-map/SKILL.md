---
name: qc-site-map
description: Create or update qc-site-map.md, a screen-first map of screens, navigation, role access, integrations and regression anchors. Optional, most useful for projects with an existing system. Use when the user asks for a site map, screen inventory or screen-level impact map.
argument-hint: "<project-id>"
---

# QC Site Map

Follow `.claude/rules/skill-protocol.md`; this skill works on the whole project, so skip the trace check.

## Input

- `project-context-master` (required). If missing, ask the user to run `/qc-context-master`.
- Approved sources: site maps, wireframes, role matrices, flows, specs, old test cases.
- The existing `qc-site-map`, if any. Keep screen IDs and the QC Lead's edits.

## Steps

1. Read `references/qc-site-map-writing-guide.md` and `templates/qc-site-map-template.vi.md`.
2. Build the screen inventory with stable `SCR-<NNN>` IDs. Mark each screen `Confirmed`, `Derived`, `Need confirm` or `Conflict`, with its source.
3. Add navigation, role access, screen–feature mapping, integration/state touchpoints and regression anchors. Map features to `MODULE` names from `project-config` where possible.
4. Put unmapped screens, conflicts and assumptions in section 11, and assess readiness in section 12.
5. Write the file in place, in Vietnamese.

## Boundaries

- Never invent a screen without evidence.
- The map describes structure. It does not confirm business rules.
