**Kiểm toán V_LADDER ghi nhận 1 CRITICAL, 7 MAJOR và 4 MINOR.** Bản đếm độc lập khớp **8/8 tổng W200** từ raw. Một lịch khả thi ngoài menu vượt oracle pilot, nên cần sửa cách đo headroom trước decision run.

### Phát hiện CRITICAL

Tại SimApp 100% dynamic, seed 88100, commit sớm 60 ms trước HO đạt **63/71 ở W100 và 72/80 ở W200**, mỗi cửa sổ hơn oracle đã lưu 1 frame, với rival giữ nguyên. Chỉ thêm lịch này đã nâng tổng oracle W200 từ 528 lên **ít nhất 529/709**. `code/p3m/ladder.py:41`, `code/p3m/ladder.py:181`.

### Phát hiện MAJOR

1. **Ngân sách tune lệch.** L0, L1 và L4 có 8 cấu hình mỗi arm, L2 và L3 có 24, REF có 40. Cap fallback vẫn được chấm cho mọi arm. `code/p3m/ladder.py:26`, `code/runs/ladder.py:185`.
2. **L4 được hưởng copy path nhanh hơn ngay cả khi gửi trước 0 MB.** Cùng radio và cùng 3 MB tại SimApp, freeze của L1 và L4 lần lượt là 100,5 và 60,0 ms. `code/p3m/ladder_calibration.py:39`, `code/p3m/ladder.py:158`.
3. **State, payload remote và FIFO chưa chia sẻ ngân sách link.** Sổ byte ghi cả ba, nhưng FIFO chuyển tức thời và payload chịu penalty cố định. `code/p3m/mobility.py:305`, `code/p3m/mobility.py:357`, `code/p3m/coupling.py:184`.
4. **Tập hiện tại thiếu hint sai.** Raw có 0/70 episode train và 0/14 episode pilot sai hint. Tính riêng bộ sinh cho thấy cả 20 seed test đã cấu hình đều cho hint đúng. `code/p3m/ladder.py:35`, `code/p3m/mobility.py:272`.
5. **Hint dựa vào HO danh định tìm từ toàn tuyến.** Chỉ 2/10 episode chính có lead thực đúng 100 ms với L4 đã tune. `code/p3m/mobility.py:134`, `code/p3m/mobility.py:272`.
6. **REF thiếu timer tính từ anchor của S_WAIT_P.** Ở CarMap 2,30 MB, seed 88100, cấu hình REF hold 0 ms yêu cầu HO muộn hơn timer gốc 40 ms. `code/p3m/ladder.py:167`, `code/p3m/readiness.py:94`, `code/p3m/coupling.py:46`.
7. **L3 chưa tính riêng chi phí tạo và cài checkpoint mỗi vòng.** Một ca CarMap 2,30 MB có 30 và 230 predump nhưng cùng freeze 25,5 ms. `code/p3m/ladder.py:103`, `code/p3m/migration.py:67`.

### Kết quả và kiểm chứng

Trên **709 frame qua 10 HO ở 5 cell chính**, W200 lần lượt đạt **346, 458, 472, 469, 508 và 475** cho L0, L1, L2, L3, L4 và REF. Best published hồi cứu đạt **510**, oracle trên menu đã lưu đạt **528**. Đây là số mô tả từ hai seed pilot.

`python3 -B recount.py` kiểm 18.816 dòng candidate, tái lập 42 lựa chọn tune và xác nhận oracle đã lưu không thua ứng viên nào trong 3.136 phép so sánh nội menu. Pytest có 11 test chạy riêng đạt. Lượt chạy đủ file kết thúc mã 137 dưới giới hạn CPU, nên test vét cạn menu chưa hoàn tất ở lượt này. Decision run chưa chạy.

**Trước decision run**, cần mở rộng hoặc chứng nhận cận oracle, lấy mẫu hint đúng, sai và trễ theo HO thực, cân ngân sách tune, bổ sung S_WAIT_P đúng trigger, chạy đối chứng cùng copy path và xử lý chi phí link cùng overhead mỗi vòng L3.

Tệp bàn giao gồm [REPORT.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/V_ladder/REPORT.md), [FINDINGS.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/V_ladder/FINDINGS.md), [recount.py](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/V_ladder/recount.py) và [recount.txt](/home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/V_ladder/recount.txt).