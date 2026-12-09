# R2B · Kế hoạch chạy phần lưới vượt thời gian local

**Người phụ trách** Doan Van Tai. Claude điều phối GCP theo R2_COMMON. Code không ghi vào cây M10. Chỉ sao chép thư mục code của R2B, dùng `M2_params/params.yaml` từ snapshot M10 để tái tạo đầu vào. [SHA-256](INPUTS.sha256)

## Phạm vi

Lưới danh định gồm 746.496 cell, trong đó 116.640 thuộc vùng source-anchored trước khi lọc attainability. Tích Descartes là 3 state × 2 dynamic × 2 BW × 3 overhead × 4 CV × 2 fps × 3 app budget × 2 load × 2 rival count × 18 cặp trigger/limit × 4 hold × 3 profile. Replay warm 5 ms ở lưới này. Hai mức warm khác dùng panel `replay`.

Pilot v2 trên 3 cell với 1 train và 1 explore seed tốn 7,62 / 25,51 / 65,79 CPU-s; ca 50 MB, 1 Gb/s có horizon dài nhất, ca 50 MB, 10 Gb/s có số action oracle được chấm lớn nhất. Quy đổi tuyến tính sang 10 + 10 seed cho ước lượng khoảng 76–658 CPU-s/cell theo mức pilot. Ngoại suy toàn lưới khoảng 5,7×10^7–4,9×10^8 CPU-s. Riêng vùng source-anchored nếu dùng cùng hai biên là 8,9×10^6–7,7×10^7 CPU-s. Các biên này là ước lượng theo pilot, không phải cận trên thuật toán hoặc mức đặt ngân sách. GCP cần đo theo tranche và có thể bắt đầu phần premise riêng.

## Lệnh từ thư mục job/code

Chuẩn bị Python 3.14 và dependency bằng `requirements.txt`. Trên bản mirror giữ đường dẫn tương đối như source, thay các đường dẫn env bằng vị trí mirror nếu cần. Xác minh hash từ đúng thư mục code trước khi chạy.

```bash
sha256sum --check ../INPUTS.sha256
P=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/.venv/bin/python3
export P3M_WORKSPACE=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
SHARD=0
SHARDS=65536
OUT="../results/gcp_premise/shard_${SHARD}"
mkdir -p "$OUT"
timeout 18000 /usr/bin/time -p "$P" -m runs.r2b --panel full --part premise --out "$OUT" --workers 2 --shards "$SHARDS" --shard "$SHARD" > "$OUT/run.log" 2>&1
timeout 1200 "$P" -m runs.r2b_score "$OUT" --out "$OUT/scored" > "$OUT/score.log" 2>&1
```

Chạy lại cùng lệnh sau timeout sẽ tiếp tục theo `done.json`; hash cấu hình, nhóm seed và code phải trùng. Từng shard có tối đa 12 cell và mỗi bước dùng nhiều nhất hai worker. Đầu ra mỗi cell giữ arms của từng seed, cặp đối chiếu, oracle đã duyệt và witness thắng, cùng timing. Ước lượng mỗi shard 912–7.896 CPU-s theo pilot. Không khởi chạy đồng thời các shard của job nếu vượt giới hạn worker chung.

Score mọi shard riêng biệt. Với các shard rời nhau, cộng mẫu số và tử số tương ứng trong `scored/regions.csv` theo region, W và CV. Mỗi cell thuộc duy nhất một shard. Đếm cell loss nếu strongest tuned B-arm có loss ≥0,5 frame/cutover tại ít nhất một trong 5 budget. Trong các cell đó đếm `low_oracle_cells` khi cả 5 budget OR gain <0,5 so với strongest fixed B3. Nhãn KILL Step 1 khi tỷ lệ đó lớn hơn 2/3 trong vùng source-anchored, kiểm và báo cả hai W. Giữ raw theo shard để đối chiếu CI ghép và tính lại nếu cần.

Nếu premise toàn miền còn headroom, chạy thêm methods và hai reformulation với cùng seed, shard và input. Thay riêng lệnh simulation và scorer như sau.

```bash
OUT="../results/gcp_methods/shard_${SHARD}"
mkdir -p "$OUT"
timeout 18000 /usr/bin/time -p "$P" -m runs.r2b --panel full --part full --out "$OUT" --workers 2 --shards "$SHARDS" --shard "$SHARD" > "$OUT/run.log" 2>&1
timeout 1200 "$P" -m runs.r2b_score "$OUT" --out "$OUT/scored" > "$OUT/score.log" 2>&1
```

Chấm R2_COMMON §5 theo `summary.csv`, `frontier.csv` và `mechanism.csv`. Train 18000–18009 chọn knob và trọng số mix. Score 28000–28009, lọc attainment trước verdict. Đối chiếu overlap thực, rival met trên offered và duplicate bytes. `frontier.csv` giữ cả Pareto trực tiếp về protected loss, rival loss, overlap và Pareto khi thêm các chi phí byte/render. Cấu hình method thắng tại cùng cell chỉ được tính một lần cho mẫu số KEEP. Seed 68xxx dành cho confirmation sau này.

## Local

Các panel `core`, `reviewer`, `hold`, `replay` là reduced subset. Chạy từ code với cùng env, timeout 1190 s cho mỗi tranche và tối đa hai worker.

```bash
timeout 1190 /usr/bin/time -p "$P" -m runs.r2b --panel core --part premise --out ../results/premise_core --workers 2 --shards 3 --shard 0
timeout 1190 /usr/bin/time -p "$P" -m runs.r2b --panel reviewer --part full --out ../results/full_reviewer --workers 2
timeout 1190 /usr/bin/time -p "$P" -m runs.r2b --panel hold --part full --out ../results/full_hold --workers 2 --shards 4 --shard 0
timeout 1190 /usr/bin/time -p "$P" -m runs.r2b --panel replay --part full --out ../results/full_replay --workers 2
```

Chạy tiếp shard 1 và 2 của premise core và shard 1 tới 3 của hold. Hồ sơ start/timing thực tế nằm trong `results/*.log`.
