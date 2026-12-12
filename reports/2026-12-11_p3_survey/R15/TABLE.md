# R15 · Bảng mã hóa bổ sung

Doan Van Tai · Đọc kiểm theo brief R15.

## A

### R15-015 · Uirapuru: Timely Video Analytics for High-Resolution Steerable Cameras on Edge Devices

| Column | Value |
| --- | --- |
| id | R15-015 |
| first_author | Guilherme Henrique Apostolo |
| year | 2025 |
| venue | ACM MobiCom |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3680207.3765260 |
| arxiv | 2509.01371 |
| url | https://doi.org/10.1145/3680207.3765260 |
| version_read | arXiv author version |
| reading_level | AI-T (§3–5, PDF tr.4–13) |
| pdf_path | pdfs/Uirapuru.pdf |
| strand | A |
| C1 | det-seg-track |
| C2 | edge |
| C3 | config;model-select;frame-filter;other:lập kế hoạch tile theo PTZ |
| C4 | edge-GPU |
| C5 | single |
| C6 | none |
| C7 | none |
| C8 | real-GPU |
| C9 | deadline-miss |
| C10 | accuracy |
| C11 | content-drift |
| C12 | per-frame-or-slot |
| C13 | optimization;search-profiling |
| C14 | testbed |
| C15 | static-config |
| C16 | nr |
| C17 | nr |
| baselines_named | UNCOP; Uniform Tiling |
| gain_regime | Tới 4,53× tốc độ inference khi giữ accuracy tương đương, hoặc tới 1,45× accuracy theo budget, trên dữ liệu camera steerable (§4). |
| no_gain_regime | nr |
| limitations_stated | §5 mô tả chi phí plan và boundary của tile skipping. |
| assumptions_observed | AI: độ trễ chính là inference trên thiết bị edge gần camera, không phân bổ UL nhiều camera. |
| replaces_adds | Thay tiling đồng đều bằng tile/model phụ thuộc vùng và góc camera. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §3, PDF tr.4–8 \| C2: §3, PDF tr.4–8 \| C3: §3, PDF tr.4–8 \| C4: §3, PDF tr.4–8 \| C5: §3, PDF tr.4–8 \| C6: §3, PDF tr.4–8 \| C7: §4, PDF tr.8–13 \| C8: §4, PDF tr.8–13 \| C9: §4, PDF tr.8–13 \| C10: §4, PDF tr.8–13 \| C11: §3, PDF tr.4–8 \| C12: §3, PDF tr.4–8 \| C13: §3, PDF tr.4–8 \| C14: §4, PDF tr.8–13 \| C15: §4, PDF tr.8–13 \| baselines_named: §4, PDF tr.8–13 \| gain_regime: §4.2–4.4, PDF tr.9–12 \| limitations_stated: §4.2–4.4, PDF tr.9–12 \| assumptions_observed: §3, PDF tr.4–8 \| replaces_adds: §3, PDF tr.4–8 |
| reused_from | nr |

### R15-005 · LimitNet: Progressive, Content-Aware Image Offloading for Extremely Weak Devices & Networks

| Column | Value |
| --- | --- |
| id | R15-005 |
| first_author | Ali Hojjat |
| year | 2024 |
| venue | ACM MobiSys |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3643832.3661856 |
| arxiv | 2504.13736 |
| url | https://doi.org/10.1145/3643832.3661856 |
| version_read | arXiv v1, manuscript with MobiSys reference |
| reading_level | AI-T (§3–5, PDF tr.4–13) |
| pdf_path | pdfs/LimitNet.pdf |
| strand | A |
| C1 | det-seg-track |
| C2 | split |
| C3 | config;other:mã hóa ưu tiên theo nội dung |
| C4 | UL-radio;device-compute |
| C5 | single |
| C6 | none |
| C7 | avg-rate |
| C8 | nr |
| C9 | deadline-miss |
| C10 | accuracy |
| C11 | channel-fast |
| C12 | per-frame-or-slot |
| C13 | supervised-predictor |
| C14 | analysis-sim;testbed |
| C15 | static-config |
| C16 | nr |
| C17 | yes |
| baselines_named | JPEG; Starfish; neural compression variants |
| gain_regime | Bảng 4 báo tiết kiệm bandwidth trung bình 61,24% ImageNet1000, 83,68% CIFAR100 và 42,25% COCO theo BD-Rate trên các codec so sánh. |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: workload ảnh rời và LPWAN, mô hình một ảnh trong queue; decoder ở cloud, không đo multi-tenant GPU. |
| replaces_adds | Cho phép decode thành phần quan trọng sớm bằng stream progressive từ MCU. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §3, PDF tr.4–7 \| C2: §3, PDF tr.4–7 \| C3: §3, PDF tr.4–7 \| C4: §3, PDF tr.4–7 \| C5: §3, PDF tr.4–7 \| C6: §3, PDF tr.4–7 \| C7: §4.1–4.4, PDF tr.7–12 \| C9: §4.1–4.4, PDF tr.7–12 \| C10: §4.1–4.4, PDF tr.7–12 \| C11: §3, PDF tr.4–7 \| C12: §3, PDF tr.4–7 \| C13: §3, PDF tr.4–7 \| C14: §4.1–4.4, PDF tr.7–12 \| C15: §4.1–4.4, PDF tr.7–12 \| C17: §3, PDF tr.4–7 \| baselines_named: §4.1–4.4, PDF tr.7–12 \| gain_regime: §4.2, Bảng 4, PDF tr.9 \| assumptions_observed: §3, PDF tr.4–7 \| replaces_adds: §3, PDF tr.4–7 \| artifact: https://github.com/ds-kiel/LimitNet |
| reused_from | R15/CLAUDE_NOTE.md |

### R15-003 · Elf: Accelerate High-resolution Mobile Deep Vision with Content-aware Parallel Offloading

| Column | Value |
| --- | --- |
| id | R15-003 |
| first_author | Wuyang Zhang |
| year | 2021 |
| venue | ACM MobiCom |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3447993.3448628 |
| arxiv | nr |
| url | https://doi.org/10.1145/3447993.3448628 |
| version_read | MobiCom author-hosted proceedings |
| reading_level | AI-T (§3–5,7–8, PDF tr.4–13) |
| pdf_path | pdfs/Elf.pdf |
| strand | A |
| C1 | det-seg-track |
| C2 | multi-edge |
| C3 | frame-filter;offload-target;other:chia vùng ảnh đa server |
| C4 | UL-radio;edge-GPU;device-compute |
| C5 | single |
| C6 | none |
| C7 | nr |
| C8 | real-GPU |
| C9 | mean |
| C10 | accuracy |
| C11 | content-drift;load-change |
| C12 | per-frame-or-slot |
| C13 | supervised-predictor;optimization |
| C14 | testbed |
| C15 | static-config |
| C16 | nr |
| C17 | yes |
| baselines_named | single server; uniform split; frame/model compression variants |
| gain_regime | Tới 4,85× tốc độ, 52,6% ít băng thông hơn với 4 edge server, tổn thất accuracy dưới 1% trong cấu hình tác giả nêu (§7, PDF tr.8–12). |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: đa server phục vụ phân vùng ảnh từ một client trong phép đo chính. |
| replaces_adds | Thay whole-frame one-server bằng chia và điều phối các vùng ảnh dự báo. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §3–6, PDF tr.4–8 \| C2: §3–6, PDF tr.4–8 \| C3: §3–6, PDF tr.4–8 \| C4: §3–6, PDF tr.4–8 \| C5: §3–6, PDF tr.4–8 \| C6: §3–6, PDF tr.4–8 \| C7: §7.1–7.4, PDF tr.8–12 \| C8: §7.1–7.4, PDF tr.8–12 \| C9: §7.1–7.4, PDF tr.8–12 \| C10: §7.1–7.4, PDF tr.8–12 \| C11: §3–6, PDF tr.4–8 \| C12: §3–6, PDF tr.4–8 \| C13: §3–6, PDF tr.4–8 \| C14: §7.1–7.4, PDF tr.8–12 \| C15: §7.1–7.4, PDF tr.8–12 \| C17: §3–6, PDF tr.4–8 \| baselines_named: §7.1–7.4, PDF tr.8–12 \| gain_regime: §7.2–7.4, PDF tr.9–12 \| assumptions_observed: §3–6, PDF tr.4–8 \| replaces_adds: §3–6, PDF tr.4–8 \| artifact: https://github.com/wuyangzhang/elf |
| reused_from | R15/CLAUDE_NOTE.md |

## AIRAN

### R15-022 · Rate-Assured GPU Inference for 5G AI Slices

| Column | Value |
| --- | --- |
| id | R15-022 |
| first_author | Yu-Hong Shen |
| year | 2026 |
| venue | ACM SIGCOMM (demo/poster track) |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3789240.3830291 |
| arxiv | nr |
| url | https://ir.lib.nycu.edu.tw/handle/11536/196102/full |
| version_read | NYCU institutional abstract; DBLP SIGCOMM proceedings |
| reading_level | AI-A |
| pdf_path | none |
| strand | AIRAN |
| C1 | generic-DNN |
| C2 | edge |
| C3 | GPU-sched;other:bảo đảm rate theo slice |
| C4 | edge-GPU |
| C5 | nr |
| C6 | compute-only |
| C7 | nr |
| C8 | nr |
| C9 | deadline-miss |
| C10 | nr |
| C11 | nr |
| C12 | nr |
| C13 | nr |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | nr |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: giới hạn đã đọc là abstract. Phân biệt rate guarantee GPU ở MEC và co-location baseband. |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | nr |
| I5 | nr |
| I6 | nr |
| evidence | C1: NYCU Abstract \| C2: NYCU Abstract \| C3: NYCU Abstract \| C4: NYCU Abstract \| C6: NYCU Abstract \| C9: NYCU Abstract \| assumptions_observed: NYCU Abstract |
| reused_from | nr |

### R15-001 · AoRA: AI-on-RAN for Backhaul-free Edge Inference

| Column | Value |
| --- | --- |
| id | R15-001 |
| first_author | Siyavushkhon Kholmatov |
| year | 2025 |
| venue | ACM SIGCOMM (demo) |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3718958.3750517 |
| arxiv | nr |
| url | https://pure.kaist.ac.kr/en/publications/aora-ai-on-ran-for-backhaul-free-edge-inference/ |
| version_read | KAIST institutional abstract |
| reading_level | AI-A |
| pdf_path | none |
| strand | AIRAN |
| C1 | nr |
| C2 | edge |
| C3 | nr |
| C4 | nr |
| C5 | nr |
| C6 | nr |
| C7 | nr |
| C8 | nr |
| C9 | nr |
| C10 | nr |
| C11 | nr |
| C12 | nr |
| C13 | nr |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | Abstract báo transport latency giảm hơn 30% so MEC và 70% so cloud trong prototype BS. |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: abstract mô tả inference tại BS với GPU/NPU, chưa xác nhận cùng chia GPU với PHY hoặc workload vision. |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | nr |
| I5 | nr |
| I6 | measured-system |
| evidence | C2: KAIST Abstract \| I6: KAIST Abstract \| gain_regime: KAIST Abstract \| assumptions_observed: KAIST Abstract |
| reused_from | R15/CLAUDE_NOTE.md |

### R15-010 · dApps: Enabling Real-Time AI-Based Open RAN Control

| Column | Value |
| --- | --- |
| id | R15-010 |
| first_author | Andrea Lacava |
| year | 2025 |
| venue | Computer Networks |
| venue_type | journal |
| peer_reviewed | yes |
| doi | 10.1016/j.comnet.2025.111342 |
| arxiv | 2501.16502 |
| url | https://doi.org/10.1016/j.comnet.2025.111342 |
| version_read | arXiv accepted manuscript with journal DOI |
| reading_level | AI-T (§4–7, PDF tr.8–30) |
| pdf_path | pdfs/dApps.pdf |
| strand | AIRAN |
| C1 | na |
| C2 | na |
| C3 | na |
| C4 | na |
| C5 | na |
| C6 | na |
| C7 | na |
| C8 | na |
| C9 | na |
| C10 | na |
| C11 | na |
| C12 | na |
| C13 | na |
| C14 | na |
| C15 | na |
| C16 | na |
| C17 | na |
| baselines_named | na |
| gain_regime | na |
| no_gain_regime | na |
| limitations_stated | na |
| assumptions_observed | na |
| replaces_adds | na |
| I1 | none |
| I2 | O-RAN-xApp-rApp |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | measured-system |
| evidence | I2: §4–6, PDF tr.8–22 \| I6: §4–6, PDF tr.8–22 \| artifact: https://github.com/wineslab/dApp-framework |
| reused_from | R15/CLAUDE_NOTE.md |

## B

### R15-027 · Communication resource allocation and multi-DNN inference optimization in edge computing-aided video analytics

| Column | Value |
| --- | --- |
| id | R15-027 |
| first_author | Weiyang Qian |
| year | 2026 |
| venue | Computer Communications |
| venue_type | journal |
| peer_reviewed | yes |
| doi | 10.1016/j.comcom.2026.108607 |
| arxiv | nr |
| url | https://www.sciencedirect.com/science/article/pii/S0140366426001970 |
| version_read | Elsevier abstract và section previews |
| reading_level | AI-A |
| pdf_path | none |
| strand | B |
| C1 | det-seg-track |
| C2 | edge |
| C3 | UL-radio-sched;model-select;offload-target;other:phân bổ GPU |
| C4 | UL-radio;edge-GPU;device-compute |
| C5 | nr |
| C6 | radio-and-compute |
| C7 | nr |
| C8 | nr |
| C9 | deadline-miss |
| C10 | accuracy |
| C11 | channel-fast;load-change |
| C12 | per-frame-or-slot |
| C13 | optimization;DRL |
| C14 | analysis-sim |
| C15 | static-config |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | Publisher Abstract báo accuracy cao hơn và giữ yêu cầu real-time trong mô phỏng. §6 preview nêu FR1, 135 PRB và 720 kHz/PRB. Giá trị và baseline chưa xác nhận qua PDF. |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: mạng 5G và GPU là mô hình số trong publisher preview. Chưa xác nhận scheduler testbed hoặc trace. |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | DRL-online |
| I5 | nr |
| I6 | simulation |
| evidence | C1: Publisher Abstract và §3–5 previews \| C2: Publisher Abstract và §3–5 previews \| C3: Publisher Abstract và §3–5 previews \| C4: Publisher Abstract và §3–5 previews \| C6: Publisher Abstract và §3–5 previews \| C9: Publisher Abstract và §6 Settings preview \| C10: Publisher Abstract và §6 Settings preview \| C11: Publisher Abstract và §3–5 previews \| C12: Publisher Abstract và §3–5 previews \| C13: Publisher Abstract và §3–5 previews \| C14: Publisher Abstract và §6 Settings preview \| C15: Publisher Abstract và §6 Settings preview \| I4: Publisher Abstract và §3–5 previews \| I6: Publisher Abstract và §3–5 previews \| gain_regime: Publisher Abstract và Conclusion preview \| assumptions_observed: Publisher Abstract và §3–5 previews |
| reused_from | nr |

### R15-030 · Edge-Coordinated Task Scheduling and Resource Allocation for Multiple Video Analytics Services

| Column | Value |
| --- | --- |
| id | R15-030 |
| first_author | Yiming Wang |
| year | 2026 |
| venue | IEEE Transactions on Cognitive Communications and Networking |
| venue_type | journal |
| peer_reviewed | yes |
| doi | 10.1109/TCCN.2025.3594335 |
| arxiv | nr |
| url | https://doi.org/10.1109/TCCN.2025.3594335 |
| version_read | Crossref repository record |
| reading_level | metadata |
| pdf_path | none |
| strand | B |
| C1 | nr |
| C2 | nr |
| C3 | nr |
| C4 | nr |
| C5 | nr |
| C6 | nr |
| C7 | nr |
| C8 | nr |
| C9 | nr |
| C10 | nr |
| C11 | nr |
| C12 | nr |
| C13 | nr |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | nr |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | nr |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | nr |
| I5 | nr |
| I6 | nr |
| evidence | identity: Crossref title and DOI |
| reused_from | nr |

### R15-028 · Accelerating Real-Time Multi-View Edge Video Analytics with Spatial-Temporal Correlation

| Column | Value |
| --- | --- |
| id | R15-028 |
| first_author | Jiachen Sun |
| year | 2025 |
| venue | IEEE ICC |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1109/ICC52391.2025.11161618 |
| arxiv | nr |
| url | https://ieeexplore.ieee.org/abstract/document/11161618 |
| version_read | IEEE Xplore Abstract |
| reading_level | AI-A |
| pdf_path | none |
| strand | B |
| C1 | det-seg-track |
| C2 | edge |
| C3 | offload-target;frame-filter;other:phân bổ resource |
| C4 | nr |
| C5 | nr |
| C6 | nr |
| C7 | nr |
| C8 | nr |
| C9 | nr |
| C10 | accuracy |
| C11 | content-drift |
| C12 | nr |
| C13 | DRL;optimization |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | Abstract báo tăng accuracy và giảm tổng latency trên Wildtrack. Cỡ hiệu ứng và baseline chưa xác nhận. |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | nr |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | DRL-online |
| I5 | nr |
| I6 | nr |
| evidence | C1: IEEE Xplore Abstract \| C2: IEEE Xplore Abstract \| C3: IEEE Xplore Abstract \| C10: IEEE Xplore Abstract \| C11: IEEE Xplore Abstract \| C13: IEEE Xplore Abstract \| I4: IEEE Xplore Abstract \| gain_regime: IEEE Xplore Abstract |
| reused_from | nr |

### R15-029 · Joint Video Frame Scheduling and Resource Allocation for Device-Edge Collaborative Video Intelligent Analytics

| Column | Value |
| --- | --- |
| id | R15-029 |
| first_author | Jiayi Li |
| year | 2025 |
| venue | IEEE WCNC |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1109/WCNC61545.2025.10978266 |
| arxiv | nr |
| url | https://doi.org/10.1109/WCNC61545.2025.10978266 |
| version_read | Crossref repository record |
| reading_level | metadata |
| pdf_path | none |
| strand | B |
| C1 | nr |
| C2 | nr |
| C3 | nr |
| C4 | nr |
| C5 | nr |
| C6 | nr |
| C7 | nr |
| C8 | nr |
| C9 | nr |
| C10 | nr |
| C11 | nr |
| C12 | nr |
| C13 | nr |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | nr |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | nr |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | nr |
| I5 | nr |
| I6 | nr |
| evidence | identity: Crossref title and DOI |
| reused_from | nr |

### R15-004 · EMP: Edge-assisted Multi-vehicle Perception

| Column | Value |
| --- | --- |
| id | R15-004 |
| first_author | Xumiao Zhang |
| year | 2021 |
| venue | ACM MobiCom |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3447993.3483242 |
| arxiv | nr |
| url | https://doi.org/10.1145/3447993.3483242 |
| version_read | MobiCom author-hosted proceedings |
| reading_level | AI-T (§2–3,5, PDF tr.2–11) |
| pdf_path | pdfs/EMP.pdf |
| strand | B |
| C1 | teleop-vehicle |
| C2 | edge |
| C3 | frame-filter;other:phân vùng point cloud theo xe |
| C4 | UL-radio;edge-GPU;device-compute |
| C5 | multi-small |
| C6 | radio-only |
| C7 | trace |
| C8 | real-GPU |
| C9 | mean |
| C10 | accuracy |
| C11 | channel-fast;mobility-handover;load-change |
| C12 | per-frame-or-slot |
| C13 | rule;optimization |
| C14 | trace-emulation;testbed |
| C15 | static-config |
| C16 | nr |
| C17 | yes |
| baselines_named | single-view; naive multi-view/aggregation; static partition comparisons |
| gain_regime | Bài báo giảm độ trễ E2E 49–65% so cách perception tập trung truyền các view đầy đủ trong phép thử local testbed (§5.2). |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: dữ liệu LiDAR và nhiều xe đóng góp cùng bài toán fusion; khác nhiều luồng video độc lập. |
| replaces_adds | Chia môi trường theo vùng và điều chỉnh khối tải trước edge fusion. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §3.1–3.5, PDF tr.4–7 \| C2: §3.1–3.5, PDF tr.4–7 \| C3: §3.1–3.5, PDF tr.4–7 \| C4: §3.1–3.5, PDF tr.4–7 \| C5: §3.1–3.5, PDF tr.4–7 \| C6: §3.1–3.5, PDF tr.4–7 \| C7: §5.1–5.6, PDF tr.8–11 \| C8: §5.1–5.6, PDF tr.8–11 \| C9: §5.1–5.6, PDF tr.8–11 \| C10: §5.1–5.6, PDF tr.8–11 \| C11: §3.1–3.5, PDF tr.4–7 \| C12: §3.1–3.5, PDF tr.4–7 \| C13: §3.1–3.5, PDF tr.4–7 \| C14: §5.1–5.6, PDF tr.8–11 \| C15: §5.1–5.6, PDF tr.8–11 \| C17: §3.1–3.5, PDF tr.4–7 \| baselines_named: §5.1–5.6, PDF tr.8–11 \| gain_regime: §5.2, H.9–10, PDF tr.8–9 \| assumptions_observed: §3.1–3.5, PDF tr.4–7 \| replaces_adds: §3.1–3.5, PDF tr.4–7 \| artifact: https://github.com/Shawnxm/EMP |
| reused_from | R15/CLAUDE_NOTE.md |

## C

### R15-012 · Coordinating Communication and Computing for Wireless VR in Open Radio Access Networks

| Column | Value |
| --- | --- |
| id | R15-012 |
| first_author | Hongtao Li |
| year | 2025 |
| venue | IEEE Transactions on Mobile Computing |
| venue_type | journal |
| peer_reviewed | yes |
| doi | 10.1109/TMC.2025.3540111 |
| arxiv | nr |
| url | https://hub.hku.hk/handle/10722/361996 |
| version_read | HKU institutional abstract; DOI at Crossref |
| reading_level | AI-A |
| pdf_path | none |
| strand | C |
| C1 | AR-XR |
| C2 | device-or-edge |
| C3 | offload-target |
| C4 | UL-radio |
| C5 | nr |
| C6 | nr |
| C7 | slot-sim |
| C8 | nr |
| C9 | nr |
| C10 | nr |
| C11 | nr |
| C12 | nr |
| C13 | nr |
| C14 | analysis-sim |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | nr |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: abstract xác nhận xApp và ns-GP-O-RAN, chưa xác nhận compute model, coupling và baseline qua toàn văn. |
| replaces_adds | nr |
| I1 | nr |
| I2 | O-RAN-xApp-rApp |
| I3 | nr |
| I4 | nr |
| I5 | nr |
| I6 | simulation |
| evidence | C1: HKU Abstract \| C2: HKU Abstract \| C3: HKU Abstract \| C4: HKU Abstract \| C7: HKU Abstract \| C14: HKU Abstract \| I2: HKU Abstract \| I6: HKU Abstract \| assumptions_observed: HKU Abstract |
| reused_from | S2/HANDOFF_TO_S1.csv H05 |

### R15-013 · EdgeSync: Efficient Edge-Assisted Video Analytics via Network Contention-Aware Scheduling

| Column | Value |
| --- | --- |
| id | R15-013 |
| first_author | Qiang Xu |
| year | 2025 |
| venue | IEEE PerCom Workshops |
| venue_type | workshop |
| peer_reviewed | yes |
| doi | 10.1109/PERCOMWORKSHOPS65533.2025.00079 |
| arxiv | nr |
| url | https://doi.org/10.1109/PERCOMWORKSHOPS65533.2025.00079 |
| version_read | IEEE author PDF |
| reading_level | AI-T (§III–VII, PDF tr.2–6) |
| pdf_path | pdfs/EdgeSync.pdf |
| strand | C |
| C1 | det-seg-track |
| C2 | edge |
| C3 | config;batching;other:căn lịch capture/offload |
| C4 | UL-radio;edge-GPU |
| C5 | multi-small |
| C6 | radio-and-compute |
| C7 | real-RAN |
| C8 | real-GPU |
| C9 | deadline-miss |
| C10 | none |
| C11 | load-change;channel-fast |
| C12 | per-frame-or-slot |
| C13 | optimization;search-profiling |
| C14 | testbed |
| C15 | static-config;greedy-heuristic |
| C16 | nr |
| C17 | nr |
| baselines_named | random; evenly spaced; all together |
| gain_regime | Tại 7 client, ≥93% request xong trong SLO so 65–85% với các lịch đối chứng trên Celona 4G LTE testbed (§VII, H.4). |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: thay thời điểm gửi phía app, không sửa RAN MAC. Không lượng hóa accuracy như outcome chính. |
| replaces_adds | Phối hợp thời điểm capture/offload để vừa giảm tranh chấp UL vừa tăng cơ hội batching GPU. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §III–VI, H.2, PDF tr.2–4 \| C2: §III–VI, H.2, PDF tr.2–4 \| C3: §III–VI, H.2, PDF tr.2–4 \| C4: §III–VI, H.2, PDF tr.2–4 \| C5: §III–VI, H.2, PDF tr.2–4 \| C6: §III–VI, H.2, PDF tr.2–4 \| C7: §VII-A, H.3, PDF tr.5 \| C8: §VII-A, H.3, PDF tr.5 \| C9: §VII-A, H.3, PDF tr.5 \| C10: §VII-A, H.3, PDF tr.5 \| C11: §III–VI, H.2, PDF tr.2–4 \| C12: §III–VI, H.2, PDF tr.2–4 \| C13: §III–VI, H.2, PDF tr.2–4 \| C14: §VII-A, H.3, PDF tr.5 \| C15: §VII-A, H.3, PDF tr.5 \| baselines_named: §VII-A, H.3, PDF tr.5 \| gain_regime: §VII-B, H.4–6, PDF tr.5–6 \| assumptions_observed: §III–VI, H.2, PDF tr.2–4 \| replaces_adds: §III–VI, H.2, PDF tr.2–4 |
| reused_from | nr |

### R15-020 · Collaborative Edge AI Inference over Cloud-RAN

| Column | Value |
| --- | --- |
| id | R15-020 |
| first_author | Pengfei Zhang |
| year | 2024 |
| venue | arXiv |
| venue_type | preprint |
| peer_reviewed | no |
| doi | nr |
| arxiv | 2404.06007 |
| url | https://arxiv.org/abs/2404.06007 |
| version_read | arXiv v1 |
| reading_level | AI-T (§II–III,V–VI, PDF tr.3–13) |
| pdf_path | pdfs/CloudRAN.pdf |
| strand | C |
| C1 | generic-DNN |
| C2 | split |
| C3 | UL-radio-sched;energy-power;other:beamforming và quantization |
| C4 | UL-radio;backhaul;device-compute |
| C5 | multi-small |
| C6 | radio-only |
| C7 | avg-rate |
| C8 | nr |
| C9 | nr |
| C10 | accuracy |
| C11 | static |
| C12 | offline |
| C13 | optimization |
| C14 | analysis-sim |
| C15 | greedy-heuristic |
| C16 | nr |
| C17 | nr |
| baselines_named | zero forcing; one-vs-one; alternative quantization and beamforming |
| gain_regime | Trong mô phỏng feature fusion, joint precoding/quantization đạt accuracy cao hơn các heuristic tùy noise, power và fronthaul (§VI). |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: bài toán AirComp nhiều sensor, không có shared GPU scheduling, tập đo mô phỏng. |
| replaces_adds | Chung precoding, beamforming và quantization fronthaul cho inference. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §II,V, PDF tr.3–10 \| C2: §II,V, PDF tr.3–10 \| C3: §II,V, PDF tr.3–10 \| C4: §II,V, PDF tr.3–10 \| C5: §II,V, PDF tr.3–10 \| C6: §II,V, PDF tr.3–10 \| C7: §VI, PDF tr.11–13 \| C10: §VI, PDF tr.11–13 \| C11: §II,V, PDF tr.3–10 \| C12: §II,V, PDF tr.3–10 \| C13: §II,V, PDF tr.3–10 \| C14: §VI, PDF tr.11–13 \| C15: §VI, PDF tr.11–13 \| baselines_named: §VI, PDF tr.11–13 \| gain_regime: §VI, H.5–10, PDF tr.11–13 \| assumptions_observed: §II,V, PDF tr.3–10 \| replaces_adds: §II,V, PDF tr.3–10 |
| reused_from | nr |

## D

### R15-008 · Remembrall: Leaning into Memory for Accurate Video Analytics on System-on-Chip GPUs

| Column | Value |
| --- | --- |
| id | R15-008 |
| first_author | Murali Ramanujam |
| year | 2026 |
| venue | USENIX NSDI |
| venue_type | conference |
| peer_reviewed | yes |
| doi | nr |
| arxiv | nr |
| url | https://www.usenix.org/conference/nsdi26/presentation/ramanujam |
| version_read | NSDI 2026 proceedings |
| reading_level | AI-T (§2–6, PDF tr.3–13) |
| pdf_path | pdfs/Remembrall.pdf |
| strand | D |
| C1 | det-seg-track |
| C2 | edge |
| C3 | GPU-sched;other:chọn data và lịch retrain |
| C4 | edge-GPU;device-compute |
| C5 | nr |
| C6 | compute-only |
| C7 | none |
| C8 | real-GPU |
| C9 | deadline-miss |
| C10 | accuracy |
| C11 | content-drift |
| C12 | per-segment |
| C13 | optimization;search-profiling;rule |
| C14 | testbed |
| C15 | static-config |
| C16 | nr |
| C17 | yes |
| baselines_named | Ekya variants; no-retraining; no-drift adaptation |
| gain_regime | Trên SoC GPU, chi phí retraining giảm 2,8–10× và accuracy cao hơn 18–45% so baseline tùy thiết bị/workload (§5). |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: đánh giá thời gian chia sẻ inference/retraining trên SoC. Không có policy UL. |
| replaces_adds | Dùng embedding memory và partial retraining nhằm thay retraining đắt ở các edge GPU yếu. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §2–4, PDF tr.3–8 \| C2: §2–4, PDF tr.3–8 \| C3: §2–4, PDF tr.3–8 \| C4: §2–4, PDF tr.3–8 \| C5: §2–4, PDF tr.3–8 \| C6: §2–4, PDF tr.3–8 \| C7: §5, PDF tr.9–12 \| C8: §5, PDF tr.9–12 \| C9: §5, PDF tr.9–12 \| C10: §5, PDF tr.9–12 \| C11: §2–4, PDF tr.3–8 \| C12: §2–4, PDF tr.3–8 \| C13: §2–4, PDF tr.3–8 \| C14: §5, PDF tr.9–12 \| C15: §5, PDF tr.9–12 \| C17: §2–4, PDF tr.3–8 \| baselines_named: §5, PDF tr.9–12 \| gain_regime: §5.2–5.4, PDF tr.9–12 \| assumptions_observed: §2–4, PDF tr.3–8 \| replaces_adds: §2–4, PDF tr.3–8 \| artifact: https://github.com/muralisr/remembrall |
| reused_from | R15/CLAUDE_NOTE.md |

### R15-016 · Octopus: Accuracy-aware resource scheduling for multi-video streaming inference at the edge

| Column | Value |
| --- | --- |
| id | R15-016 |
| first_author | Mingyu Li |
| year | 2026 |
| venue | Computer Networks |
| venue_type | journal |
| peer_reviewed | yes |
| doi | 10.1016/j.comnet.2025.111887 |
| arxiv | nr |
| url | https://www.sciencedirect.com/science/article/pii/S1389128625008539 |
| version_read | Publisher abstract; volume 275, February 2026 |
| reading_level | AI-A |
| pdf_path | none |
| strand | D |
| C1 | det-seg-track |
| C2 | edge |
| C3 | GPU-sched;other:schedule continuous learning |
| C4 | edge-GPU |
| C5 | nr |
| C6 | compute-only |
| C7 | nr |
| C8 | nr |
| C9 | nr |
| C10 | accuracy |
| C11 | content-drift |
| C12 | nr |
| C13 | nr |
| C14 | testbed |
| C15 | fifo-or-fair-share |
| C16 | nr |
| C17 | nr |
| baselines_named | even GPU allocation |
| gain_regime | Abstract báo 34,19% accuracy cao hơn so evenly allocating GPU trong prototype; chi tiết workload và mẫu số chưa xác nhận. |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | nr |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | nr |
| I5 | nr |
| I6 | nr |
| evidence | C1: Publisher Abstract \| C2: Publisher Abstract \| C3: Publisher Abstract \| C4: Publisher Abstract \| C6: Publisher Abstract \| C10: Publisher Abstract \| C11: Publisher Abstract \| C14: Publisher Abstract \| C15: Publisher Abstract \| baselines_named: Publisher Abstract \| gain_regime: Publisher Abstract |
| reused_from | nr |

### R15-023 · Ouroboros: Instilling Motion Awareness in ViTs for Efficient Video Analytics on the Edge

| Column | Value |
| --- | --- |
| id | R15-023 |
| first_author | Chanjeong Park |
| year | 2026 |
| venue | ACM MobiSys |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3745756.3809212 |
| arxiv | nr |
| url | https://www.sigmobile.org/mobisys/2026/accepted_papers/ |
| version_read | DBLP/MobiSys accepted-paper record |
| reading_level | metadata |
| pdf_path | none |
| strand | D |
| C1 | nr |
| C2 | nr |
| C3 | nr |
| C4 | nr |
| C5 | nr |
| C6 | nr |
| C7 | nr |
| C8 | nr |
| C9 | nr |
| C10 | nr |
| C11 | nr |
| C12 | nr |
| C13 | nr |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | nr |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | nr |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | nr |
| I5 | nr |
| I6 | nr |
| evidence | identity: Official MobiSys accepted papers; DBLP |
| reused_from | nr |

### R15-032 · Resource-Elastic Multi-Stream Edge-Cloud Cooperative Object Detection for Surveillance Video Analytics

| Column | Value |
| --- | --- |
| id | R15-032 |
| first_author | Rui Lai |
| year | 2026 |
| venue | IEEE Internet of Things Journal |
| venue_type | journal |
| peer_reviewed | yes |
| doi | 10.1109/JIOT.2026.3755382 |
| arxiv | nr |
| url | https://doi.org/10.1109/JIOT.2026.3755382 |
| version_read | Crossref Early Access metadata |
| reading_level | metadata |
| pdf_path | none |
| strand | D |
| C1 | nr |
| C2 | nr |
| C3 | nr |
| C4 | nr |
| C5 | nr |
| C6 | nr |
| C7 | nr |
| C8 | nr |
| C9 | nr |
| C10 | nr |
| C11 | nr |
| C12 | nr |
| C13 | nr |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | nr |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | nr |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | nr |
| I5 | nr |
| I6 | nr |
| evidence | identity: Crossref title, authors and IEEE Early Access |
| reused_from | nr |

### R15-026 · DualRT: A Qos-Aware Soft Real-Time Video Analytics Framework for Dual-Stage GPU-CPU Tasks on Edge

| Column | Value |
| --- | --- |
| id | R15-026 |
| first_author | Changhong Zhu |
| year | 2025 |
| venue | Concurrency and Computation: Practice and Experience |
| venue_type | journal |
| peer_reviewed | yes |
| doi | 10.1002/cpe.70174 |
| arxiv | nr |
| url | https://onlinelibrary.wiley.com/doi/10.1002/cpe.70174 |
| version_read | Abstract nhà xuất bản đi qua Crossref |
| reading_level | AI-A |
| pdf_path | none |
| strand | D |
| C1 | det-seg-track |
| C2 | edge |
| C3 | config;batching;other:điều khiển CPU concurrency |
| C4 | edge-GPU;edge-CPU |
| C5 | nr |
| C6 | compute-only |
| C7 | nr |
| C8 | nr |
| C9 | nr |
| C10 | nr |
| C11 | bursty-arrivals |
| C12 | nr |
| C13 | DRL |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | Abstract báo QoS tăng trung bình 13,3% và max throughput tăng trung bình 24,6% so với các đối chứng của bài. Tên baseline và cách tính QoS chưa xác nhận. |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: abstract mô tả edge đa tác vụ GPU–CPU, không có bằng chứng RAN. |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | multi-agent |
| I5 | nr |
| I6 | measured-system |
| evidence | C1: Wiley Abstract qua Crossref \| C2: Wiley Abstract qua Crossref \| C3: Wiley Abstract qua Crossref \| C4: Wiley Abstract qua Crossref \| C6: Wiley Abstract qua Crossref \| C11: Wiley Abstract qua Crossref \| C13: Wiley Abstract qua Crossref \| I4: Wiley Abstract qua Crossref \| I6: Wiley Abstract qua Crossref \| gain_regime: Wiley Abstract qua Crossref \| assumptions_observed: Wiley Abstract qua Crossref |
| reused_from | nr |

### R15-031 · SEEB-GPU: Early-Exit Aware Scheduling and Batching for Edge GPU Inference

| Column | Value |
| --- | --- |
| id | R15-031 |
| first_author | Srinivasan Subramaniyan |
| year | 2025 |
| venue | ACM/IEEE SEC |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3769102.3772715 |
| arxiv | nr |
| url | https://doi.org/10.1145/3769102.3772715 |
| version_read | Crossref proceedings metadata |
| reading_level | metadata |
| pdf_path | none |
| strand | D |
| C1 | nr |
| C2 | nr |
| C3 | nr |
| C4 | nr |
| C5 | nr |
| C6 | nr |
| C7 | nr |
| C8 | nr |
| C9 | nr |
| C10 | nr |
| C11 | nr |
| C12 | nr |
| C13 | nr |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | nr |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | nr |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | nr |
| I4 | nr |
| I5 | nr |
| I6 | nr |
| evidence | identity: Crossref title, authors and SEC proceedings |
| reused_from | nr |

### R15-002 · Inference serving with end-to-end latency SLOs over dynamic edge networks

| Column | Value |
| --- | --- |
| id | R15-002 |
| first_author | Vinod Nigade |
| year | 2024 |
| venue | Real-Time Systems |
| venue_type | journal |
| peer_reviewed | yes |
| doi | 10.1007/s11241-024-09418-4 |
| arxiv | nr |
| url | https://link.springer.com/article/10.1007/s11241-024-09418-4 |
| version_read | Springer OA 2024. Bản RTSS 2022 DOI 10.1109/RTSS55097.2022.00032, cùng công trình. |
| reading_level | AI-T (§1–2,5–7, PDF tr.1–6,24–38) |
| pdf_path | pdfs/JellyfishJournal.pdf |
| strand | D |
| C1 | det-seg-track |
| C2 | edge |
| C3 | config;model-select;batching;GPU-sched;admission-drop |
| C4 | UL-radio;edge-GPU |
| C5 | multi-small |
| C6 | compute-only |
| C7 | trace |
| C8 | real-GPU |
| C9 | deadline-miss |
| C10 | accuracy |
| C11 | channel-fast;load-change |
| C12 | per-frame-or-slot |
| C13 | optimization;search-profiling |
| C14 | trace-emulation;testbed |
| C15 | static-config;EDF-or-deadline-drop |
| C16 | nr |
| C17 | yes |
| baselines_named | B_L; B_M; B_H; static DNN with EDF |
| gain_regime | Ở thử nghiệm heterogeneous clients với LTE trace, B_M miss 11,78% với 4 client và 31,94% với 8, Jellyfish 0,95% và 1,62% (§7.3, Bảng 2). |
| no_gain_regime | 75 ms, 25 FPS, 8 clients LTE là trường hợp quá tải còn miss được nêu trong §7.3. |
| limitations_stated | nr |
| assumptions_observed | AI: emulation cấp trace băng thông theo client, không mô hình MAC chia PRB giữa UE. |
| replaces_adds | Thêm collective adaptation giữa input size, DNN variant, batch và khách so static DNN/EDF. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §3–5, H.3,8 \| C2: §3–5, H.3,8 \| C3: §3–5, H.3,8 \| C4: §3–5, H.3,8 \| C5: §3–5, H.3,8 \| C6: §3–5, H.3,8 \| C7: §6–7, H.13–16; §7.3 baseline \| C8: §6–7, H.13–16; §7.3 baseline \| C9: §6–7, H.13–16; §7.3 baseline \| C10: §6–7, H.13–16; §7.3 baseline \| C11: §3–5, H.3,8 \| C12: §3–5, H.3,8 \| C13: §3–5, H.3,8 \| C14: §6–7, H.13–16; §7.3 baseline \| C15: §6–7, H.13–16; §7.3 baseline \| C16: §6–7, H.13–16; §7.3 baseline \| C17: §3–5, H.3,8 \| baselines_named: §6–7, H.13–16; §7.3 baseline \| gain_regime: §7.3, Bảng 2 \| no_gain_regime: §7.3, Bảng 2 \| assumptions_observed: §3–5, H.3,8 \| replaces_adds: §3–5, H.3,8 \| artifact: https://github.com/vuhpdc/jellyfish |
| reused_from | R15/CLAUDE_NOTE.md |

### R15-009 · Orion: Interference-aware, Fine-grained GPU Sharing for ML Applications

| Column | Value |
| --- | --- |
| id | R15-009 |
| first_author | Foteini Strati |
| year | 2024 |
| venue | ACM EuroSys |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3627703.3629578 |
| arxiv | nr |
| url | https://doi.org/10.1145/3627703.3629578 |
| version_read | EuroSys author-hosted proceedings |
| reading_level | AI-T (§3,5–7, PDF tr.4–13) |
| pdf_path | pdfs/Orion.pdf |
| strand | D |
| C1 | generic-DNN |
| C2 | edge |
| C3 | GPU-sched;GPU-partition |
| C4 | edge-GPU |
| C5 | multi-small |
| C6 | compute-only |
| C7 | none |
| C8 | real-GPU |
| C9 | tail |
| C10 | none |
| C11 | bursty-arrivals |
| C12 | per-frame-or-slot |
| C13 | rule;search-profiling |
| C14 | testbed |
| C15 | fifo-or-fair-share |
| C16 | yes |
| C17 | yes |
| baselines_named | MPS; CUDA Streams; temporal sharing; REEF; isolated ideal |
| gain_regime | A100 với inference ưu tiên và job nền, throughput theo GPU tới 7,3× so baseline tuần tự trong cấu hình báo cáo; §6.2 có p99 và throughput riêng theo loại job. |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: GPU scheduling tổng quát, một số workload vision nhưng thiếu wireless UL/edge deployment trong đánh giá. |
| replaces_adds | Ghép kernel theo profile interference và compute/memory thay static MPS hoặc time-sharing. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §3,5, PDF tr.4–8 \| C2: §3,5, PDF tr.4–8 \| C3: §3,5, PDF tr.4–8 \| C4: §3,5, PDF tr.4–8 \| C5: §3,5, PDF tr.4–8 \| C6: §3,5, PDF tr.4–8 \| C7: §6.1–6.5, PDF tr.8–13 \| C8: §6.1–6.5, PDF tr.8–13 \| C9: §6.1–6.5, PDF tr.8–13 \| C10: §6.1–6.5, PDF tr.8–13 \| C11: §3,5, PDF tr.4–8 \| C12: §3,5, PDF tr.4–8 \| C13: §3,5, PDF tr.4–8 \| C14: §6.1–6.5, PDF tr.8–13 \| C15: §6.1–6.5, PDF tr.8–13 \| C16: §6.1–6.5, PDF tr.8–13 \| C17: §3,5, PDF tr.4–8 \| baselines_named: §6.1–6.5, PDF tr.8–13 \| gain_regime: §6.2, H.7–8, PDF tr.9–11 \| assumptions_observed: §3,5, PDF tr.4–8 \| replaces_adds: §3,5, PDF tr.4–8 \| artifact: https://github.com/eth-easl/orion |
| reused_from | R15/CLAUDE_NOTE.md |

### R15-014 · Pantheon: Preemptible Multi-DNN Inference on Mobile Edge GPUs

| Column | Value |
| --- | --- |
| id | R15-014 |
| first_author | Lixiang Han |
| year | 2024 |
| venue | ACM MobiSys |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3643832.3661878 |
| arxiv | nr |
| url | https://doi.org/10.1145/3643832.3661878 |
| version_read | MobiSys author-hosted proceedings |
| reading_level | AI-T (§3–6, PDF tr.4–11) |
| pdf_path | pdfs/Pantheon.pdf |
| strand | D |
| C1 | det-seg-track |
| C2 | edge |
| C3 | GPU-sched;model-select |
| C4 | edge-GPU |
| C5 | multi-small |
| C6 | compute-only |
| C7 | none |
| C8 | real-GPU |
| C9 | deadline-miss |
| C10 | accuracy |
| C11 | load-change;bursty-arrivals |
| C12 | per-frame-or-slot |
| C13 | rule;optimization;search-profiling |
| C14 | testbed |
| C15 | EDF-or-deadline-drop;static-config |
| C16 | nr |
| C17 | yes |
| baselines_named | EDF variants; fixed model/scheduling baselines |
| gain_regime | Bài báo giảm deadline miss đến 97,5% trên các workload edge GPU và kiểm accuracy của các exit (§6). |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: concurrency là task/model scheduling tại GPU, chưa có MAC hoặc UL service. |
| replaces_adds | Thêm preemption và exit selection để phân phối thời gian cho nhiều DNN real-time. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §3–5, PDF tr.4–8 \| C2: §3–5, PDF tr.4–8 \| C3: §3–5, PDF tr.4–8 \| C4: §3–5, PDF tr.4–8 \| C5: §3–5, PDF tr.4–8 \| C6: §3–5, PDF tr.4–8 \| C7: §6.1–6.5, PDF tr.8–11 \| C8: §6.1–6.5, PDF tr.8–11 \| C9: §6.1–6.5, PDF tr.8–11 \| C10: §6.1–6.5, PDF tr.8–11 \| C11: §3–5, PDF tr.4–8 \| C12: §3–5, PDF tr.4–8 \| C13: §3–5, PDF tr.4–8 \| C14: §6.1–6.5, PDF tr.8–11 \| C15: §6.1–6.5, PDF tr.8–11 \| C17: §3–5, PDF tr.4–8 \| baselines_named: §6.1–6.5, PDF tr.8–11 \| gain_regime: §6.2, H.13–15, PDF tr.8–10 \| assumptions_observed: §3–5, PDF tr.4–8 \| replaces_adds: §3–5, PDF tr.4–8 \| artifact: https://github.com/PantheonInfer/Pantheon |
| reused_from | nr |

### R15-025 · Edge Computing Resource Management for Cross-Camera Video Analytics: Workload and Model Adaptation

| Column | Value |
| --- | --- |
| id | R15-025 |
| first_author | Huan-Ting Chen |
| year | 2024 |
| venue | IEEE Access |
| venue_type | journal |
| peer_reviewed | yes |
| doi | 10.1109/ACCESS.2024.3355815 |
| arxiv | nr |
| url | https://doi.org/10.1109/ACCESS.2024.3355815 |
| version_read | NTU author manuscript. Định danh cuối IEEE Access 12, 12098–12109. |
| reading_level | AI-T (§III–V, PDF tr.3–11) |
| pdf_path | pdfs/CrossCameraAdapt.pdf |
| strand | D |
| C1 | det-seg-track |
| C2 | multi-edge |
| C3 | offload-target;GPU-sched;other:lịch retrain |
| C4 | edge-GPU;edge-CPU;backhaul |
| C5 | multi-small |
| C6 | compute-only |
| C7 | none |
| C8 | real-GPU |
| C9 | mean |
| C10 | accuracy |
| C11 | load-change;content-drift |
| C12 | nr |
| C13 | optimization;rule |
| C14 | testbed |
| C15 | fifo-or-fair-share;static-config |
| C16 | nr |
| C17 | nr |
| baselines_named | Evenly mapping, Random mapping và biến thể noR |
| gain_regime | Trên CityFlowV2 5 camera, throughput trung bình tăng 12% so Evenly mapping và 32% so Random mapping. Mean latency giảm 15% và 65% (§V-C3, H.12–13). |
| no_gain_regime | Với 1 hoặc 5 compute node, throughput trùng baseline vì không phát sinh lựa chọn offload trong setup 5 stream (§V-C4, H.14). |
| limitations_stated | nr |
| assumptions_observed | AI: tác giả đưa chi phí truyền giữa compute node vào orchestration. Thiết lập không định lượng tranh chấp wireless UL. |
| replaces_adds | Cân bằng workload và chọn thời điểm retrain theo drift giữa nhiều camera. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §III–IV, H.4–8, PDF tr.3–8 \| C2: §III–IV, H.4–8, PDF tr.3–8 \| C3: §III–IV, H.4–8, PDF tr.3–8 \| C4: §III–IV, H.4–8, PDF tr.3–8 \| C5: §III–IV, H.4–8, PDF tr.3–8 \| C6: §III–IV, H.4–8, PDF tr.3–8 \| C7: §V-A–C, PDF tr.8–11 \| C8: §V-A–C, PDF tr.8–11 \| C9: §V-A–C, PDF tr.8–11 \| C10: §V-A–C, PDF tr.8–11 \| C11: §III–IV, H.4–8, PDF tr.3–8 \| C13: §III–IV, H.4–8, PDF tr.3–8 \| C14: §V-A–C, PDF tr.8–11 \| C15: §V-A–C, PDF tr.8–11 \| baselines_named: §V-A–C, PDF tr.8–11 \| gain_regime: §V-C3–4, H.12–14, PDF tr.9–10 \| no_gain_regime: §V-C3–4, H.12–14, PDF tr.9–10 \| assumptions_observed: §III–IV, H.4–8, PDF tr.3–8 \| replaces_adds: §III–IV, H.4–8, PDF tr.3–8 |
| reused_from | nr |

### R15-006 · SHEPHERD: Serving DNNs in the Wild

| Column | Value |
| --- | --- |
| id | R15-006 |
| first_author | Hong Zhang |
| year | 2023 |
| venue | USENIX NSDI |
| venue_type | conference |
| peer_reviewed | yes |
| doi | nr |
| arxiv | nr |
| url | https://www.usenix.org/conference/nsdi23/presentation/zhang-hong |
| version_read | NSDI 2023 proceedings |
| reading_level | AI-T (§2–8, PDF tr.3–14) |
| pdf_path | pdfs/SHEPHERD.pdf |
| strand | D |
| C1 | generic-DNN |
| C2 | edge |
| C3 | GPU-sched;batching;placement-replica;admission-drop |
| C4 | edge-GPU |
| C5 | multi-large |
| C6 | compute-only |
| C7 | none |
| C8 | real-GPU |
| C9 | deadline-miss |
| C10 | none |
| C11 | bursty-arrivals;load-change |
| C12 | per-frame-or-slot |
| C13 | optimization;rule |
| C14 | analysis-sim;testbed |
| C15 | greedy-heuristic |
| C16 | yes |
| C17 | nr |
| baselines_named | Nexus; Clockwork; HERD variants |
| gain_regime | Reported tới 18,1× goodput và 1,8× utilization so prior systems, phụ thuộc burst và workload (§7). |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: serving chung cho web services và mô hình vision, không có policy radio hay video UL. |
| replaces_adds | Ghép lập kế hoạch theo nhóm với runtime batch/preemption cho workload bursty. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §3–6, PDF tr.5–10 \| C2: §3–6, PDF tr.5–10 \| C3: §3–6, PDF tr.5–10 \| C4: §3–6, PDF tr.5–10 \| C5: §3–6, PDF tr.5–10 \| C6: §3–6, PDF tr.5–10 \| C7: §7, PDF tr.10–14 \| C8: §7, PDF tr.10–14 \| C9: §7, PDF tr.10–14 \| C10: §7, PDF tr.10–14 \| C11: §3–6, PDF tr.5–10 \| C12: §3–6, PDF tr.5–10 \| C13: §3–6, PDF tr.5–10 \| C14: §7, PDF tr.10–14 \| C15: §7, PDF tr.10–14 \| C16: §7, PDF tr.10–14 \| baselines_named: §7, PDF tr.10–14 \| gain_regime: §7.1–7.3, H.8–11, PDF tr.10–12 \| assumptions_observed: §3–6, PDF tr.5–10 \| replaces_adds: §3–6, PDF tr.5–10 |
| reused_from | R15/CLAUDE_NOTE.md |

### R15-011 · MOSAIC: Spatially-Multiplexed Edge AI Optimization over Multiple Concurrent Video Sensing Streams

| Column | Value |
| --- | --- |
| id | R15-011 |
| first_author | Ila Gokarn |
| year | 2023 |
| venue | ACM MMSys |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3587819.3590986 |
| arxiv | 2305.03222 |
| url | https://doi.org/10.1145/3587819.3590986 |
| version_read | arXiv author version with MMSys DOI |
| reading_level | AI-T (§2–6, PDF tr.3–10) |
| pdf_path | pdfs/MOSAIC.pdf |
| strand | D |
| C1 | det-seg-track |
| C2 | edge |
| C3 | frame-filter;batching;other:ghép tile không gian |
| C4 | edge-GPU |
| C5 | multi-small |
| C6 | compute-only |
| C7 | none |
| C8 | real-GPU |
| C9 | mean |
| C10 | accuracy |
| C11 | content-drift |
| C12 | per-frame-or-slot |
| C13 | optimization;rule |
| C14 | testbed |
| C15 | fifo-or-fair-share;static-config |
| C16 | nr |
| C17 | nr |
| baselines_named | FCFS; Uniform-M |
| gain_regime | Detect người từ drone, 6 camera giả lập và batch 4, 4,75× throughput (23 FPS mỗi camera) với tổn thất accuracy ≤1% so FCFS (§5.1). |
| no_gain_regime | nr |
| limitations_stated | §6 phân tích theo dõi đối tượng và trường hợp độ chính xác giảm khi ROI/tile không đủ. |
| assumptions_observed | AI: bộ dữ liệu mô phỏng các stream tại thiết bị Jetson, phần UL chưa được đo hoặc mô hình hóa. |
| replaces_adds | Chèn canvas tile từ nhiều stream thay infer frame rời hoặc batch cố định. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §2–3, PDF tr.3–6 \| C2: §2–3, PDF tr.3–6 \| C3: §2–3, PDF tr.3–6 \| C4: §2–3, PDF tr.3–6 \| C5: §2–3, PDF tr.3–6 \| C6: §2–3, PDF tr.3–6 \| C7: §4–5, PDF tr.7–10 \| C8: §4–5, PDF tr.7–10 \| C9: §4–5, PDF tr.7–10 \| C10: §4–5, PDF tr.7–10 \| C11: §2–3, PDF tr.3–6 \| C12: §2–3, PDF tr.3–6 \| C13: §2–3, PDF tr.3–6 \| C14: §4–5, PDF tr.7–10 \| C15: §4–5, PDF tr.7–10 \| baselines_named: §4–5, PDF tr.7–10 \| gain_regime: §5.1, H.5–6, PDF tr.8–9 \| limitations_stated: §5.1, H.5–6, PDF tr.8–9 \| assumptions_observed: §2–3, PDF tr.3–6 \| replaces_adds: §2–3, PDF tr.3–6 |
| reused_from | S2/HANDOFF_TO_S1.csv H07 |

### R15-017 · PacketGame: Multi-Stream Packet Gating for Concurrent Video Inference at Scale

| Column | Value |
| --- | --- |
| id | R15-017 |
| first_author | Mu Yuan |
| year | 2023 |
| venue | ACM SIGCOMM |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1145/3603269.3604825 |
| arxiv | nr |
| url | https://doi.org/10.1145/3603269.3604825 |
| version_read | SIGCOMM author-hosted paper |
| reading_level | AI-T (§2–6, PDF tr.2–13) |
| pdf_path | pdfs/PacketGame.pdf |
| strand | D |
| C1 | det-seg-track |
| C2 | edge-cloud |
| C3 | frame-filter;other:gate packet trước decode |
| C4 | edge-CPU;edge-GPU |
| C5 | multi-large |
| C6 | compute-only |
| C7 | none |
| C8 | real-GPU |
| C9 | mean |
| C10 | accuracy |
| C11 | content-drift;load-change |
| C12 | per-frame-or-slot |
| C13 | supervised-predictor;rule |
| C14 | testbed;deployment |
| C15 | static-config |
| C16 | nr |
| C17 | yes |
| baselines_named | original pipeline; Reducto; InFi; TensorRT variants |
| gain_regime | Tăng concurrency 2,1–4,8× với >90% inference accuracy tại các thiết lập nêu trong §6.2; hiệu quả theo bottleneck decode. |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: workload video lớn nhưng tài nguyên trọng tâm là decoder; không có điều độ PRB UL. |
| replaces_adds | Lọc gói trước decoder thay chỉ lọc frame sau decode. |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | C1: §2–5, PDF tr.2–8 \| C2: §2–5, PDF tr.2–8 \| C3: §2–5, PDF tr.2–8 \| C4: §2–5, PDF tr.2–8 \| C5: §2–5, PDF tr.2–8 \| C6: §2–5, PDF tr.2–8 \| C7: §6, PDF tr.8–13 \| C8: §6, PDF tr.8–13 \| C9: §6, PDF tr.8–13 \| C10: §6, PDF tr.8–13 \| C11: §2–5, PDF tr.2–8 \| C12: §2–5, PDF tr.2–8 \| C13: §2–5, PDF tr.2–8 \| C14: §6, PDF tr.8–13 \| C15: §6, PDF tr.8–13 \| C17: §2–5, PDF tr.2–8 \| baselines_named: §6, PDF tr.8–13 \| gain_regime: §6.2, H.10–12, PDF tr.9–11 \| assumptions_observed: §2–5, PDF tr.2–8 \| replaces_adds: §2–5, PDF tr.2–8 \| artifact: https://github.com/yuanmu97/PacketGame |
| reused_from | nr |

## G

### R15-007 · From Bits to Tokens: Knowledge-Driven Generative Communication of Multimodal Data

| Column | Value |
| --- | --- |
| id | R15-007 |
| first_author | Xingyu Chen |
| year | 2026 |
| venue | USENIX NSDI |
| venue_type | conference |
| peer_reviewed | yes |
| doi | nr |
| arxiv | nr |
| url | https://www.usenix.org/conference/nsdi26/presentation/chen-xingyu |
| version_read | NSDI 2026 proceedings |
| reading_level | AI-T (§2–5, PDF tr.3–14) |
| pdf_path | pdfs/BitsTokens.pdf |
| strand | G |
| C1 | other:semantic multimedia (ảnh, video, radar) |
| C2 | split |
| C3 | config;other:ưu tiên semantic token |
| C4 | UL-radio;device-compute |
| C5 | single |
| C6 | none |
| C7 | trace |
| C8 | real-GPU |
| C9 | mean |
| C10 | accuracy |
| C11 | channel-fast |
| C12 | per-frame-or-slot |
| C13 | supervised-predictor;rule |
| C14 | trace-emulation;testbed |
| C15 | static-config |
| C16 | nr |
| C17 | nr |
| baselines_named | ProgJPEG; learned baselines; raw variants theo modality |
| gain_regime | Ví dụ classification ở PLR 10%: Top-1 accuracy khoảng 0,55–0,65 so dưới 0,2 cho các baseline nêu trong §1; §5 tách workload ảnh/video/radar. |
| no_gain_regime | nr |
| limitations_stated | Fixed per-frame processing và biến thiên inference qua modality/hardware được thảo luận ở §4–5. |
| assumptions_observed | AI: kênh mất gói và task accuracy được đo, không đo contention radio–GPU giữa nhiều camera. |
| replaces_adds | Ưu tiên token ngữ nghĩa và phục hồi tiến dần từ token còn nhận được. |
| I1 | none |
| I2 | semantic-or-goal-comm |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | measured-system |
| evidence | C1: §3–4, PDF tr.4–8 \| C2: §3–4, PDF tr.4–8 \| C3: §3–4, PDF tr.4–8 \| C4: §3–4, PDF tr.4–8 \| C5: §3–4, PDF tr.4–8 \| C6: §3–4, PDF tr.4–8 \| C7: §5.1–5.5, PDF tr.9–14 \| C8: §5.1–5.5, PDF tr.9–14 \| C9: §5.1–5.5, PDF tr.9–14 \| C10: §5.1–5.5, PDF tr.9–14 \| C11: §3–4, PDF tr.4–8 \| C12: §3–4, PDF tr.4–8 \| C13: §3–4, PDF tr.4–8 \| C14: §5.1–5.5, PDF tr.9–14 \| C15: §5.1–5.5, PDF tr.9–14 \| I2: §3–4, PDF tr.4–8 \| I6: §3–4, PDF tr.4–8 \| baselines_named: §5.1–5.5, PDF tr.9–14 \| gain_regime: §1, §5.2–3, PDF tr.3,9–11 \| limitations_stated: §1, §5.2–3, PDF tr.3,9–11 \| assumptions_observed: §3–4, PDF tr.4–8 \| replaces_adds: §3–4, PDF tr.4–8 |
| reused_from | R15/CLAUDE_NOTE.md |

### R15-018 · INAR-VL: Input-Aware Routing for Edge–Cloud Vision–Language Inference

| Column | Value |
| --- | --- |
| id | R15-018 |
| first_author | Ahmed Šabanović |
| year | 2026 |
| venue | ACM MobiSys Workshops |
| venue_type | workshop |
| peer_reviewed | yes |
| doi | 10.1145/3812836.3814782 |
| arxiv | 2605.18853 |
| url | https://doi.org/10.1145/3812836.3814782 |
| version_read | arXiv author version with official DBLP workshop record |
| reading_level | AI-T (§3–5, PDF tr.3–6) |
| pdf_path | pdfs/INARVL.pdf |
| strand | G |
| C1 | other:VLM ảnh tĩnh |
| C2 | edge-cloud |
| C3 | offload-target;model-select;config |
| C4 | edge-GPU;backhaul |
| C5 | single |
| C6 | none |
| C7 | none |
| C8 | profiled |
| C9 | mean |
| C10 | accuracy |
| C11 | content-drift |
| C12 | per-frame-or-slot |
| C13 | rule;optimization;search-profiling |
| C14 | analysis-sim;testbed |
| C15 | static-config |
| C16 | yes |
| C17 | nr |
| baselines_named | always-edge; always-cloud; static two-model routing; oracle |
| gain_regime | 72,1% accuracy trung bình, so static two-model 71,2%, và 36% request giữ tại edge trên ba benchmark VQA (§5.2). |
| no_gain_regime | Bài nêu cận best-of cao hơn 18,5 điểm phần trăm; transfer cost tăng khi bandwidth thấp (§5.2–5.3). |
| limitations_stated | nr |
| assumptions_observed | AI: ảnh tĩnh từ VQA; phép robustness sweep throughput nhưng chưa có RAN hoặc camera streaming cạnh tranh. |
| replaces_adds | nr |
| I1 | none |
| I2 | none |
| I3 | workload |
| I4 | none |
| I5 | none |
| I6 | measured-system |
| evidence | C1: §3–4, PDF tr.3–5 \| C2: §3–4, PDF tr.3–5 \| C3: §3–4, PDF tr.3–5 \| C4: §3–4, PDF tr.3–5 \| C5: §3–4, PDF tr.3–5 \| C6: §3–4, PDF tr.3–5 \| C7: §5.1–5.3, PDF tr.5–6 \| C8: §5.1–5.3, PDF tr.5–6 \| C9: §5.1–5.3, PDF tr.5–6 \| C10: §5.1–5.3, PDF tr.5–6 \| C11: §3–4, PDF tr.3–5 \| C12: §3–4, PDF tr.3–5 \| C13: §3–4, PDF tr.3–5 \| C14: §5.1–5.3, PDF tr.5–6 \| C15: §5.1–5.3, PDF tr.5–6 \| C16: §5.1–5.3, PDF tr.5–6 \| I3: §3–4, PDF tr.3–5 \| I6: §3–4, PDF tr.3–5 \| baselines_named: §5.1–5.3, PDF tr.5–6 \| gain_regime: §5.2, Bảng 2,4, PDF tr.5–6 \| no_gain_regime: §5.2, Bảng 2,4, PDF tr.5–6 \| assumptions_observed: §3–4, PDF tr.3–5 |
| reused_from | nr |

### R15-019 · SLA-Aware Distributed LLM Inference Across Device-RAN-Cloud

| Column | Value |
| --- | --- |
| id | R15-019 |
| first_author | Hariz Yet |
| year | 2026 |
| venue | arXiv |
| venue_type | preprint |
| peer_reviewed | no |
| doi | nr |
| arxiv | 2602.23722 |
| url | https://arxiv.org/abs/2602.23722 |
| version_read | arXiv v1 |
| reading_level | AI-T (§II–V, PDF tr.2–8) |
| pdf_path | pdfs/SLADeviceRAN.pdf |
| strand | G |
| C1 | VLM-LLM-video |
| C2 | device-or-edge |
| C3 | model-select;offload-target;GPU-partition |
| C4 | UL-radio;DL-radio;edge-GPU;device-compute;backhaul |
| C5 | multi-large |
| C6 | compute-only |
| C7 | real-RAN |
| C8 | real-GPU |
| C9 | deadline-miss |
| C10 | none |
| C11 | load-change |
| C12 | offline |
| C13 | search-profiling |
| C14 | testbed |
| C15 | static-config |
| C16 | nr |
| C17 | nr |
| baselines_named | fixed device/edge/cloud and MIG configurations |
| gain_regime | RAN-edge quantized variants tập trung dưới 0,5 s; cloud WAN đạt tối đa 32,9% dưới 0,5 s và 100% dưới 1 s. MIG duy trì timing proxy của DU dưới DL saturation, tới 20 inference client (§IV–V). |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: video robot phát lại theo cadence 0,5 s, mỗi request một frame; test DL saturation với MIG cố định, mục tiêu latency là chính và không đo accuracy tác vụ. |
| replaces_adds | Đo đồng địa điểm VLM và vRAN trên GH200 với MIG, nhiều tier và định dạng model. |
| I1 | none |
| I2 | AI-RAN-GPU-share |
| I3 | workload |
| I4 | none |
| I5 | none |
| I6 | measured-system |
| evidence | C1: §II–III, H.1, PDF tr.2–4 \| C2: §II–III, H.1, PDF tr.2–4 \| C3: §II–III, H.1, PDF tr.2–4 \| C4: §II–III, H.1, PDF tr.2–4 \| C5: §II–III, H.1, PDF tr.2–4 \| C6: §II–III, H.1, PDF tr.2–4 \| C7: §III–V, PDF tr.3–8 \| C8: §III–V, PDF tr.3–8 \| C9: §III–V, PDF tr.3–8 \| C10: §III–V, PDF tr.3–8 \| C11: §II–III, H.1, PDF tr.2–4 \| C12: §II–III, H.1, PDF tr.2–4 \| C13: §II–III, H.1, PDF tr.2–4 \| C14: §III–V, PDF tr.3–8 \| C15: §III–V, PDF tr.3–8 \| I2: §II–III, H.1, PDF tr.2–4 \| I3: §II–III, H.1, PDF tr.2–4 \| I6: §II–III, H.1, PDF tr.2–4 \| baselines_named: §III–V, PDF tr.3–8 \| gain_regime: §IV–V, PDF tr.4–8 \| assumptions_observed: §II–III, H.1, PDF tr.2–4 \| replaces_adds: §II–III, H.1, PDF tr.2–4 |
| reused_from | nr |

### R15-024 · Evidence-QoE-Aware Video Delivery for Real-Time AI Video Chat

| Column | Value |
| --- | --- |
| id | R15-024 |
| first_author | Hequn Wang |
| year | 2026 |
| venue | ACM MSWiM |
| venue_type | conference |
| peer_reviewed | yes |
| doi | nr |
| arxiv | nr |
| url | https://mswimconf.com/2026/proceedings/mswim/0213_1189018.pdf |
| version_read | MSWiM 2026 kỷ yếu, PDF tr.1 abstract qua tra cứu web |
| reading_level | AI-A |
| pdf_path | none |
| strand | G |
| C1 | VLM-LLM-video |
| C2 | edge |
| C3 | config;other:QP theo vùng và semantic feedback |
| C4 | UL-radio |
| C5 | nr |
| C6 | nr |
| C7 | nr |
| C8 | nr |
| C9 | deadline-miss |
| C10 | accuracy |
| C11 | content-drift;bursty-arrivals |
| C12 | per-frame-or-slot |
| C13 | nr |
| C14 | nr |
| C15 | nr |
| C16 | nr |
| C17 | nr |
| baselines_named | nr |
| gain_regime | Abstract báo cải thiện response accuracy và latency trong phiên hỏi đáp video có phản hồi VLM. Mức chênh lệch và baseline chưa xác nhận. |
| no_gain_regime | nr |
| limitations_stated | nr |
| assumptions_observed | AI: abstract mô tả uplink giới hạn và feedback trễ. Chưa xác nhận contention nhiều UE hoặc GPU. |
| replaces_adds | nr |
| I1 | nr |
| I2 | nr |
| I3 | workload |
| I4 | nr |
| I5 | nr |
| I6 | nr |
| evidence | C1: MSWiM PDF tr.1, Abstract \| C2: MSWiM PDF tr.1, Abstract \| C3: MSWiM PDF tr.1, Abstract \| C4: MSWiM PDF tr.1, Abstract \| C9: MSWiM PDF tr.1, Abstract \| C10: MSWiM PDF tr.1, Abstract \| C11: MSWiM PDF tr.1, Abstract \| C12: MSWiM PDF tr.1, Abstract \| I3: MSWiM PDF tr.1, Abstract \| gain_regime: MSWiM PDF tr.1, Abstract \| assumptions_observed: MSWiM PDF tr.1, Abstract |
| reused_from | nr |

## sim-testbed

### R15-021 · Colosseum: Large-Scale Wireless Experimentation Through Hardware-in-the-Loop Network Emulation

| Column | Value |
| --- | --- |
| id | R15-021 |
| first_author | Leonardo Bonati |
| year | 2021 |
| venue | IEEE DySPAN |
| venue_type | conference |
| peer_reviewed | yes |
| doi | 10.1109/DySPAN52821.2021.9616557 |
| arxiv | 2110.10617 |
| url | https://doi.org/10.1109/DySPAN52821.2021.9616557 |
| version_read | arXiv author version of DySPAN paper |
| reading_level | AI-T (§II–IV) |
| pdf_path | pdfs/Colosseum2021.pdf |
| strand | sim-testbed |
| C1 | na |
| C2 | na |
| C3 | na |
| C4 | na |
| C5 | na |
| C6 | na |
| C7 | na |
| C8 | na |
| C9 | na |
| C10 | na |
| C11 | na |
| C12 | na |
| C13 | na |
| C14 | na |
| C15 | na |
| C16 | na |
| C17 | na |
| baselines_named | na |
| gain_regime | na |
| no_gain_regime | na |
| limitations_stated | na |
| assumptions_observed | na |
| replaces_adds | na |
| I1 | none |
| I2 | none |
| I3 | none |
| I4 | none |
| I5 | none |
| I6 | none |
| evidence | identity: §II–III |
| reused_from | R15 identity audit S3-089 |
