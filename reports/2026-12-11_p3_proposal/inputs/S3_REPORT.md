# S3 · Xu hướng, thách thức, tiêu chuẩn và artifact

**Người phụ trách Doan Van Tai** · 11/12/2026 · Bằng chứng do Codex tổng hợp theo brief S3.

Corpus có **76 hàng nguồn**. Trong đó **20 survey**, **17/20 đã phản biện**, và **15 tài liệu tiêu chuẩn hoặc công nghiệp**. Từ 20 survey trích **95 mục thách thức**, gộp thành **17 nhóm**, trong đó **14 nhóm được ít nhất hai survey nêu**. Các số đếm mô tả corpus đã tìm và mã hóa. [Bảng nguồn](TABLE.md) · [Thách thức và locators](CHALLENGES.md)

## 1. Hướng hoạt động trong 2024–2026

Đây là số title DBLP khớp regex theo năm được DBLP gán. Số trong ngoặc là lượt khớp của venue trong giai đoạn 2024–2026.

| Hướng | 2024 | 2025 | 2026 | Venue trong dữ liệu 2024–2026 | Diễn biến |
| --- | ---: | ---: | ---: | --- | --- |
| Edge inference / serving | 40 | 52 | 65 | TMC (80), INFOCOM (26), MobiSys (11) | Số thô tăng; tỷ lệ ở nhóm venue chung gần ổn định giữa 2025 và 2026. |
| Semantic / task-oriented communication | 13 | 35 | 40 | TMC (39), JSAC (38), INFOCOM (7) | Tăng mạnh sau 2024, tỷ lệ 2026 hạ so với 2025. |
| LLM/VLM trên thiết bị hoặc edge | 7 | 23 | 50 | INFOCOM (20), TMC (19), MobiCom (9), MobiSys (8) | Cùng nhóm venue, tăng từ 1,28 lên 14,79 title trên 1.000 records. |
| Video analytics | 21 | 34 | 18 | TMC (31), INFOCOM (10), ToN (7), MobiSys (5) | Đỉnh 2025, giảm năm 2026 cả ở nhóm venue chung. |
| Network/edge digital twin | 13 | 15 | 27 | TMC (31), JSAC (11), INFOCOM (6) | Tăng 2024–2026. Bảng cả sáu năm có đỉnh 36 vào 2023. |
| Split computing | 7 | 12 | 15 | TMC (22), SEC (3), INFOCOM (3) | Tăng từ nền thấp trong nhóm venue chung. |
| XR offloading/rendering | 6 | 10 | 5 | TMC (12), MobiSys (2), ATC (1), ToN (1), JSAC (1) | Đỉnh 2025 với số nhỏ. Workshop MobiCom tiếp tục có XR trong 2026. |
| AI-RAN hoặc vRAN có GPU | 0 | 1 | 4 | SIGCOMM (1), INFOCOM (4) | Số title còn thấp, có thêm tín hiệu qua workshop và prototype. |

DBLP trả **16.060 records thô**, có **14.138 records đủ điều kiện**, **693 lượt khớp** và **613 records duy nhất khớp ít nhất một chủ đề**. Chủ đề thứ chín, world model, có **1 title**. So sánh tỷ lệ dùng 12 venue có dữ liệu cả ba năm. DBLP SPARQL còn trống 2026 ở MobiCom, HotNets, SEC và stream ATC; MobiCom, SEC và ACM SIGOPS ATC có chương trình 2026 chính thức. Một số bài chuyên ngành không dùng cụm từ trong title, một số record cùng nhãn venue là demo, và một title có thể khớp nhiều nhóm. [Regex, độ phủ và bảng 2021–2026](TREND.md) · [Từng title và DBLP key](TREND_MATCHES.csv) · [Bảng theo venue](TREND_BY_VENUE.csv)

S3-051 (NSDI), S3-052 (MobiSys) và S3-053 (MobiSys) cho thấy RAN–MEC, scheduling và AR latency/accuracy đã có prototype. Các chương trình CFP-11–15 đưa XR, Open/AI RAN và mobile foundation models vào MobiCom. CFP-03–08 tại MobiSys trải từ edge systems đến on-device GenAI, wearable XR và orchestration. CFP-01–02 ở SIGCOMM và CFP-09–10 ở INFOCOM cho thấy quan tâm từ networking. [Bảng nguồn](TABLE.md) · [15 workshop/CFP, chủ đề và nguồn chính thức](WORKSHOPS.md)

## 2. Thách thức được nhiều survey nêu

| Challenge group | Surveys | Phạm vi đã xác nhận |
| --- | ---: | --- |
| Phối hợp radio–compute theo latency và chất lượng | 11 | S3-051/S3-052 đo RAN và compute cùng workload. S3-058 kiểm PDU-set trong mô phỏng RAN DL. |
| Mở rộng về UE, stream, node hoặc model | 10 | S3-010 [196] dẫn EdgeShard; S3-056 §V đo cụm Jetson/cloud. S3-053 §6 đo capacity AR dưới accuracy SLA. |
| Privacy, bảo mật và isolation | 10 | S3-009 §5.1 và S3-010 §7 nêu cơ chế/yêu cầu. Chưa thấy phép đo bảo mật xuyên tầng cùng latency và accuracy trên UL video nhiều UE. |
| Interoperability và controller coordination | 8 | PACIFISTA S3-057 §IX, có trong danh mục của S3-013, đo xung đột xApp. Chưa xác nhận interoperability nhiều vendor cho toàn bộ đường deadline UL–GPU. |
| Thích nghi với tải, kênh hoặc nội dung | 7 | CE-CoLLM S3-054 trong S3-011 [84] đo thích nghi text. S3-051 §7.3 và S3-052 §7 đo latency RAN–MEC. |
| Benchmark, testbed và dữ liệu tái lập | 5 | S3-051, S3-075, S3-086 và S3-096 có từng phần. Chưa thấy dataset đã kiểm có cả UL nhiều UE, GPU queue và nhãn chất lượng. |
| Giải thích, kiểm chứng hoặc căn cứ lý thuyết | 5 | S3-004 §7.1, S3-019 §6.7 và S3-015 §VII nêu trực tiếp. Chưa thấy phép đo explainability của joint RAN–GPU policy. |
| Split/compression/early exit | 5 | S3-011 [81], [84] dẫn S3-056 và S3-054. Có phép đo split/early-exit cho text thiết bị–edge–cloud. |
| Twin, fidelity, đồng bộ và dự báo | 5 | S3-075 và S3-093 có replay/emulation. Chưa xác nhận closed-loop twin dùng deadline và accuracy chung cho UL–GPU. |
| Năng lượng | 4 | S3-006 mô phỏng XR power saving. S3-043 §6.2 đo công suất RAN; chưa xác nhận đo đồng thời UE, RAN và GPU với quality target video. |
| Phối hợp camera hoặc nhiều model/đa phương thức | 4 | S3-009 §5.2 và S3-010 §7 nêu thách thức. S3-053 đo AR, S3-096 có nhãn video QA. Chưa xác nhận phép đo đồng bộ UL–GPU cho multimodal pipeline cùng lúc. |
| Ứng dụng mới và tương tác người dùng | 3 | S3-053 và S3-059 đo các tác vụ AR hoặc rendering riêng. |
| Thực thi, decoding, bộ nhớ/KV | 3 | S3-056 đo text inference; S3-094 cung cấp profile và simulator. |
| Reliability và suy giảm khi lỗi | 3 | S3-003 §6 và S3-019 §6.4 đặt vấn đề. Chưa thấy đo fault recovery đạt đồng thời deadline và accuracy cho pipeline S3. |

Mỗi survey được đếm một lần trong mỗi nhóm. Liên kết trích dẫn kiểm được gồm EdgeShard (S3-010 [196], S3-011 [81]), CE-CoLLM (S3-011 [84], S3-009 References) và PACIFISTA (S3-013 References). SMEC, ARMA và Eunoia là kiểm tra bổ sung từ ngoài các danh mục đó. Nhận định “chưa thấy” giới hạn ở nguồn đã rà. [Danh sách từng mục và kiểm tra references](CHALLENGES.md) · [Nhật ký backward](SEARCH_LOG.md)

**Mốc đo hệ thống.** Với AR tải động trên testbed srsRAN của bài SMEC, tỷ lệ request đạt latency SLO là **91,2%** với SMEC, **59,3%** với Default, **60,4%** với Tutti và **16,4%** với ARMA. Đây là số bài báo công bố trong cùng kịch bản. S3 chưa chạy lại các phép đo này. [S3-051 §7.1, §7.3, Figs. 13–16](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao)

## 3. Tiêu chuẩn và phần sử dụng trong hệ thống

| Tính năng | Version và capability | Mức sử dụng kiểm được |
| --- | --- | --- |
| PDU sets, PSDB, PSER và discard | TS 23.501 §5.7.7, §5.37.5 (S3-031) và TS 38.300 §16.15 (S3-032). PSDB áp giữa UE–UPF theo chiều; xử lý và discard theo cấu hình. | S3-058 dùng deadline PDU set trong mô phỏng DL. S3-051 và S3-052 dùng BSR hoặc ước lượng latency app. Chưa xác nhận đường nối normative PDU-set handling đến GPU scheduler ở hai bài này. |
| Delay Status Report (DSR) | TS 38.321 §5.4.9, §6.1.3.72 (S3-033). MAC CE phản ánh dữ liệu UL có thời gian còn lại dưới ngưỡng; Rel-19 có multiple-entry. | S3-051 §4 dùng BSR/SR để ước lượng arrival. Cách đưa DSR vào remaining budget của GPU job chưa thấy ở prototype đã mã hóa. |
| ECN/L4S | TS 23.501 §5.37.3 và TS 38.300 §16.16 mô tả congestion exposure. | Có bài về split rendering với L4S trong PAYWALLED. S3-059 §III–V đo adaptation từ PHY. Chưa kiểm được việc dùng chung L4S, PDU-set và GPU admission trong cùng phép đo. |
| AI/ML NG-RAN và air interface | S3-032 §16.20, §22.1–22.4 và S3-034 §7.11, §7.13. TR 38.843 (S3-035) nghiên cứu CSI feedback, beam và positioning, Rel-19 đưa thêm mô tả normative trong TS và nghiên cứu mobility (S3-036). | S3-057/S3-060 có xApp/O-RAN. Chưa thấy phối hợp các hook AI/ML NR với per-frame GPU scheduler của video UL trong các hàng đã code. |
| Rel-20 6G compute và XR | TR 22.870 §6.18, §6.24–25, §6.33–34, §9.3–4, §9.15 và §12 (S3-037) khảo sát QoS exposure, distributed AI compute/inference và XR rendering. TR 38.914 §§4–5 (S3-038) nêu kịch bản/KPI radio. | Phạm vi **study**. Chưa xác nhận giao thức hay trace chuẩn cung cấp joint GPU–radio service theo các yêu cầu này. |
| O-RAN WG2 | S3-044 §4.1–4.8 cho policy/use cases; S3-045 §9.1, §10 và Annex A.6 đặc tả R1 cho A1 policy và AI/ML workflow. | S3-060 có xApp dự báo radio hỗ trợ MEC upscaling. Chưa xác nhận dùng R1 workflow để nối deadline job với GPU admission. |

**AI-RAN Alliance.** WG1 AI-for-RAN bao phủ AI receiver, CSI/beam và RAN management (S3-040). WG2 AI-and-RAN bàn hạ tầng hợp nhất và orchestration (S3-041, đọc được một phần), với bằng chứng co-location trong S3-014, S3-043, S3-055 và S3-061. WG3 AI-on-RAN tập trung vào ứng dụng AI mobile-native và dịch vụ phân tầng (S3-042). Báo cáo AITRAS có theo dõi compute/RAN khi **100 UE stream** (Fig. 11) và phép đo lab riêng **khoảng 500 W cho 20 cell** (§6.2). Eunoia §4 Fig. 4 so với static MPS trên private 5G và dùng multi-cell emulation ở phần đánh giá; workload AI là text/TimelyLLM. Các phép đo cho thấy co-location vận hành được trong điều kiện công bố. Chưa xác nhận accuracy video và per-UE deadlines khi cùng dùng GPU trong các kịch bản đó. [Bảng tiêu chuẩn, status và locator](STANDARDS.md) · [AITRAS](https://www.softbank.jp/en/corp/set/data/technology/research/topics/126/img/pdf/SoftBank_AI_RAN_Whitepaper_December2024.pdf) · [Eunoia](https://arxiv.org/abs/2610.15404)

## 4. Artifact cho multi-user UL và shared edge GPU

| Thành phần | Dữ liệu hoặc công cụ | Giới hạn ghép |
| --- | --- | --- |
| Tranh chấp UL nhiều người | S3-075 Colosseum twinning có cấu hình scheduler/PRB; S3-087 Simu5G hoặc S3-088 ns-3 NR/5G-LENA mô hình nhiều UE. S3-072/073 đối chiếu biến động UL/DL. | Dùng trace độc lập cần nêu giả định về tương quan giữa UE và phản ứng scheduler. |
| Timing radio theo gói | S3-077/099 EDAF–OAI cho UL timestamps và sequence, S3-086 CellReplay cho replay phụ thuộc workload. | GPU queue và job outcome cần thêm nguồn. |
| Nhãn video/AR | S3-079 BDD100K cho detection/tracking, S3-080 Objectron cho pose/3D bbox; S3-053 §6.2 cho workload AR; S3-076 cho packet arrivals XR. | Packet arrivals XR là traffic demand. Thời gian phục vụ qua UL cần trace hoặc mô hình radio riêng. |
| Service time GPU | S3-051 công khai workload, GPU contention và per-frame E2E/processing. S3-082/083 đối chiếu profile theo model/batch. S3-084/085 mô tả multi-tenant production load. | NVIDIA/MLPerf lệ thuộc SKU/cấu hình; Alibaba thiếu radio, frame ID và app deadlines. |
| LLM/VLM | S3-094 Vidur và S3-095 Azure cho serving; S3-096/097 cho video QA quality. | Cần video upload timeline, vision encoder profile, chất lượng theo request và stage timestamps. |
| Nguồn gần nhất với UL/GPU thực | S3-051 SMEC, S3-100 XGain UC1 theo video use case và S3-101 ULR-MC5G theo packet trên hai link thương mại. | Log SMEC có frame ID ứng dụng và probe UL/DL độc lập. XGain archive và CSV DataPort chưa được kiểm. |

Có thể thiết lập **trace-driven simulation hoặc lab emulation** mà không lấy thêm field data cho từng input. Các thành phần liên kết qua giả định và phải kiểm từng phần. Trong nguồn đã rà, chưa tìm được corpus công khai có khóa chung theo frame/request cho **UE/cell, thời điểm sinh frame, service hoặc grant UL, GPU queue/start/end, biến thể model/batch, nhãn chất lượng và các lượt chạy ghép cặp dưới nhiều policy**. Kiểm kê SMEC xác nhận có thể ghép một số log E2E–processing, còn probe UL/DL dùng chỉ mục riêng. Kết quả offline ghép các nguồn có thể kiểm độ nhạy. Khái quát hiệu quả ngoài thực địa cần bằng chứng tương ứng. [32 mục artifact](ARTIFACTS.md) · [Inventory và audit SMEC](../../2026-12-08_ranmec_lever/A_smec/inventory.md)

## Phạm vi xác minh

- **717 lượt ghi tiêu đề qua query** trên tám nhánh, có trùng giữa query. Nhật ký giữ mẫu số theo strand. Có 429 và 503 ở một số provider; dùng DBLP SPARQL, Crossref, OpenAlex khi có kết quả, và đối chiếu bibliography PDF. Các follow-up cuối đạt hai lượt khoảng 20 kết quả mỗi strand, không thêm survey vào tập giữ.
- VLM streaming ở edge được phủ qua tài liệu có mục multimodal (S3-003, S3-009, S3-010) và benchmark (S3-096–097). Chưa xác nhận một tập survey riêng đủ lớn cho VLM streaming nhiều người. WG2 Alliance mới kiểm được một phần toàn văn. Một số licence dataset chưa xác minh.
- Bốn stream DBLP còn trống 2026 và một số track khó phân biệt chỉ theo metadata. Không chạy experiment/simulation trong literature survey. Không có kết quả đo, seed hay cấu hình thí nghiệm mới do S3 tạo.

## Ba câu hỏi đọc lại

1. Khi giữ các venue có đủ cả ba năm gần nhất, hướng nào vẫn tăng cả về số title và tỷ lệ title trên 1.000 records?
2. PSDB và DSR cung cấp phần nào của thông tin deadline, và GPU scheduler còn thiếu phần nào?
3. Vì sao frame ID của SMEC chưa đủ để ghép probe UL/DL với một job GPU?

[Bảng CSV](table.csv) · [Nhật ký](SEARCH_LOG.md) · [Nguồn cần truy cập](PAYWALLED.md) · [Checksum](SHA256SUMS)
