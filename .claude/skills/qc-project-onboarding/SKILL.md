---
name: qc-project-onboarding
description: Create or update the configuration of one project in the QC Kit (project-config.md and source-authority.md under projects/<project-id>/qc-lead/). Run first for every new project. Use only when the user explicitly invokes /qc-project-onboarding.
argument-hint: "<project-id>"
disable-model-invocation: true
---

# QC Project Onboarding

Target project: `$ARGUMENTS`. If empty, list the folders in `projects/` (except `_template`) and ask which one, or ask for a new project ID.

Talk to the user in Vietnamese.

## Workflow

1. **Validate the ID** against `.claude/rules/naming-convention.md`. `_template` is not a project.
2. **Locate the project.** If `projects/<project-id>/` does not exist, copy `projects/_template/` to it. Otherwise read both existing config files and keep every value the user does not change.
3. **Show what is missing.** List only fields still set to `Chưa xác định` and empty tables, not the whole files.
4. **Ask in small groups**, in this order. Accept "chưa có" for any answer and leave the field as `Chưa xác định`.
   1. Description, domain, target users, critical journeys, project type (A/B/Mixed), platform type.
   2. Modules, scope, BA and QC milestones.
   3. Roles, and who decides each rule type.
   4. Authority of each source type.
   5. Environments, test accounts, Jira and Google Sheets targets, other links.
   6. Test case template (see below).
   7. Project variables, only if the project needs them: product languages, identity documents. They are optional; do not list unset ones as missing.

   Mention that the test case language is English unless they want Vietnamese for this project. Do not make them confirm the default.
5. **Write the files.** Update `Cập nhật` with today's date. Bump `Phiên bản` only when content of an already onboarded file changes.
6. **Report** in this form:
   - Files created or changed.
   - Fields still unknown, and what each one blocks (see below).
   - Next step: put source files in `sources/<MODULE>/raw/`, then run `/qc-source-intake <project-id>/<MODULE>`. Project-wide documents go under the reserved module `COMMON`.

## Test case template

Each project uses its own template; the kit has no default. Tell the user:

> **Cần QC Lead cung cấp template test case hợp lệ của dự án.** Đặt file vào `projects/<project-id>/qc-lead/templates/`. Dự án trong công ty dùng biểu mẫu công ty; dự án ngoài công ty dùng biểu mẫu của khách hàng hoặc mẫu trung tính của kit.

A valid template:

- is an `.xlsx` file inside the project folder, approved for this project by the QC Lead;
- has one sheet with a single header row containing at least the columns for TC ID, Title, Pre-conditions, Test Steps, Expected Result and Priority. Columns for Rule ID, Source, Risk, Scenario and Test Data are recommended;
- has only sample rows below that header: the export deletes everything there;
- has no macros, charts or drawn shapes, which the export cannot keep. Pictures are kept;
- contains no data, names or branding from another project or an unrelated company.

Steps:

1. If the QC Lead has no template, offer the neutral sample and copy it only when they agree: `templates/Testcase_template.sample.xlsx` of this skill → `qc-lead/templates/Testcase_template.xlsx`. Never take a template from another project.
2. Read the sheet names and headers, then fill in `Test case template`, `Sheet test case trong template` and the column table in `project-config`. Ask when a column match is not obvious.
3. Run `python3 .claude/skills/qc-func-tc-design/scripts/md_to_xlsx.py --check <project-id>` and report the result. The script cannot judge the last two criteria: check sheets, headers, footers and pictures yourself and ask the QC Lead to confirm.

If there is no template yet, leave `Chưa xác định` and list it as an open item for the QC Lead.

## What missing fields block

| Missing | Effect |
|---|---|
| Section 1 or 2 of `project-config` | Onboarding is incomplete; test design cannot start |
| Valid test case template | Test cases can be written in `.md`; xlsx export and G1 cannot start |
| Module list | Intake cannot start |
| Decision owner for a rule type | QnA for that type has no owner |
| Source authority | Rules from that source type cannot become `Confirmed` without a resolved QnA |
| Jira or Sheets target | Publishing to that tool (G3) cannot start |
| Environment | Design can continue; execution (G2) cannot |

## Boundaries

- Never infer project facts from the project name, general domain knowledge, or another project's files.
- Never open files in `sources/*/raw/` or `BA/`; reading them needs G0.
- Refuse to record passwords, tokens, or production accounts. Record the test account name and where the secret is kept.
- Only edit the two config files and `qc-lead/templates/` of the target project. Never modify a template the QC Lead provided.
