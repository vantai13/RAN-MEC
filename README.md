# RAN-MEC

Hồ sơ nghiên cứu Paper 3 của Doan Van Tai, vùng RAN–MEC. Bài toán là dịch vụ edge (XR/AR) bị trễ hạn frame khi chuyển site hoặc handover. Repo chứa code, báo cáo từng giai đoạn, brief giao việc và các bảng tổng hợp, từ 07/12/2026.

Phần lớn code và báo cáo do AI (Codex, Claude, Gemini) thực hiện theo brief. Dòng đầu mỗi báo cáo ghi người thực hiện.

## Bắt đầu đọc ở đâu

- [reports/INDEX.md](reports/INDEX.md) liệt kê các giai đoạn theo thứ tự, kèm nhãn đánh giá.
- [reports/2026-12-09_p3_restart/](reports/2026-12-09_p3_restart/) là giai đoạn hiện tại (làm lại từ 09/12). Xem `RESUME.md`, `DIRECTION.md`, thang baseline trong `ladder/` (`ARMS.md`, `RUN_PLAN.md`, các `REPORT_*.md`).
- [paper_v07/](paper_v07/) là các bản thảo cũ, tới v07 "Deadline Protection During RAN–MEC Cutovers".

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| `reports/2026-12-07_*` | Tìm RQ, hướng 3 (twin RAN và edge theo pha cutover), các vòng hệ thống trên ns-3 |
| `reports/2026-12-08_huong3_*` | SYS4, SYS5, đọc sâu bản v07 |
| `reports/2026-12-08_ranmec_lever` | Tìm đòn bẩy trên log SMEC |
| `reports/2026-12-08_p3_math` | Mô hình toán mức slot NR/XR (M1 tới M10) |
| `reports/2026-12-08_p3_loop` | Vòng lặp phương pháp phía edge, vòng 0 tới 3 |
| `reports/2026-12-09_p3_restart` | Làm lại, chọn hướng B, thang baseline L0 tới L5 và oracle |
| `paper_v07` | Mã LaTeX, hình và PDF của các bản thảo |
| `tools` | Script đồng bộ từ thư mục làm việc và bộ lọc |

## Phần không có trong repo

- Dữ liệu thô của các lần chạy (khoảng 8 GB). Repo chỉ giữ bảng tổng hợp, checksum và log pipeline. Dữ liệu thô nằm trong thư mục làm việc local.
- PDF và bản text của bài báo người khác, bản clone repo bên thứ ba (SMEC auto-evaluation, srsRAN). Báo cáo ghi nguồn và DOI.
- Cache, môi trường Python, thư mục build.
- Địa chỉ máy chủ và e-mail đã được thay bằng `<VM_IP>` và `email-redacted`.

Cập nhật lại từ thư mục làm việc bằng `bash tools/sync.sh`.
