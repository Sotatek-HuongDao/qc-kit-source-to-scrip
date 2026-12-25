# Path Registry

Skill tra `Logical name` để lấy đường dẫn, không ghi cứng đường dẫn. Mọi path tính từ `projects/<project-id>/`. Nếu không tìm thấy logical name, dừng và hỏi.

| Logical name | Path | Nội dung |
|---|---|---|
| `project-config` | `qc-lead/project-config.md` | Cấu hình dự án |
| `source-authority` | `qc-lead/source-authority.md` | Ai chốt loại rule nào, thứ tự ưu tiên nguồn |
| `testcase-template` | `qc-lead/templates/` | Template test case của riêng dự án, do QC Lead cung cấp; file đang dùng khai báo trong `project-config` |
| `project-context-master` | `qc-lead/project-context-master.md` | Tri thức tổng hợp của dự án |
| `qc-site-map` | `qc-lead/qc-site-map.md` | Bản đồ màn hình (tùy chọn) |
| `worklog` | `qc-lead/agent-work-log.local/` | Nhật ký chạy skill theo từng máy |
| `agent-work-log` | `qc-lead/agent-work-log.md` | Nhật ký tổng hợp |
| `qc-dashboard` | `qc-lead/qc-dashboard.md` | Trạng thái theo module, rule, case |
| `raw-sources` | `sources/<MODULE>/raw/` | File nguồn gốc do người dùng đặt vào |
| `source-snapshots` | `sources/<MODULE>/snapshots/` | Bản chụp nội dung đọc từ Jira/Sheets qua MCP |
| `source-register` | `sources/<MODULE>/source-register.md` | Danh mục nguồn đã duyệt |
| `ba-baseline` | `BA/<MODULE>/` | Tài liệu BA theo phiên bản |
| `rule-register` | `QC/<MODULE>/01-rules/` | Rule và trạng thái |
| `question-backlog` | `QC/<MODULE>/02-qna/` | QnA gửi BA |
| `func-test-scenarios` | `QC/<MODULE>/03-scenarios/` | Risk, coverage, scenario |
| `func-test-cases` | `QC/<MODULE>/04-testcases/` | Test case và test data |
| `test-runs` | `QC/<MODULE>/05-runs/` | Run plan, kết quả, evidence |
| `defects` | `QC/<MODULE>/06-defects/` | Defect |
| `reconcile` | `QC/<MODULE>/07-reconcile/` | Đối chiếu với BA |
| `reports` | `QC/<MODULE>/08-reports/` | Báo cáo |
| `publish` | `QC/<MODULE>/09-publish/` | Lệnh ghi ra Jira/Sheets chờ duyệt |
| `approvals` | `QC/<MODULE>/approvals/` | Yêu cầu duyệt, lịch sử phê duyệt và lịch sử publish |

Các thư mục module được tạo khi module bắt đầu.
