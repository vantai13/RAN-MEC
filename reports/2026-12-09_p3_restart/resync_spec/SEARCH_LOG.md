# Tìm các bài dùng ReSync hoặc CSM làm baseline

Ngày 09/12/2026, UTC+7. Câu hỏi là tài liệu công bố sau mỗi bài có triển khai, mô phỏng hoặc báo kết quả cho arm mang cơ chế ReSync hay CSM hay không. Trích dẫn trong related work, so sánh kiến trúc bằng lời và số liệu dẫn lại được ghi nhận riêng. Dùng ngày xuất bản trực tuyến làm mốc cho từng bài, 24/07/2026 cho ReSync và 10/11/2023 cho CSM. Bản gốc, tr. 21044 và 7084. [ReSync](https://doi.org/10.1109/TMC.2026.3716750), [CSM](https://doi.org/10.1109/TMC.2023.3331773).

## Truy vấn và số kết quả

Số web là số mục công cụ trả về để sàng, gồm bản trùng, trang tác giả và kết quả sai chủ đề. Tổng 73 mục của sáu lần tìm riêng có thể trùng nhau. Không dùng tổng này làm số bài trích dẫn. Số OpenAlex là số work trên trang forward citation của seed DOI tại lần tra.

| Loại | Công cụ, truy vấn hoặc bộ lọc | Mục trả về | Sau sàng |
| --- | --- | ---: | --- |
| Lookup và keyword | Web, `"ReSync: Coordinated Live-Migration for Stateful Containers in Mobile Edge Computing"` | 12 | Metadata bài gốc và backward links |
| Lookup | Web, `"10.1109/TMC.2026.3716750"` | 12 | Metadata bài gốc và backward links |
| Keyword | Web, `"ReSync" "Scheuer" "migration" baseline` | 12 | Một work trích ReSync đã có trong OpenAlex |
| Lookup và keyword | Web, `"Seamless Cross-Edge Service Migration for Real-Time Rendering Applications"` | 18 | CORMO-RAN và Xia et al. có trong OpenAlex, một preprint UAV ngoài danh sách đó |
| Keyword | Web, `"10.1109/TMC.2023.3331773" "migration" baseline` | 13 | Web3D và preprint UAV đã thấy |
| Keyword | Web, `"Cloud-assisted service migration" "CSM" baseline dual rendering` | 6 | Có dấu vết bài ICPADS object detection trong OpenAlex |
| Forward | OpenAlex `get_citing_papers` với DOI `10.1109/TMC.2026.3716750`, tối đa 100 | 1/1 | 1 trích dẫn xác minh ở §1 và §3, 0 baseline |
| Forward | OpenAlex `get_citing_papers` với DOI `10.1109/TMC.2023.3331773`, tối đa 100 | 15/15 | 15 work riêng biệt qua DOI. 0 baseline được xác minh |
| Forward | Semantic Scholar với `DOI:10.1109/TMC.2026.3716750` và `DOI:10.1109/TMC.2023.3331773`, limit 100/bài | Không có kết quả kiểm được | Hai lần gọi bị hủy vì công cụ exec thiếu phê duyệt tương tác. Không tính là 0 trích dẫn. |

OpenAlex trả về một trang cho mỗi seed, hai HTTP request, không bị cắt. Seed ReSync là W7170349968. Seed CSM là W4388579715. [ReSync trên OpenAlex](https://openalex.org/W7170349968), [CSM trên OpenAlex](https://openalex.org/W4388579715).

Hai batch thăm dò qua Web trả 18 mục cho bốn truy vấn `"ReSync: Coordinated Live-Migration for Stateful Containers in Mobile Edge Computing" "baseline"`, `"10.1109/TMC.2026.3716750"`, `"Seamless Cross-Edge Service Migration for Real-Time Rendering Applications" "baseline"` và tên đầy đủ CSM. Batch thứ hai trả 18 mục cho `"ReSync" "Scheuer" "migration" baseline -canyam -eurekamag`, `"Cloud-assisted service migration" "CSM" baseline dual rendering`, `"10.1109/TMC.2023.3331773" "migration" baseline` và `"MOSE" service migration handover edge migration 2022`. Truy vấn MOSE chỉ dùng kiểm năm để xếp ladder.

## Work đã sàng

Với mỗi dòng có mã trong bảng dưới, Web tìm hai truy vấn trong cùng một lần gọi. Template là `"<tựa đề của work>" "CSM"` và `"<tựa đề của work>" "Seamless Cross-Edge Service Migration"`. Dòng R1 thay hai vế bằng `"ReSync"` và `"Scheuer"`. C11 đọc trực tiếp bản tác giả cung cấp. C16 đến từ tìm theo tựa đầy đủ ở trên. Tên đầy đủ ở đầu liên kết cho phép lặp đúng truy vấn.

| Mã | Work, năm, venue và dạng truy cập | Mục web theo tên | Mức kiểm và kết quả |
| --- | --- | ---: | --- |
| R1 | [Migration as a Steady-State Execution Primitive](https://arxiv.org/abs/2610.32720), 2026, arXiv 2610.32720, OA. Metadata arXiv ghi đã được chấp nhận tại IoT 2026 | 3 | Kiểm §1, §2.2 và §3. Làm thí nghiệm checkpoint/restore, pre-copy và post-copy trong WAMR, còn nhắc ReSync ở §1 và §3. [Toàn văn](https://arxiv.org/html/2610.32720) |
| C1 | [AI-Driven Handover Management and Load Balancing Optimization in Ultra-Dense 5G/6G Cellular Networks](https://www.mdpi.com/2227-7080/13/7/276), 2025, Technologies, OA | 4 | Kiểm §2–5 và tài liệu [9]. Dẫn làm bối cảnh XR/QoS. |
| C2 | [Quality of Experience-Oriented Cloud-Edge Dynamic Adaptive Streaming](https://www.mdpi.com/2073-8994/17/2/194), 2025, Symmetry, OA | 2 | Bài khảo sát. Kiểm toàn văn web theo [104] và DOI trong danh mục, chưa thấy thí nghiệm chạy CSM. |
| C3 | [Remote Rendering for Virtual Reality](https://arxiv.org/html/2507.00623), 2025, MeditCom, DOI 10.1109/MEDITCOM64437.2025.11104418, bản arXiv OA 2507.00623 | 0 | Citation [20] ở §II. Phép đo §IV, Bảng I–III so framework và giao thức multimedia. |
| C4 | [Delay- and Resource-Aware Satellite UPF Service Optimization](https://doi.org/10.1109/TMC.2024.3494043), 2024 online, 2025 số báo, IEEE TMC | 12 | OpenAlex và metadata. Chưa có bản toàn văn truy cập được để kiểm arm. |
| C5 | [CORMO-RAN](https://research.chalmers.se/publication/553297/file/553297_Fulltext.pdf), 2026, IEEE TMC, DOI 10.1109/TMC.2026.3715058, PDF mở ở Chalmers | 3 | §II và tài liệu [22] mô tả CSM trong related work. Các phần đánh giá ở tr. PDF 8–16 bàn về xApp và các cấu hình migration/energy của hệ RAN. |
| C6 | [Distributed cache optimization for Metaverse scenarios under 3D Gaussian Splatting rendering](https://doi.org/10.1016/j.future.2025.108038), 2025 online, 2026 số báo, FGCS | 0 | OpenAlex và metadata. Publisher trả nội dung giới hạn. Chưa kiểm arm. |
| C7 | [A Fair and Efficient Resource Allocation Algorithm for Cloud Rendering Jobs](https://doi.org/10.1109/TSC.2025.3570847), 2025, IEEE TSC | 1 | OpenAlex và abstract. Chưa kiểm arm. |
| C8 | [Context-Aware AIGC Service Migration in Edge Intelligence Networks via Transformer DRL](https://hub.hku.hk/handle/10722/380374), 2026, IEEE TSC, DOI 10.1109/TSC.2026.3656910 | 3 | OpenAlex và abstract ở HKU. Repository không có file. Chưa kiểm được phần baseline. |
| C9 | [Enabling Streaming Analytics for Digital Twin Applications in Mobile Edge Computing Networks](https://www.cs.cityu.edu.hk/~weliang/papers/XLXRLXXZLF26.pdf), 2026, IEEE TPDS, DOI 10.1109/TPDS.2026.3673833, PDF đọc được | 2 | §I, tr. 1296, và tài liệu [9] dẫn cho nhu cầu tài nguyên. Các cấu hình so sánh ở §VII và Hình 4–10 đánh giá thuật toán placement/model selection. |
| C10 | [Quantum-Enhanced Multi-Agent Reinforcement Learning for Ubiquitous LLM Inference via Embodied UAV Swarms](https://doi.org/10.1109/TCCN.2026.3716252), 2026, IEEE TCCN | 3 | OpenAlex và metadata/abstract. Chưa kiểm arm. |
| C11 | [ReSync](https://doi.org/10.1109/TMC.2026.3716750), 2026, IEEE TMC, PDF do tác giả dự án cung cấp | Đọc trực tiếp | AI-F. CSM ở §VII, tr. 21058 và tài liệu [55], tr. 21060. §V-C, Hình 15–16 không chạy CSM. |
| C12 | [BSTL](https://doi.org/10.1109/ICWS67624.2025.00064), 2025, IEEE ICWS | 0 | OpenAlex và metadata/abstract. Chưa kiểm arm. |
| C13 | [Hierarchical Reinforcement Learning-Based Dual-Objective Caching Optimization for Dynamic–Static Metaverse Scenes](https://doi.org/10.1109/TMC.2026.3683656), 2026, IEEE TMC | 2 | OpenAlex và abstract. Chưa kiểm arm. |
| C14 | [Optimisation of Web-Edge-Cloud Intelligent Collaborative Rendering System for Dynamic Web3D Scenes](https://doi.org/10.1007/978-3-032-22264-0_39), CGI 2025, ấn bản Springer ghi 2026 trong chỉ mục OpenAlex | 1 | Tra cứu [danh mục công khai](https://ouci.dntb.gov.ua/en/works/7WjKXRwD/), có CSM ở mục 18. Chưa kiểm arm. |
| C15 | [Millisecond-Level Live Migration of Object-Detection Applications in Edge Environments](https://doi.org/10.1109/ICPADS67057.2025.11323197), 2025, IEEE ICPADS | 1 | OpenAlex và [trang có danh sách trích dẫn](https://www.researchgate.net/publication/399791103_Millisecond-Level_Live_Migration_of_Object-Detection_Applications_in_Edge_Environments) cho thấy có CSM. Chưa xem được mục đối chứng của bài. |
| C16 | [Predictive Scheduling and Model Sharing for Continuous UAV Edge Inference](https://arxiv.org/abs/2605.02180), 2026, arXiv 2605.02180 v2, OA | Từ lookup CSM | Ngoài 15 work OpenAlex. Kiểm §II mục Mobility-Aware Service Continuity, tài liệu [15], và phần đánh giá tại bản HTML. [Toàn văn](https://arxiv.org/html/2605.02180) |

Các tựa rút gọn dùng để hiển thị ở R1, C2, C3, C5 và C12. Tựa chính xác đã đưa vào truy vấn lần lượt là `Migration as a Steady-State Execution Primitive: A Runtime for Virtual Stationarity in Low-Earth Orbit`, `Quality of Experience-Oriented Cloud-Edge Dynamic Adaptive Streaming: Recent Advances, Challenges, and Opportunities`, `Remote Rendering for Virtual Reality: Performance Comparison of Multimedia Frameworks and Protocols`, `CORMO-RAN: Energy Efficiency at the Near-RT RIC via Lossless Migration of O-RAN xApps` và `BSTL: Bayesian Signal Temporal Logic for Predictive Edge Service Monitoring`.

Tra cứu bổ sung từng bài dùng tựa đầy đủ của C8 với `TFSCM "compared"` (12 mục), cụm `"Millisecond-Level Live Migration" "132.8" "baseline"` (0), tựa đầy đủ của C4 với `comparison` (14), của C6 và C7 với `baseline` (13 và 12), cụm `"Hierarchical Reinforcement Learning-Based Dual-Objective Caching Optimization" baseline` (12), của C10 với `Q-MAA2C baseline` (9), cụm `"BSTL: Bayesian Signal Temporal Logic" baseline "B​​STL"` (14), và tựa rút gọn `"Optimisation of Web-Edge-Cloud Intelligent Collaborative Rendering System" comparison` (12). Chạy thêm `filetype:pdf` cho ba cụm `"Millisecond-Level Live Migration of Object-Detection Applications"`, `"Context-Aware AIGC Service Migration"`, `"Delay- and Resource-Aware Satellite UPF Service Optimization"` kèm truy vấn tựa Crossport. Batch trả 15 mục và không đưa ra PDF đối chứng cần đọc. Bốn truy vấn đồng thời kết hợp Crossport với CSM hoặc tựa CSM, ReSync DOI với `compare OR comparison OR evaluated` và `"Seamless cross-edge" "CSM" "compared with" service migration rendering` không trả mục nào. Các lượt mở theo DOI của C4, C6–C8, C10, C12–C15 gặp lỗi truy cập nội dung qua Web. Đối chiếu thêm trang repository HKU và danh mục mở cho các dòng tương ứng.

## Kết quả và giới hạn

OpenAlex cho **1** work trích ReSync và **15** work trích CSM. Web bổ sung **1** preprint trích CSM ngoài 15 work đó. Xác minh đủ phần liên quan để loại vai trò baseline ở **1/1** ứng viên ReSync và **7/16** ứng viên CSM. **9/16** ứng viên CSM còn thiếu phần thực nghiệm để loại trừ dứt khoát. Có **0** bài được xác nhận chạy ReSync hoặc CSM làm baseline trong phần đã kiểm. Dừng sau khi mở phần đánh giá đọc được, chạy truy vấn chính xác và tìm thêm bản toàn văn cho các ứng viên gần nhất. Số trích dẫn có thể thay đổi theo chỉ mục và thời điểm.
