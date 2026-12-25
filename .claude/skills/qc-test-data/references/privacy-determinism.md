# Privacy và determinism

## Privacy

- Ưu tiên dữ liệu synthetic.
- Không dùng email, điện thoại, ID, địa chỉ hoặc tài khoản thật.
- Nếu bắt buộc dùng bản sao production theo chính sách dự án, dữ liệu phải được anonymize trước khi vào non-production và giữ referential integrity.
- Không lưu mapping có thể đảo ngược vào artifact kiểm thử.

## Determinism

- Dùng seed cố định, sequence hoặc timestamp được truyền vào thay vì lấy thời gian hiện tại không kiểm soát.
- Cùng input/seed phải sinh cùng output khi mục tiêu là reproduce.
- Mỗi test sở hữu data của mình hoặc có namespace để tránh va chạm khi chạy song song.
- Static fixture phù hợp dữ liệu reference bất biến; dữ liệu có lifecycle nên được tạo theo factory/sequence và có cleanup.

## Traceability

Tên dataset nên chứa category và case/rule, ví dụ `BND-NAME-MAX-01`. Tránh chèn tên dự án hoặc thông tin người dùng vào naming convention của skill dùng chung.
