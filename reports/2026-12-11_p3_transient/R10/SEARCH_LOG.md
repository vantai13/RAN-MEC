# R10 · Nhật ký tìm để phản chứng và đối chiếu

11/12/2026, Doan Van Tai. Tra cứu do Codex theo brief R10. Câu hỏi khóa trước khi tra nguồn tại [CHOICES.md](CHOICES.md). Luồng giữ nguồn có khả năng xác minh hoặc thách thức việc chưa có phép đo kết hợp HO, late frame UL, queue GPU đích, nhiều UE và mạng thương mại.

## Keyword theo kho, 2025–2026 trước

Sàng nhan đề và snippet của toàn bộ số hit ghi dưới đây. Hit là khối nguồn do công cụ trả, có trang PDF trùng công trình. Lọc năm thủ công vì web search không có khoảng năm tuyệt đối. Mỗi dòng đưa số hit và công trình giữ cho việc đọc/kiểm sâu ở lượt đó, cho phép cùng công trình được giữ ở nhiều dòng.

| ID | Công cụ và bộ lọc | Truy vấn | Hit sàng | Giữ và lý do |
| --- | --- | --- | ---: | --- |
| Q25 | Web medium, batch theo bốn domain, 2025–2026 | Bốn truy vấn trước vòng chạy riêng, xem JSON tham số | 18 | 2, SMEC và User-Centric MAR. X5G là testbed 5G riêng, GPU tăng tốc PHY. Phần còn lại thiên về dự đoán radio, render DL, thiết kế hoặc mô phỏng. |
| Q01 | Web short, chỉ ACM DL, 2025–2026 | `site:dl.acm.org 2025 2026 commercial 5G handover uplink video frame deadline mobile edge GPU latency multi user` | 6 | 0, AlignDual là xử lý tại thiết bị, Campus5G là private testbed, Virtuoso ngoài khoảng năm và vấn đề. |
| Q02 | Web short, chỉ IEEE Xplore, 2025–2026 | `site:ieeexplore.ieee.org 2025 2026 handover 5G uplink mobile augmented reality multiple UEs frame deadline edge GPU` | 18 | 1, User-Centric MAR có camera frame deadline. X5G dùng GPU cho PHY, Joint Transmission-Rendering về DL render cục bộ, service segmentation thiên về migration, testbed metaverse đo mạng, một số hit cũ. |
| Q03 | Web short, chỉ arXiv, 2025–2026 | `site:arxiv.org 2025 2026 TARMM handover 5G multi UE GPU queue frame offloading mobility commercial` | 7 | 2, TARMM có HO/edge AI, rural multi-connectivity có UL thương mại theo gói. IUP giữ ở mức sàng vì benchmark packet/core, các hit khác thiên ngoài phạm vi. |
| Q04 | Web short, chỉ USENIX, 2025–2026 | `site:usenix.org 2025 2026 5G mobility handover uplink augmented reality GPU queue deadline multi UE` | 17 | 1, SMEC testbed và phép đo MEC thương mại. Loại mục lặp theo PDF, lịch hội nghị và bài security. |
| Q21 | Web medium, batch theo bốn domain, 2021–2024 | Bốn truy vấn giai đoạn cũ, xem JSON tham số | 18 | 1, Real-Time Uplink release. Empirical 5G và Device-Based LTE tập trung tầng network/transport. Service migration và offloading model thiếu joint field measurement. |
| Q05 | Web short, 2021–2024, nhiều kho | `2021 2022 2023 2024 commercial cellular handover edge GPU real-time video frame latency multiple user 5G LTE offloading measurement "handover"` | 17 | 5, CAV note, M2HO, Vivisect, Real-Time Uplink, Wheels. Các ứng viên C-V2X và transit thấy HO latency nhưng thiếu edge frame queue, video streaming 2403.00752 chủ yếu DL, và một hit 2026 ngoài lượt cũ. |

JSON tham số của Q25/Q21 và toàn bộ keyword ở [search_terms.json](/home/vantai/papers/r2/p3tr/R10/raw/search_terms.json). Kết quả gốc ở [queries.jsonl](/home/vantai/papers/r2/p3tr/R10/raw/queries.jsonl).

## Lần theo trích dẫn

| ID | Phương pháp, khóa và bộ lọc | Hit sàng | Giữ và lý do |
| --- | --- | ---: | --- |
| SB1 | Semantic Scholar references, `DOI:10.1109/MetaCom62920.2024.00032`, limit 40, đối chiếu References PDF v2 | 40 meta, 0 trong 2021–2026 | 0 ứng viên hiện đại. Các nguồn gốc testbed, simulation và offload nằm trước cửa sổ. |
| SF1 | Semantic Scholar citations, `DOI:10.1109/MetaCom62920.2024.00032`, limit 30 | 18, 17 trong khoảng năm | 2 đọc thêm, EdgeWarp (gộp dạng SEC và arXiv) và Handling Data Handoff. QoE semantic MAR và Wrona sàng tại nhan đề/abstract, bằng chứng công khai chưa xác nhận HO thực địa. Các dòng còn lại là survey, caching, mô phỏng hoặc ngoài phạm vi. |
| SB2 | Semantic Scholar references, `ARXIV:2604.24501`, limit 40, đối chiếu References PDF v2 | 40 meta, 30 trong khoảng năm | 2, EdgeWarp và Vivisect. GCN handover/mobility load management xét radio, mô phỏng offload và VR streaming thiếu cột kết hợp. |
| SF2 | Semantic Scholar citations, `ARXIV:2604.24501`, limit 30 | 0 | 0, API trả `data: []`. Kiểm lại bằng title query Q18. |
| SB3 | Semantic Scholar references, `DOI:10.1145/3789240.3829199`, limit 40, đối chiếu References PDF ACM | 40 meta, 16 trong khoảng năm | 3, M2HO, Wheels, Teleop5G (Teleop5G cũng đọc trong bibliography PDF). Fog/NR-Scope chủ về telemetry và thiếu GPU queue. |
| SF3 | Semantic Scholar citations, `DOI:10.1145/3789240.3829199`, limit 30 | 0 | 0, API trả `data: []`. Kiểm lại bằng title query Q19. |
| Q18 | Web short, title + cited by, TARMM | 12 | 0 citing link xác nhận. Patents, bản sao anchor và topic-similar GCN. |
| Q19 | Web short, title + cited by + Grant-to-Buffer, GBR-CC | 8 | 0 citing link xác nhận. Bài gốc, profile, blog và bài có quan hệ chưa xác định. |

Ba lượt backward từ API có cursor 40. Phần danh mục trích dẫn còn lại được sàng bằng PDF tại chỗ. Kết quả đi xuôi phản ánh chỉ mục lúc truy vấn, kể cả hai tập rỗng. S2 raw giữ nội dung từng record. DOI của EdgeWarp được đối chiếu trước khi dùng vì trường venue của đồ thị S2 gắn nhầm cho phiên bản conference.

## Tra cứu đầu mối và nguồn sát

| ID | Công cụ và truy vấn | Hit sàng | Giữ và lý do |
| --- | --- | ---: | --- |
| L1 | Web medium, bốn cụm SAGE, RadioSight, ULR DOI, CICV5G DOI | 21 | SAGE/RadioSight/CICV5G, giữ lead chính chủ, bỏ kết quả DataPort chung, profile và blog. |
| L2 | Web medium, bốn cụm Berlin/MeMU/Real-Time Uplink/LTM | 22 | Bốn đầu mối. Giữ repo, PDF tác giả và ETSI, bỏ tin nhà mạng và patent. |
| L3 | Web medium, GBR-CC/SAGE/chương trình MobiCom/Hassan/Wheels/Comp-HO/TARMM | 20 | GBR-CC, Hassan, Comp-HO, chương trình SAGE/RadioSight. Bỏ bản sao và tài liệu quản lý KPI ngoài phạm vi. |
| Q06 | Web short, tiêu đề đầy đủ SAGE | 15 | 1, program/author page dẫn đến DOI, PDF ACM và slide. |
| Q07 | Web short, `"RadioSight" "Predictive mmWave" PDF MobiCom Zhang DOI` | 16 | 1, bản arXiv và chương trình MobiCom. Bỏ bản sao và repo danh sách bài. |
| Q08 | Web short, tìm chung hai DOI dataset | 0 | 0, tách Q13–Q15. |
| Q09 | Web short, `"Berlin V2X" Hernangomez MobileInsight "PUSCH" data` | 14 | 1, README chính chủ, giữ HF để đối chiếu file listing. |
| Q10 | Web short, `"5G-MeMU" "mmWave" Ghoshal uplink GitHub 5gmemu` | 18 | 1, repo, PDF tác giả, chương trình workshop. |
| Q11 | Web short, LTM, 3GPP, 20/50 ms, TS 38.133/38.300 | 18 | 3, hai spec Release 18 và Ericsson Figure 3. Bỏ patent, phiên bản spec không dùng và bản sao. |
| Q12 | Web short, tìm chung TeleXR/Zhuge/Loki | 0 | 0, tra TeleXR ở Q20. |
| Q13 | Web short, CICV5G + Zenodo DOI | 18 | 1, descriptor Scientific Data và repo. |
| Q14 | Web short, ULR-MC5G + DOI DataPort | 2 | 1, descriptor chính thức. Kiểm riêng DataPort. |
| Q15 | Web short, CICV5G + Zhang + 150000 | 18 | 1, xác nhận descriptor, repo và dấu vết preprint. |
| Q16 | Web short, CellReplay và Real-Time Uplink | 1 | 0, reading-group không phải artifact. Dùng nguồn K2 và kiểm độc lập URL. |
| Q17 | Web short, CAV note kết hợp M2HO | 0 | 0, Q05 và follow trả bản tác giả. |
| Q20 | Web short, `"TeleXR" mobility teleoperation freeze remote 5G latency network` | 17 | 1, xác định arXiv:2506.01135 và đọc PDF gốc. |
| Q21A | Web short, fast conditional HO/public transit/Wheels/61 ms | 17 | 1, nghiên cứu transit kiểm lân cận. Thiếu frame/GPU. Wheels kiểm riêng. |
| follow | Web medium, tìm author/program SAGE, Nature data availability, Ericsson, Wheels/CAVNote/RadioSight/NetworkAware | 25 | 7 work/nguồn chính, gồm SAGE, CICV5G, Ericsson, Wheels, CAV note, NetworkAware và CISTER. RadioSight trùng Q07. Nature trả lỗi ở lệnh find, dùng PDF tải trực tiếp. |
| follow2 | Web medium, Wheels/SAGE/CICV5G/Leon | 19 | 2 xuất xứ mới để thử tải, Wheels và bản sao thông tin SAGE. Một lệnh click trả lỗi nội bộ, dùng trực tiếp link từ trang tác giả. |
| OA1 | Web medium, click link PDF/slide SAGE, mở Zenodo/Berlin/MeMU, find Ericsson và DOI RadioSight | 7 | 4, slide SAGE, README MeMU, Ericsson Fig. 3 và DOI RadioSight. Các trang lỗi thử lại bằng endpoint khác. |
| OA2 | Web medium, mở ACM SAGE, DataPort Berlin, arXiv NetworkAware; tìm Berlin size, SAGE PDF, LTM và Leon | 21 | 2 lookup cần giữ, Leon institutional copy và NetworkAware original. Bản sao bài và tổng quan sàng ở snippet. |
| OA3 | Web medium, nhan đề Telesa, TARMM, StreamGuard và Berlin | 22 | 4 hồ sơ dùng kiểm phiên bản, bỏ bài trùng và NR-Scope conference short paper khi kiểm identity của bản full. |
| OA4 | Web medium, Berlin DOI, TeleXR DOI, Zhuge/Loki, Xu/3GPP DRX, mở Ericsson | 19 | 2, thêm locator Ericsson và TeleXR. Các hit patent/standards phụ không chứng minh dải SA. |
| OA5 | Web short, mở Berlin DOI và arXiv, tìm DOI cùng kích thước và giấy phép | 15 | 2 nguồn chính thức, GitHub citation và bài arXiv. DataPort vẫn lỗi. |
| OA6 | Web medium, Xu 1.681/623 ms, TR 38.838/38.835 và Zhuge/Loki | 18 | Locator XR ở mục packet-arrival/HO. Không dùng patent làm bằng chứng event thương mại. |
| OA7 | Web medium, CICV5G exact title, Xu operational, Zhuge/Loki, 3GPP 38.838 | 19 | Xác nhận arXiv và nguồn gốc để kiểm thêm. |
| OA8 | Web short, truy vấn riêng Loki, Zhuge và mục HO trong TR 38.838 | 20 | Theo lại các đầu mối nêu trong G3. |
| OA9 | Web short, Loki exact title và TR 38.838 archive | 19 | 2, nhận diện Loki và bản TR. Bỏ patent. |
| OA10–11 | Web find trên ACM/DBLP 2021 và click DOI của Loki | 2 + 1 lỗi | 1, MobiCom 2021 và DOI. DOI landing trả lỗi web, đối chiếu program/DBLP. |
| LTMonly | Web open Ericsson, dòng 101 | 1 | Fig. 3 và đoạn Performance analysis. |

Các lookup chính danh bằng Crossref/arXiv/USENIX và probe artifact bằng DataCite, Zenodo, GitHub, IEEE DataPort, Google Drive chạy theo danh sách URL được lưu với từng HTTP status. Ghi tất cả URL và lịch sử tại [raw](/home/vantai/papers/r2/p3tr/R10/raw). Bản text tra cứu web tiếp nối tại [followups.jsonl](/home/vantai/papers/r2/p3tr/R10/raw/followups.jsonl).

Dừng khi đã có lượt theo bốn kho, hai giai đoạn năm, ba cặp snowball và đọc/phân loại các nguồn sát nhất, cùng các probe cho dataset được chỉ định. Kết quả là sàng lọc theo mục tiêu, giới hạn bởi hit công cụ và truy cập nguồn. Hai nhánh forward trả rỗng và raw Berlin chưa truy cập trực tiếp được vẫn được giữ trong kết quả.
