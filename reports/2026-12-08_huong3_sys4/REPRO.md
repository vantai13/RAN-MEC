# Tái lập SYS4

Doan Van Tai · 08/12/2026. Mã và báo cáo do Codex thực hiện trên bản sao mã v07. Chạy các lệnh từ thư mục báo cáo SYS4. Các manifest trong mixed, sensitivity và validation là kết quả đã giữ để kiểm lại, có hash của mỗi CSV. Runner yêu cầu một tên output chưa tồn tại.

## Chấm lại tại chỗ

```bash
sha256sum -c lock.sha256
bash reproduce.sh
python3 score.py mixed sensitivity
python3 summarize.py mixed
python3 summarize.py mixed --comparator local_expiry
python3 summarize.py sensitivity
python3 summarize.py sensitivity --comparator local_expiry
python3 diagnose.py
python3 property_audit.py --v07 ../2026-12-08_huong3_ack_cutover
python3 independent_sys4.py --compare-exports --output independent_sys4.json \
  mixed sensitivity validation ../2026-12-08_huong3_ack_cutover/{truth_epa,truth_eva}
```

Mỗi cặp dùng cùng simulator seed 742234 với cùng run ID và fading trace. EPA dùng run IDs 950000–950053 (mixed) và một tập con 971000–971053 (sensitivity). EVA cộng 10000. Sensitivity tái dùng cùng các run ID trong các biến thể, không cộng dồn như strata độc lập. Đo thời gian scan qua `std::chrono` trên host nên replay chỉ so event logic và kết quả mô phỏng, không kỳ vọng thời lượng CPU byte-identical. Tập kết quả hiện tại gồm raw CSV, stderr, manifest JSON và hash. `score.py` và script audit độc lập đọc lại raw chứ không cần chạy simulator.

## Capture đã chạy

```bash
python3 run.py mixed --first 950000 --workers 5 --lock lock.sha256
python3 run.py sensitivity --kind sensitivity --first 971000 --workers 5 --lock lock.sha256 --arms incumbent expiry local_expiry ideal rtt1000 rtt8000 mac0
```

Native là bản ns-3.47 cục bộ của dự án, Git HEAD `e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f`. `native/build.sh` biên dịch lại preload LTE và chương trình nếu có cây ns-3 và các thư viện đã build. Hai fading files đi cùng cây simulator có SHA-256 dưới đây.

| Trace | SHA-256 |
|---|---|
| fading_trace_EPA_3kmph.fad | `8c61ecdbf0fc7faa7cac2491a2d1f2038cd884ebecc6eae79436c922dfd053a4` |
| fading_trace_EVA_60kmph.fad | `22ea331d2e77d1e1790df96003378cace72c8cbee50b666989e06b5979077aca` |

Working copy giữ `smoke` và `validation` với seed khác. Bản scorer preflight đầu tiên bắt nhầm lỗi vì lấy floor thời điểm yêu cầu (10 ns trước mốc TTI) thay cho slot ID. Sửa trước khi khóa bằng cách đối chiếu slot ID trong log `loan` với TTI của `applied`. `smoke_rescore.log` và `validation_rescore.log` xác nhận chấm lại. `smoke_score.log` giữ traceback đợt đầu. Native, mọi arm, và các tiêu chí được khóa trước hai panel mới. 
