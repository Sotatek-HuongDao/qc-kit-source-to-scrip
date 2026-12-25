# Naming Convention

- `project-id`: chữ thường, nối bằng gạch ngang. Ví dụ `yuzu-money`.
- `MODULE`: chữ in hoa, số, gạch dưới. Ví dụ `WALLET`, `USER_LOGIN`.

- `COMMON`: module dành riêng cho nguồn và rule dùng chung toàn dự án.

## File có phiên bản

`<MODULE>_<type>_<YYYYMMDD>_v<N>.<ext>`

| Artifact | `type` | Đuôi |
|---|---|---|
| Rule register | `rules` | `.md` |
| Scenario | `scenarios` | `.md` |
| Test case | `testcases` | `.md`, `.xlsx` |
| Test data | `testdata` | `.md` |
| Đối chiếu BA | `reconcile` | `.md` |
| Báo cáo nháp | `report` | `.md` |

- Nếu dự án có nhiều nền tảng, test case tách file theo nền tảng: `type` là `testcases-<variant>`, ví dụ `testcases-mobile-native`.
- Không ghi đè; tăng `N`. Khi đọc, lấy `N` cao nhất.
- Bản `.md` và `.xlsx` của cùng bộ test case dùng chung ngày và phiên bản.

## File theo ID hoặc tên cố định

| Artifact | Tên file |
|---|---|
| Question backlog | `<MODULE>_questions.md` |
| Run plan | `PLAN-<NNN>.md` |
| Kết quả chạy | `RUN-<NNN>.md`; evidence trong `RUN-<NNN>-evidence/` |
| Defect | `BUG-<NNN>.md` |
| Báo cáo đã ký | `COMPLETED-<YYYYMMDD>_v<N>.md` |
| Snapshot nguồn trực tuyến | `SRC-<NNN>_<YYYYMMDD>_v<N>.md` |
| Lệnh publish | `PUB-<NNN>.json` |
| Yêu cầu duyệt | `<GATE>-request.md` |

File trong `qc-lead/`, `source-register.md`, question backlog, yêu cầu duyệt, kết quả chạy đang mở và defect được cập nhật tại chỗ.
