# Project Config

| Mục | Giá trị |
|---|---|
| Project ID | yuzu-money |
| Tên dự án | Yuzu Money |
| Phiên bản | v1 |
| Cập nhật | 2026-12-25 |

## 1. Thiết lập kit (bắt buộc)

| Mục | Giá trị | Giá trị hợp lệ |
|---|---|---|
| Project type | Chưa xác định | `A` (mới, mô tả thô), `B` (đã có hệ thống/tài liệu cũ), `Mixed` (khai theo module ở mục 3) |
| Test case language | English | `English`, `Vietnamese` |
| Test case template | `qc-lead/templates/SotaTek_testcase_template.xlsx` | File `.xlsx` do QC Lead cung cấp, ví dụ `qc-lead/templates/<file>.xlsx` |
| Sheet test case trong template | Test cases | Tên sheet chứa bảng test case |
| Platform type | Chưa xác định | `web-responsive`, `web-static`, `mobile-native`, `mobile-hybrid`, `desktop-native` (có thể chọn nhiều) |

### Biến dự án (tùy chọn)

Chỉ khai báo khi dự án yêu cầu. Biến để `Chưa xác định` thì agent bỏ qua mục kiểm tra dùng biến đó.

| Biến | Giá trị | Ý nghĩa |
|---|---|---|
| PRODUCT_LANGUAGES | Chưa xác định | Ngôn ngữ hiển thị của sản phẩm, cách nhau bằng dấu phẩy. Khác với `Test case language` |
| IDENTITY_DOCUMENTS | Chưa xác định | Loại giấy tờ hoặc mã định danh mà sản phẩm nhận, cách nhau bằng dấu phẩy |

### Cột của template test case

Ghi tên cột đúng như trong template. Sáu trường đầu bắt buộc. Trường không có trong template thì ghi `-`, khi đó trường chỉ có trong file `.md`.

| Trường | Cột trong template |
|---|---|
| TC ID | TC ID |
| Title | Test Title/Summary of test cases |
| Pre-conditions | Pre-conditions |
| Test Steps | Test Steps |
| Expected Result | Expected Result |
| Priority | Priority |
| Rule ID | Rule ID |
| Source | Source |
| Risk | Risk |
| Scenario | Scenario |
| Test Data | Test Data |

## 2. Tổng quan (bắt buộc)

- Mô tả: Chưa xác định
- Domain: Chưa xác định
- Người dùng mục tiêu: Chưa xác định
- Luồng nghiệp vụ trọng yếu: Chưa xác định

## 3. Module

| MODULE | Tên | Loại A/B | Trong phạm vi? | Milestone BA | Milestone QC |
|---|---|---|---|---|---|

## 4. Vai trò

| Vai trò | Người phụ trách | Người dự phòng |
|---|---|---|
| QC Lead (duyệt G4) | Chưa xác định | Chưa xác định |
| QC (duyệt G0–G3) | Chưa xác định | Chưa xác định |
| BA (xác nhận nghiệp vụ) | Chưa xác định | Chưa xác định |
| PO / Release Owner | Chưa xác định | Chưa xác định |

## 5. Môi trường

| Môi trường | URL / Build | Được phép thực thi? | Ghi chú |
|---|---|---|---|

## 6. Tài khoản test

Không ghi mật khẩu. Không dùng tài khoản production.

| Role | Tên tài khoản | Nơi lưu mật khẩu |
|---|---|---|

## 7. Jira và Google Sheets

| Mục | Giá trị |
|---|---|
| Jira site | Chưa xác định |
| Jira project key | Chưa xác định |
| Issue type cho defect | Chưa xác định |
| Issue type cho QnA | Chưa xác định |
| Spreadsheet ID cho test case | Chưa xác định |
| Tên sheet | Chưa xác định |

## 8. Liên kết khác

| Tên | Loại | Link | Ghi chú |
|---|---|---|---|
