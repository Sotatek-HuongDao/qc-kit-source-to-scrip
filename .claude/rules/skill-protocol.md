# Skill Protocol

Quy trình chung cho mọi skill `qc-*` làm việc trên một module.

1. **Xác định phạm vi:** `<project-id>/<MODULE>` từ tham số hoặc yêu cầu. Thiếu thì hỏi. Module phải có trong `project-config` (trừ `COMMON`).
2. **Ghi nhật ký:** `python3 .claude/scripts/worklog.py start <project-id> <skill> [input ...]`, giữ lại run ID được in ra.
3. **Đọc** phiên bản mới nhất của input qua `path-registry.md`. Nếu input bắt buộc chưa có, nêu skill cần chạy trước rồi dừng.
4. **Làm tiếp dở dang:** nếu đã có artifact của bước này, cập nhật từ phiên bản mới nhất, giữ ID cũ và phần QC đã sửa tay. Không làm lại từ đầu.
5. **Kiểm tra:** `python3 .claude/scripts/check_trace.py <project-id>/<MODULE>`. Sửa hết `LỖI` thuộc phần mình tạo; báo lại `GAP`.
6. **Dashboard:** `python3 .claude/scripts/dashboard.py <project-id>`.
7. **Kết thúc nhật ký:** `python3 .claude/scripts/worklog.py end <project-id> <run-id> <Done|Stopped> [output ...]`.
8. **Báo cáo** bằng tiếng Việt: file đã tạo, số lượng, gap, việc cần người dùng quyết định, bước tiếp theo. Không dán toàn bộ artifact lên chat.

Skill không tự chuyển qua gate. Khi cần duyệt, viết request theo `gate-policy.md` rồi dừng.
