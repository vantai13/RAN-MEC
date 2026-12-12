# S2 · Các hướng tích hợp cho video inference trên wireless edge

Doan Van Tai · 11/12/2026 · Phân tích tài liệu có hỗ trợ AI theo brief S2.

Phạm vi gồm công trình 2023–2026 có đóng góp chính về digital twin, AI-RAN, LLM serving, LLM control, reinforcement learning, world model hoặc semantic communication. [Bảng chuyển S1](HANDOFF_TO_S1.csv) ghi 7 công trình tập trung trực tiếp vào bài toán lõi. Các trị số bên dưới là kết quả do tác giả từng bài công bố, với các baseline và thiết lập riêng. S2 đối chiếu tài liệu và tính lại số đếm từ [bảng bằng chứng](TABLE.md).

## 1. Mức bằng chứng theo hướng

| Strand | Screened | Kept | Measured-system | Simulation | Vision-position | AI-T ngoài survey | Survey AI-T |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DT | 176 | 10 | 6 (S2-001, S2-004, S2-005, S2-008, S2-009, S2-010) | 3 (S2-002, S2-006, S2-007) | 1 (S2-003) | 8 | S2-003 |
| AIRAN | 178 | 10 | 7 (S2-011, S2-012, S2-061, S2-015, S2-016, S2-017, S2-018) | 2 (S2-014, S2-019) | 1 (S2-013) | 7 | S2-012 |
| LLMSERVE | 173 | 9 | 4 (S2-023, S2-025, S2-026, S2-027) | 4 (S2-021, S2-022, S2-024, S2-028) | 1 (S2-020) | 8 | S2-020 |
| LLMCTRL | 189 | 8 | 6 (S2-030, S2-032, S2-033, S2-034, S2-035, S2-036) | 1 (S2-031) | 1 (S2-029) | 7 | S2-029 |
| RL | 148 | 9 | 3 (S2-038, S2-044, S2-045) | 5 (S2-037, S2-040, S2-041, S2-042, S2-043) | 1 (S2-039) | 8 | S2-039 |
| WM | 174 | 7 | 0 | 6 (S2-046, S2-047, S2-049, S2-050, S2-051, S2-052) | 1 (S2-048) | 6 | S2-048 |
| SEM | 227 | 8 | 4 (S2-054, S2-055, S2-059, S2-060) | 3 (S2-056, S2-057, S2-058) | 1 (S2-053) | 7 | S2-053 |
| **Tổng** | 1265 | 61 | 30 | 24 | 7 | 51 | 7 |

`measured-system` gồm prototype, hệ thống, demo hoặc pipeline chạy thật có phép đo liên quan đến tích hợp. Cột đo bao gồm 3 bài ở mức AI-A (S2-001, S2-011, S2-061). Phân loại I6 của ba bài này dựa trên mô tả và kết quả tác giả công bố ở abstract, nên có 27 hàng đo đã đối chiếu toàn văn theo mục. `simulation` gồm simulator, trace replay để đánh giá policy counterfactual và simulator hiệu chỉnh bằng phép đo GPU. `vision-position` gồm tổng quan và đề xuất kiến trúc. Tổng quan S2-012 được xếp vào cột đo vì có PoC. Mỗi hướng đạt tối thiểu 5 bài AI-T ngoài một survey AI-T. Tổng số sàng lọc cộng theo hướng, nên một nhan đề có thể xuất hiện ở nhiều hướng. Số đếm mô tả tập tài liệu đã kiểm.

## 2. Công trình mạnh nhất, khả năng và chi phí

| Strand | Công trình và bằng chứng | Chi phí và điều kiện |
| --- | --- | --- |
| DT | **3 hệ thống**. Colosseum S2-004 thử xApp bằng SDR-in-the-loop (§VII). TraceTwin S2-008 ánh xạ trace tải thương mại vào testbed rồi đo xác suất delay ≤ 15 ms từ **0,959 đến 0,974** cho bốn cấu hình PRB của profile AR smart factory (§§3–5, Bảng 4). OpenTwin S2-010 hiệu chỉnh từ KPM và kiểm hành động xApp trước khi áp dụng (§IX). | S2-004 cần hiệu chỉnh RF và dựng topology (§§VII–X). S2-008 dùng profile tạo từ downlink và SLO proxy. S2-010 nêu chi phí chạy lại mô phỏng so với ngân sách near-RT (§§I, IX). |
| AIRAN | **4 hệ thống**. Beaver S2-016 đo trên Aerial/H200 với hai trace Madrid và O-RAN TRACTOR tái tạo tải cho 16 cell. p99.9 UL L1 là **1,467 và 1,426 ms** với deadline **1,5 ms**, giữ **74% và 73%** throughput Llama-3.3-70B so với throughput không giới hạn (§6.2, Hình 11). Eunoia S2-017 chạy TimelyLLM với Llama 70B và 4 UE OTA trong một cell. Phần đa cell giả lập đến 27 cell và đo overhead điều phối **< 27 µs** (§4.2, Bảng 2). ScaleRAN S2-018 đo đồng tenant LDPC, YOLO và LLM (§§4–6). AoRA S2-061 đưa inference vào trạm 5G. Abstract SIGCOMM báo transport latency giảm **hơn 30% so với MEC** và **70% so với cloud**. | S2-016 đo can nhiễu HBM ngay khi chia SM (§3). S2-018 cần phân vùng tạo trước và profile thời gian giải mã (§4). Yếu tố quyết định ở AoRA là bỏ chặng vận chuyển. Thiết lập, chi phí inference, cách cô lập accelerator và chia GPU với PHY chưa xác nhận từ toàn văn. [Abstract SIGCOMM](https://conferences.sigcomm.org/sigcomm/2025/program/papers-info/) |
| LLMSERVE | **4 hệ thống**. EdgeLoRA S2-025 điều phối nhiều adapter trên thiết bị có unified memory (§§3–4). EdgeShard S2-026 chọn thiết bị và điểm chia với latency Llama2-13B giảm **28,8%** so với Cloud-Edge-Opt ở một cấu hình (§V). CE-CoLLM S2-023 giảm từ **112.128 xuống 956,62 KB/yêu cầu** trên Alpaca so với cách chia lớp thông thường (§IV, Bảng II). S2-027 tách phần trễ theo stage, dùng compute thật và traffic shaping (§§III–IV). | S2-025 phụ thuộc locality, bộ nhớ và chi phí tải adapter. S2-026 đo trên router/switch điều chỉnh băng thông. S2-023 phụ thuộc confidence và tỷ lệ thoát sớm. Các setup này chưa đo queue của video encoder và uplink chung nhiều máy quay. |
| LLMCTRL | **3 hệ thống**. AgentRAN S2-030 chuyển intent thành hành động UL trên OTA và có thử mobility qua channel emulator (§IV). S2-035 dùng LLM để tạo bộ phân loại LightGBM, đo accuracy **97,7%** so với **84%** của luật ngưỡng tế bào và suy luận nhanh hơn direct LLM khoảng **384×** (§V, Bảng II). Confucius S2-032 báo xử lý intent trên mạng production (§§7–9). | S2-035 đo **384 ms** cho orchestration warm với Llama-3.1-8B, còn classifier thực thi ở mức dưới 1 ms (§V). S2-030 ghi suy giảm mục tiêu MTC tạm thời khi đổi ưu tiên (§IV). Chi phí sinh và kiểm hành động nằm ở đường điều khiển. |
| RL | **3 hệ thống**. PandORA S2-038 đo trade-off giữa các slice khi chạy đồng thời (§§5–7). OpenRAN Gym S2-044 chuyển xApp từ Colosseum sang Arena và POWDER, đo throughput và giao tiếp (§§4–5). REAL S2-045 chạy SAC online với srsRAN/OSC RIC qua ZeroMQ (§§III–V). | S2-044 đối chiếu trên các testbed với cấu hình radio đã biết. S2-045 dùng đường RF ảo và workload tập trung vào RAN. Các phép đo này chưa lượng hóa chi phí thu mẫu và exploration khi đồng thời chia GPU cho vision. |
| WM | **0 hệ thống vòng kín đã đo**, có **3 đánh giá offline dùng dữ liệu thực**. Mobile Network Control S2-049 dùng dữ liệu sáu tháng từ **150 sector** (§VI). S2-051 kiểm chọn vị trí lấy mẫu trên bộ RSSI indoor (§V). StarWorld S2-052 báo giảm **76%** sai số dự đoán tác động của đổi ABR lên QoE trong replay trace Starlink (§VI). | S2-049 dùng thời lượng ngủ làm proxy năng lượng (§§V–VI). S2-051 cần tập đo và bản đồ từ nơi khảo sát. S2-052 replay trên network future đo ở phía người dùng (§VI). Chi phí rollout và chất lượng dự đoán phụ thuộc điều kiện thu dữ liệu. |
| SEM | **4 pipeline có phép đo**. RemoteSem S2-054 dùng **0,07 Mbps**, so với **0,93 Mbps H.264** và **0,58 Mbps H.265**, trong chế độ low latency (§III, Bảng I). Robots of Meaning S2-060 giảm payload từ **230.400 xuống 5.400 byte/frame** so với RGB 320×240 đầu vào (§III). GenSC S2-055 đưa nhiễu thu từ Wi-Fi 7 vào pipeline feature (§§II–IV). S2-059 đo compute cho motion-to-LLM và ước tính phần delay mạng (§V). | S2-054 báo semantic encoding chiếm phần lớn trễ. S2-060 dùng PSNR offline và chưa công bố mAP hoặc mission latency đa robot (§§III–IV). S2-059 phụ thuộc chi phí tách motion và băng thông giả định. Baseline RGB thô và codec low latency phản ánh hai loại so sánh khác nhau. |

## 3. Điểm yếu lặp lại và phạm vi áp dụng

| Strand | Số hàng minh họa | Điểm yếu và locator |
| --- | ---: | --- |
| DT | 3 | **Độ khớp và đồng bộ**. EdgeBlueprint S2-009 đo TCP throughput trên twin thấp hơn **49–60%** và tail RTT hẹp hơn so với Wi-Fi vật lý (§VIII). S2-010 tách kiểm thử xApp khỏi mức giảm sai số KPM **18,9% xuống 10,3%** ở nhánh mô phỏng (§IX-A). S2-006 đưa chi phí cập nhật bản sao vào mô hình và giả lập delay liên nút (§§III, VI). |
| AIRAN | 3 | **Cô lập và cấu hình lại**. S2-016 ghi ảnh hưởng HBM với co-tenant (§3). YinYangRAN S2-015 đo cấu hình lại MIG **6,9 s** so với cấp lại SM qua MPS **0,266 s** trong setup của bài (§III-D, Hình 7). S2-018 dựa vào profile và các phân vùng tạo trước (§4). Quan sát từ setup là deadline L1 và thời gian decode chưa đủ để suy frame SLO. |
| LLMSERVE | 3 | **Phụ thuộc mô hình tải và đường truyền**. S2-025 sinh arrival theo Gamma và mức phổ biến adapter theo power law (§4). S2-027 tái tạo mạng bằng traffic shaping (§III). S2-024 mô hình hóa placement và truyền giữa các node (§5). Các thiết lập này giới hạn khả năng suy sang contention UL giữa thiết bị thật. |
| LLMCTRL | 3 | **Độ trễ và chi phí bảo đảm hành động**. ORCA S2-031 đo một lượt FIR khoảng **33 s** (§III). Aether S2-036 ghi **55%** runtime thử nghiệm là LLM calls (§IX). S2-030 cho thấy hành động đổi ưu tiên có ảnh hưởng tạm thời đến MTC (§IV). Khả năng chạy theo frame đòi hỏi đánh giá riêng cho từng đường thực thi. |
| RL | 3 | **Khả năng chuyển môi trường**. S2-043 giả định băng tần trực giao cố định theo server (§II). S2-037 thay số server và CPU trong cùng họ simulator (§5). S2-041 nối RIC thật với radio ns-3 (§§III–IV). Các đối chiếu này kiểm một phần dịch chuyển phân phối, còn shared GPU và handover thực chưa được đo cùng lúc. |
| WM | 3 | **Sai lệch rollout ngoài miền**. S2-046 giả định topology và cấu trúc nhân quả (§§III, V). S2-047 thay số làn và phân bố trong cùng mô hình V2X (§V). S2-051 đánh giá action trên tập RSSI đã thu (§V). Nguồn cần để xác nhận hiệu quả khi chuyển site hoặc khi workload vision đổi vẫn chưa có trong các thiết lập này. |
| SEM | 3 | **Đánh đổi payload, trễ và chất lượng**. S2-054 đo chi phí encoding (§III). S2-056 tại nén 10× báo PSNR toàn ảnh **27,01 dB**, so với **28,45 dB** của JPEG, cùng cải thiện ở vùng quan tâm (§V). S2-058 đo accuracy theo bit với selective retransmission và feedback (§VI, Bảng II–III). Tải cạnh tranh và trễ compute phía nhận cần được đo cùng chỉ số chất lượng tác vụ. |

## 4. Các cặp công nghệ đi cùng nhau

| Cặp trong một hệ thống hoặc đề xuất | Đo | Simulation | Vision/tổng quan | Phép thử hoặc phạm vi |
| --- | --- | --- | --- | --- |
| DT + RAN/xApp | 3 (S2-004, S2-008, S2-010) | 0 | 0 | Thử policy điều khiển RAN hoặc cấu hình tài nguyên trên twin. |
| DT + RL | 1 (S2-004) | 1 (S2-040) | 0 | Colosseum thử DRL slicing (§VII). KubeRL dùng Eclipse Ditto làm workload trong gym (§§IV–VI). Bài DT + MARL DOI `10.1109/TMC.2025.3628502` còn chờ toàn văn. |
| AI-RAN chia GPU + LLM serving | 4 (S2-012, S2-016, S2-017, S2-018) | 1 (S2-019) | 0 | Đo L1 và tải LLM đồng thời. Phép đo ở S2-016 và S2-017 lần lượt dùng replay có compute thật và có thêm ca OTA. |
| AI-RAN chia GPU + vision model | 1 (S2-018) | 0 | 0 | YOLO đồng tenant (§§4–6). S2-061 chưa xác nhận setup chia cùng GPU từ abstract. |
| AI-RAN chia GPU + RL | 0 | 1 (S2-014) | 0 | CAORA dùng SAC để cấp MIG mô phỏng (§§IV–VII). |
| RAN/xApp + RL | 4 (S2-004, S2-038, S2-044, S2-045) | 3 (S2-014, S2-041, S2-042) | 0 | Bằng chứng đo đến từ các vòng điều khiển RAN. |
| RAN/xApp + LLM sinh hoặc chọn hành động | 2 (S2-030, S2-035) | 1 (S2-031) | 0 | S2-035 đo classifier do LLM tạo trên fast path (§V). |
| DT + LLM controller/validator | 1 (S2-036) | 0 | 0 | Prototype dùng twin để đánh giá thay đổi cấu hình ISP (§§IV–IX). |
| WM + RL | 0 | 4 (S2-046, S2-047, S2-050, S2-022) | 0 | AdaptiveLayer dùng surrogate reward. Ba công trình còn lại mô hình hóa động lực wireless. |
| LLMSERVE + RL hoặc reward model | 0 | 1 (S2-022) | 0 | PPO chọn điểm chia mô hình trên fading model (§§III–V). |
| SEM + LLM inference | 1 (S2-059) | 0 | 0 | Đo codec và suy luận, dùng mô hình bandwidth cho đường truyền. |
| WM + LLM/agent điều phối edge phân tán | 0 | 0 | 1 (S2-048) | Kiến trúc edge general intelligence, thách thức phối hợp rollout (§V-C). |
| AI-RAN + DT/XR dùng hạ tầng hội tụ | 0 | 0 | 1 (S2-013) | Blueprint dẫn kết quả từ nhiều nguồn (§§3–5). Cấu hình đo tích hợp PHY, radio và ứng dụng XR/twin chưa xác nhận. |

Mỗi cặp đếm các hàng có bằng chứng cho cả hai thành phần trong phạm vi nêu. Một hàng có thể xuất hiện ở nhiều cặp. `O-RAN-xApp-rApp` nhận diện đường điều khiển O-RAN, còn `AI-RAN-GPU-share` yêu cầu vRAN và AI dùng cùng GPU. Qua các lượt tìm AIRAN Q202, Q209 và lookup AoRA Q240–Q247, S2 chưa thấy phép đo hội đủ tranh chấp uplink giữa nhiều máy quay, tranh chấp GPU với vRAN L1 và frame deadline gắn với chất lượng ứng dụng. Các hàng gần nhất là S2-016, S2-017, S2-018 và S2-061.

## 5. Thách thức mở từ 7 survey

| Strand | Survey AI-T và thách thức | Hệ thống liên quan và phần đã xử lý |
| --- | --- | --- |
| DT | S2-003, §§7–8, tr. 31–34. Tương tác liên domain, tái sử dụng mô hình và chi phí cập nhật state. | **3 hàng**. S2-010 hiệu chỉnh KPM trong một setup, S2-009 đo chênh lệch physical–twin, S2-008 dựng tải từ trace. Đồng bộ vòng kín qua nhiều O-Cloud và fidelity ở vision deadline còn mở. |
| AIRAN | S2-012, §VI, tr. 6. Orchestration, khả năng tương tác giữa nhà cung cấp và chuẩn hóa quản trị tài nguyên. | **3 hàng**. S2-016, S2-017 và S2-018 đo tranh chấp GPU trong các cấu hình đã chọn. Phần orchestration rộng hơn vẫn phụ thuộc GPU/runtime và độ phủ workload. |
| LLMSERVE | S2-020, §5, tr. 12. Trade-off chính xác–tốc độ khi speculative decoding, giới hạn parallelism, communication và dị chủng thiết bị. | **4 hàng**. S2-026 chạm tới dị chủng và băng thông, S2-025 chạm tới memory, S2-028 và S2-027 kiểm chi phí speculation hoặc phối hợp qua simulator và testbed tương ứng. Video nhiều tenant với jitter wireless vẫn thiếu đo trực tiếp. |
| LLMCTRL | S2-029, §VIII-A/B, tr. 43–47. Latency, compute, semantic correctness, explainability và chuẩn đánh giá. | **4 hàng**. S2-035 rút ngắn fast path, S2-034 và S2-033 kiểm output bằng benchmark, S2-036 thử xác thực thay đổi mạng. Tính tương thích đa nhà mạng và độ bao phủ hành động còn giới hạn. |
| RL | S2-039, §6, tr. 21–23. Transfer, động lực chưa biết, khả năng giải thích và safe offloading. | **3 hàng**. S2-042 kiểm constraint mô phỏng, S2-044 thử chuyển nền tảng, S2-037 đổi tham số ngoài cấu hình train. Safe RL trên joint radio và GPU với vision thật chưa được xác nhận. |
| WM | S2-048, §V-C, tr. 19–21. Safety, long-tail generalization, chi phí rollout và phối hợp nhiều agent. | **3 hàng**. S2-049 tách prediction và đánh giá policy counterfactual, S2-052 thêm trust gate, S2-051 kiểm ít mẫu trên dữ liệu thu. Calibration ngoài site ban đầu hoặc khi tải đổi còn thiếu kiểm chứng. |
| SEM | S2-053, §§V–VII, tr. 14–20. Semantic quantization theo ngữ cảnh, đồng bộ tri thức giữa encoder/decoder và thích nghi kênh cho nhiều tác vụ. | **4 hàng**. S2-056 thêm vùng object, S2-058 phối hợp feature, S2-059 và S2-060 minh họa pipeline ứng dụng. Còn thiếu đối chiếu cùng task, tải, deadline và codec mạnh. |

## 6. Kiểm tra claim theo thiết lập đánh giá

Trong **24 hàng `simulation`**, các điều kiện dưới đây giới hạn phạm vi claim. Chúng gồm cả replay từ trace thật và mô phỏng dựa trên profile GPU.

| Strand | Số hàng | Claim và điều kiện của phép thử |
| --- | ---: | --- |
| DT | 3 | S2-002 dùng profile vision từ camera làm input cho mô phỏng placement (§VI). S2-006 tăng số truy vấn được phục vụ dưới mô hình delay liên nút và mobility (§VI). S2-007 báo gain ở một số KVI trong môi trường mô hình hóa, với một ca JDM throughput thấp hơn khoảng 5% (§6, Hình 3). |
| AIRAN | 2 | S2-014 báo đáp ứng **98,3%** nhu cầu RAN dưới profile MIG và burst tổng hợp (§VII). S2-019 dùng hàm tốc độ dịch vụ, phân phối nhu cầu và chance constraint để so vi phạm RAN (§§V–VI). Cả hai đưa ra kết quả từ mô hình orchestration, chưa có phép đo tail kernel đồng tenant. |
| LLMSERVE | 4 | S2-021 mô hình hóa distortion và tài nguyên để chọn pruning, radio và CPU (§VI). S2-022 dùng fading Nakagami-m, surrogate reward và có ca tương đương A2C/DQN (§§IV–V). S2-024 đặt encoder bằng mô hình node/link, 20 lặp mỗi scenario (§5). S2-028 báo sai số mô hình prefill **7,4%**, decode **5,2%** và có xu hướng ước lượng thiếu do bỏ NCCL (§5.1). Gain goodput đến từ DSD-Sim. |
| LLMCTRL | 1 | S2-031 giảm tối đa **60,7%** cosine error của feature importance trong thiết lập mô phỏng (§IV). FIR khoảng **33 s** (§III). Phạm vi claim là diễn giải xung đột xApp theo KPI. |
| RL | 5 | S2-037 đổi số server/CPU trong cùng họ simulator (§5). S2-040 dùng latency liên cluster làm tham số gym và so delay/rejection (§§IV–VI). S2-041 dùng RIC thật, gNB/UE và kênh ns-3 (§§III–V). S2-042 báo giảm **50%** số vi phạm SLA và dùng thêm **9%** tài nguyên ở large-scale slicing dùng dữ liệu ns-3 (§VI-C, Hình 5). Abstract diễn đạt 50% theo SLA satisfaction. Báo cáo dùng cách mô tả đại lượng trong phần thí nghiệm. S2-043 giả định băng tần cố định theo server (§II, §V). |
| WM | 6 | S2-046 giảm **58%** tương tác huấn luyện với đồ thị nhân quả giả định (§§III–V). S2-047 đổi số làn trong mô hình V2X với blockage giả lập (§V). S2-050 so sample efficiency trên ba mô hình tác vụ wireless (§IV). S2-049 suy counterfactual ngủ cell từ log và dùng thời lượng ngủ làm proxy (§§V–VI). S2-051 replay trên tập đo RSSI indoor có sẵn (§V). S2-052 đánh giá tác động đổi ABR bằng trace replay phía người dùng (§VI). |
| SEM | 3 | S2-056 dùng dataset stereo và kênh AWGN (§V). S2-057 báo nén **104×** với accuracy từ **73,3% xuống 68,1%** ở một cấu hình benchmark (§IV). S2-058 báo **87,61%** so với **86,37%** của baseline tốt nhất ở cột ít bit nhất của object recognition, dưới feature budget và feedback của bài (§VI, Bảng II). |

Hai claim cần thêm thông tin để đặt đúng phạm vi. Kiến trúc hội tụ S2-013 dẫn các trị số độ trễ, SINR và chi phí từ nhiều thiết lập (§5, Bảng 1). AoRA S2-061 có kết quả transport latency tại abstract, còn so sánh latency end-to-end và điều kiện cạnh tranh GPU cần đọc toàn văn. [Abstract và hồ sơ KAIST](https://pure.kaist.ac.kr/en/publications/aora-ai-on-ran-for-backhaul-free-edge-inference/)

[Nhật ký sàng lọc](SEARCH_LOG.md) ghi lượt dừng do hết credits, lỗi MCP/HTTP và truy vấn dừng từng hướng. [Danh sách cần toàn văn](PAYWALLED.md) ghi 7 DOI, gồm 3 bài giữ ở AI-A và 4 ứng viên ngoài bảng. Các bài đo dùng workload, baseline và cách đo khác nhau nên báo cáo giữ nguyên đơn vị, điều kiện và chỉ tiêu từng bài. Khảo sát chưa xác nhận độ tin cậy thống kê chung giữa các bài. S2 không chạy lại testbed hay mô phỏng của nguồn.
