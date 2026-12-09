Đã hoàn tất [báo cáo A_smec](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/REPORT.md). Báo cáo dùng lại dữ liệu SMEC ở commit ghim, kiểm kê 421 tệp đo, phân rã latency cho 35 điều kiện và so sánh oracle trên 50 cặp điều kiện.

| Quyết định | Baseline tốt nhất → oracle | Kết luận ở ngưỡng +10 pp |
|---|---|---|
| Chọn replica theo cửa sổ 1 s | 60,52% → 66,11% trên 8.049 vị trí frame SS Dallas | **KILL**, tối đa **+5,59 pp** |
| Chọn replica theo cửa sổ 5 s | 96,13% → 98,69% trên 7.104 vị trí frame AR Seoul | **KILL**, tối đa **+2,56 pp** |
| Chọn replica SS theo từng request | 60,52% → 77,84% kỳ vọng trên 8.049 frame SS Dallas | **KEEP** cho cận lạc quan **+17,33 pp**, CI bootstrap 95% **[15,11 đến 19,12] pp**. **NEEDS-DATA** cho routing thật |
| Chọn scheduler theo workload | Giữ SMEC đạt ngang oracle ở 6/6 ô ứng dụng × workload | **KILL**, **0 pp** headroom thêm |

Phân loại được **91.857/104.701** miss khi đếm theo nhóm thí nghiệm. Ví dụ, ở Dallas AR dưới GPU stress `sm-60`, **2.569/3.110** miss có thể đạt SLO 100 ms bằng cách thay riêng processing bằng median `nostress`. Với replay, cửa sổ thời gian được tái dựng từ FPS danh định. Corpus công khai thiếu trace đồng bộ giữa hai replica và log testbed theo request, nên chưa xác nhận được mức tăng khi triển khai hoặc tỷ trọng nguyên nhân của các miss còn lại dưới SMEC.

**Đã chạy và kiểm chứng.** Chạy pipeline dưới đây, kiểm SHA-256 của chín tệp kết quả qua các lần chạy và tái tính độc lập từ log thô. **PASS** cho 600/600 dòng headroom và 35/35 dòng phân rã. Bảng chính giữ tệp `.txt.back` thuộc commit. Khi loại tệp theo bộ lọc của script vẽ gốc, gap cửa sổ lớn nhất ở các cặp bị ảnh hưởng vẫn chỉ **+2,65 pp**. Hai lượt rà soát cuối bằng Claude hết thời gian, mã thoát 124. [Log chạy](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/run.log) · [Log kiểm chứng](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/verification.log)

```bash
bash -o pipefail -c 'PYTHONDONTWRITEBYTECODE=1 A_smec/.venv/bin/python3 -u A_smec/code/run.py | tee A_smec/run.log'
```

[Kê khai dữ liệu](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/inventory.md) · [Phân rã latency](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/decomposition.csv) · [Scheduler](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/schedulers.csv) · [Headroom](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/headroom.csv) · [Mã nguồn](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/code/) · [Cấu hình](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/code/settings.json)