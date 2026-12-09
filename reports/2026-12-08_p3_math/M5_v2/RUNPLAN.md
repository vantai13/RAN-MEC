# M5 · Kế hoạch chạy E3 trên VM 32 vCPU

**Người thực hiện** Codex (job M5, do Claude giao). Tác giả chưa đọc. Claude sửa dòng này lúc 16:08. Kế hoạch từ pilot M5, ngày 08/12/2026.

Manifest có **12.132 kịch bản** gồm 12.096 HARQ off và 36 HARQ on. Mỗi cell có 20 train và 20 test seed, mỗi seed có cutover và control. Độ nhạy generator thay một tham số mỗi lần quanh danh định. Robustness HARQ dùng cấu hình danh định, tải 1,2, bốn competitor và cả hai clock.

| Cấu hình | HARQ off | HARQ on | Tổng kịch bản |
|---|---:|---:|---:|
| urban_micro_cg_g1 | 4.032 | 12 | 4.044 |
| urban_macro_vr_g3 | 4.032 | 12 | 4.044 |
| n78_smec_tdd_cg_g2_g4 | 4.032 | 12 | 4.044 |

## Thời gian pilot

| Cell | Clock | HARQ | CPU-s | Wall-s |
|---|---|---|---:|---:|
| n78_smec_tdd_cg_g2_g4 G2 g2_overlap_ms=20, 4 rival, tải 1.2 | release | off | 175,38 | 178,94 |
| urban_macro_vr_g3 G5 g5_intra_ratio=3, 4 rival, tải 1.2 | arrival | off | 309,79 | 344,50 |
| urban_macro_vr_g3 G6 nominal, 4 rival, tải 1.2 | arrival | on | 283,68 | 322,03 |
| urban_micro_cg_g1 G1 nominal, 1 rival, tải 0.5 | release | off | 68,43 | 83,85 |

Dự toán **44.847.472 CPU-s**, khoảng **432,6 giờ** với hiệu suất giả định 90%. Mỗi pilot gồm một train và một test seed có đối chứng. Dự toán nhân 20 cho 40 seed/cell, lấy pilot nặng nhất mỗi cấu hình và tính riêng HARQ. Biên theo min và max pilot là 16.604.421–75.168.520 CPU-s. Đây là ngoại suy từ bốn cell. Độ khó MILP, CPU VM và khả năng đạt tải có thể làm thời gian khác.

## Lệnh trên VM

Giữ M5_v2, M2_params/params.yaml và M4_mech/mech.yaml ở cùng thư mục cha. Chạy tám shard đan xen, mỗi shard bốn worker. Chỉ chạy đồng thời cả tám shard khi đủ 32 vCPU.

```bash
cd ~/p3math/M5_v2
python3.14 -m venv .venv
.venv/bin/python3 -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p results/e3
.venv/bin/python3 -m runs.e3 manifest > results/e3/manifest.jsonl
seq 0 7 | xargs -P 8 -I SHARD bash -c 'set -euo pipefail
mkdir -p "results/e3/shard-$1"
.venv/bin/python3 -m runs.e3 run --workers 4 --shards 8 --shard "$1" --out "results/e3/shard-$1" > "results/e3/shard-$1/run-$(date +%Y%m%dT%H%M%S).log" 2>&1' _ SHARD
```

Một cell hoàn tất có một JSON ghi atomically. Chạy lại với cùng thư mục, shard và fingerprint sẽ bỏ qua cell hoàn tất. File tạm là dấu của cell chưa hoàn tất và lần chạy lại sẽ tính lại cell đó. JSON chứa lượt train/test, cận và nguyên nhân miss cho các policy chọn trên train. Phiên M5 chạy bốn pilot cục bộ. Full E3 và triển khai VM chưa chạy.
