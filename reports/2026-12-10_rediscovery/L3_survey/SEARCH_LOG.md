# L3. Nhật ký tìm và sàng lọc

**Ngày** 10/12/2026. **Người phụ trách** Doan Van Tai.

**Câu hỏi lọc** Ứng dụng tương tác qua 4G hoặc 5G thật thất bại ra sao, kéo dài hoặc lặp bao lâu, và nguồn đã đo ở tầng nào?

Giữ một công trình một lần theo DOI/arXiv hoặc tiêu đề chuẩn hóa. Đọc title và metadata ở vòng đầu. Bản có khả năng phù hợp được kiểm thêm theo abstract và các mục setup, kết quả hoặc tài liệu chính thức. Chỉ tính số bài có trong TABLE.csv khi có số đo định lượng và locator PDF đã kiểm. Số giữ theo query là số bài trong bảng mà query đó tìm lại được, nên có thể trùng giữa các query.

## OpenAlex và sàng lọc từng bài

Công cụ **paper_search.search_openalex**. Bộ lọc `from_publication_date:2022-01-01`, tối đa 24 mục hiển thị mỗi query. Các nhãn dưới đây mô tả lý do dừng sàng trong đợt này.

### O01. 5G cloud gaming commercial network measurement quality latency

Nhận 24 mục. Giữ 3 bài cho bảng. Không có lỗi từ tool.

- Enhancing Performance in Programmable 5G Networks, Blockchains, and Cloud Gaming (2024, `W7217111833`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Evolving Mobile Cloud Gaming with 5G Standalone Network Telemetry (2024, `10.48550/arxiv.2402.04454`) · giữ trong bảng với ID Telesa.
- Video Streaming and Cloud Gaming Services Over 4G and 5G: A Complete Network and Service Metrics Dataset (2023, `10.1109/mcom.005.2200719`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- A comparative measurement study of cross-layer 5G performance under different mobility scenarios (2024, `10.1016/j.comnet.2024.110952`) · giữ trong bảng với ID CrossLayer.
- ZGaming: Zero-Latency 3D Cloud Gaming by Image Prediction (2023, `10.1145/3603269.3604819`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- The Transformative Impact of 5G Technology on Digital Entertainment: Advancing Streaming, Cloud Gaming, and Interactive Media Experiences (2025, `W7219961094`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- An Analysis of Cloud Gaming Platforms Behaviour Under Synthetic Network Constraints and Real Cellular Networks Conditions (2023, `10.1007/s10922-023-09720-9`) · Chưa truy cập bản PDF đủ để kiểm locator.
- Positioning in 5G and 6G Networks—A Survey (2022, `10.3390/s22134757`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Improving Cloud Streamed Gaming Quality using Latency Compensating GamePlay Enhancements (2024, `10.22555/pjets.v12i1.1111`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Cloud Native Network Slice Orchestration in 5G and Beyond (2023, `10.70675/2790b9b2z863cz49d7zab05z8ff918e5eec7`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Cloud VR on 5G: A Performance Validation in Industrial Scenarios (2024, `10.1109/ojcoms.2024.3413328`) · giữ trong bảng với ID IndustrialVR.
- Evolution of Non-Terrestrial Networks From 5G to 6G: A Survey (2022, `10.1109/comst.2022.3199901`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- 5G Network: techniques to Increase Quality of Service and Quality of Experience (2022, `10.22247/ijcna/2022/214508`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Resource Allocation in Multi-access Edge Computing for 5G-and-beyond networks (2023, `10.1016/j.comnet.2023.109720`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Zero Touch Management: A Survey of Network Automation Solutions for 5G and 6G Networks (2022, `10.1109/comst.2022.3212586`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Reducing latency and jitter in 5G radio access networks (2022, `10.70675/d8048253zf45fz4136z9c3fz3cf364403791`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Objective Quality Metrics Assessment for Cloud Gaming (2023, `10.2478/bhee-2023-0005`) · Bài gaming/video nhưng không thấy đồng thời edge gần, RAN thật và số suy giảm có locator.
- Cloud Gaming: Redefining the Future of Entertainment beyond Conventional PCs (2025, `10.70454/jricst.2025.20404`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Measurements and Analyses of 4G/5G Mobile Broadband Networks: An Overview and a Case Study (2023, `10.1155/2023/6205689`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Utilization of cloud RAN architecture with eCPRI fronthaul in 5G network (2023, `W7132974441`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Evaluation of Uplink Video Streaming QoE in 4G and 5G Cellular Networks Using Real-World Measurements (2025, `10.1109/access.2025.3554340`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- 5G-MAP: Demystifying the Performance Implications of Cloud-Based 5G Core Deployments (2025, `10.1145/3680207.3723492`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- 5G Business Models for Mobile Network Operators—A Survey (2022, `10.1109/access.2022.3205011`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- BUFFERBLOAT, NOT THE RADIO: LATENCY IN A MULTI-USER 5G STANDALONE NETWORK (2026, `10.26577/jpcsit5320267`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.

### O02. 5G mobile augmented reality edge real world latency measurement

Nhận 24 mục. Giữ 0 bài cho bảng. Không có lỗi từ tool.

- 5G MEC Computation Handoff for Mobile Augmented Reality (2024, `10.1109/metacom62920.2024.00032`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Towards Optimising Transport Protocols on the 5G Edge for Mobile Augmented Reality (2023, `10.1145/3607546.3616806`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Towards an Evolved Immersive Experience: Exploring 5G- and Beyond-Enabled Ultra-Low-Latency Communications for Augmented and Virtual Reality (2023, `10.3390/s23073682`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Optimization of Mobile Augmented Reality Experience by Integrating Virtual Reality and 5G Networks (2025, `10.70517/ijhsa463746`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Mobile Augmented Reality: User Interfaces, Frameworks, and Intelligence (2023, `10.1145/3557999`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Characterizing Distributed Mobile Augmented Reality Applications at the Edge (2023, `10.1145/3624354.3630584`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- InDepth: Real-time Depth Inpainting for Mobile Augmented Reality (2022, `10.1145/3517260`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- AccuMO: Accuracy-Centric Multitask Offloading in Edge-Assisted Mobile Augmented Reality (2023, `10.1145/3570361.3592531`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Ultra-Reliable Low-Latency in 5G: A Close Reality or a Distant Goal? (2024, `10.1145/3696348.3696862`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Characterization of Mobile Augmented Reality Tasks Supported by Edge Computing Resources (2026, `10.5753/sbrc.2026.19355`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Towards augmented and mixed reality on future mobile networks (2023, `10.1007/s11042-023-15301-4`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- EfMAR: An Outdoor Mobile Augmented Reality Framework for Geospatial Measurements (2026, `10.3390/s26134063`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Networking and Cyber Foraging for Mobile Augmented Reality (2023, `10.1007/978-3-030-67822-7_11`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- A Lightweight Task Offloading Framework for Latency-Sensitive Augmented Reality on Mobile Devices (2026, `10.58346/jowua.2026.i3.124`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Breaking Edge Shackles: Infrastructure-Free Collaborative Mobile Augmented Reality (2022, `10.1145/3560905.3568546`) · Truyền thông khác loại truy cập hoặc ứng dụng ngoài phạm vi.
- Enhancing patient healthcare with mobile edge computing and 5G: challenges and solutions for secure online health tools (2024, `10.1186/s13677-024-00654-4`) · Ngoài chủ đề lọc theo title/abstract.
- 5G on the Roads: Latency-Optimized Federated Analytics in the Vehicular Edge (2023, `10.1109/access.2023.3301330`) · Ngoài chủ đề lọc theo title/abstract.
- Ultra-low latency communication technology for Augmented Reality application in mobile periphery computing (2023, `10.1515/pjbr-2022-0112`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- A Survey on Mobile Edge Computing for Video Streaming: Opportunities and Challenges (2022, `10.1109/access.2022.3220694`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- The Evolution of Mobile Communication: A Comprehensive Survey on 5G Technology (2024, `10.33140/jsndc.04.01.06`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Autonomous Vehicles Enabled by the Integration of IoT, Edge Intelligence, 5G, and Blockchain (2023, `10.3390/s23041963`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- A Proof of Concept Resource Management Scheme for Augmented Reality Applications in 5G Systems (2025, `10.1109/dyspan64764.2025.11115950`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Measurements and Analyses of 4G/5G Mobile Broadband Networks: An Overview and a Case Study (2023, `10.1155/2023/6205689`) · trùng mục đã sàng ở query trước.
- Distributed edge AI architecture for ultra-low latency 5G applications (2025, `10.30574/wjaets.2025.15.2.0520`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.

### O03. 5G teleoperation latency vehicle mobile network edge measurement

Nhận 24 mục. Giữ 3 bài cho bảng. Không có lỗi từ tool.

- Network Latency in Teleoperation of Connected and Autonomous Vehicles: A Review of Trends, Challenges, and Mitigation Strategies (2024, `10.3390/s24123957`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Image and Command Transmission Over the 5G Network for Teleoperation of Mobile Robots (2024, `10.1109/robot61475.2024.10797434`) · Chưa truy cập bản PDF đủ để kiểm locator.
- 5G-Based Low-Latency Teleoperation: Two-Way Timeout Approach (2023, `10.1007/978-3-031-43360-3_38`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Towards Low Latency Networks for Teleoperation (2022, `10.5281/zenodo.18411324`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Case for Vehicle-Edge Collaborative Multi-Sensor Data Fusion for Autonomous Vehicle Teleoperation (2026, `10.23919/ifipnetworking70592.2026.11579007`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Toward 5G Edge Computing for Enabling Autonomous Aerial Vehicles (2023, `10.1109/access.2023.3235067`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Deep Reinforcement Learning Assistance for Resilient Haptic Teleoperation over a 5G Network (2026, `10.48550/arxiv.2610.29511`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Safe Teleoperation of Connected and Automated Vehicles (2023, `10.1002/9781119857433.ch10`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Design and Evaluation of Remote Driving Architecture on 4G and 5G Mobile Networks (2022, `10.3389/ffutr.2021.801567`) · giữ trong bảng với ID RemoteDriving.
- Teleoperating Autonomous Vehicles Over Commercial 5G Networks: Are We There Yet? (2026, `10.1109/ton.2026.3686751`) · giữ trong bảng với ID Teleop5G.
- DoNext: An Open-Access Measurement Dataset for Machine Learning-Driven 5G Mobile Network Analysis (2025, `10.1109/tmlcn.2025.3564239`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Internet of robotic things with a local LoRa network for teleoperation of an agricultural mobile robot using a digital shadow (2024, `10.1007/s42452-024-06106-7`) · Truyền thông khác loại truy cập hoặc ứng dụng ngoài phạm vi.
- A Survey on Enabling XR Services in Beyond 5G Mobile Networks (2024, `10.1109/access.2024.3392509`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- 5G-enhanced Teleoperation in Real-Life Port Environments: Lessons Learned from the 5G-Blueprint Project (2024, `10.1109/eucnc/6gsummit60053.2024.10597023`) · giữ trong bảng với ID PortLessons.
- Network Digital Twin for 5G-Enabled Mobile Robots (2025, `10.1109/wcnc61545.2025.10978546`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Unlocking the power of 4G/5G mobile networks: An empirical dive into quality and energy efficiency in YouTube Edge services (2025, `10.1016/j.comnet.2025.111344`) · Bài gaming/video nhưng không thấy đồng thời edge gần, RAN thật và số suy giảm có locator.
- Predictive Display With Perspective Projection of Surroundings in Vehicle Teleoperation to Account Time-Delays (2023, `10.1109/tits.2023.3268756`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Physics-Informed Deep Reinforcement Learning for Dynamic 5G NR Network Slice Orchestration in AGV Teleoperation (2026, `10.1007/s11277-026-12223-w`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Zero-touch service orchestration in 5G and beyond mobile networks (2023, `10.5821/dissertation-2117-404663`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Mobile Services for Smart Agriculture and Forestry, Biodiversity Monitoring, and Water Management: Challenges for 5G/6G Networks (2023, `10.3390/telecom4010006`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- CSI-Assisted Edge SLAM Testbed Platform for 5G Connected Unmanned Autonomous Vehicles (2026, `10.1109/balkancom71095.2026.11605018`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Remote-Timber: An Outlook for Teleoperated Forestry With First 5G Measurements (2023, `10.1109/mie.2023.3284202`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Communication-Aware Consistent Edge Selection for Mobile Users and Autonomous Vehicles (2024, `10.1109/vtc2024-fall63153.2024.10757784`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Data-Driven, Real-Time Diagnostics of 5G and Wi-Fi Networks Using Mobile Robotics (2025, `10.3390/jsan14060110`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.

### O04. 5G mobile video conferencing measurement cellular network latency

Nhận 24 mục. Giữ 1 bài cho bảng. Không có lỗi từ tool.

- 5G Business Models for Mobile Network Operators—A Survey (2022, `10.1109/access.2022.3205011`) · trùng mục đã sàng ở query trước.
- Realtime mobile bandwidth and handoff predictions in 4G/5G networks (2022, `10.1016/j.comnet.2021.108736`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Measurements and Analyses of 4G/5G Mobile Broadband Networks: An Overview and a Case Study (2023, `10.1155/2023/6205689`) · trùng mục đã sàng ở query trước.
- A Survey on Handover Optimization in Beyond 5G Mobile Networks: Challenges and Solutions (2023, `10.1109/access.2023.3284905`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Data-driven Predictive Latency for 5G: A Theoretical and Experimental Analysis Using Network Measurements (2023, `10.1109/pimrc56721.2023.10293861`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Measuring and Assessing Performance of Mobile Broadband Networks and Future 5G Trends (2022, `10.3390/su14020829`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Measurement analysis and performance evaluation of mobile broadband cellular networks in a populated city (2022, `10.1016/j.aej.2022.10.052`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- A survey on the handover management in 5G-NR cellular networks: aspects, approaches and challenges (2023, `10.1186/s13638-023-02261-4`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- A Survey on Enabling XR Services in Beyond 5G Mobile Networks (2024, `10.1109/access.2024.3392509`) · trùng mục đã sàng ở query trước.
- Mobile Cellular Wireless Networks (2024, `10.1002/9781394267781.ch18`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- 5G LATENCY PERFORMANCE ANALYSIS FOR VIDEO STREAMING APPLICATIONS (2026, `10.30572/2018/kje/170117`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Scheduling Algorithms for 5G Networks and Beyond: Classification and Survey (2022, `10.1109/access.2022.3174579`) · Tổng quan, luận án tổng hợp, hoặc ngoài bài đo gốc.
- Live Free-Viewpoint Video in Immersive Media Production Over 5G Networks (2022, `10.1109/tbc.2022.3154612`) · Có setup đáng xem, chưa xác nhận metric thất bại và locator cho bảng.
- Design and Evaluation of Remote Driving Architecture on 4G and 5G Mobile Networks (2022, `10.3389/ffutr.2021.801567`) · giữ trong bảng với ID RemoteDriving.
- An Analysis 5G Network Latency for Upload and Download: Case Study of 5G Network in Medan City (2024, `10.30596/jcositte.v5i2.20001`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- EFFICIENCY OF MULTIPLE ACCESS OPTIONS FOR 5G AND 6G CELLULAR NETWORKS (2022, `10.36724/2409-5419-2022-14-2-19-26`) · Ngoài chủ đề lọc theo title/abstract.
- Measurements of 5G Standalone Network (2026, `10.47459/cndcgs.2026.37`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- M 2 ATURE: Mobile Multistage Throughput Prediction for Adaptive Video Streaming in Cellular Networks (2026, `10.1145/3724400`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- DoNext: An Open-Access Measurement Dataset for Machine Learning-Driven 5G Mobile Network Analysis (2025, `10.1109/tmlcn.2025.3564239`) · trùng mục đã sàng ở query trước.
- Simulation and Analysis of Mobile Access (SAMA): Cellular Radio Access Network Simulator and Performance Evaluator Applied to 5G (2025, `10.1049/cmu2.70077`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Measurement and Analysis of 4G/5G Mobile Signal Coverage in a Heavy Industry Environment (2024, `10.3390/s24082538`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Throughput Prediction of 5G Network Based on Trace Similarity for Adaptive Video (2024, `10.3390/app14051962`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Effectiveness of Handover Control Parameters on Handover Performance in 5G and beyond Mobile Networks (2022, `10.1155/2022/2266282`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- Network Anomaly Detection in 5G Networks (2022, `10.18280/mmep.090213`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.

### O05. 5G standalone latency measurement commercial network uplink handover

Nhận 24 mục. Giữ 2 bài cho bảng. Không có lỗi từ tool.

- Uplink End-to-End Latency Characterization of a 5G NSA Access Network (2025, `10.1145/3676151.3719381`) · Chưa truy cập bản PDF đủ để kiểm locator.
- Descriptor: Uplink Latency and Radio-KPI Dataset for Multi-Connectivity Evaluation in Commercial 5G Networks (ULR-MC5G) (2026, `10.1109/ieeedata.2026.3716938`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- A survey on the handover management in 5G-NR cellular networks: aspects, approaches and challenges (2023, `10.1186/s13638-023-02261-4`) · trùng mục đã sàng ở query trước.
- Evaluation of Uplink Video Streaming QoE in 4G and 5G Cellular Networks Using Real-World Measurements (2025, `10.1109/access.2025.3554340`) · trùng mục đã sàng ở query trước.
- Measurement-Driven Modeling of End-to-End Latency in an Indoor Private Standalone 5G Network (2026, `10.3390/network6030078`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Optimizing Handover Performance in 5G Networks Using Dual Connectivity (2026, `10.1007/s11277-026-11944-2`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- A Large-Scale Dataset of 4G, NB-IoT, and 5G Non-Standalone Network Measurements (2023, `10.1109/mcom.011.2200707`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Empirical performance analysis and ML-based modeling of 5G non-standalone networks (2024, `10.1016/j.comnet.2024.110207`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Enhancing Container Port Operations: Performance Evaluation of Private 5G Standalone Network (2026, `10.1109/vtc2026-spring68026.2026.11757223`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Experimental Evaluation of Multi-Connectivity Strategies for Reliable Low-Latency Uplink Communications in Rural 5G Networks (2026, `10.1109/ojcoms.2026.3695929`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Performance Evaluation of an Open Source Implementation of a 5G Standalone Platform (2024, `10.1109/access.2024.3367120`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- A First Large-Scale Study of Operational 5G Standalone Networks (2025, `10.1145/3768990`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Me, Network Signal Guru, and 5G Standalone (2025, `10.5281/zenodo.17574038`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- 5Gone: Uplink Overshadowing Attacks in 5G-SA (2026, `10.48550/arxiv.2602.10272`) · Ngoài chủ đề lọc theo title/abstract.
- Teleoperating Autonomous Vehicles Over Commercial 5G Networks: Are We There Yet? (2026, `10.1109/ton.2026.3686751`) · giữ trong bảng với ID Teleop5G.
- M2HO: Mitigating the Adverse Effects of 5G Handovers on TCP (2024, `10.1145/3636534.3690680`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- A study on 5G performance and fast conditional handover for public transit systems (2023, `10.1016/j.comcom.2023.07.020`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- How mature is 5G deployment? A cross-sectional, year-long study of 5G uplink performance (2025, `10.1016/j.comcom.2025.108153`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Towards Intelligent Mobility Management: Customized Handover in 5G O-RAN Networks (2025, `10.1145/3737895.3768302`) · Có workload liên quan nhưng số được gợi ý là mô phỏng, replay hoặc chưa xác định qua radio thật.
- An Experimental Study of Low-Latency Video Streaming over 5G (2024, `10.1109/meditcom61057.2024.10621182`) · giữ trong bảng với ID LowLatency5G.
- Utilizing the VITAL-5G platform to advance 5G standalone integration with vertical industries (2025, `10.1186/s13638-025-02456-x`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.
- Reducing latency and jitter in 5G radio access networks (2022, `10.70675/d8048253zf45fz4136z9c3fz3cf364403791`) · trùng mục đã sàng ở query trước.
- Measuring and Assessing Performance of Mobile Broadband Networks and Future 5G Trends (2022, `10.3390/su14020829`) · trùng mục đã sàng ở query trước.
- Too Many Reports, Too Few Handovers: A Large-Scale Study of Configuration Inefficiencies in Operational 5G Networks (2026, `10.1145/3856978`) · KPI mạng, trace, công cụ hoặc mô hình, giữ làm phụ trợ nếu có ích.

## Trích dẫn xuôi

Công cụ **scholar_search.get_paper_citations**, giới hạn 20 mục/seed, trang đầu. Không gặp 429 trong bốn lượt, nên không dùng nhánh OpenAlex dành cho 429. Seed DOI đầu trả về nhánh MIMO/Ising ngoài ý định, loại toàn bộ sau khi kiểm tiêu đề. Lượt DOI SIGCOMM 2022 trả lỗi 404 ở Semantic Scholar.

### DOI:10.1145/3447993.3448619

Nhận 20 mục. Giữ 0 bài. Còn trang tiếp theo.

- Test in Parallel, Flip in Sequence: A Delta-Encoded Ising Engine for MIMO Detection · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- M-QAM MIMO Maximum-Likelihood Detection with QAOA: ML-Rate Offline Angle Design and Correlated Infinite-Size Spin-Glass Models · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Performance of QUBO-Formulated MIMO Detection Under Hardware Precision Constraints · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- X-ResQ: Parallel Reverse Annealing for Quantum Maximum-Likelihood MIMO Detection with Flexible Parallelism · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Digital Annealing with Parallel Flip Dynamics · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- MMGaP: Multi-User MIMO Detection and Precoding using GPU-assisted Physics-inspired Computation · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- A 10.8mW Mixed-Signal Simulated Bifurcation Ising Solver using SRAM Compute-In-Memory with 0.6us Time-to-Solution · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Unified sparse optimization via quantum architectures and hybrid techniques · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Exploring Intelligent Dynamic Resource Provisioning for Elastic Massive MIMO vRAN · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- High-order-modulation large MIMO detector based on physics-inspired methods · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Design of a Mixed-Signal Compute-in-Memory Ising Solver With Sub-μs Time-to-Solution and Optimal Decaying Noise Profile · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Parallel tempering–inspired distributed binary optimization with in-memory computing · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Optimizing Configuration Selection in Reconfigurable-Antenna MIMO Systems: Physics-Inspired Heuristic Solvers · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Quantum and Quantum-Inspired Computation for NextG MIMO Wireless Communications · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Assessing and advancing the potential of quantum computing: A NASA case study · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- A Mixed-Signal Compute-in-Memory Architecture for Solving All-to-All Connected MAXCUT Problems with Sub-µs Time-to-Solution · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Multi Digit Ising Mapping for Low Precision Ising Solvers · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Optimizing Reconfigurable Antenna MIMO Systems with Coherent Ising Machines · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- X-ResQ: Reverse Annealing for Quantum MIMO Detection with Flexible Parallelism · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.
- Benchmarking the operation of quantum heuristics and Ising machines: scoring parameter setting strategies on optimization applications · MIMO/Ising hoặc workload khác, không có ứng dụng đích ở cấp người dùng.

### DOI:10.1145/3387514.3405882

Nhận 20 mục. Giữ 0 bài. Còn trang tiếp theo.

- Towards 6G's 100‐μ s Latency: A Physical‐Layer Perspective · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Real-Time Mobile Analytics Architectures for Distributed Enterprise Operations · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- From Telemetry to Intelligence: A Data-Centric Survey of O-RAN · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Too Many Reports, Too Few Handovers: A Large-Scale Study of Configuration Inefficiencies in Operational 5G Networks · trùng query trước.
- A Cross-Country Measurement Study of Inter-cell Interference in Cellular Networks · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- The Energy Impact on Mobile Clients of TCP Pacing During Video Streaming · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Cost-Benefit Aware Participation in Federated Learning Client Selection · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- SpecRelay: Amortize or Avoid the Round Trip in Edge-Cloud Speculative Decoding · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Comparative Performance Assessment of 4G and 5G Mobile Networks: Evidence from Municipal-Level Measurements in Colombia · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- DynSL: Resource-Adaptive Model Training across Heterogeneous Edge Devices · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- VAMS: V2V-assisted multipath video streaming for teleoperated driving · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- The Cost of Dreaming: A Survey of Computational Constraints in Generative and Latent World Models · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Energy–Throughput Co-Optimization for Multi-User DNN Inference in Multi-Tier Edge–Cloud Systems · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Bounding Mobile Latency from Network Interconnections · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Beyond QCI: Understanding Performance Competition Between an MVNO and Its Host MNO · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- BALA: A Blockchain-Assisted Lightweight Authentication protocol for IoT-enabled smart metering devices in 5G networks · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Characterizing Inter-Cell Interference in 5G NSA: Insights from a Large-Scale Measurement Campaign · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Measurement-Based Bitrate-Energy-Quality Analysis of Neural Audio Codec Decoders on Laptop and Phone Platforms · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Lizard: Bandwidth-Adaptive Real-Time Video Analytics through Content-Aware Packet Discarding at Last-Mile Edge Routers · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Where Should Agents Live? Energy-Memory Characterization of Agentic AI for the Edge-Cloud Continuum · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.

### DOI:10.1145/3730567.3764434

Nhận 9 mục. Giữ 1 bài. Phản hồi không có trang tiếp theo.

- Seeing Through the Stack: Cross-Layer Observability and Forecasting in Video Streaming · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- LiveART: Scaling WebRTC Ingestion · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Looking at Stars: Analyzing Real-Time Video Conferencing over Starlink · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- PAVE: Mitigating Non-Congestive Delay for Seamless Video Calls over NextG Mobile Networks · đã có trong tập đọc đối chiếu.
- StreamGuard: Exploring a 5G Architecture for Efficient, Quality of Experience-Aware Video Conferencing · giữ trong bảng.
- CellTwin: Reproducible Cellular Network Emulation via High Resolution, in situ Measurement-Driven ML · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- Beyond Wi-Fi: Private 5G for Better Multi-User Quality-of-Experience · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.
- L4Span: Spanning Congestion Signaling over NextG Networks for Interactive Applications · đã có trong tập đọc đối chiếu.
- FlowWise: Stateful Fast-Slow Model Serving for Streaming Traffic Intelligence · chưa xác nhận đủ điều kiện app, mạng và đo đạc để vào bảng từ lượt truy vết này.

- `DOI:10.1145/3544216.3544219` · lỗi 404. Không có bản ghi nhận được, giữ 0.

## Tìm bổ sung và tra chính xác bằng web

Số nhận là số mục hiển thị gồm trang dự án, bài, video, tiêu chuẩn và phiên bản trùng. Số giữ đếm theo tiêu đề có trong bảng, đối chiếu được với PDF dùng thực tế. Kết quả khác gồm tài liệu bối cảnh, bản trùng, trang không phải bài, ngoài phạm vi hoặc chưa có số/locator phù hợp. Lượt tra cứu một DOI hoặc kho dữ liệu không được tính là bài sàng mới.

| Lượt | Query | Công cụ | Số nhận | Số giữ | Lỗi và lý do loại |
| --- | --- | --- | --- | --- | --- |
| W01 | 5G commercial cloud gaming measurements latency stalls edge Lim Xu MobiCom NSDI IMC | web.search_query | 23 | 4 | Các mục còn lại thuộc diện mô tả phía trên |
| W02 | 5G commercial augmented reality mobile edge measurements latency frames MobiCom IMC NSDI CellReplay | web.search_query | 24 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W03 | 5G standalone non standalone tail latency performance mobile edge measurements IMC MobiCom SIGCOMM | web.search_query | 24 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W04 | 5G video conferencing QoE measurement commercial cellular cellular RTT freeze 5G IMC | web.search_query | 23 | 4 | Các mục còn lại thuộc diện mô tả phía trên |
| W05 | 5G edge mobile offloading remote control teleoperation latency commercial measurement application study | web.search_query | 30 | 3 | Các mục còn lại thuộc diện mô tả phía trên |
| W06 | 5G mobile edge RAN scheduling uplink AR XR latency measurement DRX TDD Google paper | web.search_query | 26 | 3 | Các mục còn lại thuộc diện mô tả phía trên |
| W07 | 5G mobility handover cloud gaming extended reality edge latency EdgeWarp LTE | web.search_query | 32 | 3 | Các mục còn lại thuộc diện mô tả phía trên |
| W08 | edge RAN GPU contention CloudRIC Concordia SRSLTE vRAN application tail latency | web.search_query | 24 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W09 | 5G public dataset 5Gophers 5G trace cloud gaming AR latency radio cell identifier | web.search_query | 20 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W10 | mobile network interactive application remote inference AR Jaguar Glimpse Furion Edge LTE latency | web.search_query | 23 | 2 | Các mục còn lại thuộc diện mô tả phía trên |
| W11 | 5G application QoE quantitative comparative measurement 5G mmwave AR cloud gaming COTS trace | web.search_query | 28 | 5 | Các mục còn lại thuộc diện mô tả phía trên |
| W12 | Understanding Impact Cellular RAN induced Delay Video Conferencing Yi MobiCom pdf | web.search_query | 21 | 2 | Các mục còn lại thuộc diện mô tả phía trên |
| W13 | Understanding 5G performance for real-world services SIGCOMM 2022 pdf games AR | web.search_query | 29 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W14 | An Empirical Study of 5G Effect of Edge Transport Protocol Application Performance pdf cloud gaming AR | web.search_query | 27 | 3 | Các mục còn lại thuộc diện mô tả phía trên |
| W15 | Uplink End-to-End Latency Characterization of a 5G NSA Access Network Azuaje PDF uplink | web.search_query | 24 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W16 | CloudRIC Open Radio Access Network shared heterogeneous computing pdf Beaver GPU vRAN | web.search_query | 26 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W17 | 5G dataset EDAF ULR-MC5G Telesa ARMA Domino CellReplay dataset github license | web.search_query | 16 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W18 | remote rendering cloud XR public dataset 5G Yeregui Gonzalez Morin Zenodo telemetry license | web.search_query | 13 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W19 | 5G mobile edge computing mobile multimodal LLM over 5G latency VLM robot private 5G paper | web.search_query | 28 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W20 | Evaluating Cloud VR Gaming Experience 5G mmWave LEO pdf latency application | web.search_query | 31 | 3 | Các mục còn lại thuộc diện mô tả phía trên |
| W21 | 5G remote augmented reality application performance 5G QoE experimental mobile commercial Zhang Kong ARISE pdf | web.search_query | 26 | 5 | Các mục còn lại thuộc diện mô tả phía trên |
| W22 | "Can 5G mmWave support Multi-User AR" Guo pdf arxiv | web.search_query | 18 | 2 | Các mục còn lại thuộc diện mô tả phía trên |
| W23 | "Edge vs Cloud" "Large Language Models Over 5G Networks" pdf | web.search_query | 17 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W24 | "Cloud VR on 5G" Peñaherrera github dataset | web.search_query | 18 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W25 | 5G real cloud gaming dataset public network telemetry GAViST5G IEEE ULR-MC5G Zenodo license packet | web.search_query | 18 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W26 | Domino IMC github dataset 5G trace manifest license Remote Piloting Baltaci mediaTUM dataset | web.search_query | 17 | 2 | Các mục còn lại thuộc diện mô tả phía trên |
| W27 | 5G DRX interactive traffic latency measurement 5G power saving cellular carrier aggregation deactivation cell sleep real measurement frame | web.search_query | 20 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W28 | PAVE Mitigating Non-Congestive Delay Seamless Video Calls pdf | web.search_query | 18 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W29 | L4Span Spanning Congestion Signaling interactive pdf Beyond Wi-Fi Private 5G for Better Multi-User Quality-of-Experience pdf | web.search_query | 18 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W30 | An Analysis of Cloud Gaming Platforms Behaviour Under Synthetic Network Constraints Real Cellular Networks Conditions pdf | web.search_query | 28 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W31 | Evaluation of Uplink Video Streaming QoE in 4G and 5G Cellular Networks Using Real-World Measurements pdf | web.search_query | 27 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W32 | 5G-MAP Demystifying Performance Implications Cloud Based 5G Core Deployments pdf | web.search_query | 30 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W33 | Understanding 5G performance for real-world services Yuan fastly pdf cloud edge | web.search_query | 27 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W34 | Evolving Mobile Cloud Gaming with 5G Standalone Network Telemetry Wan DOI 2025 Telesa Lim Effect of Edge 10124095 | web.search_query | 19 | 3 | Các mục còn lại thuộc diện mô tả phía trên |
| W35 | Leveraging 5G Physical Layer Monitoring for Adaptive Remote Rendering XR DOI Yeregui Experimental Study Low-Latency Video Streaming ORAN Casparsen doi | web.search_query | 20 | 4 | Các mục còn lại thuộc diện mô tả phía trên |
| W36 | 5G Cloud gaming QoE public traces Video Streaming and Cloud Gaming Services Over 4G and 5G Complete Network Service Metrics Dataset | web.search_query | 27 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W37 | CellReplay public trace artifact cellular network 5G github license 5Gophers 5Gdataset ULR-MC5G | web.search_query | 16 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W38 | "Gauging 5G Standalone Performance" Limani DOI | web.search_query | 16 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W39 | "Performance Evaluation of L4S in XR Scenarios" DOI Steininger | web.search_query | 18 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W40 | "Near Real-Time Data-Driven Control of Virtual Reality Traffic" doi Casparsen | web.search_query | 19 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W41 | "Experimental Study of Low-Latency Video Streaming" "Casparsen" 2412.12751 doi | web.search_query | 16 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W42 | "Teleoperating Autonomous Vehicles Over Commercial 5G Networks" doi Fezeu | web.search_query | 20 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W43 | "evolving mobile cloud gaming with 5g standalone network telemetry" Wan arxiv published | web.search_query | 19 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W44 | "Leveraging 5G Physical Layer Monitoring" "11165569" doi | web.search_query | 0 | 0 | Không có kết quả |
| W45 | "PAVE: Mitigating" Goodsol Lee pdf github | web.search_query | 17 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W46 | "An Analysis of Cloud Gaming Platforms Behaviour" 09720 pdf author | web.search_query | 18 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W47 | "Split Rendering with L4S over 5G" Son pdf Huawei | web.search_query | 11 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W48 | site:goodsollee.github.io PAVE Lee | web.search_query | 7 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W49 | "5G" "Image and Command Transmission Over the 5G Network" PDF teleoperation | web.search_query | 18 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W50 | "10.1007/s10922-023-09720-9" hal Marchal pdf | web.search_query | 15 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W51 | "5G-enhanced Teleoperation in Real-Life Port Environments" pdf measured | web.search_query | 18 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W52 | "Can 5G mmWave support Multi-user AR?" DOI OR link | web.search_query | 18 | 2 | Các mục còn lại thuộc diện mô tả phía trên |
| W53 | "Video Streaming and Cloud Gaming Services Over 4G and 5G" "109808" dataset doi | web.search_query | 17 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W54 | "Ghoshal" "Can 5G mmWave Support Multi-user AR" "98785" DOI | web.search_query | 9 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W55 | "2024" "Performance Evaluation of L4S in XR Scenarios" ieee doi 2025 | web.search_query | 15 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W56 | "WebRTC over 5 G" Nakazato measurement Tokyo home pc | web.search_query | 18 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W57 | "Telesa" "Evolving Mobile Cloud Gaming" "10.1109" | web.search_query | 1 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W58 | "Can 5G mmWave Enable Edge-Assisted Real-Time Object Detection" pdf | web.search_query | 18 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W59 | "Domino Data Sets" 10.34770/wrnz-fz39 CC license | web.search_query | 14 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W60 | "A 5G dataset" researchers Raca cell id 1 second | web.search_query | 16 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W61 | "Video Streaming and Cloud Gaming services over 4G and 5G" dataset IEEE DataPort Baena DOI | web.search_query | 18 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W62 | "Beyond throughput, the next generation" Raca 5G "one second" cell identity | web.search_query | 7 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W63 | "EDAF: An End-to-End Delay Analytics Framework" DOI publication | web.search_query | 19 | 0 | Các mục còn lại thuộc diện mô tả phía trên |
| W64 | "Leveraging 5G Physical Layer Monitoring" Yeregui 2025 conference doi IEEE 11165569 | web.search_query | 16 | 1 | Các mục còn lại thuộc diện mô tả phía trên |
| W65 | "5G-enhanced teleoperation in real-life port environments" 10.1109 | web.search_query | 18 | 1 | Các mục còn lại thuộc diện mô tả phía trên |

## Mở hồ sơ, kiểm license và tra OA

| Query hoặc hồ sơ | Công cụ | Số nhận | Số giữ vào bảng | Kết quả |
| --- | --- | --- | --- | --- |
| https://github.com/PrincetonUniversity/Domino-IMC | web.open | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://doi.org/10.14459/2022mp1687221 | web.open | 0 | 0 | Lỗi truy cập qua web |
| https://vbn.aau.dk/ws/files/851947341/Open_Access_Article.pdf | web.open | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://github.com/williamsentosa95/cellreplay | web.open | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://github.com/uccmisl/5Gdataset | web.open | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://doi.org/10.5281/zenodo.10691661 | web.open | 0 | 0 | Lỗi truy cập qua web |
| https://ieeexplore.ieee.org/abstract/document/10124095 | web.open | 0 | 0 | Lỗi truy cập qua web |
| https://snu.elsevierpure.com/en/publications/pave-mitigating-non-congestive-delay-for-seamless-video-calls-ove/ | web.open | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://www.usenix.org/conference/nsdi26/presentation/lee-goodsol | web.open | 0 | 0 | Lỗi truy cập qua web |
| https://github.com/PrincetonUniversity/Domino-IMC · Dataset | web.find | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://github.com/williamsentosa95/cellreplay · traces | web.find | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://github.com/uccmisl/5Gdataset · License | web.find | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://data.europa.eu/data/datasets/10-14459-2022mp1687221?locale=en · license | web.find | 0 | 0 | Không khớp từ khóa |
| https://github.com/hendrikcech/imc22-remote-piloting · data | web.find | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://github.com/csamUMA/5g-multiconnectivity-reliability-evaluation · License | web.find | 0 | 0 | Không khớp từ khóa |
| https://vbn.aau.dk/ws/files/851947341/Open_Access_Article.pdf · DATA AVAILABILITY | web.find | 0 | 0 | Không khớp từ khóa |
| https://github.com/PrincetonUniversity/Domino-IMC/tree/main/data · README | web.find | 0 | 0 | Không khớp từ khóa |
| https://ieee-dataport.org/open-access/processed-uplink-latency-and-radio-kpi-dataset-commercial-5g-multi-connectivity · License | web.find | 0 | 0 | Lỗi truy cập qua web |
| https://mediatum.ub.tum.de/1687221 · license | web.find | 0 | 0 | Lỗi truy cập qua web |
| https://cora.ucc.ie/bitstreams/a0782899-2f0b-4741-9493-2b203db55bea/download · second | web.find | 0 | 0 | Lỗi truy cập qua web |
| https://zenodo.org/records/10691661 · License | web.find | 0 | 0 | Lỗi truy cập qua web |
| https://networking.umn.edu/5gophers · dataset | web.find | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://cloud-gaming-traces.lhs.inria.fr/data.html · datasets | web.find | 0 | 0 | Lỗi truy cập qua web |
| https://www.usenix.org/conference/nsdi24/presentation/ko · EdgeRIC | web.find | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://wanhaoran.github.io/publication/ · Evolving Mobile Cloud Gaming | web.find | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://ieeexplore.ieee.org/abstract/document/11165569 · DOI | web.find | 0 | 0 | Lỗi truy cập qua web |
| https://ece.northeastern.edu/fac-ece/dkoutsonikolas/nuwins/project/dissect_5g_network_perf.html · Multi-user AR | web.find | 1 | 0 | Đọc trang hồ sơ hoặc kiểm tài liệu phát hành |
| https://doi.org/10.34770/wrnz-fz39 · license | web.find | 0 | 0 | Lỗi truy cập qua web |
| https://datacommons.princeton.edu/discovery/ · Domino | web.find | 0 | 0 | Không khớp từ khóa |
| https://ieee-dataport.org/documents/e2e-dataset-video-streaming-and-cloud-gaming-services-over-4g-and-5g · Download | web.find | 0 | 0 | Lỗi truy cập qua web |
| 10.1109/INFOCOM59046.2026.11571323 | paper_search.search_unpaywall | 0 | 0 | Không có bản ghi OA trả về. Kiểm thêm theo trang tác giả hoặc nhà xuất bản. |
| 10.1145/3676151.3719381 | paper_search.search_unpaywall | 0 | 0 | Không có bản ghi OA trả về. Kiểm thêm theo trang tác giả hoặc nhà xuất bản. |
| 10.1145/3544216.3544219 | paper_search.search_unpaywall | 0 | 0 | Không có bản ghi OA trả về. Kiểm thêm theo trang tác giả hoặc nhà xuất bản. |
| 10.1109/ICMEW68306.2025.11152037 | paper_search.search_unpaywall | 0 | 0 | Không có bản ghi OA trả về. Kiểm thêm theo trang tác giả hoặc nhà xuất bản. |
| 10.1007/s10922-023-09720-9 | paper_search.search_unpaywall | 0 | 0 | Không có bản ghi OA trả về. Kiểm thêm theo trang tác giả hoặc nhà xuất bản. |
| 10.34770/wrnz-fz39 | DataCite API, rightsList | 1 | 0 | Creative Commons Attribution 4.0 International |
| 10.14459/2022mp1687221 | DataCite API, rightsList | 1 | 0 | Record không ghi license máy đọc được |
| 10.21227/xp31-0x80 | DataCite API, rightsList | 1 | 0 | Creative Commons Attribution 4.0 International |
| 10.5281/zenodo.10691661 | DataCite API, rightsList | 1 | 0 | Creative Commons Attribution 4.0 International |
| 10.5281/zenodo.8044933 | DataCite API, rightsList | 1 | 0 | Creative Commons Attribution 4.0 International, Open Access |

## Tải và đọc PDF

Nguồn hợp lệ được lưu ở thư mục PDF ngoài Git. Đọc văn bản bằng `pdftotext -layout`, kiểm số trang bằng `pdfinfo`. Render trực tiếp trang số liệu của QCON, Teleop5G, Yeregui và LoopTailor bằng `pdftoppm`. Chỉ sao chép bản thư viện đã có cho nguồn được giữ. Không chạy script trong file tải về.

| Tệp đích | URL tải | Kết quả |
| --- | --- | --- |
| CrossMob | https://fangmingliu.github.io/files/5G_Measurement.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| CloudARmmWave | https://qiangxu1996.github.io/assets/pdf/pam2022-final64.pdf | Lượt đầu tải dở, tải tiếp thành công và kiểm đúng công trình PAM |
| AsyncAR | https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/ems23.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| ARAnchor | https://www.cs.ucr.edu/~jiasi/pub/cellularAR_secon20.pdf | Bản AR UCR không tải được. Lượt đoán arXiv trả sai bài, đã loại khi kiểm tiêu đề |
| CloudTelemetry | https://arxiv.org/pdf/2402.04454 | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| Teleop5G | https://arxiv.org/pdf/2507.20438 | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| RemoteDriving | https://pure.tue.nl/ws/portalfiles/portal/194429806/ffutr_02_801567.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| LowLatencyVideo | https://arxiv.org/pdf/2403.00752 | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| StreamGuard | https://arxiv.org/pdf/2604.26223 | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| ClosedLoop | https://arxiv.org/pdf/2205.05314 | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| London | https://arxiv.org/pdf/2310.14090 | Không lưu được bản PDF đọc được trong lượt này |
| Athena | https://conferences.sigcomm.org/hotnets/2024/papers/hotnets24-258.pdf | Không lưu được bản PDF đọc được trong lượt này |
| Concordia | https://www.microsoft.com/en-us/research/wp-content/uploads/2021/08/concordia-sigcomm21.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| Wheels | https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/imc_rep25.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| TeleopArch | https://arxiv.org/pdf/2606.17654 | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| TelDrives | https://rostandakfezeu.github.io/assets/pdf/ccat3.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| Jaguar | https://about.att.com/ecms/dam/sites/labs_research/content/publications/N_Jaguar_Low_Latency_Mobile_Augmented_Reality_with_Flexible_Tracking.pdf | HTTP 403 |
| Nordic | https://cgi.di.uoa.gr/~ppantaz/publications/2024_Globecom_NordicDat.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| EmpiricalEdge | https://mcyphi.org/anhnguyen/papers/TMC-22-AnhNguyen.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| CloudRIC | https://dspace.networks.imdea.org/bitstream/handle/20.500.12761/1795/mobicom24-final428_authors_v.pdf?sequence=1 | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| CloudARmmWave | https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/pam22.pdf | Lượt đầu tải dở, tải tiếp thành công và kiểm đúng công trình PAM |
| VLM | https://arxiv.org/pdf/2611.37337 | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| ARAnchor | https://arxiv.org/pdf/2007.10956 | PDF sai tiêu đề, loại |
| IndustrialVR | https://vbn.aau.dk/ws/portalfiles/portal/770140219/Cloud_VR_on_5G_A_Performance_Validation_in_Industrial_Scenarios.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| ARAnchor2 | https://www.cs.ucr.edu/~jiasi/pub/cellularAR_secon20.pdf | Không lưu được bản PDF đọc được trong lượt này |
| CloudAR2 | https://qiangxu1996.github.io/assets/pdf/pam2022-final64.pdf | HTTP 404 |
| CloudAR | https://qiangxu1996.github.io/assets/pdf/Ghoshal2022_5GmmWaveMultiUserAR.pdf | Lượt đầu tải dở, tải tiếp thành công và kiểm đúng công trình PAM |
| IndustrialVR2 | https://vbn.aau.dk/files/770140219/Cloud_VR_on_5G_A_Performance_Validation_in_Industrial_Scenarios.pdf | HTTP 403, dùng URL Aalborg khác |
| L4Span | https://arxiv.org/pdf/2510.02682 | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| DatasetGaming | https://riuma.uma.es/xmlui/bitstream/handle/10630/26850/1-s2.0-S1389128623002530-main.pdf?sequence=1 | Không lưu được bản PDF đọc được trong lượt này |
| CellReplay | https://www.usenix.org/system/files/nsdi25-sentosa.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| CloudCore | https://vtechworks.lib.vt.edu/server/api/core/bitstreams/a6243d69-b7e7-43e0-b608-05ae7bb71e4d/content | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| YoutubeEdge | https://repository.essex.ac.uk/40893/1/Unlocking%20the%20power%20of%204G.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| YoutubeQoe | https://smartness2030.tech/wp-content/uploads/2024/05/wcn2024.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| PortLessons | https://www.marquez-barja.com/images/papers/5G-enhanced_Teleoperation_in_Real-Life_Port_Environments_Lessons_Learned_from_the_5G-Blueprint_Project-AuthorVersion.pdf | Lượt đầu timeout khi tải dở. Lượt thử lại đọc được PDF |
| RobotTeleop | https://repositorio.inesctec.pt/server/api/core/bitstreams/2646f3c3-3227-4713-908d-527932d829d4/content | Timeout ở lượt đầu |
| DatasetGaming2 | https://d197for5662m48.cloudfront.net/documents/publicationstatus/164806/preprint_pdf/2827a7d1e9bd866b957804da788bb4a5.pdf | Không phân giải được host |
| RobotTeleop | https://repositorio.inesctec.pt/server/api/core/bitstreams/2646f3c3-3227-4713-908d-527932d829d4/content | Timeout ở lượt đầu |
| PortLessons | https://www.marquez-barja.com/images/papers/5G-enhanced_Teleoperation_in_Real-Life_Port_Environments_Lessons_Learned_from_the_5G-Blueprint_Project-AuthorVersion.pdf | Lượt đầu timeout khi tải dở. Lượt thử lại đọc được PDF |
| CloudAR3 | https://link.springer.com/content/pdf/10.1007/978-3-030-98785-5_8.pdf | Không lưu được PDF từ URL thử |
| ARObject | https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/mascots23.pdf | Lưu được PDF, kiểm tiêu đề trước khi dùng |
| Raca | https://cora.ucc.ie/server/api/core/bitstreams/a0782899-2f0b-4741-9493-2b203db55bea/content | Lượt đầu tải dở, tải tiếp thành công và kiểm đúng bản UCC |
| CloudARmmWave | https://ece.northeastern.edu/fac-ece/dkoutsonikolas/publications/pam22.pdf | Lượt đầu tải dở, tải tiếp thành công và kiểm đúng công trình PAM |
| CloudAR | https://qiangxu1996.github.io/assets/pdf/Ghoshal2022_5GmmWaveMultiUserAR.pdf | Lượt đầu tải dở, tải tiếp thành công và kiểm đúng công trình PAM |
| CloudAR3 | https://link.springer.com/content/pdf/10.1007/978-3-030-98785-5_8.pdf | Không lưu được PDF từ URL thử |
| Raca | https://cora.ucc.ie/server/api/core/bitstreams/a0782899-2f0b-4741-9493-2b203db55bea/content | Lượt đầu tải dở, tải tiếp thành công và kiểm đúng bản UCC |

## Tổng kết và điều kiện dừng

- OpenAlex nhận 120 bản ghi, theo đếm tiêu đề chuẩn hóa còn **109** ứng viên sau gộp trùng trong 5 query. Riêng phần thêm từ trích dẫn xuôi làm số tiêu đề đã lướt cộng dồn thành 157, kể cả seed lạc đề đã loại. Dùng số OpenAlex cho ngưỡng sàng lọc và không cộng các tiêu đề web trùng.
- Bảng chính có **27 bài và 32 dòng**. Có 14 nguồn đọc PDF để đối chiếu và 5 nguồn chưa có PDF đọc được thuộc danh mục theo dõi.
- Dừng vì đã qua ngưỡng sàng lọc và giữ bài theo brief. Các truy vấn cuối được dùng để xác nhận định danh, license, điều kiện radio thật và truy cập OA. Đây là khảo sát có chủ đích trong phạm vi lane, chưa phải systematic review toàn bộ cơ sở dữ liệu.
- Đếm và kiểm chéo bằng `python3 -I` trên CSV và các PDF. Không chạy simulation, experiment hay phân tích trace thô.
