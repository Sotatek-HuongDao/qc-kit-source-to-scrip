# Gate Policy

## Các gate

| Gate | Duyệt điều gì | Mở khóa |
|---|---|---|
| G0 – Start | Danh sách file và link nguồn được đọc, mục tiêu, phạm vi | Đọc đúng nguồn đã liệt kê; ghi `source-register`, `snapshots/` và `01-rules/` |
| G1 – Design | Rule, scenario, test case, test data, QnA còn mở | Test-ready; ghi run plan `05-runs/PLAN-*` |
| G2 – Run | Run plan, build, môi trường, dữ liệu, cleanup | Ghi kết quả chạy `05-runs/RUN-*` (cần cả G1 còn hiệu lực) |
| G3 – Publish | File `09-publish/PUB-*.json` chứa chính xác từng lệnh ghi | Chạy đúng các lệnh đó, mỗi lệnh một lần |
| G4 – Complete | Báo cáo, coverage, defect và rủi ro còn lại | Ghi báo cáo `08-reports/COMPLETED-*` |

## Cách duyệt

1. Agent ghi `QC/<MODULE>/approvals/<GATE>-request.md` theo mẫu dưới, tóm tắt trên chat rồi dừng chờ.
2. QC gửi **đúng một dòng**, không kèm nội dung khác:
   - Duyệt: `DUYET G1 <project-id>/<MODULE>`
   - Thu hồi: `THU HOI G1 <project-id>/<MODULE>`
3. Hook ghi vào `approvals.jsonl` người duyệt, thời điểm và mã băm của từng file trong request.

Agent không được tự ghi `approvals.jsonl`, không tìm cách vòng qua hook. Câu trả lời như "ok" không phải là phê duyệt gate.

```markdown
# G1 request: <project-id>/<MODULE>

<Tóm tắt nội dung cần duyệt, QnA còn mở, rủi ro>

## Files

- `QC/<MODULE>/01-rules/<file>`
- `QC/<MODULE>/04-testcases/<file>`
```

Đường dẫn trong `## Files` tính từ thư mục dự án. Với G0, nguồn trực tuyến ghi cùng danh sách theo dạng `jira:<ISSUE-KEY>`, `sheets:<spreadsheetId>` hoặc `drive:<fileId>`.

## Hiệu lực

- Mỗi gate dùng **bản ghi mới nhất**, nên request phải liệt kê toàn bộ file còn hiệu lực, không chỉ file mới thêm.
- File đã duyệt bị sửa hoặc xóa thì gate hết hiệu lực. Thay đổi nội dung bằng phiên bản mới rồi xin duyệt lại.

## Giới hạn

- Hook không xác minh vai trò của người gõ lệnh, chỉ ghi tên tài khoản máy.
- Hook kiểm tra lệnh Bash theo đường dẫn xuất hiện trong lệnh, nên không chặn được mọi cách ghi gián tiếp. Quyền trên Jira/Sheets vẫn phải cấu hình tại công cụ đó.
- Đọc Jira/Sheets/Drive ngoài G0, gồm cả tìm kiếm JQL, sẽ hỏi người dùng từng lần.
- Mã băm không theo dõi được thay đổi trên Jira/Sheets. Nội dung đã đọc phải lưu vào `snapshots/`.
