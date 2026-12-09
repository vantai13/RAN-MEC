# Nhật ký tra cứu D_codex

Ngày 09/12/2026. Câu hỏi sàng là công trình nào đo vấn đề trong vùng RAN–MEC và công trình nào có thể làm đối chứng với cùng hành động, thông tin lúc chạy và mẫu số. Giữ bài công bố 2022 tới 2026 ở IEEE, ACM, USENIX hoặc venue tương đương. Dùng bài cũ hơn cho nguồn gốc baseline. Đọc PLAN, FACTS, ba bảng S1 tới S3, TREND_MAP, khảo sát G1 và LEVERS trước khi tra nguồn mới. Giữ độc lập với các job còn lại.

## Sàng tại chỗ

| Lượt | Công cụ và bộ lọc | Số sàng | Số giữ vào literature | Lý do loại |
|---|---|---:|---:|---|
| L1 | grep, cut, sed trên S1_migration, di động, dời state, tài nguyên và bảo trì | 23 bài | 12 | Ngoài tập hành động, hội thảo phụ, preprint hoặc đo riêng một thành phần của stack. |
| L2 | Cùng công cụ trên S2_ran_app, lập lịch radio, stream và RAN–compute | 23 bài và 7 chuẩn | 9 bài | Traffic dataset, transport xa quyết định, chuẩn hoặc preprint. |
| L3 | Cùng công cụ trên S3_checkchange, thay đổi có kế hoạch | 28 bài | 4 bài | Nhiều mục là routing hoặc kiểm policy RAN. Giữ Centralium và Crescent. EdgeWarp và SMEC trùng L1 và L2. |
| L4 | G1_lit và LEVERS, giữ nội dung liên quan trực tiếp tới contention hoặc handover | 30 hệ thống và 9 lever | 9 công trình | Các hệ thống chạy ở một chặng hoặc workload xa XR/AR. |
| L5 | find trong thư viện và Windows. pdftotext -layout theo tên các PDF đích | Kiểm bản PDF cho từng mục dùng trích đoạn trong bảng | 0 công trình mới | Dùng metadata trên trang đầu để phân biệt bản xuất bản với bản tác giả. |

L1 giữ EdgeWarp, ReSync, Trung, MOSE, SDSM, CSM, Rong, MoDEMS, He, Gundall, CORMO-RAN và KubeDSM. L2 giữ Casparsen 2025 và 2026, Paymard, Zipper, EdgeRIC, EdgeWarp, QCON, Yeregui và SMEC. L4 giữ EdgeWarp, SMEC, ARMA, Pendulum, Zipper, EdgeRIC, QCON, Tutti và Sonata. Số giữ trong mỗi nguồn có giao. [Bảng đã gộp](REPORT.md#literature-theo-hướng).

## Tìm theo từ khóa

Dùng web search, sàng theo năm và venue sau khi xem kết quả. Mẫu số là mục trong phản hồi gồm bài, trang giới thiệu, PDF, và bản ghi trùng. Số giữ là công trình khác nhau trong chính lượt đó. Kết quả trùng giữa lượt chỉ tính một lần trong từng hướng.

| ID | Truy vấn nguyên văn | Sàng | Giữ | Lý do loại |
|---|---|---:|---:|---|
| W-A | RAN scheduler edge cutover replica switch PRB 5G application PDU set EdgeRIC deadline Casparsen | 18 | 1 | Giữ EdgeRIC. Các mục khác là chuẩn, hướng dẫn, poster trùng hoặc patent. |
| W-B | ReSync coordinated stateful live migration mobile edge computing EdgeWarp 2026 alternative replay handover DOI | 21 | 4 | Giữ ReSync, Trung, EdgeWarp và Rong. Bỏ stateless handoff, cache, survey, trùng và bài ngoài kỳ. |
| W-C | edge cutover codec reference recovery cloud gaming QCON From Source to Solution tackling packet losses USENIX 2026 | 19 | 2 | Giữ LADR và QCON. Phần lớn là trang và phiên bản trùng của LADR. |
| W-D | 2026 5G MEC joint RAN edge compute per request deadline contention SMEC ARMA SLO scheduling 2026 conference IEEE | 18 | 3 | Giữ SMEC, ARMA và đầu mối Pendulum từ nhóm tác giả. Bỏ bản SMEC trùng và trang trình bày. |
| W-E | 2026 concurrent service migrations MEC backhaul resource contention multiple migration He CASM CORMO | 18 | 2 | Giữ CASM và He. Bỏ migration DC ngoài phạm vi, chuẩn và trùng. |
| W-F | 2026 edge planned maintenance cutover coordinated RAN replica CORMO RAN Centralium Crescent canary | 16 | 1 | Giữ CORMO-RAN. Bỏ patent, hướng dẫn nhà cung cấp và thảo luận chuẩn. |

Các lượt nhiều truy vấn sau dùng cùng web search. Tool trả chung kết quả cho cả nhóm và không gán từng URL cho truy vấn gốc. Mẫu số là số mục của nhóm đã sàng. Cột giữ ghi số công trình khác nhau dùng trong báo cáo hoặc trong ladder của cả nhóm.

| Nhóm | Các truy vấn trong cùng lượt | Sàng | Giữ | Kết quả và loại |
|---|---|---:|---:|---|
| G1 | multi migration planning scheduling edge computing concurrent pre-copy He 2025 2026 IEEE mobile edge migration shared bandwidth scheduling MoDEMS migration · ReSync coordinated live migration stateful containers mobile edge computing 3716750 PDF EdgeWarp ACM 3770610 · 5G real time rendering seamless cross edge service migration dual rendering missing frames 3331773 hairpin grace streaming cutover codec 2025 2026 · planned maintenance service migration 5G RAN edge cutover downtime Gundall CORMO RAN 3715058 standby Kubernetes 2026 | 22 | 7 | Giữ He, CASM, MOSE, MoDEMS, ReSync, EdgeWarp, SDSM. Bỏ trùng, chuẩn, survey và bài ngoài scope. |
| G2 | "Seamless Cross-Edge Service Migration" 3331773 rendering · ACM SIGCOMM 2024 GRACE Hairpin streaming 2024 codec packet loss QCON NSDI 2026 mobile cloud gaming decode · IEEE "CORMO-RAN" 3715058 Gundall downtime optimized 2022 Centralium SIGCOMM 2025 Crescent NSDI 2024 · shared live migrations edge computing 2025 He multiple migrations 2026 KubeDSM batch migration MoSE bandwidth resource | 18 | 8 | Giữ GRACE, Hairpin, LADR, Logan, Prism, CORMO-RAN, He và KubeDSM. Truy vấn ngắn chưa trả hồ sơ CSM. Bỏ live CDN và đồng bộ nhiều màn hình. |
| G3 | "ReSync" "coordinated" "Scheuer" author pdf 2026 replay synchronization handover · "Seamless Cross-Edge Service Migration for Real-Time Rendering Applications" Li 7084 IEEE computer.org dblp · SMEC USENIX NSDI 2026 Zhang ARMA MobiSys DOI Zipper NSDI Tutti deadline cooperative RAN edge scheduling · joint radio computation scheduling latency augmented reality edge RAN 2026 2025 SMEC ARMA Tutti Yeregui multiuser XR TMC | 20 mục văn bản gồm 2 kết quả tra đoạn | 3 | Giữ CSM, SMEC, X-OAR. 2 lượt find trên bài ReSync chưa lấy được Evaluation. Bỏ review, demo khác hành động và nhiều trang SMEC trùng. |
| G4 | Tutti Coupling 5G RAN Mobile Edge Computing 10.1145/3495243.3560538 filetype:pdf Dongzhu Xu Sonata · Downtime Optimized Live Migration of Industrial Real-Time Control Services Gundall ISIE DOI 2022 2203.12935 · 5G Edge Relocator seamless mobile application handover ICC 2023 DOI application migration concurrency · "Congestion-Aware Scalable Service Migration in Resource-Constrained Wide Area Networks" PDF Cong 3727194 | 18 | 4 | Giữ Tutti, Sonata, Gundall và CASM. TS 23.548 là nguồn cho bậc chuẩn. Loại patent, hội nghị ngoài scope và bản trùng. |
| G5 | Pendulum Network-Compute Joint Scheduling Live Video Analytics MobiSys ACM DOI 2024 · 5G 3GPP TS 38.331 A3 timeToTrigger 18.5 ETSI 38.300 V18.5.0 TS23.548 EAS relocation 6.3.3 · IEEE 10.1109/OJCOMS.2025.3571498 adaptive RAN slicing ORAN dblp QCON usenix lee · Clark Live Migration of Virtual Machines NSDI 2005 10.5555 PARTIES NSDI SMEC RAN baseline origin proportional fair 2000 high data rate cdma doi | 17 | 4 | Giữ Pendulum, Casparsen 2025, QCON và Clark. Pendulum là INFOCOM 2026. Loại blog và bản trùng. |
| G6 | Crescent Emulating Heterogeneous Production Network at Scale USENIX NSDI 2024 ByteDance · Towards Context-Aware Edge-Cloud Continuum Orchestration 3752229 IEEE early access November December 2026 · Enabling Service Continuity for Stateful Service Segmentation IEEE 3661972 open PDF Trung · TARMM 2604.24501 published proceedings Yan target base station handover 2026 | 23 | 3 | Crescent, Yeregui, Trung. Loại trang tin và mirror. TARMM giữ dưới dạng preprint ngoài mẫu đếm. |

| G7 | "EdgeWarp" "ReSync" baseline evaluation stateful MEC migration comparison 2026 2025 · "SMEC" "Pendulum" baseline evaluation radio edge scheduling SLO 2026 video analytics comparison · "Seamless Cross-Edge Service Migration" CSM baseline ReSync comparison edge rendering evaluation 2025 2026 · "ReSync" Scheuer "EdgeWarp" testbed downtime lead time state size migration baseline | 15 | 0 mới | Các hồ sơ CSM thuộc cùng một bài. Chưa có đánh giá xác nhận các phương pháp mới được dùng làm baseline. |
| G8 | "Enabling Streaming Analytics for Digital Twin Applications in Mobile Edge Computing Networks" IEEE 2026 · "Predictive Scheduling and Model Sharing for Continuous UAV Edge Inference" 2605.02180 published 2026 | 16 | 0 mới | Bài TPDS tập trung placement digital twin và chọn model thay vì lịch RAN theo request. UAV ngoài workload đã chọn và kết quả tìm trả bản arXiv. |

## Xác minh và truy cập

| Truy vấn hoặc thao tác | Công cụ | Số sàng và giữ | Kết quả |
|---|---|---|---|
| DOI trực tiếp cho Paymard, Casparsen 2025 và 2026, ReSync, CSM, EdgeWarp, MOSE, SDSM, Rong, MoDEMS, Trung, Logan, Prism, Korneev, Yeregui, X-OAR, ARMA, Tutti, Sonata, CASM, KubeDSM, He, CORMO-RAN | Python urllib đến Crossref. Mỗi truy vấn một DOI và một work. | 23 DOI, 22 trả bản ghi ngay. Mục còn lại xác minh IEEE. | DOI của Casparsen 2025 trả HTTP 429 trên Crossref. IEEE Xplore 11007140 xác minh đã xuất bản. CASM trên IEEE là Early Access, Crossref đã ghi kỳ 12/2026. |
| Tiêu đề Pendulum, Gundall, Centralium, PARTIES, Time-Constrained Service Handoff | Crossref rows=1 theo tiêu đề, một lượt mỗi bài | 5/5 bản ghi khớp | Cả năm dùng trong REPORT hoặc ladder. Time-Constrained Service Handoff được xác minh thêm trên [IEEE TSC 16(3), 2023](https://ieeexplore.ieee.org/document/9899742/), tr. 2241 tới 2253. Crossref ghi năm online 2022. |
| 2604.24501, 2412.12751, 2311.08969, 2602.03262, 2203.12935 và 2501.07130 | arXiv, một lượt mỗi ID | 6/6 ID đúng tên, 0 bài trùng đưa vào đếm | Đọc version ở catalog và trang đầu PDF. TARMM ở v2 và chưa xác minh được venue phản biện. |
| Trang của SMEC, QCON, LADR, Zipper, EdgeRIC, Clark, GRACE, Hairpin và Crescent | Proceedings USENIX | 9/9 nguồn dùng được | Lượt mở đoán URL Crescent trước đó lỗi, tìm theo tên ra trang tác giả Gao. |
| ReSync, CSM, Tutti, CASM, X-OAR và Sonata theo DOI | OpenAlex works theo DOI | 6/6 đối chiếu, 5/6 closed và 1/6 OA | X-OAR có bản kho Sapienza nhưng PDF trả 403. Giữ Abstract. |
| ReSync, CSM và Tutti theo tiêu đề, DOI và tên tác giả | find, web theo tên, Abstract IEEE và OpenAlex | 3/3 giữ mức Abstract hoặc metadata, 0/3 toàn văn mở | ReSync có danh mục References. CSM được dẫn ở [55]. Chưa xác định có dùng làm đối chứng trong Evaluation. |
| Đọc cold và iterative pre-copy trong MOSE, MOSE trong CORMO-RAN, Tutti trong ARMA và SMEC, PARTIES trong SMEC, Hairpin trong LADR | pdftotext -layout, grep, sed | 5 công trình có evaluation được kiểm | Dẫn lại trong Related Work không đủ để xác nhận baseline. |
| Đọc từ xa LADR, Pendulum và Time-Constrained Service Handoff | curl -fLsS đưa thẳng vào pdftotext -layout - - | 3/3 PDF đọc được | LADR §§5 tới 6, Pendulum §§IV tới VIII và Fig. 23, TSC §§4 tới 6. |
| Lưu PDF OA LADR, Pendulum, ETSI TS 23.548 vào /home/vantai/papers/r2/p3restart/ | curl -fLsS --max-time … -o … | 3 lần thử, 0 tệp tạo | LADR và Pendulum lỗi curl 23 khi ghi ra ngoài workspace. Hai lần require_escalated trả “approval request failed”. ETSI timeout sau 20 s. Đọc §6.3.4 của ETSI qua trang nhà xuất bản được index. Không lưu PDF vào chỗ khác. |
| Kiểm score, số nguồn và số liệu cũ | python3, pdftotext, grep và sed | 6 hướng, 42 ô, 15 dòng ladder và 5 mục paywall | Kiểm cấu trúc và liên kết local bằng Python. Đọc CSV cũ độc lập và đối chiếu EdgeWarp Tables 4, 5 và 6 bằng pdftotext. Lượt kiểm đầu vướng do FACTS làm tròn đỉnh 42,125 thành 42 frame/cutover ở miền mở rộng. Sau khi đối chiếu giá trị gốc, các phép kiểm đạt. Không chạy simulation ở pha chọn hướng. |

**Dừng tìm.** Mẫu đã phân biệt tính khả thi của B và D, có nguồn cho các baseline và định vị được panel oracle của Pendulum. Tìm bổ sung không mang lại full text mở của ReSync hay số oracle của nó. Kết quả sàng web và thư viện có thiên lệch theo từ khóa, venue và khả năng truy cập. Một mục chưa tìm thấy được ghi *not confirmed in the sources checked*.
