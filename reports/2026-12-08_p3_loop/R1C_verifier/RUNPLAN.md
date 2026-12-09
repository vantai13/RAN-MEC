# R1C trên GCP

Người phụ trách nghiên cứu Doan Van Tai. Codex lập kế hoạch theo `R1_COMMON.md`, `R1C.md` và `CLAUDE_NOTE.md` ngày 08/12/2026. Claude thực thi trên VM 12 vCPU theo bàn giao. Chạy tuần tự từng lệnh dưới đây, với tối đa ba worker của R1C. Dùng thư mục kết quả mới cho mỗi mode và clock. Các CSV được ghi nguyên tử theo design nên lượt bị ngắt vẫn giữ được design đã hoàn thành. Khi tiếp tục, dùng cùng code, manifest, mode, clock, lát cắt và thư mục kết quả.

## Đầu vào

Đặt `R1C_verifier/code` với cấu trúc như laptop. Tạo cây chỉ đọc dưới `$R1C_REF` và sao các file sau vào đúng đường dẫn tương đối. `P3M_REFERENCE_WORKSPACE` phải trỏ đến `$R1C_REF`. Thư mục gốc của nguồn trên laptop là `/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math`.

| File dưới `$R1C_REF` | SHA-256 |
| --- | --- |
| `M2_params/params.yaml` | `c8df8df912d8c462eae00a8fa635220eb36db0ee7e7127d3a5a807cea24bd847` |
| `M4_mech/mech.yaml` | `80714bef5cf76b95670d86518baddc6bb5930d4293262e96d7637d5a26a3d21f` |
| `M10_v23/screen/production_manifest_6.jsonl` | `a65af0b8e1e54ecaf0d2c14a71d7d1903e345e96f6a41d1971b8d94b4c77907d` |

Ba file trên là toàn bộ đầu vào ngoài `code/` của bước 1. Bước 2 đọc thêm CSV từng design do bước 1 sinh. Khi chạy cả test M10, sao tiếp bốn fixture vào đúng đường dẫn tương đối với `$R1C_REF`. Test có đầu vào riêng gồm `M3_ns3ref/reference.json`, `../2026-12-07_huong3_p1/raw.jsonl`, `../2026-12-08_ranmec_lever/competitor_padding.txt` và `../2026-12-08_ranmec_lever/R2_weakchannel/sources/srsRAN_Project/tests/unittests/ran/sch/tbs_calculator_test_data.h`. Không cần thư mục `screen/production_m10`, `screen/pilot_m10`, `.venv` laptop hoặc PDF ETSI để tái lập mô phỏng.

## Bước 1

Thời gian pilot đo trên laptop là 19,41 / 22,49 / 60,46 / 151,97 CPU-s cho hai seed mỗi design. Quy đổi tuyến tính ra 194–1.520 CPU-s/design với 20 seed. Dự toán dưới đây là CPU-s, không phải thời gian đã đo. Trần chính xác còn phụ thuộc số khe và độ khó của oracle tune trên train seed. Giữ giới hạn 20 phút mỗi bước trên laptop. Với ba worker trên GCP, ưu tiên `stress` và `deadline`, rồi bù vùng tải thấp và controls qua `core`.

| Mode | Designs | Dự toán CPU-s | Thư mục CSV thô | Mục đích |
| --- | --- | --- | --- | --- |
| `reduced` lát G4 | 2 | 1.200–3.040 | `results/gcp_reduced_g4` | Hai design G4 long-hold còn thiếu trong lượt local, CBR/burst và 30 km/h. Cận dưới từ pilot burst, cận trên từ pilot nặng nhất. |
| `stress` | 16 | 3.100–24.320 | `results/gcp_stress` | G1/G3/G4/G6 ở tải 0,9–1,1 và 4 đối thủ, CBR/burst × 3/30 km/h. Procedure G4/G6 sát PDB. |
| `deadline` | 8 | 1.550–12.160 | `results/gcp_deadline` | G4/G6 đặt hold sát PDB cả timing lẫn procedure. Tách khỏi lưới production vì đây là sensitivity. |
| `core` | 12 | 2.330–18.240 | `results/gcp_core` | Lát cắt production XR chậm gồm tải 0,7/0,9/1,1, 1/4 rivals, G2/G5 controls. |
| `local` | 72 | 13.970–109.440 | `results/gcp_factorial_subset` | Cùng 12 design với 3 profile × 2 tốc độ. Dùng để so sánh có ghép cặp theo yếu tố. |
| `full` | 1.332 | 258.410–2.024.640 | `results/gcp_full` | Toàn bộ 222 design production × 3 profile × 2 tốc độ. Tách lát cắt nếu vượt ngân sách GCP. |

`core`, `local` và `full` có các design giao nhau. Chấm riêng mỗi mode hoặc bỏ trùng bằng cách giữ một CSV cho mỗi design theo mode production. Không gộp `stress`, `deadline` vào mẫu số production vì một số procedure cùng tên nhưng khác tham số. Dùng `full` riêng để áp dụng quy tắc KILL của brief. Arrival clock là đối chiếu riêng và dùng cùng seed.

```bash
cd "$R1C_JOB/code"
export P3M_REFERENCE_WORKSPACE="$R1C_REF"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p ../logs ../results
sha256sum "$R1C_REF/M2_params/params.yaml" "$R1C_REF/M4_mech/mech.yaml" "$R1C_REF/M10_v23/screen/production_manifest_6.jsonl"
R1C_PYTHON=python3.14
timeout 180s "$R1C_PYTHON" -m venv ../gcp-venv
timeout 300s ../gcp-venv/bin/python -m pip install -r requirements.txt
P=../gcp-venv/bin/python
timeout 240s "$P" -m pytest -q -p no:cacheprovider tests screen > ../logs/gcp_tests.log 2>&1

timeout 75m "$P" -m runs.verifier_premise reduced --workers 2 --design-offset 2 --design-count 2 --out ../results/gcp_reduced_g4 > ../logs/gcp_reduced_g4.log 2>&1
timeout 4h "$P" -m runs.verifier_premise stress --workers 3 --out ../results/gcp_stress > ../logs/gcp_stress.log 2>&1
timeout 2h "$P" -m runs.verifier_premise deadline --workers 3 --out ../results/gcp_deadline > ../logs/gcp_deadline.log 2>&1
timeout 3h "$P" -m runs.verifier_premise core --workers 3 --out ../results/gcp_core > ../logs/gcp_core.log 2>&1
timeout 12h "$P" -m runs.verifier_premise local --workers 3 --out ../results/gcp_factorial_subset > ../logs/gcp_factorial_subset.log 2>&1
```

Chia production thành lát cắt 12 design. Với mỗi `R1C_OFFSET = 0, 12, …, 1320` dùng lệnh sau. Chỉ số 1320 chạy đúng 12 design cuối. Có thể đặt trần ngân sách từng lượt và chạy tiếp từ CSV đã hoàn thành. Thời lượng pilot cho thấy chạy toàn lưới vượt xa một phiên bốn giờ với ba worker. Báo số design đã hoàn thành trước khi quyết định mở thêm ngân sách. Nếu chỉ còn ngân sách cho đối chiếu arrival, dùng lát cắt `core` dưới đây.

```bash
timeout 3h "$P" -m runs.verifier_premise full --workers 3 --design-offset "$R1C_OFFSET" --design-count 12 --out "../results/gcp_full_$R1C_OFFSET" > "../logs/gcp_full_$R1C_OFFSET.log" 2>&1
timeout 3h "$P" -m runs.verifier_premise core --clock arrival --workers 3 --out ../results/gcp_core_arrival > ../logs/gcp_core_arrival.log 2>&1
```

Chấm và kiểm đẳng thức từng mode. `cells.csv` có CI paired bootstrap 2.000 mẫu, `pairs.csv` có từng seed, `frontier.csv` có mọi action, `regions.csv` tổng hợp vùng và `contrasts.csv` so sánh có ghép yếu tố. `configuration.json` trong mỗi thư mục thô ghi mode, clock, manifest, workers và lát cắt.

```bash
timeout 360s "$P" -m runs.verifier_summary "../results/$R1C_RUN" --out "../results/${R1C_RUN}_summary" > "../logs/${R1C_RUN}_summary.log" 2>&1
timeout 360s "$P" -m runs.verifier_checks "../results/$R1C_RUN" --summary "../results/${R1C_RUN}_summary" > "../logs/${R1C_RUN}_checks.log" 2>&1
```

Chấm và kiểm từng lát cắt production trước khi tổng hợp. Khi gọi gate, truyền các thư mục raw có `configuration.json` và summary đã kiểm. Module dưới kiểm danh tính cell, loại lần chạy arrival khỏi production và chỉ cấp nhãn khi đủ cả lưới cùng 10 train và 10 test seeds. Dùng `loss` cho maintenance/procedure và `loss_charged` cho mobility. Dùng `L_fixed >= 0,5` để đếm loss cells. Với lưới đủ và `H < 0,5` ở ít nhất 2/3 cho cả hai họ, áp dụng KILL theo brief và dừng tại bước 1.

```bash
R1C_VALIDATED=()
for ((R1C_OFFSET=0; R1C_OFFSET<1332; R1C_OFFSET+=12)); do
  R1C_SHARD="../results/gcp_full_$R1C_OFFSET"
  if [[ -f "${R1C_SHARD}_summary/cells.csv" && -f "../logs/gcp_full_${R1C_OFFSET}_checks.log" ]]; then
    R1C_VALIDATED+=("$R1C_SHARD")
  fi
done
timeout 360s "$P" -m runs.verifier_gate "${R1C_VALIDATED[@]}" --out ../results/gcp_production_gate.csv > ../logs/gcp_production_gate.log 2>&1
```

## Bước 2 có điều kiện

Chỉ đánh giá V0–V4 khi bước 1 còn headroom theo brief. Chạy một cell có đủ 20 seed bằng lệnh dưới. Lấy `R1C_PREMISE_CSV` từ đúng mode của tham số `R1C_MODE`. Với timing, `R1C_TRIGGER` là `maintenance` hoặc `mobility`, `R1C_PARAMETER` là ngưỡng ms tương ứng. Với procedure, dùng `immediate`, `0`. `R1C_WINDOW` là 100 hoặc 200, `R1C_RECEIVER` là `unordered` hoặc `in_order` dành cho procedure. Thay `R1C_HISTORY=10` để thử cửa sổ quan sát khác so với 40 ms. Procedure là cải biên thứ hai so với timing. So sánh cả với fixed tối ưu train và V0. Khi kết quả đầy đủ, ghép ở cấp seed theo design/cell, đếm ngưỡng chung trên loss cells, kiểm phần giảm dịch vụ đối thủ và dự đoán load 0,9–1,1.

```bash
timeout 1170s "$P" -m runs.verifier_evaluate "$R1C_PREMISE_CSV" --premise-mode "$R1C_MODE" --family "$R1C_FAMILY" --trigger "$R1C_TRIGGER" --parameter "$R1C_PARAMETER" --window "$R1C_WINDOW" --receiver "$R1C_RECEIVER" --history-ms "$R1C_HISTORY" --out "../results/$R1C_STAGE2_CELL" > "../logs/$R1C_STAGE2_CELL.log" 2>&1
```

Đo pilot bước 2 bằng cell nhẹ trên GCP rồi chọn timeout và ước lượng CPU theo số lần replay thực. Với 5 mốc, tối đa 15 action qua mọi lần recheck. Bốn knob V2 có tổng 12 mẫu/cặp, cộng một matched control mỗi mẫu. Chỉ phần tune và calibration có thể cần khoảng 1.800 slot replay episodes cho mỗi cell timing 5 lựa chọn, trước cả test. Chưa có số CPU-s thực nghiệm cho benchmark này. Output gồm `pairs.csv`, `summary.csv`, `tuning.csv` và `frontier.csv`. Timing G4 cần mô hình edge buffer có lịch hold khả thi tại lúc quyết định trước khi áp dụng bước 2. Bộ chạy hiện phát hiện và báo điều kiện này. Procedure có thể đánh giá G4 với snapshot ngay trước khi hold bắt đầu.
