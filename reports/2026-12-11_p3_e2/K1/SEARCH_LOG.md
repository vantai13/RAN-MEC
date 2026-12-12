# Nhật ký tìm nguồn K1 · 11/12/2026

**Người phụ trách** Doan Van Tai. **Thực hiện** Codex theo brief K1. Câu hỏi trước khi tìm và tiêu chí giữ bằng chứng có trong [CHOICES.md](CHOICES.md). Nhật ký có hai đơn vị đếm: hit hiển thị được sàng theo từng batch, và công trình duy nhất trong [sources.csv](sources.csv). Các mã nguồn giữ có thể xuất hiện trong nhiều batch.

## Thư viện và nguồn thu được

1. Đọc discovery REPORT §3/§5, kiểm luận điểm G1 trong `KNOWN.md` và audit R1 phần B, dùng L3 SOURCES và TABLE cùng hồ sơ SMEC/QCON để định hướng. Sàng **46/46** dòng inventory L3 theo title, venue, ID và vai trò. Dùng lại **20** bản PDF có nguồn công khai đã lưu trong các thư mục dự án: **14** từ L3, **3** từ thư viện đối chiếu khác (EdgeWarp, Chameleon, InferLine) và **3** chuẩn từ R5. EdgeWarp đọc để đối chiếu phạm vi và được ghi bản arXiv. Các nguồn không giữ thường thuộc DASH thuần DL, handover hay QoE không có metric/điều kiện khớp. L3 và G1 không dùng làm chứng cứ chính.
2. [Danh mục](sources.csv) có **43** công trình/tài liệu duy nhất, **37** PDF hợp lệ, **3** bài cần lấy full text qua thư viện trường, **2** nguồn có OA nhưng PDF không truy xuất được qua URL đã thử, và **1** đặc tả sản phẩm đọc HTML/protobuf. Các nguồn chỉ dùng sàng lọc vẫn có reading level và scope.
3. Mỗi PDF được kiểm bằng `pdfinfo`, đọc chọn lọc đúng mục theo bảng, tách bản hiện hành và bản đã xuất bản. Dùng file chính thức hoặc bản tác giả. Cột version nêu rõ arXiv/manuscript nếu nội dung đọc khác bản giá trị xuất bản. Hai trường hợp cần chú ý: **Teleop5G** dùng arXiv:2507.20438v1 với DOI ToN đã xác minh; **RuralUL** dùng bản arXiv:2604.24352 mà heading ghi đã được OJCOMS chấp nhận, không gộp nhầm với data descriptor ULR.
4. **Kiểm định danh.** Crossref DOI lookup 24 mục cho 23 bản ghi khớp; JCAB lookup trả 404 vì một ký tự cuối sai. Tra cứu title Crossref xác nhận `10.1109/TNET.2021.3106937`, đối chiếu [IEEE](https://ieeexplore.ieee.org/document/9525630). Lookup title riêng cho Wrona, Hidden Cost và TokyoRTC, mỗi lần 3 bản ghi, giữ kết quả khớp tên. Định danh khác kiểm trên trang USENIX, ACM/IEEE, arXiv, ETSI, trang viện/trường hoặc NVIDIA. [DOI trả về](/home/vantai/papers/r2/p3e2/K1/raw/doi_results.json) · [Lookup title](/home/vantai/papers/r2/p3e2/K1/raw/metadata_recovery.json)

## Lượt tìm

- **MCP paper-search `search_papers`**, keyword `real time edge video analytics deadline uplink GPU queue frame loss bitrate`, DBLP + Crossref + OpenAlex, tối đa 10 mỗi provider. Sàng 16 kết quả (0/6/10), 2 nguồn peer-reviewed khớp scope (ARMA, SMEC) và preprint MoS để đọc bản gốc. Loại tài liệu quá xa zone, review, công nghệ encode chung, luận văn và nguồn ngoài kỳ có nguồn gần hơn.
- **MCP paper-search `search_dblp`**, keyword `edge video analytics bandwidth latency`, tối đa 20. Trả 0; tiếp tục bằng keyword hẹp và lookup title.
- **MCP paper-pilot `search_literature`**, keyword `commercial 5G uplink one way latency packet loss real time video`, OpenAlex, 2021–2026, newest/publication date, limit 20. Sàng 20, 0 nguồn thêm để hiệu chuẩn B1. Các hit mới chủ yếu là application/platform khác, testbed private hoặc preprint proxy. Tập trung tiếp vào các đo thương mại và carrier cross-layer bằng W10/W12.
- **Chaining có mục tiêu.** Đọc ARMA §2.4/§10, SMEC §2.4/§8, Nexus §4.3/§8, InferLine §8. Các citation mở thêm được kiểm trong những batch lookup/keyword bên dưới; giữ nguồn gốc Chameleon, Reducto, Clipper, Nexus và Clockwork. Mốc 2021–2026 được áp lúc sàng; các bài cũ trong danh mục là nguồn trực tiếp của hệ thống hoặc cơ chế được hỏi. Không lấy abstract của bài paywall để gán số hay kết luận cơ chế.

Các batch Web bên dưới chứa truy vấn nguyên văn. `web.run` trả một danh sách gộp cho batch, nên mẫu số là số hit hiển thị của cả batch. Tổng **267** lượt hit trên 13 batch, có trùng URL và trùng bài. Giữ hay loại căn cứ vào nội dung và độ gần sau khi mở nguồn; danh sách dưới ghi các ID được dùng hoặc giữ làm đầu mối chính.

### W1 · keyword · 20 hit, 5 nguồn giữ hoặc giữ để tra tiếp

- `edge video analytics joint bitrate GPU queue adaptive overload deadline network bandwidth SMEC VideoStorm JCAB AccMPEG AWStream`
- `mobile edge offloading average uplink rate latency deadline application bitrate wrong adaptation congested video objective experiments ARMA SASE mobile augmented reality`
- `mobile edge augmented reality frame deadlines tail CDF GPU contention rank edge SMEC ARMA VisualPrint Furion 2021 2022 2023 2024 2025`
- `edge video analytics upstream load shedding overload GPU deadline frame filtering AWStream Reducto SMEC`

Giữ JCAB, SMEC, Wrona, ARMA, UplinkE2E. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W2 · keyword · 27 hit, 6 nguồn giữ hoặc giữ để tra tiếp

- `commercial 5G uplink residual packet loss HARQ RLC measured uplink BLER post HARQ real time video Domino Teleoperating commercial 5G`
- `commercial 5G uplink one way latency low load packet loss measurement 5G SA uplink real-time WebRTC Domino uplink UDP`
- `5G XR RLC UM AM media bearer operator commercial real time AR uplink maxRetxThreshold TS 38.331 TS 26.522`
- `production serving overload request deadline Triton ModelQueuePolicy Clockwork Nexus Clipper INFaaS drop SLO`

Giữ Domino, NR_RLC, NR_RRC, Triton, UplinkE2E, SA_NSA. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W3 · keyword · 24 hit, 5 nguồn giữ hoặc giữ để tra tiếp

- `Domino cellular WebRTC IMC 2025 FDD 15 MHz TDD one way QCON Teleoperating Autonomous Vehicles over Commercial 5G Networks video`
- `edge augmented reality edge cloud site latency distributions crossover deadline selection 5G edge AR latency CDF satellite cloud`
- `5G mobile XR consecutive frame deadline misses burst service freezes measurement SMEC MEC mobile augmented reality`
- `Chameleon JCAB joint configuration bandwidth allocation video analytics GPU queue edge video analytics AccMPEG Ekya Concerto deadline`

Giữ SMEC, JCAB, ContextAR, HiddenCost, DelayMAR. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W4 · keyword · 21 hit, 5 nguồn giữ hoặc giữ để tra tiếp

- `2024 2025 2026 video analytics joint uplink GPU queues configuration adaptation deadline edge video streaming InferLine SURF JEVA`
- `2024 2025 2026 mobile augmented reality edge offloading uplink bandwidth latency budget accuracy adaptive ARMA`
- `mobile 5g uplink packet loss commercial measured cellular deadline 5G uplink HARQ packet traces operator cross-layer 2021 2022 2023 2024 2025`
- `video analytics edge uplink frame drop before GPU overload high bitrate improves latency tandem queue session length throughput AR`

Giữ DelayMAR, OffloadMAR, Wrona, ARISE, ULR. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W5 · lookup/keyword · 21 hit, 5 nguồn giữ hoặc giữ để tra tiếp

- `ARISE High Capacity AR Offloading Inference Serving via Proactive Scheduling DOI`
- `Towards End-to-End Latency Guarantee in MEC Live Video Analytics with App-RAN Mutual Awareness pdf`
- `AccMPEG NSDI 2022 Reducto SIGCOMM 2020 Chameleon SIGCOMM 2018 PDF configuration GPU bandwidth`
- `utility aware load shedding real time video analytics edge DOI venue 2307.02409`

Giữ ARMA, ARISE, LoadShedding, Reducto, AccMPEG. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W6 · lookup/keyword · 21 hit, 4 nguồn giữ hoặc giữ để tra tiếp

- `Clockwork OSDI 2020 Nexus SOSP 2019 Clipper NSDI 2017 INFaaS ATC 2021 pdf deadline queue`
- `NVIDIA Triton dynamic batcher queue policy timeout_action REJECT DELAY default_timeout_microseconds model_config.proto`
- `Domino IMC 2025 QCON NSDI 2026 5G uplink packet loss retransmission OWD`
- `3GPP 5G XR RLC UM assumed 38.838 38.835 26.928 RLC UM NR XR ETSI`

Giữ Triton, Domino, NR_RLC, MediaXR. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W7 · lookup/keyword · 23 hit, 6 nguồn giữ hoặc giữ để tra tiếp

- `Hidden Cost of the Edge service latency crossover empirical edge computing 2104.14050 DOI publication`
- `Context-Aware Augmented Reality with 5G Edge IEEE DOI`
- `ARMA Augmented Reality mobile edge MobiSys 2025 EdgeWarp NSDI 2025 latency PDF`
- `commercial 5G packet loss uplink packet loss rate teleoperation 5G cross layer HARQ one way 5G midband SA`

Giữ ContextAR, HiddenCost, ARMA, Teleop5G, RuralUL, SA_NSA. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W8 · lookup/keyword · 18 hit, 4 nguồn giữ hoặc giữ để tra tiếp

- `"Uplink End-to-End Latency Characterization of a 5G NSA Access"`
- `"PAVE: Mitigating Non-Congestive Delay" 11571323`
- `"Offloading-Aware Control of AI Task Allocation and Virtual Object Quality" PDF`
- `"Delay-guaranteed Mobile Augmented Reality Task Offloading" pdf`

Giữ PAVE, OffloadMAR, DelayMAR, UplinkE2E. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W9 · lookup/keyword · 18 hit, 4 nguồn giữ hoặc giữ để tra tiếp

- `"Nexus: A GPU Cluster Engine for Accelerating DNN-Based Video Analysis" pdf`
- `"Enabling High-Quality Real-Time Communications with Adaptive Frame-Rate" usenix`
- `"Data-Driven Image Resolution and Uplink Power Control for Mobile Augmented Reality Applications" DOI`
- `"ARISE" "High-Capacity AR Offloading" DOI`

Giữ Nexus, AFR, ARISE, Wrona. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W10 · lookup/keyword · 20 hit, 4 nguồn giữ hoặc giữ để tra tiếp

- `"Domino" 5G "artifact" IMC github packet traces`
- `"SMEC" "Dallas" NSDI github frame data`
- `"5G" "RLC UM" "XR" 3GPP 38.838 38.835 FTP`
- `commercial 5G AR packet loss rate measured uplink UDP low rate latency teleop urban RLC HARQ performance public network`

Giữ SMEC, ULR, RuralUL, SA_NSA. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W11 · venue keyword · 18 hit, 2 nguồn giữ hoặc giữ để tra tiếp

- `site:arxiv.org edge offloading mean delay deadline violation augmented reality video latency cloud empirical`
- `site:usenix.org video analytics GPU queue overload edge deadline upstream filter frame latency`
- `site:dl.acm.org video analytics bandwidth GPU scheduling real time edge joint frame rate deadline 2022 2023 2024 2025`
- `site:dl.acm.org interactive video 5G access OWD frame rate deadline stalls IMC CoNEXT 2021 2025`

Giữ AFR, SMEC. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W12 · lookup · 18 hit, 3 nguồn giữ hoặc giữ để tra tiếp

- `"Data-Driven Adaptive Resource Allocation for Reliable Low-Latency Uplink Communications" packet loss latency 0.25`
- `"How mature is 5G deployment" packet loss uplink latency author pdf`
- `"Performance Benchmarking of 5G SA and NSA Networks for Wireless Data Transfer" uplink packet loss`
- `"Empirical Evaluation of Wireless Technologies for Resilient and Reliable Remote Control" 5G loss latency`

Giữ SA_NSA, MatureUL, RuralUL. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

### W13 · standards/configuration lookup · 18 hit, 2 nguồn giữ hoặc giữ để tra tiếp

- `ETSI TR 126 926 V19.0.0 pdf RLC XR`
- `srsRAN project configuration reference max_nof_harq_retx max_retx_thresh rlc am`
- `Domino IMC 2025 actual evidence T Mobile RLC retransmission figure 19`
- `open 5g SA measurement post HARQ residual BLER uplink commercial measurements QXDM RLC AM RTT`

Giữ Domino, MediaXR. Các hit còn lại trùng, khác workload/tầng đo, hoặc là nguồn thứ cấp.

## Lookup chính thức và truy xuất toàn văn

| Lookup | Số và lý do giữ |
|---|---|
| Web open USENIX Clockwork, Clipper, INFaaS, ACM Nexus, NVIDIA Batchers | 5 yêu cầu, 4 mục hiển thị có URL trong output gộp. Giữ 5/5 sau đối chiếu PDF/protobuf. |
| Web open ETSI TR 26.926, trang EdgeWarp NSDI, MDPI SA/NSA. Find NVIDIA `default_timeout_microseconds`, srsRAN `max_nof_harq_retx`, arXiv RuralUL `packet loss` | 6 yêu cầu, 5 mục có URL, một `Internal Error ()` với trang EdgeWarp. Giữ 4 nguồn chính trong danh mục và xử lý EdgeWarp từ PDF sẵn. srsRAN làm đầu mối cấu hình lab, không gán operator. |
| Web open IEEE JCAB, DOI DelayMAR, DOI MatureUL, IEEE OffloadMAR, IT UplinkE2E, NSDI25 program, arXiv RuralUL, thư viện Stuttgart LoadShedding | 8 yêu cầu, 4 mục có URL kết quả trong phần trả về. DOI 10.1016/j.adhoc.2024.103539 và 10.1016/j.comcom.2025.108153 báo `URL … is not accessible via this tool`; Crossref và bản công khai phục hồi cả hai. Duy trì 7 nguồn theo ID và trạng thái truy xuất; chương trình NSDI chỉ xác minh venue. |
| Web keyword 3 tên/ID `Offloading-Aware Control of AI Task Allocation and Virtual Object Quality in MAR Apps doi author download pdf`, `Data-Driven Image Resolution and Uplink Power Control Wrona 2025 DOI PDF`, `How mature is 5G deployment 108153 DOI` | 18 mục hiển thị, giữ OffloadMAR, Wrona và MatureUL. Kết quả khác là bản trùng, bài liên quan khác và tin tổng hợp. |
| Web open IEEE JCAB, USENIX NSDI EdgeWarp, ETSI TR 26.926 reference; keyword tên JCAB kèm DOI và `An edge performance inversion Hidden Cost Edge Ali Eldin ACM DOI SoCC 2021` | 19 mục hiển thị, giữ JCAB và HiddenCost theo DOI đúng, ETSI dùng URL trực tiếp. Nguồn EdgeWarp dùng bản arXiv sẵn. |
| Chuỗi URL trực tiếp `curl` từ thư viện, publisher, arXiv, trang tác giả | Danh mục URL và kết quả trong [lượt chính](/home/vantai/papers/r2/p3e2/K1/raw/pdf_origins.tsv), [lượt bổ sung](/home/vantai/papers/r2/p3e2/K1/raw/followup_origins.tsv) và [HTTP/timeout](/home/vantai/papers/r2/p3e2/K1/raw/followup.log). Bổ sung MoS qua `https://arxiv.org/pdf/2611.33898`, giữ PDF v1. Triton giữ tài liệu chính thức và schema raw `r26.02`. |

### Các lỗi truy xuất đã ghi

- Oulu `ContextAR` và Wrona trả `curl: (22) The requested URL returned error: 403`. ContextAR phục hồi qua Helda. Wrona có URL postprint công khai trong chỉ mục nhưng PDF vẫn bị 403. MDPI SA/NSA PDF cũng trả 403, bản HTML công khai truy xuất được.
- URL tác giả MatureUL trả `curl: (22) The requested URL returned error: 404`; phục hồi từ repository IMDEA. File phục hồi đầu báo `Syntax Error: Couldn't find trailer dictionary` và `Syntax Error: Invalid XRef entry 706`. Lượt sau dùng URL repository có `sequence=1&isAllowed=y`; `pdfinfo` đọc sạch và file lỗi được giữ riêng trong raw.
- Lượt đầu ContextAR Helda và DelayMAR dossier báo `curl: (28) Operation timed out after 18000 milliseconds` với số byte lần lượt **3.891.160/4.310.526** và **64.519.314/65.066.927**. Retry tự động tải đủ. Poppler báo `Syntax Error (47939698): No current point in closepath` và cùng thông báo tại byte **52665564** trong dossier DelayMAR. Đoạn bài cần đọc vẫn trích được với title, DOI và locator; dossier ghi bài bắt đầu ở PDF tr. 128. [Log chính](/home/vantai/papers/r2/p3e2/K1/raw/download.log) · [Log bổ sung](/home/vantai/papers/r2/p3e2/K1/raw/followup.log)
- K1 gắn nhãn `paywalled` theo nghĩa thực hành **chưa tìm được full text OA xác nhận** cho ba nguồn dưới đây. Người phụ trách có thể lấy bản nhà xuất bản qua trường. Các bài chỉ xuất hiện như đầu mối.
  - PAVE, INFOCOM 2026. [IEEE DOI](https://doi.org/10.1109/INFOCOM59046.2026.11571323)
  - Uplink End-to-End Latency Characterization of a 5G NSA Access Network, ICPE Companion 2025. [ACM DOI](https://doi.org/10.1145/3676151.3719381)
  - Offloading-Aware Control of AI Task Allocation and Virtual Object Quality in MAR Apps, TMC 2026. [IEEE DOI](https://doi.org/10.1109/TMC.2025.3640384)

Lượt kiểm định dạng đầu nhận `AssertionError` vì biểu thức đếm nhãn không nhận dấu chấm đặt trong phần in đậm. Chuẩn hóa định dạng nhãn và chạy lại cùng các kiểm tra số liệu.

**Điểm dừng.** Các hàng A có 3–5 nguồn gốc sát nhất, các hãng/hệ thống B2 đã đủ 6 trường hợp, và B1 đã có đo thương mại cùng chuẩn, kèm khoảng thiếu ở tầng HARQ/RLC. Dừng theo phạm vi brief sau các lookup chuyên biệt, chưa đạt tiêu chí bão hòa hai lượt độc lập × 20 hit. Không suy rộng verdict ra ngoài tập nguồn kiểm được.

[Hit gộp, trích tên và URL theo batch](/home/vantai/papers/r2/p3e2/K1/raw/search_results.json) · [Nguồn PDF và trạng thái](/home/vantai/papers/r2/p3e2/K1/raw) · [sources.csv](sources.csv)
