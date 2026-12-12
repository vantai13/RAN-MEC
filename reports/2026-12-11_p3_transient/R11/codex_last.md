Đã hoàn tất R11 qua hai phiên. [Báo cáo REVIEW.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/R11/REVIEW.md) có đủ bốn bảng Pareto, 180 mẫu frame miss và đối chiếu từng số liệu P1.

| Recording | B cố định 2 Mbps | R1 dẫn đầu ở Q gần 2 Mbps | B trần 8 Mbps → C+ |
|---|---:|---:|---:|
| Driving, 54.966 frame | 1.099 miss | 1.128 miss | 3,076% → 1,255% miss |
| Weak-signal, 26.726 frame | 536 miss | 716 miss | 8,991% → 0,572% miss |

Ở Q gần 2 Mbps, B tĩnh ít miss hơn R1 trên cả hai recording. Chênh lệch driving có CI 95% chứa 0. Ở trần 8 Mbps, C+ giảm miss đồng thời tăng Q từ **7,754 lên 7,813 Mbps** ở driving và từ **7,281 lên 7,645 Mbps** ở weak-signal. Khoảng cách này được xác nhận trong replay. Khả năng thu hồi nó trên mạng thực vẫn chưa được kiểm chứng.

- **R4-proxy+B** giữ một epoch có base UL **263 ms**, khiến **44.889 frame** bị loại trước byte đầu. Kết quả **83,199% miss** của P1 khớp khi replay lại.
- **GPU, driving, ρ = 0,8.** Externality khớp P1 ở **+4,165 pp** với send-all + FIFO, **+1,100 pp** với send-all + EDF và **+0,788 pp** với R1 + EDF. Đối chứng chỉ tăng tải cho mức tăng tương ứng **+0,605 / +0,153 / +0,116 pp**. Với L + FIFO chạy một mình, **18.213/18.258** miss là overwrite trước byte UL đầu tiên.

**Kiểm chứng.** `audit_a.py`, `probe.py`, `audit_b.py`, `recheck_r3.py`, `diagnostics.py` và các test replay đã chạy. Khớp **18/18** headline, **10/10** dòng residual, **112/112** ô GPU và **8/8** ô R3 trước/sau bản vá scratch. Tổng thời gian các bước có log là **274,58 CPU-s / 227,41 wall-s**. Lượt GPU đầu gặp `IndexError: list index out of range`; lượt chạy lại đã hoàn tất. Manifest P1 còn một mục lệch hash, `codex_last.md: FAILED`. Manifest mã và raw P1 đều khớp.

[Mã và fixture](/home/vantai/papers/r2/p3tr/R11) · [CSV và dữ liệu kiểm](/home/vantai/papers/r2/p3tr/R11/raw) · [Log](/home/vantai/papers/r2/p3tr/R11/logs) · [SHA256SUMS](/home/vantai/papers/r2/p3tr/R11/SHA256SUMS)