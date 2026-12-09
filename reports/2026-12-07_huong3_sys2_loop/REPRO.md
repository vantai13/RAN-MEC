# SYS2 · Tái lập vòng cải tiến

Người phụ trách **Doan Van Tai**, 07/12/2026. Chạy trong thư mục này. Replay đã dùng ns-3.47 revision e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f, binary cũ cho cal2, bản instrumented chỉ thêm sink cho UE. Python 3 và C++23. Tất cả chạy local.

- WSL VS Code Claude Code 2.1.337 với Sonnet qua safe mode, gói đã lưu theo từng round. Gemini Hydrogen qua Antigravity với input riêng, cùng report và đoạn native C++. [Claude prompts](claude/BRIEF.md) · [Gemini prompt](gemini/BRIEF.md)
- Điều kiện RF và RNG match với SYS2 v02, namespace mới từ 740000 cho cal risk2. SHA đặt trước thu raw. [Cấu hình seed](fresh_config.json) · [Hash capture](capture.sha256) · [Manifest](native/cal2/manifest.json) · [Log native](calibration_capture.log)
- Replay UE cộng sidecar trên đúng seed cũ, xem [Thiết kế](telemetry/ue_ceiling/DESIGN.md), [Transfer](telemetry/ue_ceiling/TRANSFER.md), [Manifest cal](telemetry/ue_ceiling/raw/manifest.json), [Manifest nominal](telemetry/ue_ceiling/raw_heldout/manifest.json).
- Các tập cũ đã mở dùng khám phá. Mô phỏng truth2 và shift2 chưa được mở. Đóng nhánh risk sau cal2 và nhánh RSRP sau replay nominal với ngưỡng cố định. 

```bash
(cd ../2026-12-07_huong3_sys2 && sha256sum -c truth_release.sha256 && sha256sum -c v02_review.sha256)
sha256sum -c capture.sha256
(cd native/cal2 && sha256sum -c manifest.sha256)
python3 -B telemetry/guard_mcs.py
python3 -B risk/risk_policy.py develop
python3 -B risk/risk_policy.py cal2
python3 -B risk/audit_calibration.py
python3 -B audit_receiver_guard.py ../2026-12-07_huong3_sys2/native cal telemetry/ue_ceiling/raw
python3 -B audit_receiver_guard.py ../2026-12-07_huong3_sys2/native heldout telemetry/ue_ceiling/raw_heldout
```

Các lệnh trên đọc raw đã lưu. Để tái lập từng phân tích lũy kế, xem [hướng dẫn](debt/REPORT.md). Để sinh split calibration mới theo đúng cấu hình khóa trước, lệnh đã thực thi là `python3 -B capture_fresh.py cal2`. Runner dùng thư mục output mới và đối chiếu SHA của native source/binary/libraries trước khi chạy. Kiểm bộ kết quả cuối bằng `sha256sum -c ROUND_ARTIFACTS.sha256`.
