# Reproduction và triage

## Vòng lặp reproduce → minimize → isolate → capture

1. Reproduce: chạy đầy đủ report và xác nhận failure hiện tại.
2. Minimize: bỏ một step, field hoặc dependency; chạy lại; giữ thay đổi chỉ khi lỗi vẫn xuất hiện.
3. Isolate: thu hẹp từ end-to-end xuống page/API/component nhỏ nhất có thể quan sát.
4. Capture: lưu steps tối thiểu, input, output, log/ảnh/trace liên quan và build.

## Khi không tái hiện ổn định

- Flaky: cùng code và environment nhưng kết quả đảo giữa pass/fail.
- Environment-specific: ổn định trong một OS/browser/timezone/config nhưng khác environment.
- Data-dependent: chỉ xảy ra với account hoặc input cụ thể.
- Not reproduced: chưa thấy sau khi đã khớp environment, data và chạy lặp; ghi rõ giới hạn thay vì đóng như không có lỗi.

## Duplicate

Ưu tiên stable anchor: error type, message template đã bỏ giá trị động, top stack/component, action/test name, endpoint pattern và actual behavior. Bỏ timestamp, request ID, port, UUID và dữ liệu ngẫu nhiên trước khi so sánh.

Exact match chỉ là tín hiệu; near-duplicate hoặc cùng symptom khác root cause cần human review. Không tự close/merge.

## Evidence tối thiểu

- Build/commit và environment.
- Minimal steps và test data.
- Expected/actual có nguồn.
- Frequency hoặc số lần thử.
- Log/ảnh/trace vừa đủ để chứng minh symptom.
- Repro status và giới hạn.
