# S1 · Mười công trình ưu tiên đọc

Doan Van Tai · 11/12/2026 · Chọn và tóm tắt bằng chứng: Codex.

Thứ tự ưu tiên mức sát bài toán và khả năng đối chiếu cơ chế/điều kiện thí nghiệm, kèm nguồn gốc thích nghi, bằng chứng GPU serving, feature transmission, handover và VLM. Locator đi với bản ghi trong [TABLE.md](TABLE.md).

## 1. S1-015 · SMEC (USENIX NSDI 2026)

Thêm quản lý edge theo deadline và drop vào đối sánh PF, Tutti và ARMA (§2.4–3, §5.3). Thiết lập chính gồm multi-large, real-RAN và real-GPU. AR tải động đạt 91,2% đúng SLO, so với Tutti 60,4%, Default 59,3%, ARMA 16,4% (§7.3, Hình 13–16, PDF tr.12). Tác giả nêu nhận diện request, ước lượng thời gian xử lý, fairness và handover liên cell (§8, PDF tr.14). [Enabling SLO-Aware 5G Multi-Access Edge Computing with SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao).

## 2. S1-016 · ARMA (ACM MobiSys 2025)

So với Tutti và DC, chia budget theo tầng và chia sẻ RB/GPU demand qua E2 (§4–7). Thiết lập chính gồm multi-small, real-RAN và real-GPU. 4 UE trên testbed OTA: 97,2% đúng SLO, bài báo ghi mức tăng tới 48,6% so với Tutti; tail accuracy ARMA 0,68, DC 0,63, Tutti 0,56 (§8.2.1, Hình 15–17, PDF tr.10). Một app VA/UE, edge dành riêng với inference latency cố định theo model, chưa có overhead chuyển model; mở rộng latency model sang VLM để ngỏ (§9, PDF tr.11–12). [Towards End-to-End Latency Guarantee in MEC Live Video Analytics with App-RAN Mutual Awareness](https://doi.org/10.1145/3711875.3729139).

## 3. S1-012 · Pendulum (IEEE INFOCOM 2026)

Thêm profiler bitrate–backbone và tối ưu hai tài nguyên lên nhóm chính sách điều chỉnh một tầng (§II, IV–V). Thiết lập chính gồm multi-large, real-RAN và real-GPU. BDD cảnh đổi nhanh: mIoU 0,71 so với DDS 0,49 và EAAR 0,48 với D6; bộ Game đạt 0,81 so với EAAR 0,17. Với mIoU 0,5, 10 user mô hình hóa và 20 Mbps tổng, chi phí giảm 25% so với bản decoupled (§VII-A, D, PDF tr.7–9). GPU dành riêng, latency mỗi DNN cố định khi tối ưu; background tasks và mở rộng VLM để ngỏ (§VIII, PDF tr.9). [Pendulum: Network-Compute Joint Scheduling for Efficient and Accurate MEC Live Video Analytics](https://doi.org/10.1109/INFOCOM59046.2026.11571217).

## 4. S1-014 · JCAB (IEEE/ACM ToN 2021)

Thêm lựa chọn model/resolution và chia rate động kiểu Lyapunov vào các chính sách offload tĩnh (§3–5). Thiết lập chính gồm multi-small, trace và profiled. Với 2–8 user và long-term latency bound, JCAB bám được ngưỡng delay và accuracy cao hơn Delay-myopic, trong khi Non-adaptive dẫn accuracy nhưng chậm. Delay-optimal dẫn latency nhưng accuracy thấp (§5.1, Hình 5–9, PDF tr.11). Accuracy model theo target-size chưa mô tả khác biệt giữa stream; intra-frame encoding và cách đặt controller ở client được bàn riêng (§7, PDF tr.13–14). [Adaptive Configuration Selection and Bandwidth Allocation for Edge-Based Video Analytics](https://doi.org/10.1109/TNET.2021.3106937).

## 5. S1-027 · ARISE (ACM MobiSys 2024)

Thêm phối hợp chủ động lịch offload và dynamic batching theo SLA vào Clipper-like/Chameleon-like (§4, §6.3). Thiết lập chính gồm multi-large, trace và real-GPU. 1,7–6,9× số client so với các baseline trên trace 5G, giữ accuracy SLA riêng; với LTE là 2,5–5,6× ở SLA 0,02 (§6.4, Hình 13–16, PDF tr.10). Phạm vi các tác vụ AR nặng theo frame và tích hợp nhiều tác vụ được bàn trong §2, §6.8 (PDF tr.2–3,12). [ARISE: High-Capacity AR Offloading Inference Serving via Proactive Scheduling](https://doi.org/10.1145/3643832.3661894).

## 6. S1-011 · Reducto (ACM SIGCOMM 2020)

Đặt frame differencing theo accuracy ở camera thay chạy lọc nặng tại edge (§2–4). Thiết lập chính gồm single, none và real-GPU. Bỏ trung vị 51–97% frame tùy dataset/query, giảm response time 22–26% so pipeline không lọc tại target được thử (§5, Bảng 1, Hình 10, PDF tr.9). Query phức tạp và threshold tuning thích nghi hơn được để ngỏ (§4, PDF tr.6–7). [Reducto: On-Camera Filtering for Resource-Efficient Real-Time Video Analytics](https://doi.org/10.1145/3387514.3405874).

## 7. S1-020 · PPipe (USENIX ATC 2025)

Thêm pooling theo stage và placement theo class GPU vào pipeline song song (§4–5). Thiết lập chính gồm multi-large, none và real-GPU. Mô phỏng 100 GPU: phục vụ thêm 32,2–75,1% ở SLO attainment 99%; cụm 16 GPU thật: thêm 16,7–52,8% throughput so với baseline tùy cụm (§7.1–7.3, PDF tr.10–12). Bài để mở hỗ trợ mô hình và pipeline khác (§8, PDF tr.14). [PPipe: Efficient Video Analytics Serving on Heterogeneous GPU Clusters via Pool-Based Pipeline Parallelism](https://www.usenix.org/conference/atc25/presentation/kong).

## 8. S1-036 · TOCVideo (IEEE TWC 2024)

Dùng residual feature theo thời gian thay truyền video pixel hoặc nén từng feature độc lập (§III–V). Thiết lập chính gồm single, avg-rate và real-GPU. Temporal feature coding giảm số byte ở mức mAP tương đương, cùng breakdown compute/transmission trên video detection; mức gain phụ thuộc bitrate và phương án nén (§VI, Hình 5–10, PDF tr.9–12). Quan sát AI: nhiều clip đánh giá một camera/phiên; đường rate–accuracy không kiểm contention live nhiều UE (§III, §VI, PDF tr.4–5,9–12). [Task-Oriented Communication for Edge Video Analytics](https://doi.org/10.1109/TWC.2023.3314888).

## 9. S1-058 · TARMM (arXiv 2026)

Thêm temporal graph và reservation chủ động lên handover tham chiếu 3GPP (§3, §5.1). Thiết lập chính gồm multi-small, real-RAN và real-GPU. TARMM giảm p95 RTT dưới tải nặng và giảm tỷ lệ drop/freeze AR so với các baseline mobility; chỉ số đo riêng theo tác vụ VR (§5.3, §5.6, Hình 14, 19–21, PDF tr.10–12). Quan sát AI: §5.6 có GPU thật cho VR, nhưng association/resource reservation không điều phối GPU giữa UE; thử multi-UE RAN và latency theo tác vụ cần đọc riêng (§3–5, PDF tr.5–12). [TARMM: Scaling Delay-Critical Edge AI Offloading in 5G O-RAN via Temporal Graph Mobility Management](https://arxiv.org/abs/2604.24501).

## 10. S1-049 · DemandToken (arXiv 2026)

Thêm token-demand estimate và bandwidth allocation theo target vào equal/channel-only dispatch (§IV–VI). Thiết lập chính gồm multi-small, avg-rate và const. Tại 60 MHz, xấp xỉ 78% request đạt accuracy target so với 65% của đối sánh tốt nhất (+13 điểm phần trăm); đạt 85% với khoảng 95 MHz so với 175 MHz (-46%) (§VII-D, Hình 7, PDF tr.11–12). Quan sát AI: mô phỏng nhiều request ảnh/text VQA, thời gian server đã trừ/giới hạn truyền và không có serving queue hay video stream đồng thời (§III, §VII, PDF tr.3–4,9–12). [Demand-Aware Visual-Token Transmission for Multi-User Wireless-Edge VLM Inference](https://arxiv.org/abs/2612.12334).
