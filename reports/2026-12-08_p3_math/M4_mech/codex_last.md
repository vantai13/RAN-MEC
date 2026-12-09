Đã hoàn thành **6/6 mục của brief M4**, dùng lại các tài liệu hợp lệ từ lượt trước. Báo cáo có **37 nguồn**, **85 mục tham số** và công thức mô phỏng theo slot cho từng cơ chế. Trong YAML, 66 mục có nguồn hoặc được tính từ nguồn, 14 mục là giả định và 5 mục chưa có giá trị xác nhận.

| Mục | Kết quả chính |
|---|---|
| Keyframe | TR 38.838 dùng GOP **8 frame** với tỷ lệ I/P **1,5–2×**, tùy chọn **3×**. Tính lại trace VR2-5 ở **60 fps**, bitrate mục tiêu **30 Mbit/s**, thu được **1,071×** trên **450 frame intra và 3.150 frame inter**. Frame intra đầu bằng **1,191×** mean inter. |
| GTP-U End Marker | Xác nhận cơ chế giữ rồi xả DL trong một số thủ tục đổi I-UPF. Chưa xác nhận thời gian giữ DL định lượng hoặc cơ chế tương tự khi chỉ đổi EAS trên cùng tunnel. |
| Rel-18 và scheduler | Đã đối chiếu PSDB, PSER, PSIHI, PDU Set discard và công thức M-LWDF, EXP rule, EXP/PF. srsRAN có trọng số DL theo HOL/PDB. Đường DL mặc định của bản OAI đã kiểm dùng PF. |
| PDCP discardTimer | Cấu hình mẫu srsRAN cho 5QI **82/83/84/85** lần lượt là **10/10/30/10 ms**. |
| Báo hiệu | Near-RT RIC có thang vòng điều khiển **10 ms–1 s**. Benchmark NEF ghi nhận notification trung bình **30 ms** ở **1.250 giao dịch/s**. Chưa xác nhận độ trễ một chiều của release plan từ ứng dụng edge đến scheduler gNB. |

**Kiểm chứng PASS.** Đã chạy `python3 M4_mech/calc_vr2.py /home/vantai/papers/r2/p3math/M4/vr2-5_0.zip`, tái tạo JSON trùng từng byte và chấm lại bằng AWK trên **7.200 hàng eye buffer**. Cả **12/12** giá trị trace trong YAML khớp JSON. Chưa chạy mô phỏng scheduler, nên chưa có kết quả deadline hay headroom. Lần tải toàn văn bài *How to Model Cloud VR* không thành công, đã ghi trong nhật ký.

- [REPORT.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M4_mech/REPORT.md) · [mech.yaml](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M4_mech/mech.yaml)
- [SOURCES.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M4_mech/SOURCES.md) · [SEARCH_LOG.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M4_mech/SEARCH_LOG.md) · [Tài liệu và trace gốc](/home/vantai/papers/r2/p3math/M4)
- [Mã tính trace](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M4_mech/calc_vr2.py) · [Kết quả JSON](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M4_mech/vr2_ratio.json) · [Log kiểm chứng](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M4_mech/VALIDATION.log)