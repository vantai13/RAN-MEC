# R12 · Nhật ký tìm và kiểm chứng

Doan Van Tai · 11/12/2026 · Codex, brief R12. Câu hỏi đối chiếu là nguồn công khai nào cung cấp được tử số và mẫu số **cell-bin thương mại** có UL PRB used/available vượt chặt 70%, 80% hoặc 90%. Một nguồn đáp ứng sẽ thu hẹp kết luận K3 tới panel và khung lấy mẫu tương ứng.

## Phiên 1 · Tìm từ khóa và tra cứu

Nguồn khởi đầu gồm [K3/SEARCH_LOG.md](../K3/SEARCH_LOG.md), [K3/sources.csv](../K3/sources.csv) và thư mục scratch K3. Phục hồi truy vấn qua [transcript phiên 1](../logs/R12.run1732.log). Công cụ ghi là web search, lọc mục tiêu 2021–2026, ưu tiên gần trước và giữ nguồn gốc trực tiếp khi có lý do. Transcript giữ truy vấn nhưng thiếu danh sách kết quả theo từng truy vấn và các lượt trống thiếu nội dung. Vì vậy số sàng theo truy vấn ở phiên 1 là `not recoverable`. Đầu mối được giữ có bằng chứng in trong transcript, [HTTP phiên 1](http_access.csv) hoặc [HTTP bổ sung phiên 1](http_followup.csv).

| Dòng transcript | Loại | Truy vấn phục hồi | Giữ và lý do |
|---|---|---|---|
| 1166–1173 | Từ khóa và tra cứu định danh | 8 lượt bên dưới | Có đầu mối Slovakia, Notre Dame, CoNEXT/SCG. Các nhóm từ khóa được sàng lại ở phiên 2. |
| 1328–1337 | Từ khóa và lần theo schema | 10 lượt bên dưới | Giữ Kaggle, Slovakia, TRAI, Notre Dame và testbed KPM làm đối chiếu. |
| 1575–1590 | Từ khóa và mở link | 16 lượt bên dưới | Giữ DK-Root, Huang–Duan, Jiangsu, Wrona, TelecomTS, Colosseum và nguồn NSDI. Phân biệt bài field có số tổng hợp, data chưa mở và testbed. |
| 2509–2511, 2900–2901 | Tra cứu, mở trang và tìm trong trang | 5 lượt bên dưới | Giữ README VERGE, bản đọc Notre Dame và DOI Madrid. Transcript cắt ngắn một truy vấn Notre Dame. |

- Dòng 1166 · `site:ieeexplore.ieee.org OR site:dl.acm.org cellular "uplink PRB utilization" "busy hour" commercial operator measured LTE 5G 2021 2022 2023 2024 2025 2026`.
- Dòng 1167 · `"Too Many Reports, Too Few Handovers" 3856978 2026 "Handling Failures in Secondary Radio Access" 3477462`.
- Dòng 1168 · `site:zenodo.org OR site:ieee-dataport.org OR site:kaggle.com "uplink" "PRB" "utilization" cellular dataset PM counters or O-RAN KPM 2026 2025 2024 2023 2022 2021`.
- Dòng 1169 · `commercial cells real network measured "uplink PRB utilization" "congestion" dataset cell hourly operator 2021 2022 2023 2024 2025 2026`.
- Dòng 1170 · `"Performance Management Counters" Slovakia "RB utilization" "uplink" PM01 17815388`.
- Dòng 1171 · `site:semanticscholar.org OR site:scholar.google.com 5G LTE "uplink" "PRB utilization" operator live cell dataset performance counters 2026 2025 2024 2023 2022 2021`.
- Dòng 1172 · `"App-Based Performance Characterization of Cellular and Wi-Fi Networks" 2607.16008 "Comprehensive Analysis of Cellular Uplink" 2604.04371`.
- Dòng 1173 · `site:arxiv.org "uplink" "PRB utilization" O-RAN KPM dataset real testbed cells 2026 2025 2024 2023 2022 2021`.
- Dòng 1328 · `"PRBUsageUL" "Anomaly detection in cellular networks" github csv Barcelona Capgemini license`.
- Dòng 1329 · `"UL_PRB_UTIL" dataset operator 5G github download PRB cell utilization`.
- Dòng 1330 · `Notre Dame stadium "Comprehensive Analysis of Cellular Uplink Performance" Shuvo dataset raw GitHub`.
- Dòng 1331 · `Slovakia "RB utilization" site:zenodo.org/records/17815388 OR site:nature.com/s41597-026-07723-0`.
- Dòng 1332 · `Notre Dame stadium "App-Based Performance Characterization" Shuvo dataset GitHub Monisha Ghosh`.
- Dòng 1333 · `"uplink PRB utilization" busy-hour field measurement operator real cells LTE NR DOI 2026 2025 2024 2023 2022 2021`.
- Dòng 1334 · `"RRU.PrbUsedUl" dataset O-RAN KPM testbed open srsRAN Colosseum`.
- Dòng 1335 · `"PRBUsageUL" "PRBUsageDL" csv Kaggle anomaly detection cellular github train`.
- Dòng 1336 · `"UL PRB" "congestion" TRAI performance indicator operator busy hour performance report uplink 2026 2025 2024`.
- Dòng 1337 · `"O-RAN" "KPM" "PRB" dataset site:zenodo.org OR site:kaggle.com testbed LTE 5G uplink`.
- Dòng 1575 · `https://www.kaggle.com/competitions/anomaly-detection-in-cellular-networks/rules`.
- Dòng 1576 · `https://arxiv.org/html/2511.11737v1`.
- Dòng 1577 · `https://zenodo.org/records/17815388`.
- Dòng 1578 · `site:ieee-dataport.org "PRB" dataset 5G LTE uplink KPI cell`.
- Dòng 1579 · `https://www.kaggle.com/competitions/anomaly-detection-in-cellular-networks/data`.
- Dòng 1580 · `https://www.usenix.org/conference/nsdi22/presentation/weng`.
- Dòng 1581 · `site:dl.acm.org "PRB utilization" uplink LTE cell measurement operator ORAN workload`.
- Dòng 1582 · `TelecomTS "PRB" utilization uplink LTE commercial OSS cell Maatouk data`.
- Dòng 1583 · `https://www.atlantic-press-journals.com/index.php/JCTER/article/view/558`.
- Dòng 1584 · `ColO-RAN dataset KPM Colosseum uplink resource blocks granted UL scheduler outdoor real dataset 2022 2023 2024 2025`.
- Dòng 1585 · `site:ieeexplore.ieee.org uplink PRB utilization operational network cell LTE performance utilization measurement high traffic`.
- Dòng 1586 · `"Fully-Decentralized Consensus-Based Federated Learning for Cell Outage Detection" dataset PRBUsageUL GitHub`.
- Dòng 1587 · `"anomaly-detection-in-cellular-networks" "train.csv" github data Capgemini Kaggle Antonio`.
- Dòng 1588 · `https://huggingface.co/datasets/AliMaatouk/TelecomTS`.
- Dòng 1589 · `site:zenodo.org 5G "PRB" dataset KPM "uplink" radio cell data`.
- Dòng 1590 · `https://www.mdpi.com/2076-3417/12/3/1483`.
- Dòng 2509 · `"App-Based Performance Characterization" "Nabil" Notre Dame "dataset" GitHub source ...`.
- Dòng 2510 · `https://github.com/VERGE-PROJECT/OAI_RAN_KPM_dataset`.
- Dòng 2511 · `'dataset consists'`.
- Dòng 2900 · `'PRB'`.
- Dòng 2901 · `https://dl.acm.org/doi/10.1145/3615453.3616509`.

## Phiên 2 · Phản tìm có sổ kết quả

`web.run` sàng năm 2021–2026 từ mới đến cũ trong các hit liên quan. Kết quả được lọc theo domain trong câu truy vấn khi có thể. Một số truy vấn dùng cụm năm, một số dùng domain, và các lần tra cứu giữ nguồn gốc nằm ngoài dải khi cần. `scholar_search.search_papers` nhận filter năm trực tiếp. Tệp [search_results.json](search_results.json) ghi từng câu truy vấn nguyên văn, tool, bộ lọc và toàn bộ title/URL trả về được sàng. Với batch gộp, công cụ trả một danh sách chung, vì vậy số sàng tính trên batch và một hit có thể lặp giữa các batch. Số giữ là số công trình/nguồn cần kiểm sâu hoặc dùng làm đối chiếu trong batch. Các nhóm S2-A đến S2-N có 29 truy vấn và 136 hit đã sàng, gồm các mục trùng lặp. Không có hit nào xác nhận tỷ lệ vượt ngưỡng trên cell-bin thương mại.

| Mã | Loại và phạm vi | Sàng | Giữ và lý do |
|---|---|---:|---|
| S2-A | Từ khóa operator, busy-hour, TRAI, KPM | 18 | 5 nguồn kiểm sâu gồm OAI/FlexRIC, Turkcell live, Colosseum, ETSI và Huang–Duan. ETSI định nghĩa đúng counter, thiếu quan sát thực. Xếp virtual testbed, patent và mô tả API ra ngoài mẫu số field. |
| S2-B | Từ khóa theo domain IEEE DataPort, IEEE Xplore/ACM, Zenodo, Kaggle | 9 | 1 đầu mối Kaggle có UL PRB tách hướng. Các kết quả Zenodo còn lại gồm báo cáo nền tảng, simulation và mục lạc đề. DataPort có chặn robots. |
| S2-C | Lần theo Turkcell, Kaggle/Wrona, busy-hour, arXiv | 18 | 4 nhóm giữ gồm Turkcell, Kaggle cùng biến thể 4G, Huang–Duan và Jiangsu. Bỏ các patent và trang chỉ lặp định danh. |
| S2-D | Tra cứu Madrid và cặp Notre Dame, mở PDF/HTML công khai | 12 | 2 công trình Notre Dame để kiểm có raw. Ứng viên còn lại là chỉ mục, profile hoặc bản sao. Madrid được đóng qua Crossref MCP và README tác giả sau hai lỗi Crossref 429. |
| S2-E | Từ khóa theo schema Kaggle và KPI busy-hour | 18 | 2 nhóm giữ là Kaggle và TRAI. Notebook/blog cho thấy schema từng được dùng, không xác thực điều kiện phát hành raw. Quy định TRAI cho benchmark, thiếu mẫu quan sát. |
| S2-F | Từ khóa arXiv, DataPort, Scholar/Semantic Scholar, Zenodo/GitHub | 18 | 3 nhóm giữ gồm CTTC/VERGE OAI, Colosseum và Jiangsu. Các repo triển khai chuẩn, tập tổng hợp, DL testbed và bài ngoài miền bị loại khỏi thống kê thương mại. DataPort bị chặn robots. |
| S2-G | Tra cứu tác giả, poster và chương trình Notre Dame | 18 | 2 hồ sơ chính chủ để kiểm công bố endpoint, poster PHY và chương trình QoE. Trang còn lại là hồ sơ tác giả hoặc nội dung khác. |
| S2-H | `scholar_search.search_papers`, năm 2021–2026, limit 20 | 20 | 2 đối chứng đọc abstract gồm *Forecasting Busy-Hour Downlink Traffic* và *Performance Comparison of 5G NR Uplink MIMO and Uplink Carrier Aggregations*. Thiếu UL PRB theo cell-bin. Tool trả từ arXiv, 13/20 hit ngoài dải năm, đã loại theo năm thực tế. |
| S2-I | arXiv, O-RAN KPM và UL PRB | 0 | 0, lượt riêng không trả hit. Các kết quả Colosseum/OAI từ S2-F còn được giữ. |
| S2-J | IEEE Xplore, commercial LTE busy-hour | 0 | 0, lượt riêng không trả hit trong web index. |
| S2-K | ACM DL, public commercial UL traces | 0 | 0, lượt riêng không trả hit trong web index. |
| S2-L | Zenodo và IEEE DataPort, UL PRB public KPI | 1 | 0. Zenodo *Noche Magna* lạc đề, DataPort có chặn robots. |
| S2-M | Kaggle, tra feature `PRBUsageUL` | 1 | 1, hồ sơ Kaggle gốc đã thấy ở phiên 1. |
| S2-N | Google Scholar/Semantic Scholar qua chỉ mục web, tải UL thực | 3 | 1 công trình Jiangsu, các kết quả là các trang của cùng PDF. |

Các lượt lookup bổ sung mở đúng bản hoặc trường cần kiểm. Chúng phục vụ xác minh các ứng viên đã giữ, ngoài số hit từ khóa ở trên.

| Lookup | Tool/đích | Kết quả kiểm và lý do |
|---|---|---|
| Định danh 13 hàng K3 | `probe_http.py` tới Crossref, arXiv, FCC, USENIX. `paper_search.get_crossref_paper_by_doi(10.1145/3615453.3616509)`. Mở DOI Madrid ở ACM DL và trang GitLab tác giả. | Crossref REST Madrid hai lần 429, Crossref MCP trả đúng title, proceedings và năm. EdgeBOL 429 rồi 200. Hồ sơ chính chủ cho các định danh còn lại có trong [sổ nguồn](sources.csv). |
| Slovakia | Mở Nature Table 4/Fig. 2, Zenodo 17815388 (Files/README preview), DataCite 10.5281/zenodo.17815388, kiểm link README/ZIP. | Zenodo listing mở, GET README/preview/ZIP 403, DataCite 200. DataCite mô tả sector và 15 phút nhưng thiếu hướng RB. Không suy hướng từ UL/DL byte hoặc CQI. |
| Kaggle và lượt lần theo | Mở Overview/Data/Rules hai slug. Tìm mã field, tên CSV, GitHub code theo slug và tên bài Wrona. HTTP list/download đúng endpoint thử. | Wrona, Table I và đoạn dữ liệu, có `PRBUsageUL`, tập 10 BS, lấy 15 phút trong hai tuần. Các endpoint download trên máy này trả 404, chưa xác nhận quyền tải hoặc license. Thống kê target trong paper là phát hiện lỗi và F1, thiếu tỷ lệ UL PRB theo ngưỡng. [Wrona postprint](https://iris.uniroma1.it/retrieve/2e58182b-675f-4c26-b311-d75b159f92dd/Wrona_postprint_Fully-Decentralized_2025.pdf) · [Kaggle schema](https://www.kaggle.com/competitions/anomaly-detection-in-cellular-networks/overview) |
| KPM live đối chiếu testbed | Mở Turkcell README và WWRF #50, CTTC/VERGE OAI README, Colosseum §§3–4 và repo, TelecomTS dataset card. | Turkcell giữ raw PRB vì nhạy cảm. OAI/FlexRIC có UL riêng ở testbed. Colosseum ghi KPM trong môi trường twinning, TelecomTS thu trên 5G testbed. Không gộp các tập thử vào denominator field. [Turkcell](https://github.com/VERGE-PROJECT/Real-5G-Network-Dataset) · [CTTC](https://github.com/CTTCADAPTRU/OAI-KPM-dataset) · [Colosseum](https://arxiv.org/html/2409.16217) · [TelecomTS](https://huggingface.co/datasets/AliMaatouk/TelecomTS) |
| Field giờ bận và đối chứng | Mở publisher/PDF của Huang–Duan, Jiangsu, DK-Root, Wrona; arXiv:2207.01373 và 2511.16751; TRAI Gazette; ETSI TS 132 425. | Hai nguồn thương mại còn lại đo tải DL giờ bận hoặc throughput UL theo chế độ UE, thiếu tỷ lệ UL PRB cell-bin. ETSI minh định full utilization `RRU.PrbCongestionUl`, một counter khác với phần trăm PRB dùng trung bình. [DL busy-hour](https://arxiv.org/abs/2207.01373) · [UL MIMO/CA](https://arxiv.org/abs/2511.16751) · [ETSI §4.5.9.2](https://www.etsi.org/deliver/etsi_ts/132400_132499/132425/18.00.00_60/ts_132425v180000p.pdf#page=67) |
| Notre Dame và replay | arXiv abs và PDF hai phiên bản, poster SpectrumX, ACM WiNTECH program, kết quả tìm chính chủ. | HTTP 200 cho metadata/poster/program, URL data raw `not recoverable` trong nguồn đã kiểm. Kiểm đúng `n=completed/attempted` trong Fig. 8(b)/9(b). |
| CDF SCGFailure | GitHub raw ở commit 8ded388, tham chiếu mã vẽ PGF và file mẫu có `time`. | Các lệnh tại dòng 176/192/208 lần lượt đọc đúng CSV A D1, T D1, A D2. Cả ba đường có từng bước CDF đều ứng với một hàng CSV. [Mã vẽ](/home/vantai/papers/r2/p3audit/R12/http/SCG-cdf-plot.tex:176) · [Tính lại](recompute_resume.log) |

Dừng phản tìm sau khi đã kiểm trực tiếp đầu mối có UL PRB riêng, thử truy cập dữ liệu phù hợp, kiểm lại Slovakia và tìm cả các miền operator, giờ bận, KPM testbed. Các lượt hẹp cuối không tìm thêm được nguồn có mẫu số cần thiết. Phạm vi suy luận là những nguồn và endpoint đã kiểm.

## Thời gian và lỗi

CPU-s là user + sys. Wall là tổng thời gian của các nhóm lệnh có đồng hồ `/usr/bin/time`. Các lượt truy vấn web, duyệt tài liệu và viết báo cáo không có CPU/wall tương ứng. `probe_http.py` ghi exit status theo từng curl, nên exit 0 của batch chỉ xác nhận batch hoàn tất.

| Phiên | Bước đo | CPU-s | Wall s | Kết quả |
|---|---|---:|---:|---|
| 1 | `python3 -I R12/probe_http.py R12/http_targets.tsv <scratch/http> R12/http_access.csv` | 1,32 | 37,00 | PASS batch, 31 GET và 47.856.368 byte body. Timeout Madrid, TLS Purdue, Zenodo 403. [Log](http_probe.log) |
| 1 | `python3 -I R12/probe_http.py R12/http_followup.tsv <scratch/http> R12/http_followup.csv` | 0,40 | 2,37 | PASS batch, 9 GET và 2.944.528 byte body. [Log](http_followup.log) |
| 1 | `pdftotext -layout`, ba báo cáo FCC | 0,08 | 0,09 | PASS. [Log](pdf_extract.log) |
| 1 | `python3 -I R12/recompute.py …`, lượt đầu | 0,60 | 0,61 | FAIL ở locator FCC nhầm tài liệu tháng 9, EdgeBOL đã khớp. [Log](/home/vantai/papers/r2/p3audit/R12/recompute_initial.log) |
| 1 | `python3 -I R12/recompute.py …`, dùng các tài liệu FCC đúng | 0,38 | 0,39 | PASS. [Log](recompute.log) |
| 2 | `python3 -I R12/probe_http.py R12/http_resume.tsv <scratch/http> R12/http_resume.csv` | 0,37 | 33,27 | PASS batch, 7 GET và 3.208.734 byte body. PDF IMDEA Twinning tải dở, Wrona 403 qua curl, Kaggle 404. [Log](http_resume.log) |
| 2 | `python3 -I R12/probe_http.py R12/http_plot.tsv <scratch/http> R12/http_plot.csv` | 0,17 | 0,93 | PASS batch, 2 GET và 1.546.135 byte body. Cả mã vẽ SCG và PDF arXiv Twinning tải đủ. [Log](http_plot.log) |
| 2 | `python3 -I R12/recompute.py <scratch/http> <scratch>/edgebol-resume.csv` và đối chiếu `cmp` | 0,47 | 0,48 | PASS, CSV EdgeBOL đồng nhất từng byte. Thời gian đo dành cho Python. [Log](recompute_resume.log) |
| 2 | `python3 -I R12/inspect_artifacts.py <scratch/http>` | 0,36 | 0,36 | PASS, đọc prefix Madrid, đối chiếu schema EdgeBOL và metadata Slovakia. [Log](inspect_artifacts.log) |
| **Tổng cả hai phiên** | Các bước có số đo ở trên | **4,15** | **75,50** | **49 GET, 55.555.765 byte body.** |

`<scratch>` là `/home/vantai/papers/r2/p3audit/R12`. Lượt kiểm checksum chạy `sha256sum -c CHOICES.sha256` trong cả K3 và R12. Hai bộ báo cáo K3 và R12 dùng chung một số PDF đã có, và phép tính R12 dựa trên hai CSV tải mới ở phiên 1 bằng script R12. Không chạy mô phỏng.
