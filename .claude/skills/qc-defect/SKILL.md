---
name: qc-defect
description: Turn an observed failure into an evidence-based defect report in the QC Kit - reproduce, minimize, classify, assess severity, and look for duplicates. Use for "log bug", "viết bug report", or triaging a failed test run.
argument-hint: "<project-id>/<MODULE> <RUN/TC or observation>"
---

# QC Defect

Follow `.claude/rules/skill-protocol.md`.

1. **Collect** build, environment, role, preconditions, data, exact steps, actual result, frequency and evidence. Ask for what is missing; never fill it in.
2. **Check the oracle.** The expected result must come from a `Confirmed` rule. If the rule is not `Confirmed`, open a QnA instead of a defect.
3. **Classify** with `references/reproduction-triage.md`: deterministic, flaky, environment-specific, data-dependent, or not reproduced. An environment or data problem makes the run `Blocked`; it is not a defect.
4. **Minimize** the steps. Keep hypotheses about the cause separate from observations.
5. **Severity** from `references/severity-priority.md`, with the reason. Suggest a priority only when release context is known.
6. **Duplicates.** Compare with local defects, and Jira when available. List candidates; people decide on merging or closing.
7. Write `BUG-<NNN>.md` from `templates/defect.md`, status `Draft`.

A defect reported outside a test run is kept with `Run: Chưa có`. It needs a run with verdict `Fail` before publishing.

To create the Jira ticket, use `/qc-publish`. A retest is a new run on a new build; never overwrite the original result.
