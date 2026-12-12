# S3 · Thách thức từ các survey

Đơn vị đếm là survey duy nhất mỗi nhóm. Một survey có thể nêu nhiều thách thức trong cùng nhóm. Trang ở bảng dưới là thứ tự trang PDF của phiên bản đã đọc. Cột reference phân biệt liên kết trích dẫn trực tiếp và nguồn kiểm tra ngoài survey.

## Đối chiếu thách thức

| Challenge | Survey count | Survey IDs | 2024–2026 systems in references | Quick check | Measured coverage |
| --- | --- | --- | --- | --- | --- |
| Điều phối truyền thông và edge compute theo latency/chất lượng | 11 | S3-002, S3-004, S3-005, S3-006, S3-007, S3-009, S3-013, S3-014, S3-016, S3-018, S3-020 | S3-009 có CE-CoLLM S3-054 và S3-010 có EdgeShard S3-056. Cả hai xử lý placement/offload và liên kết mạng, không đo NR UL shared + GPU queue cùng nhau. | SMEC S3-051 và ARMA S3-052 có đo chung RAN/compute; S3-058 mô phỏng PDU-set DL. | Có measured systems cho joint latency, chưa xác nhận nhóm dùng đồng thời PSDB/DSR và accuracy-aware shared GPU. |
| Khả năng mở rộng nhiều UE, stream, node hoặc model | 10 | S3-001, S3-003, S3-005, S3-007, S3-012, S3-013, S3-016, S3-017, S3-018, S3-020 | S3-010 [196] → EdgeShard S3-056 §V, 15 thiết bị compute; S3-003 dẫn Ekya (2022) nên ngoài cửa sổ evidence 2024–2026. | S3-053 §6.4 đo capacity theo SLA; S3-043 Fig. 11 đo 100 UE với RAN/GPU aggregate. | Có phép đo quy mô trong từng hệ thống, mẫu đo không tương đương giữa video RAN–GPU và text serving. |
| Privacy, bảo mật, toàn vẹn và isolation | 10 | S3-003, S3-005, S3-007, S3-009, S3-010, S3-016, S3-017, S3-018, S3-019, S3-020 | S3-009 §5.1 dẫn ví dụ giữ dữ liệu local, secure speculation/lite adapters; S3-010 §7 enumerates threat conditions. | S3-055 kiểm sharing thời gian GPU giữa baseband và ML. Tiêu chí bảo mật ứng dụng được nêu ở S3-010 §7. | Chưa thấy đo bảo mật end-to-end và latency/accuracy đồng thời cho video UL nhiều UE trong tập kiểm. |
| Interoperability, dị thể, phối hợp controller  | 8 | S3-003, S3-013, S3-014, S3-015, S3-016, S3-018, S3-019, S3-020 | S3-013 references có PACIFISTA S3-057 §IX đo xApp conflicts; S3-016 §4.5 mô tả triển khai NDT. | S3-045 §9–10 chuẩn hóa interface ở Non-RT RIC. | Có phép đo xung đột xApp. Chưa xác nhận interoperability nhiều vendor cho hết đường deadline UL–GPU. |
| Thích nghi tải, kênh, nội dung hoặc điều kiện dịch vụ | 7 | S3-001, S3-005, S3-007, S3-008, S3-012, S3-019, S3-020 | S3-011 §4 / [84] → CE-CoLLM S3-054 có thích nghi edge/cloud, chỉ text. | ARMA S3-052 §§5–7 và SMEC S3-051 §7.3 đo biến động liên tầng. | Đo một phần. Các loại dynamics và workload khác nhau. |
| Benchmark, dataset và đánh giá tái lập trong điều kiện thực | 5 | S3-001, S3-007, S3-008, S3-014, S3-015 | S3-003 §6 dẫn benchmark video/LLM, S3-010 §6.3 dẫn harness và công cụ, S3-014 kêu gọi testbed. | S3-051 là testbed workload latency, S3-075 và S3-086 có artifact radio, S3-096 có nhãn. | Có các bộ thành phần; chưa thấy trace joint cùng đồng hồ và cả nhãn accuracy. |
| Khả năng giải thích, kiểm chứng hoặc giải thích lý thuyết | 5 | S3-003, S3-004, S3-008, S3-015, S3-019 | S3-019 §6.7 và S3-004 §7.1 nêu thiếu hiểu quyết định DRL/NAS. S3-015 §VII.A,D nhấn mạnh phương pháp và benchmarks. | Các testbed S3-051, S3-053 và S3-057 dùng mục tiêu khác explainability. | Chưa thấy measured system cho explainability của joint RAN/GPU policy trong tập kiểm. |
| Partition, feature/compression, early exit và trade-off chất lượng | 5 | S3-002, S3-004, S3-008, S3-011, S3-019 | S3-011 [81], [84] → EdgeShard S3-056 và CE-CoLLM S3-054, đều có thiết bị thực. S3-009 dẫn CE-CoLLM trong danh mục tham khảo. | ARISE S3-053 cho accuracy-aware frame offload mà không đo partition tính toán thiết bị–edge. | Đã đo split/exit ở text; chưa xác nhận các phép đo này chuyển nguyên trạng sang vision UL. |
| Twin đồng bộ, độ trung thực, dự báo và điều khiển vòng kín | 5 | S3-013, S3-015, S3-016, S3-017, S3-018 | S3-016 §4.1–4.3 và S3-017 §XII–XIII nêu dữ liệu và feedback; không gắn nhãn measured chỉ vì paper thuộc reference. | Crescent S3-093 §§3–6 đo emulation production; S3-075 đo tái tạo trace RAN. | Có đo emulation/replay; chưa thấy world model/twin vòng kín cho deadline/quality chung của UL–GPU. |
| Giảm năng lượng UE/GPU, RAN power saving | 4 | S3-006, S3-010, S3-011, S3-020 | S3-006 §§IV–V có kết quả mô phỏng về giảm power XR; S3-010 §7 xem năng lượng là hạn mức vận hành. | S3-043 §6.2 đo công suất RAN tại lab, S3-055 đo co-location GPU với ML. | Có phép đo riêng cho RAN; chưa xác nhận đo cả UE, RAN và shared GPU với quality target video. |
| Phối hợp camera hoặc pipeline đa model/đa phương thức | 4 | S3-001, S3-003, S3-009, S3-010 | S3-009 §5.2 nêu case video/ADAS, S3-010 §7 nêu model/benchmark. Chưa xác nhận phép đo cùng UL đa UE và shared GPU. | S3-053 §6 đo tải AR và nhiều client. S3-096 là benchmark chất lượng video. | Đo từng cấu phần; chưa thấy đo đủ pipeline đa phương thức có đồng bộ UL–GPU. |
| Mở rộng ứng dụng và tương tác với người dùng | 3 | S3-002, S3-004, S3-008 | Các survey nêu video tương tác, tác vụ ngoài classification, ứng dụng liên ngành; chưa xác minh hệ thống chung trong references. | ARISE S3-053 đo 3 loại AR tasks; S3-059 đo remote rendering tương tác. | Đã đo nhiều loại tác vụ riêng. |
| Tối ưu hoá thực thi, giải mã và bộ nhớ/KV | 3 | S3-004, S3-011, S3-012 | S3-010 bibliography có TokenSelect, NEO, FlashInfer; S3-011 §4 [81] EdgeShard S3-056 công bố profile bộ nhớ và đo inference. | S3-094 cung cấp profile LLM và simulator. Hai kết quả nền tảng khác không được code sâu. | Có dữ liệu và hệ thống text; C4/C8 của video GPU cần nguồn khác. |
| Reliability, resilience và suy giảm có kiểm soát | 3 | S3-003, S3-019, S3-020 | S3-003 §6 dẫn cơ chế phân bổ động/replication, S3-019 §6.4 nói reliability model; chưa xác nhận đo tích hợp trong các link giữ. | S3-051 §8 thảo luận kênh xấu và handover; S3-043 §7.5 là mô tả availability. | Chưa thấy đo fault recovery end-to-end vẫn đạt hai mục tiêu deadline và quality. |
| Triển khai blockchain trong NDT | 1 | S3-017 | S3-017 §XII.F. | Ngoài quick check hệ thống S3. | Một survey. |
| Định giá và kinh tế offload | 1 | S3-020 | S3-020 §7.2(9). | Ngoài quick check hệ thống S3. | Một survey. |
| Mở rộng phủ sóng và MIMO/mmWave/THz | 1 | S3-013 | S3-013 §V.B,D là survey duy nhất mã nhóm này. | Ngoài quick check hệ thống S3. | Một survey. |

## Thách thức theo từng survey

| Survey ID | Locator | Named challenge | Challenge group |
| --- | --- | --- | --- |
| S3-001 | §VIII.A p.22 | Cấu hình động với nội dung thay đổi, chi phí profiling, cấu hình đa truy vấn | Thích nghi tải, kênh, nội dung hoặc điều kiện dịch vụ |
| S3-001 | §VIII.B p.23 | Phối hợp nhiều camera, tương quan không gian/thời gian và điều phối xử lý | Phối hợp camera hoặc pipeline đa model/đa phương thức |
| S3-001 | §VIII.C pp.23–24 | Benchmark, dataset đa camera có nhãn, phương pháp đánh giá thống nhất | Benchmark, dataset và đánh giá tái lập trong điều kiện thực |
| S3-001 | §VIII.D p.24 | Triển khai video analytics quy mô lớn, heterogeneity và orchestration | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-002 | §VII.A p.20 | Nén video theo mục tiêu của tác vụ để giảm băng thông, giữ chất lượng analytics | Partition, feature/compression, early exit và trade-off chất lượng |
| S3-002 | §VII.B p.20 | Tận dụng/mở rộng 5G/6G cho analytics, xét kết hợp thiết bị–edge | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-002 | §VII.C p.20 | Tương tác giữa người dùng và quá trình video analytics | Mở rộng ứng dụng và tương tác với người dùng |
| S3-003 | §6 p.8 | Tích hợp phần cứng và phần mềm dị thể, API và triển khai nhất quán | Interoperability, dị thể, phối hợp controller  |
| S3-003 | §6 p.8 | Mở rộng theo số camera/stream và thiết bị dị thể | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-003 | §6 p.8 | Bảo vệ dữ liệu video, quyền riêng tư và công bằng khi dữ liệu không IID | Privacy, bảo mật, toàn vẹn và isolation |
| S3-003 | §6 p.8 | Chống lỗi và suy giảm có kiểm soát khi mạng hoặc node gặp sự cố | Reliability, resilience và suy giảm có kiểm soát |
| S3-003 | §6 p.8 | Giải thích kết quả video analytics, đồng thời giữ hiệu quả thực thi | Khả năng giải thích, kiểm chứng hoặc giải thích lý thuyết |
| S3-003 | §6 p.8 | Video-LLM đa phương thức và chuỗi phân tích hiệu quả | Phối hợp camera hoặc pipeline đa model/đa phương thức |
| S3-004 | §7.1 pp.45–46 | Giải thích được quyết định neural architecture search | Khả năng giải thích, kiểm chứng hoặc giải thích lý thuyết |
| S3-004 | §7.2 p.46 | Kết hợp pruning, lượng tử hóa, distillation và các phương pháp nén | Partition, feature/compression, early exit và trade-off chất lượng |
| S3-004 | §7.3 p.46 | Tối ưu đồng thời đồ thị và pipeline biên dịch/thực thi | Tối ưu hoá thực thi, giải mã và bộ nhớ/KV |
| S3-004 | §7.4 pp.46–47 | Phối hợp phân bổ task, tài nguyên và nhiều kiểu edge | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-004 | §7.5 p.47 | Ứng dụng liên ngành và khả năng thích nghi theo mục tiêu khác nhau | Mở rộng ứng dụng và tương tác với người dùng |
| S3-005 | §7.1 pp.27–28 | Thiết kế và đo trade-off latency, chất lượng, năng lượng | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-005 | §7.2 p.28 | Mạng tính toán động, tính khả dụng tải và truyền thay đổi | Thích nghi tải, kênh, nội dung hoặc điều kiện dịch vụ |
| S3-005 | §7.3 pp.28–29 | Phân công task, quản lý tài nguyên ở quy mô và tính dị thể | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-005 | §7.4 pp.29–30 | An ninh và riêng tư của dữ liệu, model và thiết bị phối hợp | Privacy, bảo mật, toàn vẹn và isolation |
| S3-006 | §V pp.13–14 | Mở rộng PDU-set handling, hỗ trợ uplink có tải thay đổi, báo BSR/DSR | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-006 | §V pp.13–14 | XR power saving và cải thiện CA/DC khi đổi cell/tài nguyên | Giảm năng lượng UE/GPU, RAN power saving |
| S3-007 | §7.4.1 pp.22–23 | Mở rộng số người dùng và ứng dụng AR/MR | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-007 | §7.4.2 p.23 | An ninh, quyền riêng tư và thông tin không gian người dùng | Privacy, bảo mật, toàn vẹn và isolation |
| S3-007 | §7.4.3 p.23 | Giảm latency, tăng băng thông, quản lý hiệu suất theo điều kiện radio | Thích nghi tải, kênh, nội dung hoặc điều kiện dịch vụ |
| S3-007 | §7.4.4 p.24 | Điều phối tài nguyên MEC, caching, energy và QoS theo ứng dụng | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-007 | §8.1 pp.25–27 | Roadmap thuật toán, kiến trúc mạng và đánh giá AR/MR theo kịch bản | Benchmark, dataset và đánh giá tái lập trong điều kiện thực |
| S3-008 | §6 p.21 | Đánh giá trên tác vụ, dữ liệu và cấu hình wireless/compute thực tế hơn | Benchmark, dataset và đánh giá tái lập trong điều kiện thực |
| S3-008 | §6 pp.21–22 | Thiết kế và đặt bottleneck theo kích thước feature, tải head, độ chính xác | Partition, feature/compression, early exit và trade-off chất lượng |
| S3-008 | §6 p.22 | Điều khiển early-exit động theo input và trạng thái | Thích nghi tải, kênh, nội dung hoặc điều kiện dịch vụ |
| S3-008 | §6 p.22 | Mở rộng SC/EE sang tác vụ ngoài image classification | Mở rộng ứng dụng và tương tác với người dùng |
| S3-008 | §6 pp.22–23 | Giải thích trade-off bottleneck theo góc nhìn lý thuyết thông tin | Khả năng giải thích, kiểm chứng hoặc giải thích lý thuyết |
| S3-009 | §5.1 pp.23–24 | Bảo mật, bảo vệ dữ liệu riêng trong inference và training liên tầng | Privacy, bảo mật, toàn vẹn và isolation |
| S3-009 | §5.2 p.25 | Mở rộng hợp tác LLM/SLM theo ngành, gồm video real-time và xử lý đa phương thức | Phối hợp camera hoặc pipeline đa model/đa phương thức |
| S3-009 | §6 p.25 | Thích nghi policy nhiều tầng theo tác vụ, tài nguyên, feedback; giảm giao tiếp và cải thiện độ bền | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-010 | §7 p.27 | Mở rộng orchestration nhiều model/đa phương thức với ngân sách bộ nhớ, điện và chất lượng | Phối hợp camera hoặc pipeline đa model/đa phương thức |
| S3-010 | §7 p.28 | Bảo mật prompt, KV cache, tenant isolation và dữ liệu ở edge | Privacy, bảo mật, toàn vẹn và isolation |
| S3-010 | §7 p.28 | Giảm năng lượng cho inference dài hạn ở edge | Giảm năng lượng UE/GPU, RAN power saving |
| S3-011 | §5 p.12 | Phối hợp nhiều thiết bị dựa vào feature thay vì chỉ trao đổi token | Partition, feature/compression, early exit và trade-off chất lượng |
| S3-011 | §5 p.12 | Giải mã song song/đa token với chất lượng đầu ra | Tối ưu hoá thực thi, giải mã và bộ nhớ/KV |
| S3-011 | §5 p.12 | Lập lịch bộ nhớ và eviction KV linh hoạt | Tối ưu hoá thực thi, giải mã và bộ nhớ/KV |
| S3-011 | §5 p.12 | Năng lượng đọc SSD và chạy đồng thời draft/target | Giảm năng lượng UE/GPU, RAN power saving |
| S3-011 | §5 p.12 | Tương tác giữa quantization, pruning, distillation với speculative decoding | Partition, feature/compression, early exit và trade-off chất lượng |
| S3-012 | §7 p.19 | Tăng tốc phần cứng, phát triển decoding hiệu quả | Tối ưu hoá thực thi, giải mã và bộ nhớ/KV |
| S3-012 | §7 p.20 | Long context và kiến trúc thay thế attention | Tối ưu hoá thực thi, giải mã và bộ nhớ/KV |
| S3-012 | §7 p.20 | Phục vụ ở môi trường phức tạp, edge và phân tán | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-012 | §7 p.21 | Thích nghi tự động theo yêu cầu latency, chất lượng, cost của ứng dụng | Thích nghi tải, kênh, nội dung hoặc điều kiện dịch vụ |
| S3-013 | §V.A pp.22–23 | Điều phối để tránh xung đột giữa các thành phần/xApp O-RAN | Interoperability, dị thể, phối hợp controller  |
| S3-013 | §V.B p.23 | Tích hợp mmWave/THz vào O-RAN | Mở rộng phủ sóng và MIMO/mmWave/THz |
| S3-013 | §V.C p.24 | Khả năng mở rộng và tối ưu hiệu năng ở mạng lớn | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-013 | §V.D p.24 | Ultra-massive MIMO tăng coverage và xử lý overhead | Mở rộng phủ sóng và MIMO/mmWave/THz |
| S3-013 | §V.E p.24 | Tích hợp MEC/O-RAN và điều phối phân bổ compute–radio | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-013 | §V.F p.25 | Tận dụng digital twin cho URLLC có kiểm chứng | Twin đồng bộ, độ trung thực, dự báo và điều khiển vòng kín |
| S3-014 | §VI p.6 | Orchestration vòng kín với yêu cầu latency, reliability, energy của RAN và AI | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-014 | §VI p.6 | Chuẩn hóa API, format và khả năng đa nhà cung cấp | Interoperability, dị thể, phối hợp controller  |
| S3-014 | §VI p.6 | Testbed, benchmark và trial thực; so sánh trade-off có kiểm chứng | Benchmark, dataset và đánh giá tái lập trong điều kiện thực |
| S3-015 | §VII.A p.23 | Tích hợp phương pháp hybrid AI trong vòng điều khiển RAN | Khả năng giải thích, kiểm chứng hoặc giải thích lý thuyết |
| S3-015 | §VII.B p.23 | Phối hợp nhiều controller và nhiều timescale | Interoperability, dị thể, phối hợp controller  |
| S3-015 | §VII.C p.23 | World model cho điều khiển dự đoán an toàn hơn | Twin đồng bộ, độ trung thực, dự báo và điều khiển vòng kín |
| S3-015 | §VII.D p.24 | Benchmark, tái lập và đánh giá chuyển miền | Benchmark, dataset và đánh giá tái lập trong điều kiện thực |
| S3-016 | §4.1 pp.23–24 | Thu, xử lý và đồng bộ dữ liệu trong edge-cloud continuum | Twin đồng bộ, độ trung thực, dự báo và điều khiển vòng kín |
| S3-016 | §4.2 pp.24–25 | Bảo mật NDT và telemetry | Privacy, bảo mật, toàn vẹn và isolation |
| S3-016 | §4.3 p.25 | Chọn và đánh giá model theo tính trung thực và tài nguyên | Twin đồng bộ, độ trung thực, dự báo và điều khiển vòng kín |
| S3-016 | §4.4 p.25 | Độ phức tạp edge-cloud, dị thể và nhiều miền | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-016 | §4.5 p.26 | Triển khai NDT khi đặt, cập nhật và duy trì các thành phần phân tán | Interoperability, dị thể, phối hợp controller  |
| S3-016 | §5.1–5.5 pp.26–28 | Compute/communication, microservices, virtualization, orchestration và energy-aware provisioning | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-017 | §XII.A–B p.40 | Lỗ hổng an ninh và rò rỉ riêng tư qua NDT | Privacy, bảo mật, toàn vẹn và isolation |
| S3-017 | §XII.C,E p.41 | Chi phí và khả năng mở rộng sang mạng thực | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-017 | §XII.D p.41 | Tương tác hai chiều thời gian thực giữa mạng và twin | Twin đồng bộ, độ trung thực, dự báo và điều khiển vòng kín |
| S3-017 | §XII.F p.41 | Triển khai blockchain hữu hiệu trong NDT | Triển khai blockchain trong NDT |
| S3-017 | §XIII.A–B p.41 | Dữ liệu twin nhất quán/chính xác và dự đoán mobility | Twin đồng bộ, độ trung thực, dự báo và điều khiển vòng kín |
| S3-017 | §XIII.C p.42 | Truy cập NDT quy mô lớn và hỗ trợ diện rộng | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-018 | §7.1–7.2 pp.17–18 | An ninh, riêng tư và hệ quả xã hội/đạo đức | Privacy, bảo mật, toàn vẹn và isolation |
| S3-018 | §7.3 và §8.3 pp.18,20 | Tương tác liên hệ, API chuẩn, chuẩn hóa và composability | Interoperability, dị thể, phối hợp controller  |
| S3-018 | §7.4 p.18 | Khả năng mở rộng và độ phức tạp | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-018 | §7.5 p.18 | Thuộc tính real-time và cập nhật đủ nhanh | Twin đồng bộ, độ trung thực, dự báo và điều khiển vòng kín |
| S3-018 | §7.6–7.7 p.18 | Điều kiện triển khai và hiệu quả quản lý tài nguyên | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-018 | §7.8–7.9 pp.19–20 | Data coherence, hiệu chỉnh model, hành lang truy cập dữ liệu chất lượng; dataverse §8.4 | Twin đồng bộ, độ trung thực, dự báo và điều khiển vòng kín |
| S3-019 | §6.1 p.21 | Partition task có quan hệ phụ thuộc | Partition, feature/compression, early exit và trade-off chất lượng |
| S3-019 | §6.2 p.21 | Offload theo sự kiện và ra quyết định dưới hạn mức | Thích nghi tải, kênh, nội dung hoặc điều kiện dịch vụ |
| S3-019 | §6.3 p.21 | Kiến trúc compute dị thể | Interoperability, dị thể, phối hợp controller  |
| S3-019 | §6.4 p.21 | Độ tin cậy cao từ mô hình/chính sách offload | Reliability, resilience và suy giảm có kiểm soát |
| S3-019 | §6.5 p.22 | Tính toàn vẹn và quyền riêng tư trong offload | Privacy, bảo mật, toàn vẹn và isolation |
| S3-019 | §6.6 p.22 | Thích ứng môi trường động | Thích nghi tải, kênh, nội dung hoặc điều kiện dịch vụ |
| S3-019 | §6.7 p.22 | Giải thích quyết định DRL | Khả năng giải thích, kiểm chứng hoặc giải thích lý thuyết |
| S3-020 | §7.2(1),(5),(12),(13), pp.17–19 | Quản lý tài nguyên, lập lịch/triển khai task, tối ưu và đặt service | Điều phối truyền thông và edge compute theo latency/chất lượng |
| S3-020 | §7.2(2),(4),(14), pp.17–19 | Tải stochastic, mobility và nhận biết môi trường thời gian thực | Thích nghi tải, kênh, nội dung hoặc điều kiện dịch vụ |
| S3-020 | §7.2(3), p.17 | An ninh, riêng tư trong giao tiếp và offload | Privacy, bảo mật, toàn vẹn và isolation |
| S3-020 | §7.2(6),(8), p.18 | Interoperability và tích hợp ML trong môi trường dị thể | Interoperability, dị thể, phối hợp controller  |
| S3-020 | §7.2(7), p.18 | Offload ở mạng kết nối quy mô lớn | Khả năng mở rộng nhiều UE, stream, node hoặc model |
| S3-020 | §7.2(9), p.18 | Kinh tế và cơ chế định giá | Định giá và kinh tế offload |
| S3-020 | §7.2(10), p.18 | Năng lượng và offload xanh | Giảm năng lượng UE/GPU, RAN power saving |
| S3-020 | §7.2(11), p.19 | Tự trị MEC khi mất kết nối với trung tâm | Reliability, resilience và suy giảm có kiểm soát |
