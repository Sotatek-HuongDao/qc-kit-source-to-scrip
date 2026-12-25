# Category dữ liệu kiểm thử

## Positive

Giá trị hợp lệ, đúng format và quan hệ, đại diện cho luồng chính hoặc partition hợp lệ.

## Negative

Thiếu required, sai type/format, enum ngoài danh sách, vi phạm quan hệ, duplicate hoặc ký tự không được phép. Mỗi dataset nên tập trung vào một rule để biết chính xác nguyên nhân fail.

## Boundary

Với constraint `[min, max]`, cân nhắc dưới min, tại min, trên min, dưới max, tại max và trên max. Không tạo các điểm biên không có contract hoặc không thể dựng an toàn.

## Edge

Unicode, khoảng trắng, null so với empty, thời gian/timezone, leap day, số rất lớn, precision, file rỗng, tên file đặc biệt, concurrency key hoặc quan hệ dữ liệu hiếm. Chỉ chọn edge liên quan đến type và rủi ro.

## Cross-module và combinatorial

- Dimension field: giữ đúng giá trị từ matrix.
- Supporting field: có thể sinh nhưng phải unique/traceable.
- Reference field: lấy từ output đã xác nhận của bước trước.
- Computed field: tính theo formula có nguồn và ghi expected value.
