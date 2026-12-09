# R2A · Kế hoạch chạy phần nặng trên GCP

Người phụ trách Doan Van Tai. Các lệnh dưới đây dành cho Claude và dùng từ `R2A_coupling/code`. Chạy từng lệnh với tối đa ba worker cho job. Local đã hoàn tất cả hai nửa upstream, 864 cell có đủ sáu trục chính, và dùng shortlist slot từ hai vùng headroom, được ghi manifest trong từng thư mục kết quả. Grid đầy đủ và oracle slot vét cạn chưa chạy trên laptop.

## Định mức từ pilot

- Pilot upstream đủ 10 train + 10 test mất 2,21 và 4,51 CPU-s/cell cho cell nhẹ và cell nặng 50 MB/1 Gb/s. Lấy mốc nặng để dự toán 864 cell balanced khoảng 3.898 CPU-s, tức khoảng 21,7 phút với ba worker chưa tính I/O. Mỗi nửa 432 cell có dự toán khoảng 1.949 CPU-s.
- Slot v1 vét lưới 8 ms mất 318,27 CPU-s cho một cell 50 MB chỉ với 2 train + 2 test, tới 473 phép chấm một seed. Nhân năm theo số seed cho định mức xấp xỉ 1.591 CPU-s/cell ở đầu nặng; độ lớn thực tế phụ thuộc số nghiệm được cắt bằng cận solo. Mốc v2 với giới hạn 8 lần chấm mới mỗi W mỗi seed mất 12,53 và 35,34 CPU-s/cell ở pilot 2+2. Ước 63–177 CPU-s/cell tại 10+10 với giới hạn đó. V2 có cache theo ingress nên giấy tờ v1 dùng để dự trù, cần đo lại từ thời gian slot v2 chưa cắt.
- Không bật HARQ. Các môi trường và seed phải được ghép cặp. Giữ mã, manifest, stdout, các kết quả toàn bộ seed và timing. Không dùng seed 68000–68999.

## Đầu vào và kiểm băm

`env.sh` cần đường dẫn `R1A_M10_INPUTS` trỏ tới gốc cây math chỉ đọc có `M2_params/params.yaml`, `M4_mech/mech.yaml`, `M10_v23/.venv/bin/python3` với các gói được ghim trong `requirements.txt`. Trên GCP đặt biến này theo vị trí giải nén, giữ data ngoài thư mục job. `INPUT_SHA256.txt` chứa băm của mã nghiên cứu, hai YAML, cấu hình và manifest. Hai YAML được ghi bằng đường dẫn tương đối từ `code`, khi layout khác cần ánh xạ tới cùng tệp qua `R1A_M10_INPUTS` và xác nhận băm độc lập.

```bash
source env.sh
sha256sum -c ../INPUT_SHA256.txt
timeout 1200 "$P" -m pytest -q -p no:cacheprovider tests/test_r2a.py
```

## A. Tái lập miền balanced và phát sinh tổng hợp

```bash
source env.sh
timeout 3600 /usr/bin/time -p "$P" -m runs.r2a upstream ../results/gcp_premise_balanced_other --design broad --shards 2 --shard 1 --workers 3 --oracle-step 4 > ../logs/gcp_premise_balanced_other.log 2>&1
timeout 900 "$P" -m runs.r2a_score ../results/gcp_premise_balanced_other > ../logs/gcp_score_balanced_other.log 2>&1
```

Tách khỏi `premise_v2_broad`, đây là lệnh tái lập nửa balanced đã chạy ở laptop với 559,09 s và hai worker. Có thể gộp bằng `runs.r2a_score --combine` khi cả hai nửa hoàn tất. Nếu cần lưới Cartesian, tạo manifest và chạy từng shard `i` tuần tự. Grid có 373.248 cell với 20 seed/cell. Từ 2,21–4,51 CPU-s/cell, tổng dự toán 825 nghìn–1,68 triệu CPU-s chưa tính I/O. Mỗi shard 364–365 cell. Bắt đầu theo shard 0 rồi đo lại thời gian và dung lượng từ `timing.csv` trước khi tiếp tục. Không tính hai cửa sổ W làm hai cell độc lập.

```bash
source env.sh
timeout 900 "$P" -m runs.r2a manifest ../results/gcp_full_grid.jsonl --design full
for i in $(seq 0 1023); do
  out="../results/gcp_up_full_${i}"
  timeout 7200 /usr/bin/time -p "$P" -m runs.r2a upstream "$out" --manifest ../results/gcp_full_grid.jsonl --shards 1024 --shard "$i" --workers 3 --oracle-step 4 > "../logs/gcp_up_full_${i}.log" 2>&1 || break
  timeout 900 "$P" -m runs.r2a_score "$out" > "../logs/gcp_score_full_${i}.log" 2>&1 || break
done
```

## B. Tính chính xác slot oracle theo lưới

```bash
source env.sh
timeout 7200 /usr/bin/time -p "$P" -m runs.r2a slot ../results/gcp_premise_slot_exact --manifest ../results/slot_first_manifest.jsonl --workers 3 --oracle-step 4 --oracle-max-extra 0 > ../logs/gcp_premise_slot_exact.log 2>&1
timeout 900 "$P" -m runs.r2a_score ../results/gcp_premise_slot_exact > ../logs/gcp_score_slot_exact.log 2>&1
```

Chấm từ `raw.csv` với `runs.r2a_score`. Kiểm manifest đủ toàn bộ cell × 10 test seed, shared control loss bằng 0 và OR không có RLF. Các dòng `oracle_exact_n` bằng mẫu số đối với các cặp đủ điều kiện chấm. Theo R2A Step 1, dùng `H_joint` và chênh B2 với OR trên loss cells, với mẫu số W riêng, không dùng upstream như cận trên của **hiệu** slot. Với lượt local slot có sàng ứng viên, `H_joint` là cận dưới khi cột `or_exact=0` và `H_upper` lấy từ cận solo theo từng kế hoạch. Giữ cả `cap_fallback` và cặp unattainable trong CSV.

## C. Phương pháp và frontier slot mở rộng

Khi cần chấm hết các phương án OR, dùng panel tám cell đã chọn từ premise và cùng ba mục tiêu tune cho tất cả policy. Bản forecast dùng CQI target quan sát được theo slot. Giữ `NC_RADIO` để kiểm nhạy cảm mẫu số, giữ `NC` chính theo phép thử.

```bash
source env.sh
timeout 14400 /usr/bin/time -p "$P" -m runs.r2a slot ../results/gcp_methods_slot_exact --manifest ../results/deep_manifest.jsonl --workers 3 --methods --radio-reference --frontier --oracle-step 4 --oracle-max-extra 0 > ../logs/gcp_methods_slot_exact.log 2>&1
timeout 900 "$P" -m runs.r2a_score ../results/gcp_methods_slot_exact > ../logs/gcp_score_methods_slot_exact.log 2>&1
timeout 900 "$P" -m runs.r2a_methods_score ../results/gcp_methods_slot_exact > ../logs/gcp_score_methods_frontier.log 2>&1
```

CPU-s phần OR vét theo mức pilot v1 có thể tới khoảng 12.728 CPU-s cho tám cell trước phần tuning bổ sung. Đọc `timing.csv` để hiệu chỉnh dự toán. Nếu cần mở thêm seed khám phá, `--extra-test` thêm 38000–38009 trong lượt định danh khác. Lần chạy này không thay lượt xác nhận dành riêng.

## D. Kiểm timer và thu thêm RLF lặp lại

Panel timer upstream đã chạy 62 cell. Nếu cần mở rộng mẫu slot đối chiếu, giữ trước danh sách cell và so riêng seed mới với 28000–28009. Để đánh giá B2 A3 nguyên bản ở các trajectory vượt 320 ms, cần xác định thời điểm A3 tự nhiên từ quỹ đạo dài trước, rồi mở cùng cửa sổ release cho mọi arm và cùng shared control. Grid full slot trong lệnh B/C vẫn dùng chân trời hiện hành, nên không trả lời câu hỏi A3 ngoài cap.

```bash
source env.sh
timeout 7200 /usr/bin/time -p "$P" -m runs.r2a slot ../results/gcp_timer_slot --manifest ../results/b2_timer_slot_manifest.jsonl --workers 3 --b2-timer --radio-reference --extra-test --oracle-step 4 --oracle-max-extra 0 > ../logs/gcp_timer_slot.log 2>&1
timeout 900 "$P" -m runs.r2a_score ../results/gcp_timer_slot > ../logs/gcp_score_timer_slot.log 2>&1
```
