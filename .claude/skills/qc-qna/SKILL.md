---
name: qc-qna
description: Create and maintain the question backlog of a module - open questions for the BA/PO, record their answers, and show which rules and test cases are blocked. The only skill that writes the backlog. Use for "tạo QnA", "câu hỏi cho BA", "cập nhật câu trả lời của BA".
argument-hint: "<project-id>/<MODULE>"
---

# QC QnA

Follow `.claude/rules/skill-protocol.md`. The backlog is `<MODULE>_questions.md`, updated in place; create it from `templates/question-backlog.md`.

## Add questions

1. Take questions from `qc-rule-analysis` or the user. Merge duplicates; if the same decision affects several rules, ask once and list all of them.
2. Write each question so the owner can answer it without extra context: the situation, both sides when sources conflict, and options where useful. One decision per question.
3. `Blocking` means the expected result cannot be written without the answer.
4. Take the owner from `source-authority`. If no one is set, write `Chưa xác định` and tell the user.
5. A suggested answer is labelled `Đề xuất của AI` in the detail section. It is never used as a rule.
6. Put the question ID in `QnA liên quan` of each rule through a new rule register version.

## Record answers

1. Record the answer as given, with who answered and where (link or date). Set `Answered`.
2. Set `Resolved` or `Accepted` only when the user states who confirmed it. Fill in `Người xác nhận` and `Ngày xác nhận`. `Accepted` is only for `Non-blocking` questions.
3. If the answer contradicts a source or another answer, keep the question open and state the contradiction.
4. Add a line to the history.

Then suggest `/qc-rule-analysis` for the affected rules.

## Report

List open blocking questions first, with owner, due date, and blocked rules and test cases. To send questions to Jira or Sheets, use `/qc-publish`.
