# Source Authority

Quy định nguồn và người có quyền chốt nghiệp vụ. Khi bảng còn `Chưa xác định`, Agent không được đặt rule liên quan thành `Confirmed` chỉ dựa vào nguồn; phải mở QnA.

## Ai chốt loại rule nào

| Loại rule | Người chốt | Nơi ghi nhận quyết định |
|---|---|---|
| Phạm vi, thay đổi yêu cầu | Chưa xác định | Chưa xác định |
| Quy tắc nghiệp vụ, luồng, trạng thái | Chưa xác định | Chưa xác định |
| Phân quyền | Chưa xác định | Chưa xác định |
| Giao diện, nội dung hiển thị | Chưa xác định | Chưa xác định |
| Tích hợp, dữ liệu, giới hạn kỹ thuật | Chưa xác định | Chưa xác định |

## Thẩm quyền theo loại nguồn

`Quyết định`: đủ căn cứ để đặt `Confirmed` khi đã được duyệt. `Bằng chứng`: chỉ hỗ trợ phân tích.

| Loại nguồn | Thẩm quyền | Điều kiện |
|---|---|---|
| Tài liệu BA đã phê duyệt | Chưa xác định | |
| QnA đã được xác nhận | Chưa xác định | |
| Ticket / acceptance criteria | Chưa xác định | |
| Figma / mockup | Chưa xác định | |
| Chat, email | Chưa xác định | |
| Test case cũ | Bằng chứng | |
| Hệ thống hiện tại, sản phẩm tương tự | Bằng chứng | Ghi rule là `Observed` |

## Khi nguồn mâu thuẫn

Đặt rule là `Conflict`, mở QnA kèm trích dẫn hai phía cho người chốt. Không tự chọn nguồn mới hơn.
