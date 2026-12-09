# SYS2 · Claim và evidence

Người phụ trách **Doan Van Tai**, 07/12/2026. Mọi phát biểu thực nghiệm giới hạn theo cấu hình, cohort, deadline và cách chấm đã khai báo.

| ID | Phát biểu có thể giữ | Kiểm tra gốc | Phạm vi |
|---|---|---|---|
| S2-1 | Sàn whole-SDU + tail + state hợp lệ cho cận số gói quá hạn | [Proof](model/MODEL.md) · [373.248 bất đẳng thức](model/TEST_RESULTS.json) · [Replay độc lập](audit/replay_result.json) | FIFO, clock đúng right edge, arrival profile hợp lệ, không drop, quan sát qua cutoff. |
| S2-2 | Grant cho phát lại có thể đi cùng sàn whole-SDU thiếu | [E1, D](native/summary_e1.json) · [Per-case raw index](native/e1/manifest.json) | 28/28 shortfalls D có retransmission-only DCI. Không tách độc lập mọi tương tác của fading, PHY errors và HARQ. |
| S2-3 | Thêm 25 PRB cải thiện compliance nhiều hơn đổi bố trí cùng 50 PRB trên grid E2 | [E2 contrasts](native/summary_e2.json) | Control +24 và +0. Practical +21 và +4. Cùng tổng PRB cấu hình, khác cell và công suất tổng. |
| S2-4 | Pooled và ≤360 m chọn floor 0, coverage 0 tại 12 ms | [Calibration](frontier/cal01/calibrators.json) · [Nominal/shift](frontier/eval01/report.json) | Cặp đã khóa, các mẫu sinh độc lập theo law mô phỏng. Bảo đảm marginal có điều kiện exchangeability. |
| S2-5 | Trong nominal, replay submit/tail thực duyệt được 121/129 ca compliant, so với 76/129 khi chọn cặp tĩnh hợp lệ bằng hindsight | [Frontier](frontier/eval01/frontier.csv) | Diagnostic retrospect. Actual submissions chưa cho biết service counterfactual khi đổi arrival. |
| S2-6 | Rút audit vào cutoff liên quan không tăng approvals hợp lệ ở nominal | [Hậu kiểm](audit/diagnostic.json) | 53 giữ 53 cho (2,3), 76 giữ 76 cho lattice và 121 giữ 121 cho replay. Dữ liệu đã mở. |
| S2-7 | Compact hai scalar biểu diễn đúng schedule đồng nhất trên lịch cơ hội đã biết | [Định nghĩa input](frontier/DESIGN.md) | Decode lặp lại đúng k trên từng tick. Arrival plan và qTX vẫn là đầu vào, chi phí wire/telemetry chưa đo. |
| S2-8 | Tài liệu gần nhất đã có reservation và time-varying curves | [Prior survey](../2026-12-07_huong3_prior_survey/REPORT.md) · [SYS2 source checks](reviews/gemini/verified_sources.md) | Chưa đủ đối chiếu toàn văn để kết luận novelty. |
| S2-9 | Trong miền lab cố định 120 m, ladder đã chọn 3 SDU/ms và 3 ms, validity 159/160, đúng 56/95, sai 0/65 | [Nguồn khóa](guard120/DESIGN.md) · [Fresh truth](guard120/evaluation.json) · [Đối chứng SYS1](guard120/comparison.json) | Scope chọn từ development cũ. Calibration và truth mới. Guard cách ly theo tham số lab, không ngoại suy sang cả cell hoặc 5G NR. |
