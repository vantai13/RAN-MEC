Đã hoàn tất T0 cho **Doan Van Tai**. Oracle có đủ **144/144 ô**, luôn đạt ít nhất số frame đúng hạn của cả hai baseline. Bản chạy lại local khớp **438/438 dòng** với GCP, gồm 432 dòng kết quả chính và 6 dòng sanity. [Báo cáo T0](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/T0/REPORT.md)

### Kết quả chính

| Trace T-Mobile | Thời gian thiếu UL ở 8 Mbps, W = 100 ms | Fixed rate | Bỏ frame quá tuổi | Oracle |
|---|---:|---:|---:|---:|
| Tín hiệu yếu | 14,724% | 21,552% | 8,991% | 0,572% |
| Lái xe | 4,207% | 3,495% | 3,076% | 1,274% |

Ba cột cuối là tỷ lệ frame miss ở **8 Mbps, 30 FPS, D = 100 ms**, trên **26.726 frame** tín hiệu yếu và **54.966 frame** lái xe. Đợt thiếu UL dài nhất trong trace tín hiệu yếu kéo dài **6,671 giây**. Ở chế độ lái xe, floor là **509/54.966 frame**, chủ yếu do thiếu byte trong ngân sách deadline.

Bốn trong sáu trace đạt mốc fixed rate **<2% miss** tại mọi mức 2/4/8 Mbps và D = 100 ms, ở cả 30 và 60 FPS. Mỗi ô operator × regime có một recording nên CI theo trace là **NA**. Kiểm tra riêng timer Verizon từ 5 lên 7 ms làm tỷ lệ miss đổi tối đa **0,042 điểm phần trăm** và cả 18 ô fixed rate vẫn đạt mốc. Bảng chính dùng cấu hình đã khóa trong `CHOICES.md`. [CellReplay, Table 2](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=18)

WebRTC Vilnius ghi **53/2.392 giây collapse**, tương ứng **2,216%** với CI 95% **[0,919%; 3,833%]**. Remote Piloting ghi **3,111 HO/phút** khi bay và **0,368 HO/phút** ở mặt đất. Tỷ lệ frame miss trong bảng là kết quả replay. Dữ liệu aerial đo được handover nhưng thiếu chuỗi PDO để chấm deadline.

### Chạy và kiểm chứng

- `python3 -I run_shards.py` chạy đủ lưới interval. GCP dùng **129,40 CPU-s / 36,22 s**. Local dùng **106,60 CPU-s / 30,92 s** với 6 worker.
- `test_replay`, `python3 -I verify.py`, `verify_packet_reference.py` và `verify_replay.py` xác nhận **720 ca vét cạn**, **30.060 cửa sổ dung lượng**, **216 ô FIFO baseline** và đủ **144 ô oracle**. `rsync` và `sha256sum -c` xác minh **465/465 mục** nhận từ GCP.
- Lượt forward cũ dừng bốn shard với `Command terminated by signal 15` và `one or more shard jobs failed`. Lượt interval đã hoàn thành cả bốn ô. Pilot exit 124, lần gián đoạn do hết credits và lỗi checksum lần đầu do thiếu hai tệp nguồn được ghi trong báo cáo cùng kết quả kiểm lại.

### Tệp đầu ra

- [episodes.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/T0/episodes.csv) · [replay.csv](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/T0/replay.csv) · [CHOICES.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/T0/CHOICES.md) · [SHA256SUMS](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/T0/SHA256SUMS)
- [Mã nguồn và lệnh tái lập](/home/vantai/papers/r2/p3tr/T0/REPRODUCE.md) · [Log đối chiếu](/home/vantai/papers/r2/p3tr/T0/resume_verify/compare_replay.log) · [DONE_GCP](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/T0/DONE_GCP)

Phép đo tiếp theo là thu đồng thời PDO, base delay và timestamp phát–nhận frame video 8 Mbps trên cùng đường UE–edge qua nhiều phiên lái xe có vùng tín hiệu yếu, để kiểm sai số của replay ở deadline 100 ms.