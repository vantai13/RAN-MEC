# Nhật ký sàng lọc cho ba hướng NDT 6G và edge

Người phụ trách **Doan Van Tai**. Sàng lọc có AI hỗ trợ (Codex, 07/12/2026), theo yêu cầu phát triển ba hướng từ RQ chuyển đường.

**Câu hỏi sàng lọc.** Với chuyển phiên giữa hai site edge, tài liệu nào đã mô hình hoá phản hồi TCP–RAN và dùng nó cho quyết định duyệt cutover? Với di trú có trạng thái, tài liệu nào đã điều phối lúc mở lưu lượng để tránh retry và gián đoạn radio trùng nhau? Với NDT ghép miền, tài liệu nào dùng mô tả theo pha để giữ quyết định SLO khi cutover làm đổi tải? Những nguồn trùng cả cơ chế và quyết định sẽ buộc thu hẹp hoặc bỏ hướng tương ứng.

Đối chiếu trước với bảng 218 bản ghi, báo cáo RQ gốc, hồ sơ A3 và B3–B4, final check về WAN migration và rollout. SMEC được đọc chọn mục từ PDF có sẵn ở đoạn scheduler và dynamic workload (PDF tr. 4, 12, 14, AI-T ở các đoạn đó). Đối chiếu nguồn mới ở mức tiêu đề, abstract hoặc snippet. Mức đọc của tác giả chưa xác nhận. Không có PDF mới tải về.

| Lượt | Loại và công cụ | Số mục sàng |
|:-----|:-----------------|------------:|
| M | Keyword, paper-search OpenAlex và DBLP, tối đa 10 mỗi nguồn mỗi query | 20 mục OpenAlex, 0 DBLP |
| W1 | Lookup và keyword, Web Search, có bộ lọc miền ITU | 29 |
| W2 | Keyword, Web Search | 31 |
| W3 | Lookup và keyword, Web Search, có bộ lọc miền USENIX | 19 |
| W4 | Lookup, Web Search, lọc miền USENIX, IETF và 5G-LENA | 18 |
| W5 | Lookup và keyword, Web Search | 13 |
| W6 | Lookup, Web Search, một query giới hạn miền ACM, USENIX hoặc Princeton | 19 |

Các lượt web xếp hạng mặc định, không lọc năm. 129 mục web gồm mục trùng, trang chuẩn, bài báo, chỉ mục, video và nội dung ngoài phạm vi. Web Search gộp kết quả nên không có số đếm theo từng query. OpenAlex trả phần lớn mục ngoài giao giữa cutover và phản hồi. DBLP không trả mục từ hai truy vấn dài của lượt M. 

## Truy vấn thực tế

- **M** · “5G edge digital twin radio transport feedback mobile traffic steering latency TCP end to end” · “edge service migration cutover retries retry amplification tail latency”
- **W1** · “site:itu.int IMT-2030 M.2160 framework immersive communication ubiquitous connectivity AI communication integrated sensing 6G” · “5G multi access edge computing "SMEC" Zhang NSDI OpenAirInterface RAN SLO transport compute” · “NeuralEmu in situ Measurement Driven ML based High Fidelity 5G Network Emulation CellReplay nsdi SIGCOMM official” · “5G edge service relocation traffic steering new sessions make before break MEC QUIC TCP RAN slicing congestion control cutover tail latency digital twin”
- **W2** · “edge service migration handover retries retry storm delay client wake reconnect SLO retry migration cutover ReSync EdgeWarp mobile edge computing” · “microservice retries overload retry amplification SLO tail latency paper metastable failures automatic retry overload NSDI OSDI retry budget synchronized” · “multi domain network digital twin 6G RAN transport edge confidential service curve network calculus multi domain latency contract TCP feedback pre deployment SLO” · “5G cross domain end to end slicing SLA decomposition Odin network calculus RAN transport p99 service curves guarantee edge paper”
- **W3** · “site:usenix.org "CellReplay: Towards accurate record-and-replay for cellular networks"” · “"NeuralEmu" "in situ" 5G network emulation SIGCOMM DOI” · “site:usenix.org metastable failures wild NSDI 2022 retries load spike trigger” · “"digital twin" "service curve" "multi-domain" latency network calculus assume guarantee contract traffic dynamic multi domain 5g”
- **W4** · “site:usenix.org "Application-Level Service Assurance with 5G RAN Slicing" Zipper” · “site:arxiv.org "Warping the Edge" EdgeWarp published 2026 ReSync coordinated live migration edge” · “site:datatracker.ietf.org "Network Digital Twin (NDT)" "Reference Architecture" NMRG” · “site:cttc-lena.gitlab.io nr 5G-LENA ns-3 scheduler proportional fair 5g documentation”
- **W5** · “"Warping the Edge: Where Instant Mobility in 5G Meets Stateful Applications" venue EdgeWarp” · “"ReSync: Coordinated Live-Migration for Stateful Containers in Mobile Edge Computing"” · “"Toward Composable Network Digital Twins" 2609.18704 "Modular Multi-Domain Digital Twin" 2606.13069” · “"multi-domain" "network calculus" "service curves" domain abstraction end-to-end latency deterministic networking 5g contract topology hidden”
- **W6** · “"Stochastic Delay Bound Prediction Enabled by Network Calculus in TSN" 5G Wiley doi” · “"Toward Composable Network Digital Twins: A Subgraph-Based Latency Prediction Study" 2609.18704” · “"NeuralEmu: in situ Measurement-Driven" Wan Xie Jamieson site:dl.acm.org OR site:usenix.org OR site:cs.princeton.edu” · “"A Reference Functional Architecture for Network Digital Twins in 6G Systems" network digital twin cross domain”

## Ba nguồn ưu tiên nếu phát triển tiếp

| Nguồn | Mức đã sàng | Tác động đến RQ |
|:------|:------------|:-----------------|
| [NeuralEmu, arXiv 2604.26080](https://arxiv.org/abs/2604.26080) | Abstract arXiv, định danh DBLP. Chưa xác nhận bản xuất bản. | Hướng 1. Kiểm dữ liệu đầu vào, khả năng mô hình hoá phản hồi thành phần và cách dựng đối chứng mạnh cho mô phỏng RAN. |
| [Metastable Failures in the Wild, OSDI 2022](https://www.usenix.org/conference/osdi22/presentation/huang-lexiang) | Abstract USENIX và snippet. | Hướng 2. Phân biệt retry burst ngắn với cơ chế duy trì overload, kiểm cách xác lập đối chứng retry. |
| [Stochastic Delay Bound Prediction Enabled by Network Calculus in TSN-5G Cross-Domain Networks](https://doi.org/10.1049/cmu2.70182) | Abstract nhà xuất bản, IET Communications 2026. | Hướng 3. Kiểm xử lý burst và điều kiện của cận trễ đa miền trước khi nhận khác biệt về mô tả theo pha cutover. |

CellReplay và Zipper được sàng ở mức abstract làm đối chứng trực tiếp, cùng ReSync, EdgeWarp, Odin và Ding theo hồ sơ cũ và trang định danh. Dừng sau một lượt sàng có mục tiêu và chọn ba nguồn ưu tiên. Lượt tìm này chưa kiểm novelty toàn diện. Chưa có thử nghiệm hay kết quả đánh giá hệ thống.
