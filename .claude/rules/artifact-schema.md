# Artifact Schema

Chuỗi truy vết: `SRC → RULE → RISK → TS → TC → RUN → BUG`. QnA liên kết với rule.

## ID

ID duy nhất trong một module, không đổi qua các phiên bản và không tái sử dụng sau khi xóa. Khi tham chiếu sang module khác, thêm tiền tố `<MODULE>/`.

| Đối tượng | ID | Ví dụ |
|---|---|---|
| Nguồn | `SRC-NNN` | `SRC-001` |
| Rule | `RULE-NNN` | `RULE-012` |
| Câu hỏi | `QA-NNN` | `QA-003` |
| Rủi ro | `RISK-NNN` | `RISK-002` |
| Scenario | `TS_<MODULE>_NNN` | `TS_WALLET_004` |
| Test case | `TC_NNN` | `TC_015` |
| Dataset | `DATA-NNN` | `DATA-007` |
| Đợt chạy | `RUN-NNN` | `RUN-001` |
| Defect | `BUG-NNN` | `BUG-002` |

## Trường bắt buộc

| Đối tượng | Trường |
|---|---|
| Nguồn | ID, Loại, File/Link, Phiên bản, Ngày hiệu lực, Owner, Thẩm quyền, Ghi chú |
| Rule | ID, Nội dung, Trạng thái, Nguồn (`SRC` + vị trí), QnA liên quan, Người xác nhận, Phiên bản hiệu lực |
| QnA | ID, Câu hỏi, Rule, Mức chặn, Tác động, Owner, Hạn, Trạng thái, Trả lời, Người xác nhận, Ngày xác nhận |
| Rủi ro | ID, Rule, Mô tả, Khả năng xảy ra, Tác động, Mức ưu tiên |
| Scenario | ID, Tiêu đề, Rule, Rủi ro, Loại test, Trọng tâm |
| Test case | TC ID, Title, Pre-conditions, Test Steps, Expected Result, Priority, Rule ID, Source, Risk, Scenario, Test Data |
| Dataset | ID, Rule, Phân loại, Giá trị, Kết quả mong đợi, Cách tạo/dọn |
| Kết quả chạy | Run ID, TC ID, Phiên bản TC, Build, Môi trường, Người chạy, Verdict, Evidence, Thời điểm |
| Defect | ID, Run, TC, Rule, Build, Bước tái hiện, Expected, Actual, Tần suất, Evidence, Severity, Trạng thái |

Tên cột trong bảng Markdown phải đúng như trên (test case dùng tên tiếng Anh ở mọi ngôn ngữ). Dòng mới trong ô dùng `<br>`; ký tự `|` viết là `\|`.

## Trạng thái

| Đối tượng | Giá trị |
|---|---|
| Rule | `Confirmed`: có quyết định nghiệp vụ được thừa nhận. `Observed`: hành vi thực tế quan sát được. `Assumption`: suy luận chờ xác nhận. `Conflict`: nguồn mâu thuẫn. `Unknown`: thiếu dữ kiện |
| Thẩm quyền nguồn | `Quyết định`, `Bằng chứng` |
| QnA | `Open`, `Answered`, `Resolved`, `Accepted`, `Deferred` |
| Mức chặn QnA | `Blocking`, `Non-blocking` |
| Verdict | `Pass`, `Fail`, `Blocked`, `Not Run`, `Superseded` |

## Kiểm tra

`python3 .claude/scripts/check_trace.py <project-id>/<MODULE>` kiểm tra ID, trạng thái, truy vết và liệt kê gap.

## Ràng buộc

- Rule chỉ thành `Confirmed` khi nguồn có thẩm quyền theo `source-authority.md`, hoặc QnA liên quan đã `Resolved`.
- Agent chỉ đặt QnA đến `Answered`. `Resolved` và `Accepted` cần tên người xác nhận và ngày.
- `Accepted` là chấp nhận giả định cho câu hỏi `Non-blocking`; rule vẫn giữ `Assumption`.
- Test case pass/fail chỉ trỏ tới rule `Confirmed`. Test khám phá từ `Observed` hoặc `Assumption` thêm tiền tố `[EXPLORATORY]` vào Title.
- `Pass` và `Fail` phải có evidence.
