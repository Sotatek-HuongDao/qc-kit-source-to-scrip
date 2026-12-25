---
name: qc-rule-analysis
description: Phân tích các source đã duyệt của một module và tách thành từng rule riêng, mỗi rule có evidence và status (Confirmed, Observed, Assumption, Conflict, Unknown), để rule đã rõ được chuyển sang test design trong khi các rule khác chờ BA. Dùng khi cần review hoặc phân tích requirement, ticket, UC, hoặc phân tích lại sau khi BA trả lời hay source thay đổi.
argument-hint: "<project-id>/<MODULE>"
---

# QC Rule Analysis

Làm theo `.claude/rules/skill-protocol.md`. Yêu cầu G0 còn hiệu lực và đã có `source-register`.

## Phân tích lần đầu

1. Đọc mọi source đã đăng ký, gồm cả `COMMON`. Dựng bức tranh tổng thể theo 5W1H: mục tiêu, actor, trigger, precondition, main/alternative/error flow, data, state, permission, integration.
2. Tách thành các rule. Một rule là một điều kiện với một kết quả quan sát được, có thể pass hoặc fail độc lập. Trích nguyên văn message, limit và label.
3. So sánh các source nói về cùng một rule trước khi gán status:

   | Status | Khi nào |
   |---|---|
   | `Confirmed` | Source có thẩm quyền `Quyết định` nêu rõ, hoặc QnA của rule đã `Resolved` |
   | `Observed` | Chỉ thấy trong hệ thống hiện có, test case cũ hoặc sản phẩm tương tự |
   | `Assumption` | Do suy luận, hoặc chỉ được nêu trong source `Bằng chứng` |
   | `Conflict` | Các source mâu thuẫn nhau. Trích dẫn cả hai phía. Không tự chọn source mới hơn |
   | `Unknown` | Cần biết hành vi này nhưng không source nào mô tả |

4. Tìm gap theo `references/knowledge-areas.md` và platform type. Ghi mỗi gap ảnh hưởng đến việc test thành một rule `Unknown`.
5. Ghi rule register, sau đó chạy `qc-qna` cho mọi rule `Conflict`, `Unknown`, và cho từng rule `Assumption` có thể làm thay đổi expected result.

## Phân tích lại

Chỉ xử lý các rule bị ảnh hưởng bởi câu hỏi đã được trả lời hoặc source đã thay đổi. Các câu hỏi khác còn mở không chặn bước này.

- QnA `Resolved` → cập nhật nội dung rule và đặt `Confirmed`, kèm người xác nhận.
- QnA `Accepted` → giữ `Assumption` và ghi chú điều kiện.
- QnA `Answered` nhưng chưa rõ hoặc mâu thuẫn với source khác → giữ nguyên rule và chuyển câu hỏi lại cho BA.
- Khi một rule thay đổi, liệt kê các scenario và test case trích dẫn rule đó. Không sửa chúng ở đây.

Ghi thành version mới. Giữ nguyên ID. Rule bị loại bỏ vẫn được giữ trong phần thay đổi, kèm lý do.

## Output

`<MODULE>_rules_<YYYYMMDD>_v<N>.md`, viết bằng tiếng Việt:

1. Tóm tắt: mục tiêu, actor, flow, source đã đọc, source còn thiếu.
2. Rule:

   | ID | Nội dung | Trạng thái | Nguồn | QnA liên quan | Người xác nhận | Phiên bản hiệu lực |
   |---|---|---|---|---|---|---|

   `Nguồn` là `SRC-<NNN>` kèm section, comment, frame hoặc page.
3. Bảng knowledge area kèm điểm số mang tính tham khảo.
4. Thay đổi so với version trước và các test artifact bị ảnh hưởng.

Nếu có ít nhất một rule `Confirmed`, bước tiếp theo là `/qc-func-scenario-design`, kể cả khi các rule khác còn chờ.

## Giới hạn

- Không bao giờ biến suy luận thành dữ kiện, và không đặt `Confirmed` chỉ vì hành vi đó phổ biến trong domain.
- Không viết scenario hoặc test case. Không sửa source.
