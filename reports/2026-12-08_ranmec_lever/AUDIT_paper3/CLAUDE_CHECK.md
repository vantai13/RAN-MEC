# Claude kiểm lại báo cáo audit Paper 3 · 08/12/2026 13:10

Người kiểm: Claude (phiên điều phối), sau khi subagent audit nộp `AUDIT_REPORT.md`. Không sửa file nào của subagent.

## Đã kiểm trên file gốc

| Điểm audit | Cách kiểm | Kết quả |
|---|---|---|
| C1, EPA mốc 332/340 trội receiver rule | Đọc `rescore_receiver.json` theo arm | Khớp. EPA fixed332 92 ca, 9.847 miss, 0 đảo nhãn ba lớp, cứu 107 gói cũ. Receiver 1 ms 86 ca, 10.715 miss, 12 gói sau switch trễ. Hiệu 868 miss |
| C1, phạm vi EVA | Cùng file | EVA fixed332 80 ca nhưng có 4 đảo nhãn gói cũ và 1 đảo nhãn UE cạnh tranh. Trội Pareto chỉ ở EPA, đúng như audit viết |
| C3, mẫu số | `competitor_and_gate.json` | Khớp. 108/108 ca đóng gate trùng dữ liệu mọi arm ở cả hai kênh. Profile burst có `extra_protected_prb` bằng 0 |
| C4a, 2 PRB bỏ phí | Mã ns-3 gốc `~/research/simulators/ns-3-dev/src/lte/model/rr-ff-mac-scheduler.cc` dòng 437 | Khớp. `rbgNum = m_dlBandwidth / rbgSize`. Bản vá `huong3_ack_cutover/native/rr-ff-mac-scheduler.cc` dòng 455 làm tròn lên khi `partial` |
| C4b, chia RBG đều | Cùng file gốc, dòng 893–896 | Khớp. `rbgPerTb = (rbgNum - rbgAllocatedNum) / nTbs`, không xét buffer |
| C4b, padding 48,2% | `competitor_padding.txt` | Khớp số in ra. Profile burst dùng 79,1% |
| C4c, vách dung lượng | `capacity_knife_edge.txt` | Khớp. Rate 4 bằng 0,965 dung lượng 24 PRB, rate 5 bằng 1,207 |

## Chưa kiểm
Toán (Prop. 1, Prop. 2, block lift) tôi không tự chạy lại `random_props.py` và `p1_oracle_check.py`. Các số TRACE ở mục C của audit tôi không lần lại. Kết luận "lợi ích sẽ mất khi có scheduler xét buffer" vẫn là suy luận của audit, chưa có thí nghiệm.

## Hệ quả cho vòng tìm RQ
Audit củng cố quyết định không cứu v07 thành bài hiệu quả. Hai bài học chuyển sang vòng 2. Thứ nhất, baseline phải gồm scheduler xét buffer, không chỉ RR của ns-3. Thứ hai, phải đếm mẫu số hiệu dụng (ca có can thiệp thật) và báo cả hai chiều đảo nhãn.
