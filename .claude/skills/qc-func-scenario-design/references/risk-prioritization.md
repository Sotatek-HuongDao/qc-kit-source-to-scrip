# Risk và ưu tiên

## Chấm điểm

- Impact: 1–5, từ ảnh hưởng không đáng kể đến mất dữ liệu, pháp lý, doanh thu hoặc an toàn.
- Likelihood: 1–5, dựa trên churn, incident, độ phức tạp, coverage và dependency.
- Risk score = Impact × Likelihood.

Mọi điểm số phải có evidence hoặc được đánh dấu là giả định cần stakeholder xác nhận.

## Vùng gợi ý

| Điểm | Vùng | Hành động kế hoạch |
|---|---|---|
| 15–25 | Critical | Ưu tiên đầu, bao phủ sâu, exploratory và evidence release |
| 10–14 | High | Bao phủ luồng chính và lỗi quan trọng |
| 5–9 | Medium | Bao phủ chọn lọc theo thay đổi |
| 1–4 | Low | Smoke hoặc chấp nhận/defer có ghi nhận |

Ngưỡng là baseline; ưu tiên ma trận chính thức của dự án nếu có.

## Khi thiếu capacity

Xếp theo risk reduction trên effort: high-risk/low-effort trước, sau đó high-risk/high-effort. Không cắt buffer để nhét thêm phạm vi. Mọi phần defer phải ghi rủi ro còn lại và người chấp nhận.
