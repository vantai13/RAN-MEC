# SYS2 · Tái lập và kiểm chứng

Người phụ trách **Doan Van Tai**. Thực thi trên WSL. ns-3.47 revision e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f, C++23, Python 3. Các trace EPA 3 km/h và EVA 60 km/h lấy đúng từ checkout ns-3. [Native config và seeds](native/config.json) · [Source inputs và binary hash](native/source.sha256) · [Library/trace hash](native/inputs.sha256)

## Kiểm bản lưu

Chạy từ thư mục báo cáo. Các lệnh kiểm hash và replay đọc raw đã lưu. Dùng thư mục output mới nếu chạy lại scorer.

```bash
sha256sum -c frozen.sha256
sha256sum -c design.sha256
sha256sum -c truth_release.sha256
(cd native && sha256sum -c source.sha256 && sha256sum -c inputs.sha256)
for split in e1 e2 cal heldout shift; do
  (cd "native/$split" && sha256sum -c manifest.sha256)
done
(cd frontier/cal01 && sha256sum -c result.sha256)
(cd frontier/eval01 && sha256sum -c result.sha256)
(cd model && sha256sum -c TEST_INPUTS.sha256 && python3 -B check_model.py)
(cd frontier && python3 -B -m unittest -v test_frontier)
python3 -B audit/replay.py --calibrator frontier/cal01/calibrators.json \
  --heldout frontier/eval01/heldout_decisions.jsonl \
  --shift frontier/eval01/shift_decisions.jsonl
python3 -B audit/diagnose.py
```

## Pipeline đã chạy

Trong `native`, build bằng `bash build.sh`. Các lệnh `python3 -B run.py e1`, `python3 -B run.py e2`, `python3 -B run.py cal` sinh development và calibration. Lượt đầu development gặp `Invalid command-line argument: --fading` khi runner truyền giá trị rỗng. Runner đã khóa bỏ option này ở chế độ no-fading để dùng giá trị mặc định. Giữ các thư mục và log đầu trong `native`. Các trace thành công và hash đã được tái sử dụng. E1/E2 được chấm bằng `native/score_development.py`, xem các log chấm và per-case JSONL.

```bash
cd frontier
python3 -B evaluate.py calibrate --native-root ../native \
  --cal ../native/cal/manifest.json --output cal01
cd ../native
python3 -B run.py heldout
python3 -B run.py shift
cd ../frontier
python3 -B evaluate.py evaluate --native-root ../native \
  --heldout ../native/heldout/manifest.json --shift ../native/shift/manifest.json \
  --calibrator cal01/calibrators.json --output eval01
python3 -B plot_frontier.py
```

Runner truth yêu cầu `truth_release.sha256` khớp. Lệnh tạo output dùng thư mục chưa tồn tại, giúp tránh ghi đè kết quả. E1 + E2 gồm 672 ca, cal 240, held-out 240, shift 96. Tổng 5.072.013 sự kiện. Log native ghi E1/E2 8,62/11,98 s cho phần technical retry và E3/E4 cal/held-out/shift 37,85/27,70/13,87 s. Scoring held-out mất 7,37 s. E1/E2 có 221.952 kiểm BSR theo byte. [E1 log](native/e1.log) · [E2 log](native/e2.log) · [Calibration log](native/cal.log) · [Held-out log](native/heldout.log) · [Shift log](native/shift.log) · [Scorer log](frontier/evaluation.log)

Artifact trong từng native manifest ghi seed, parameters, số event, trace path, return code và SHA-256. Các scorer kiểm SHA trước khi đọc. `ARTIFACTS.sha256` kiểm phần report, proof, source rà soát và thí nghiệm chính. `frozen.sha256` trỏ các bản v05/SYS1 ngoài thư mục SYS2.

## Phép xác nhận bổ sung 120 m

```bash
cd guard120
sha256sum -c source.sha256
python3 -B run.py guard120_cal
python3 -B score.py cal
sha256sum -c truth.sha256
python3 -B run.py guard120_truth
python3 -B export_results.py
python3 -B compare_fixed.py
```

Trên bản lưu, chỉ cần chạy verify và hai lệnh Python xuất kết quả cuối để replay, không gọi lại runner. Lượt đầu của wrapper cal dừng do thiếu đối số nội bộ trước khi ns-3 chạy. Lấy toàn bộ 160 ca calibration sau sửa wrapper. Truth chạy một lượt 160/160. Lượt cộng bảng đầu dừng sau per-case scoring do thiếu hai field thống kê PRB. Adapter `export_results.py` bổ sung metadata DCI gốc và tái chạy cộng bảng từ raw đã lưu. Source, cutoff, candidate và raw truth giữ byte. Tổng thêm 1.273.977 event. Log native 15,71 s cho cal và 24,14 s cho truth. [Cal log](guard120/cal_run.log) · [Truth log](guard120/truth_run.log) · [Lỗi tổng hợp](guard120/truth_score_first_attempt.log) · [Adapter](guard120/export_results.py)
