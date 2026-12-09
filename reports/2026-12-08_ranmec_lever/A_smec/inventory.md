# Kiểm kê SMEC

Người phụ trách Doan Van Tai. Codex kiểm kê theo brief A, 08/12/2026.

Cây GitHub ghim commit có 469 blob, 37,376,823 byte. Đã xác thực SHA-1 Git từng blob. Thư mục cấp cao lớn nhất là `measurements/` (36,743,446 byte). Danh sách thư mục vượt 2 GB rỗng. Nhánh measurements có 99 thư mục và 421 file đo. [Cây GitHub tại commit ghim](https://api.github.com/repos/smec-project/auto-evaluation/git/trees/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4?recursive=1)

## Các phép đo và trường dữ liệu

- **AR** là video analytics YOLO, nominal 30 fps (33,3 ms/frame). **SS** là smart stadium, video transcoding, nominal 60 fps (16,7 ms/frame). Mỗi condition ứng dụng có một luồng latency-critical trên laptop qua hotspot 5G tới edge VM. Busy có UE cạnh tranh, số UE và cell ID không được công bố theo run. Nostress không chạy stressor compute. Trong nhánh compute, sm-* là mức stress GPU, cpu-* là mức stress CPU. Scheduler của mạng thương mại không được gắn nhãn theo log. [SMEC §2.2–2.3, tr. 1760–1761](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=3) [§7.1, tr. 1767](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10) [Phụ lục A, tr. 1775](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=18)
- **UDP tổng hợp** đo riêng UL/DL theo payload mã hóa trong tên file, ở từng thành phố. Các index thuộc các probe riêng. Không có cặp UL/DL theo request ứng dụng, SLO, số UE cạnh tranh, cell ID hay timestamp từng probe.
- Timestamp lịch nằm trong tên file và có độ phân giải giây hoặc mili-giây tùy kiểu file. Trong file có index và duration. Độ phân giải ghi E2E là 1 ms với bản ghi nguyên và đến 0,000001 ms với bản ghi thập phân. AR processing và YOLO ghi 0,01 ms, SS processing ghi 0,0001 ms, UDP ghi 0,01 ms. Đây là độ phân giải định dạng. Không có BSR, PRB, MCS, grants, quyết định scheduler hay RAN-side capture trong bản tải.
- file_inventory.csv ghi trường, số dòng hợp lệ/trùng/lỗi, khoảng index và SHA-256 từng file. Các cột dưới đây đếm dòng số hợp lệ trước gộp frame trùng. Các thư mục cha cộng dồn thư mục con.

| Loại | Trường |
|---|---|
| e2e | frame_id e2e_ms |
| process | frame_id processing_ms |
| process | frame_id decode_ms encode_ms transcode_interval_ms |
| pipeline | frame_id decode_ms transcode_stage_ms encode_ms total_ms |
| inference | server_internal_frame_index inference_ms object_count |
| ul | index ul_delay_ms duration_ms packet_size_bytes sync_rtt_ms |
| dl | index dl_delay_ms time_diff_ms duration_ms total_ms packet_size_bytes sync_rtt_ms |

## Mọi thư mục dữ liệu tại commit ghim

| Thư mục | File | E2E | Process | Pipeline | Inference | UL | DL |
|---|---:|---:|---:|---:|---:|---:|---:|
| measurements | 421 | 289458 | 326832 | 39215 | 116420 | 5770 | 6593 |
| measurements/e2e-results-compute-contention | 310 | 228000 | 269084 | 0 | 92056 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar | 160 | 86745 | 91157 | 0 | 92056 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Dallas | 48 | 28138 | 28800 | 0 | 28800 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Dallas/result-nostress | 4 | 7104 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Dallas/result-sm-20 | 4 | 6878 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Dallas/result-sm-40 | 4 | 7053 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Dallas/result-sm-60 | 4 | 7103 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Dallas/results-process-nostress | 8 | 0 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Dallas/results-process-sm-20 | 8 | 0 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Dallas/results-process-sm-40 | 8 | 0 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Dallas/results-process-sm-60 | 8 | 0 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Nanjing | 56 | 28447 | 28993 | 0 | 29892 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Nanjing/result-nostress | 4 | 7081 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Nanjing/result-sm-20 | 6 | 7357 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Nanjing/result-sm-40 | 4 | 6891 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Nanjing/result-sm-60 | 4 | 7118 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Nanjing/results-process-nostress | 8 | 0 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Nanjing/results-process-sm-20 | 12 | 0 | 7585 | 0 | 7585 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Nanjing/results-process-sm-40 | 8 | 0 | 7008 | 0 | 7008 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Nanjing/results-process-sm-60 | 10 | 0 | 7200 | 0 | 8099 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Seoul | 56 | 30160 | 33364 | 0 | 33364 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Seoul/result-nostress | 5 | 8706 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Seoul/result-sm-20 | 4 | 7076 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Seoul/result-sm-40 | 4 | 6829 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Seoul/result-sm-60 | 5 | 7549 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Seoul/results-process-nostress | 12 | 0 | 9964 | 0 | 9964 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Seoul/results-process-sm-20 | 8 | 0 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Seoul/results-process-sm-40 | 8 | 0 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results-compute-contention/ar/Seoul/results-process-sm-60 | 10 | 0 | 9000 | 0 | 9000 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss | 150 | 141255 | 177927 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas | 40 | 43639 | 47940 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-cpu-10 | 4 | 9129 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-cpu-20 | 4 | 9054 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-cpu-30 | 4 | 8304 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-cpu-40 | 4 | 7987 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-nostress | 4 | 9165 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-process-cpu-10 | 4 | 0 | 9577 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-process-cpu-20 | 4 | 0 | 9591 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-process-cpu-30 | 4 | 0 | 9581 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-process-cpu-40 | 4 | 0 | 9599 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Dallas/result-process-nostress | 4 | 0 | 9592 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing | 60 | 56406 | 71631 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-cpu-10 | 5 | 10431 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-cpu-20 | 6 | 11224 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-cpu-30 | 6 | 11209 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-cpu-40 | 8 | 13036 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-nostress | 5 | 10506 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-process-cpu-10 | 5 | 0 | 11950 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-process-cpu-20 | 6 | 0 | 14310 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-process-cpu-30 | 6 | 0 | 14326 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-process-cpu-40 | 8 | 0 | 19080 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Nanjing/result-process-nostress | 5 | 0 | 11965 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul | 50 | 41210 | 58356 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-cpu-10 | 5 | 10166 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-cpu-20 | 5 | 7928 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-cpu-30 | 5 | 7287 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-cpu-40 | 5 | 6382 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-nostress | 5 | 9447 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-process-cpu-10 | 5 | 0 | 11611 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-process-cpu-20 | 5 | 0 | 11739 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-process-cpu-30 | 5 | 0 | 11822 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-process-cpu-40 | 5 | 0 | 11357 | 0 | 0 | 0 | 0 |
| measurements/e2e-results-compute-contention/ss/Seoul/result-process-nostress | 5 | 0 | 11827 | 0 | 0 | 0 | 0 |
| measurements/e2e-results | 75 | 61458 | 57748 | 39215 | 24364 | 0 | 0 |
| measurements/e2e-results/ar | 43 | 28356 | 24364 | 27058 | 24364 | 0 | 0 |
| measurements/e2e-results/ar/Dallas | 14 | 12569 | 7200 | 27058 | 7200 | 0 | 0 |
| measurements/e2e-results/ar/Dallas/result-busy | 1 | 9018 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ar/Dallas/result-nostress | 2 | 3551 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ar/Dallas/result-process-busy | 3 | 0 | 0 | 27058 | 0 | 0 | 0 |
| measurements/e2e-results/ar/Dallas/result-process-nostress | 8 | 0 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results/ar/Nanjing | 12 | 7081 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results/ar/Nanjing/result-nostress | 4 | 7081 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ar/Nanjing/result-process-nostress | 8 | 0 | 7200 | 0 | 7200 | 0 | 0 |
| measurements/e2e-results/ar/Seoul | 17 | 8706 | 9964 | 0 | 9964 | 0 | 0 |
| measurements/e2e-results/ar/Seoul/result-nostress | 5 | 8706 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ar/Seoul/result-process-nostress | 12 | 0 | 9964 | 0 | 9964 | 0 | 0 |
| measurements/e2e-results/ss | 32 | 33102 | 33384 | 12157 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Dallas | 12 | 13149 | 9592 | 12157 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Dallas/result-busy | 1 | 3984 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Dallas/result-nostress | 4 | 9165 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Dallas/result-process-busy | 3 | 0 | 0 | 12157 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Dallas/result-process-nostress | 4 | 0 | 9592 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Nanjing | 10 | 10506 | 11965 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Nanjing/result-nostress | 5 | 10506 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Nanjing/result-process-nostress | 5 | 0 | 11965 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Seoul | 10 | 9447 | 11827 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Seoul/result-nostress | 5 | 9447 | 0 | 0 | 0 | 0 | 0 |
| measurements/e2e-results/ss/Seoul/result-process-nostress | 5 | 0 | 11827 | 0 | 0 | 0 | 0 |
| measurements/latency-decomposition | 36 | 0 | 0 | 0 | 0 | 5770 | 6593 |
| measurements/latency-decomposition/Dallas | 12 | 0 | 0 | 0 | 0 | 1897 | 2394 |
| measurements/latency-decomposition/Dallas/dl | 6 | 0 | 0 | 0 | 0 | 0 | 2394 |
| measurements/latency-decomposition/Dallas/ul | 6 | 0 | 0 | 0 | 0 | 1897 | 0 |
| measurements/latency-decomposition/Nanjing | 12 | 0 | 0 | 0 | 0 | 2081 | 2399 |
| measurements/latency-decomposition/Nanjing/dl | 6 | 0 | 0 | 0 | 0 | 0 | 2399 |
| measurements/latency-decomposition/Nanjing/ul | 6 | 0 | 0 | 0 | 0 | 2081 | 0 |
| measurements/latency-decomposition/Seoul | 12 | 0 | 0 | 0 | 0 | 1792 | 1800 |
| measurements/latency-decomposition/Seoul/dl | 6 | 0 | 0 | 0 | 0 | 0 | 1800 |
| measurements/latency-decomposition/Seoul/ul | 6 | 0 | 0 | 0 | 0 | 1792 | 0 |

## Cấu hình testbed

Default dùng PF ở RAN và Linux/GPU mặc định. Tutti và ARMA thay scheduler RAN, dùng mặc định ở edge. SMEC có scheduler deadline-aware riêng ở hai phía. SS, AR, VC và FT dùng chung một RAN testbed. Dynamic thay đổi tải theo §7.1. Không có cell ID theo request. VC là video conferencing với super-resolution. FT là file transfer best effort, không có SLO deadline cho từng frame. Ở dynamic, SS vẫn có 2 UE nhưng số độ phân giải đích dao động 2–4, AR và VC mỗi app dao động 0–2 UE đang phát, và 6 UE FT thay đổi kích thước file. results/ là đầu ra do README hướng dẫn sinh và bị bỏ qua trong .gitignore. Mọi thư mục kết quả dự kiến dưới đây có 0 bản ghi công khai tại commit.

| Thư mục kết quả dự kiến | Workload | UE theo cấu hình SS/AR/VC/FT | CPU | Cấu hình |
|---|---|---|---:|---|
| results/arma_all_tasks/ | static | 2/2/2/6 | 24 | arma_enabled=1, smec_ue_indices= |
| results/arma_all_tasks_dynamic/ | dynamic | 2/2/2/6 | 24 | arma_enabled=1, yolo_model=yolov8l.pt, smec_ue_indices=, dynamic=1 |
| results/default_all_tasks/ | static | 2/2/2/6 | 24 | smec_ue_indices= |
| results/default_all_tasks_dynamic/ | dynamic | 2/2/2/6 | 24 | smec_ue_indices=, yolo_model=yolov8l.pt, dynamic=1 |
| results/smec_all_tasks/ | static | 2/2/2/6 | 24 | smec_ue_indices=1,2,3,4,5,6 |
| results/smec_all_tasks_disable/ | static | 2/2/2/6 | 24 | smec_ue_indices=1,2,3,4,5,6, smec_disable=1, smec_ignore_drop=1 |
| results/smec_all_tasks_disable_32cpu/ | static | 2/2/2/6 | 32 | smec_ue_indices=1,2,3,4,5,6, smec_disable=1, smec_ignore_drop=1 |
| results/smec_all_tasks_dynamic/ | dynamic | 2/2/2/6 | 24 | smec_ue_indices=1,2,3,4,5,6, yolo_model=yolov8l.pt, dynamic=1 |
| results/smec_all_tasks_dynamic_disable/ | dynamic | 2/2/2/6 | 24 | smec_ue_indices=1,2,3,4,5,6, yolo_model=yolov8l.pt, smec_disable=1, smec_ignore_drop=1, dynamic=1 |
| results/smec_all_tasks_dynamic_disable_32cpu/ | dynamic | 2/2/2/6 | 32 | smec_ue_indices=1,2,3,4,5,6, yolo_model=yolov8l.pt, smec_disable=1, smec_ignore_drop=1, dynamic=1 |
| results/smec_all_tasks_dynamic_rtt/ | dynamic | 2/2/2/6 | 24 | smec_ue_indices=1,2,3,4,5,6, yolo_model=yolov8l.pt, smec_rtt=1, smec_ignore_drop=1, dynamic=1 |
| results/smec_all_tasks_dynamic_wo_drop/ | dynamic | 2/2/2/6 | 24 | smec_ue_indices=1,2,3,4,5,6, yolo_model=yolov8l.pt, smec_ignore_drop=1, dynamic=1 |
| results/smec_all_tasks_rtt/ | static | 2/2/2/6 | 24 | smec_ue_indices=1,2,3,4,5,6, smec_rtt=1, smec_ignore_drop=1 |
| results/smec_all_tasks_wo_drop/ | static | 2/2/2/6 | 24 | smec_ue_indices=1,2,3,4,5,6, smec_ignore_drop=1 |
| results/tutti_all_tasks/ | static | 2/2/2/6 | 24 | tutti_enabled=1, smec_ue_indices= |
| results/tutti_all_tasks_dynamic/ | dynamic | 2/2/2/6 | 24 | tutti_enabled=1, yolo_model=yolov8l.pt, smec_ue_indices=, dynamic=1 |

README mô tả controller.log từ RAN, scheduler.log từ edge và log client/server. Các log thực tế không xuất hiện trong cây dữ liệu công khai tại commit.
[README](https://github.com/smec-project/auto-evaluation/blob/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/README.md#running-the-evaluation) [Mã thu log](https://github.com/smec-project/auto-evaluation/blob/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/src/get_results.py#L40-L167) [SMEC §7.1](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=10)

Kho `smec-measurement` ngoài commit của auto-evaluation cung cấp chương trình đo dùng để đọc ý nghĩa trường. Phân tích định lượng sử dụng các file đo thuộc đúng commit auto-evaluation đã ghim.
[Cây mã nguồn đo](https://api.github.com/repos/smec-project/smec-measurement/git/trees/ab610827faa86b5bea40b0fa98fa4b5cd83c3bd6?recursive=1)
