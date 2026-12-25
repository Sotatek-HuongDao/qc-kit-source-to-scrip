# QC Kit Source-to-Script

Kit biến nguồn thô (ticket, chat, QnA, Figma, tài liệu, test cũ) thành manual test case có truy vết. Đơn vị xử lý là **từng rule**, không phải cả UC.

## Đọc trước khi làm việc

- @.claude/rules/global-rules.md
- @.claude/rules/gate-policy.md
- `.claude/rules/skill-protocol.md`: trước khi chạy một skill `qc-*`.
- `.claude/rules/artifact-schema.md`: khi tạo hoặc sửa artifact.
- `.claude/rules/naming-convention.md`: khi đặt tên file.
- `.claude/config/path-registry.md`: khi cần đường dẫn đọc/ghi.

## Skill

| Bước | Skill |
|---|---|
| Khởi tạo | `/qc-project-onboarding`, `/qc-context-master`, `/qc-site-map` (tùy chọn) |
| Nguồn → rule | `/qc-source-intake` → `/qc-rule-analysis` → `/qc-qna` |
| Thiết kế | `/qc-func-scenario-design` → `/qc-func-tc-design`, `/qc-test-data` |
| Defect, publish | `/qc-defect`, `/qc-publish` |
| Hỗ trợ | `/qc-verify`, `/qc-dashboard-sync`, `/qc-get-work-log` |

Trong kit này chỉ dùng các skill trên. Không dùng skill cá nhân có chức năng tương tự (`qc-analyze-requirements`, `qc-requirement-review`, `qc-project-context`, `qc-test-planning`, `qc-manual-testcase-design`, `qc-test-data-design`, `qc-defect-management`): chúng không theo gate và schema của kit.

## Jira và Google Sheets

Kết nối qua MCP: Jira khai báo trong `.mcp.json`; Sheets dùng connector Google Sheets trên claude.ai của từng người. Mọi lệnh ghi đi qua `/qc-publish` và G3.

## Dự án

Mỗi dự án nằm riêng trong `projects/<project-id>/`. Xác định dự án và module trước khi làm; nếu chưa rõ thì hỏi. Không đọc hoặc dùng dữ liệu của dự án khác.

Tạo hoặc cập nhật cấu hình dự án bằng `/qc-project-onboarding <project-id>`.
