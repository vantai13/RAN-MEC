# Nhật ký sàng lọc tài liệu về kiểm SLO khi chuyển đường

Người phụ trách **Doan Van Tai**. Sàng lọc có AI hỗ trợ (Codex, 07/12/2026), theo đề xuất một RQ từ corpus vòng 2.

**Câu hỏi kiểm prior.** Có công trình nào xác định trước khi chuyển đường nhóm luồng TCP cần mô phỏng vòng kín để giữ quyết định đạt SLO p99 của dịch vụ cùng chia đường? Giữ nguồn nếu có thể làm đổi câu trả lời, cung cấp baseline vòng kín mạnh hoặc xác lập cơ chế reroute tác động vào traffic. Một công trình đã làm cùng quyết định, đầu vào và phương pháp giới hạn phạm vi mô phỏng sẽ buộc thu hẹp hoặc bỏ đề xuất.

Kiểm trước bảng 218 bản ghi, hồ sơ prior A1/A3/A4, final check B và log vòng 2. Đọc chọn mục từ các PDF có sẵn: MirrorNet PDF tr. 13, Jingubang PDF tr. 3–6 ở đoạn traffic snapshot, CausalSim §1 và §2.1, Polyphony §5.3 ở đoạn Workfeed và §4 đối chiếu với hồ sơ trước. Mức lượt này là AI-T ở những phần đã đối chiếu. Mức tác giả đọc **chưa xác nhận trong phiên**.

## Số lượt và phạm vi

| Lượt | Loại | Công cụ và bộ lọc | Xem ở mức tiêu đề hoặc snippet | Giữ mới để đề xuất |
|---|---|---|---:|---:|
| M | Keyword | paper-search OpenAlex và DBLP, tối đa 10 mỗi nguồn mỗi query, không lọc năm | 0 và 10 | 0 |
| W1 | Keyword | Web Search, xếp hạng mặc định, không lọc năm | 30 mục gộp | 0 |
| W2 | Lookup và keyword | Web Search, một query giới hạn miền USENIX | 22 mục gộp | 0 |
| W3 | Lookup và keyword | Web Search, xếp hạng mặc định | 24 mục gộp | 1, Swing, đã xuất hiện ở W2 |
| W4 | Keyword | Web Search, xếp hạng mặc định | 24 mục gộp | 2, Sanaga và Cârpa |
| W5 | Lookup | Web Search, giới hạn miền USENIX và ACM ở hai query | 18 mục gộp | 0, kiểm định danh của ứng viên |

118 mục web gồm kết quả trùng, bản tác giả, video, index, tiêu chuẩn và nguồn ngoài phạm vi. Công cụ gộp kết quả theo lượt nên không có số sàng riêng từng query. Đợt OpenAlex và DBLP cho kết quả rỗng ở query đầu và lệch chủ đề ở query thứ hai. Không dùng kết quả rỗng hoặc các mục web ngoài phạm vi làm bằng chứng về độ phủ. Velo và Kim 2006 giúp nhận diện các dòng kiểm tải và mô phỏng lai, được sàng ở mức abstract hoặc snippet. Không tải PDF mới, không tạo note nội dung và không cập nhật bảng.

## Truy vấn đã chạy

- **M, keyword**: “counterfactual trace driven simulation closed loop TCP congestion control elastic traffic network emulation replay routing” · “cross traffic elasticity closed loop predictive routing traffic engineering application open loop offered load network replay”
- **W1, keyword**: “network what-if analysis routing traffic engineering fixed demand elastic TCP congestion control counterfactual trace replay routing change” · “network digital twin routing change counterfactual closed loop transport TCP trace replay traffic workload CausalSim MimicNet” · “network emulation trace replay traffic preserves congestion control closed loop counterfactual network verification rollout transient TCP” · “traffic engineering elastic traffic oblivious routing offered load TCP counterfactual rerouting application limited transient replay network”
- **W2, lookup và keyword**: “"Verifying maximum link loads in a changing world" Velo NSDI 2025 traffic matrix” · “site:usenix.org "CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation"” · “trace replay "Swing" Vishwanath Vahdat closed-loop network different network conditions SIGCOMM” · “closed-loop network change verification TCP transport transient "routing" counterfactual prediction what-if tail latency "traffic"”
- **W3, lookup và keyword**: “"Prediction-Guided Control in Data Center Networks" Polyphony venue CausalSim inferred workload application demand ns3” · “"Realistic and Responsive Network Traffic Generation" SIGCOMM DOI Swing Vishwanath Vahdat ACM” · “network emulation selective closed loop replay TCP mixed responsive background flows hybrid foreground traffic packet network calculus adaptive simulation what-if” · “"trace replay" "routing changes" TCP sender congestion control application workload network change verification tail latency reroute”
- **W4, keyword**: “network emulator TCP background traffic responsiveness DieCast time dilation nsdi 2009 model background traffic protocol trace DieCast where's the traffic” · “"routing" "what-if" "congestion control" prediction flow-level performance app-limited network traffic evaluation” · “"TCP" "route changes" "rerouting" transient congestion window burst path switch ACK clock TCP WAN study” · “counterfactual network simulation tail latency app limited traffic transport reconfiguration selective reuse traces decision certificate verification”
- **W5, lookup**: “"Evaluating the impact of SDN-induced frequent route changes on TCP flows" CNSM DOI dblp” · “site:usenix.org NSDI 2009 "Recreating" "background traffic" path emulation iPath Sanaga” · “site:dl.acm.org "Realistic and responsive network traffic generation" Vishwanath Vahdat 2006 doi”

## Ba nguồn đề xuất đọc nếu tác giả chọn hướng

| Nguồn | Trạng thái và phần đã sàng | Phần đề nghị đọc và lý do |
|---|---|---|
| Realistic and Responsive Network Traffic Generation | SIGCOMM 2006, abstract bản tác giả. [PDF tr. 1](https://cseweb.ucsd.edu/~kvishwanath/papers/swing-sigcomm06.pdf#page=1) · [DBLP](https://dblp.uni-trier.de/pid/v/AminVahdat.html) | Kiểm cách suy ra workload tầng nguồn và khả năng làm đối chứng khi thay đổi điều kiện WAN. |
| Modeling and Emulation of Internet Paths | NSDI 2009, abstract và snippet mục 2.3 trên proceedings USENIX. [USENIX](https://www.usenix.org/legacy/events/nsdi09/tech/full_papers/sanaga/sanaga_html/index.html) | Kiểm mô hình reactivity và shared bottlenecks trong §2.3, cách đo trong §3.3, và liệu có thể dùng một đáp ứng gọn cho nhóm traffic nền. |
| Evaluating the Impact of SDN-Induced Frequent Route Changes on TCP Flows | CNSM 2017, abstract và snippet bản proceedings, DOI 10.23919/CNSM.2017.8256021. [Hồ sơ trường tác giả](https://pure.etsmtl.ca/en/publications/evaluating-the-impact-of-sdn-induced-frequent-route-changes-on-tc/) · [Proceedings](https://dl.ifip.org/db/conf/cnsm/cnsm2017/1570382299.pdf#page=1) | Kiểm các kịch bản đổi RTT, reordering và nhiều luồng cùng nút cổ chai để đối chiếu cơ chế và chọn miền pilot. |

Dừng sau khi có ba nguồn gần để đề xuất, trong phạm vi một lượt sàng lọc. Ba nguồn chờ tác giả duyệt nếu cần đọc toàn văn. Chưa khảo sát bão hòa và chưa xác nhận novelty.
