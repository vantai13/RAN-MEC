# Kế hoạch decision run L_FIX3 trên GCP

Doan Van Tai phụ trách nghiên cứu. Codex ghi theo brief L_FIX3 ngày 09/12/2026. Claude mở decision run và điều khiển VM.

## Cấu hình và seed

Manifest gồm 785 cell. Mỗi cell có 10 seed train 18000 đến 18009 và 20 seed test 88000 đến 88019. Tổng cộng 7.850 train episode và 15.700 test episode. Mỗi episode có hai nhánh hint, dùng cùng radio, rival, arrival và deadline. Trọng số chính lấy theo lớp trace. W200 quyết định cấu hình train, W100 dùng lại cấu hình đó. 7 arm, mỗi arm 24 cấu hình, tổng 168 lựa chọn mỗi nhánh. Oracle chấm sau khi tune và ghi cả menu feasible lẫn cận trên của lưới slot.
[Manifest](GRID.md) · [Lưới từng arm](ARMS.md) · [Pilot v3](pilot_v3/replay/grid.csv)

## Chi phí đo và dự phóng

| Vùng | Cell | CPU-s/train episode | CPU-s/pilot episode | CPU-s decision | Giờ 32 vCPU | Giờ 12 workers |
|---|---:|---:|---:|---:|---:|---:|
| CarMap miền chính | 324 | 14,05 trên 30 | 20,93 trên 6 | 181.157 | 1,75 | 4,66 |
| CarMap sensitivity | 21 | 20,67 trên 20 | 41,01 trên 4 | 21.565 | 0,21 | 0,55 |
| EMP sensitivity | 110 | 14,81 trên 10 | 11,36 trên 2 | 41.290 | 0,40 | 1,06 |
| SimApp sensitivity | 330 | 12,03 trên 10 | 29,26 trên 2 | 232.805 | 2,25 | 5,99 |
| Tổng | 785 | 15,76 trên 70 | 26,49 trên 14 | 476.817 | 4,60 | 12,26 |

FIX3 dùng 1.474,32 CPU-s trên 7 cell, so với 688,23 CPU-s của FIX2, gấp 2,14 lần. Train từ 7,79 lên 15,76 CPU-s trên mỗi episode, với 70 episode mỗi lượt. Chấm pilot từ 10,20 lên 26,49 CPU-s trên mỗi episode, với 14 episode mỗi lượt. Runner FIX3 hoàn tất trong 348,62 giây với 7 workers. Radio stress cần 347,87 CPU-s trên 12 episode. Dự phóng decision từ 175.924 lên 476.817 CPU-s, gấp 2,71 lần. Số đo gộp thay đổi lưới, hai nhánh, link và oracle.

Dự phóng lấy số cell mỗi vùng nhân với 10 lần CPU-s train trung bình và 20 lần CPU-s chấm trung bình. Wall time dùng CPU-s chia số vCPU nhân hiệu suất giả định 0,9. Mức 32 vCPU là dự phóng năng lực nếu được phân bổ toàn máy. Giới hạn hiện hành trên VM chia sẻ là 12 workers tổng. CPU-s của pilot mỗi episode bao gồm hai nhánh và tận dụng cache cho các plan cùng ingress và cùng state reservation. Tỷ lệ cắt tỉa và chi phí score phụ thuộc vào profile, seed và tải. EMP và SimApp có mỗi họ 1 cell thời gian, CarMap sensitivity có 2 cell. Số ước lượng chưa phản ánh đầy đủ các lead dài trong sweep.
[Bảng chi phí](pilot_v3/decision_projection.csv) · [Timing từng cell](pilot_v3/replay/timing.csv)

## Đồng bộ và chạy

VM n2-highcpu-32. Thư mục làm việc là ~/p3restart/ladder. Pipeline dùng Python từ ~/p3math/M10_v23/.venv, fixture pytest tại pytest_inputs/p3math và tham số M10 thật tại ~/p3math. Pipeline kiểm SHA-256 riêng cho code/test, tham số và kết quả. Chạy pytest trước replay. Mỗi run ID tạo thư mục riêng, ghi PIPELINE_START và PIPELINE_EXIT. File raw gzip mỗi cell chỉ rename khi đã ghi xong. Bash script không thay đổi trạng thái VM.

```bash
rsync -a --exclude=__pycache__ code/ dt4n-gcp:p3restart/ladder/code/
rsync -a --exclude=__pycache__ tests/ dt4n-gcp:p3restart/ladder/tests/
rsync -a gcp/code.sha256 gcp/m10_params.sha256 gcp/pipeline_ladder.sh dt4n-gcp:p3restart/ladder/gcp/
ssh dt4n-gcp 'ps -u "$(id -un)" -o pid,comm,args'
ssh dt4n-gcp 'cd ~/p3restart/ladder && LADDER_MODE=full LADDER_WORKERS=12 LADDER_RUN_ID=decision_fix3 bash gcp/pipeline_ladder.sh'
```

Lệnh full dành cho lượt decision. Chia shard bằng LADDER_SHARD_COUNT và LADDER_SHARD_INDEX, với run ID riêng mỗi shard. Khi chia 4 shard, mỗi shard có lần lượt 197, 196, 196 và 196 cell. Giữ tổng workers của các shard đang chạy đồng thời trong giới hạn 12. Hoàn tất khi đủ 785 cell riêng, mỗi cell có 10 seed train, 20 seed test, hai nhánh và hai cửa sổ đã kiểm, oracle khả thi ≥ mọi arm, upper bound ≥ oracle, checksum khớp và mã thoát 0. L_FIX3 chỉ chạy pilot 88100 và 88101, với train 18000 đến 18009.
[Pipeline](gcp/pipeline_ladder.sh) · [Checksum mã](gcp/code.sha256) · [Checksum tham số](gcp/m10_params.sha256)
