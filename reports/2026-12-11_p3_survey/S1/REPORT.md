# Khảo sát S1 · Hệ thống video và vision inference qua uplink tới edge

Doan Van Tai · 11/12/2026 · Tổng hợp và mã hóa bằng chứng: Codex theo S1_core.md.

Mẫu gồm **58 công trình**, **50 đã phản biện**, **57 AI-T**, **1 AI-A** và 2 nguồn foundational năm 2020. Có **9** hàng mô hình hóa tranh chấp người dùng ở cả radio lẫn compute. Trong số này **3** có cả RAN thật và GPU thật. Các con số mô tả mẫu đã kiểm, không phải ước lượng tỷ lệ xuất bản.

ID và locator nằm trong [TABLE.md](TABLE.md). [CSV](table.csv) là nguồn số đếm. Mỗi công trình có một nhánh chính, dù một số quyết định dùng được ở nhiều nhánh. Các hàng phạm vi thành phần gồm RAN-only, GPU-only, XR downlink, migration và VLM serving. Kết quả từ các hàng đó chỉ được dùng cho tầng/dịch vụ đã kiểm. C4 ghi tài nguyên tác giả mô hình hóa hoặc kiểm soát. C6 chỉ ghi tranh chấp liên người dùng có trong mô hình, nên việc cùng thấy GPU và radio trong C4 chưa đủ cho C6 = radio-and-compute. C12 lấy nhịp quyết định chính. C7/C8 ghi mức fidelity chính có bằng chứng trong đánh giá, C14 giữ được nhiều chế độ. I6 dùng `none` khi không có tích hợp và `nr` nếu abstract chưa xác nhận maturity.

| Nhánh | Giữ | Tựa riêng đã sàng trực tiếp | AI-T |
| --- | --- | --- | --- |
| A · Thích nghi cấu hình video analytics | 11 | 256 | 11 |
| B · Phân bổ băng thông và edge compute | 3 | 192 | 3 |
| C · Edge inference tích hợp hoặc nhận biết RAN | 3 | 252 | 3 |
| D · GPU serving nhiều video stream | 7 | 241 | 7 |
| E · Mobile AR/XR offloading | 9 | 282 | 9 |
| F · Split computing và feature transmission | 10 | 231 | 10 |
| G · VLM/LLM dùng đầu vào hình ảnh hoặc video | 9 | 254 | 8 |
| H · Di động, handover và biến động kênh | 6 | 157 | 6 |

## 1. Taxonomy theo quyết định và coupling

Trong mỗi cột năm, một hàng có thể góp vào nhiều quyết định/tài nguyên. 2020 chỉ gồm nguồn gốc được dùng trực tiếp, 2026 dừng ngày 11/12. C3 đếm `other:<text>` như một nhóm chỉ để đọc ma trận. Chi tiết hành động gốc nằm trong CSV.

| C3 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Tổng |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| config | 2 | 2 | 4 | 2 | 5 | 7 | 4 | 26 |
| model-select | 0 | 1 | 2 | 3 | 1 | 4 | 4 | 15 |
| frame-filter | 1 | 1 | 0 | 2 | 3 | 4 | 5 | 16 |
| split-point | 1 | 0 | 0 | 2 | 2 | 2 | 1 | 8 |
| offload-target | 0 | 2 | 2 | 1 | 1 | 1 | 3 | 10 |
| UL-radio-sched | 0 | 0 | 0 | 0 | 1 | 1 | 3 | 5 |
| bandwidth-share | 0 | 1 | 0 | 2 | 1 | 0 | 2 | 6 |
| GPU-sched | 0 | 0 | 1 | 6 | 1 | 5 | 1 | 14 |
| batching | 0 | 0 | 0 | 2 | 1 | 5 | 0 | 8 |
| GPU-partition | 0 | 0 | 1 | 1 | 0 | 3 | 0 | 5 |
| placement-replica | 0 | 1 | 0 | 2 | 2 | 3 | 1 | 9 |
| admission-drop | 0 | 0 | 1 | 3 | 1 | 0 | 2 | 7 |
| migration-handover | 0 | 0 | 0 | 0 | 2 | 1 | 2 | 5 |
| energy-power | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 3 |
| other:<text> | 1 | 1 | 4 | 6 | 2 | 6 | 9 | 29 |

| C4 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Tổng |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| UL-radio | 2 | 3 | 6 | 8 | 7 | 6 | 10 | 42 |
| DL-radio | 0 | 1 | 2 | 3 | 3 | 0 | 4 | 13 |
| edge-GPU | 1 | 2 | 3 | 8 | 7 | 10 | 10 | 41 |
| edge-CPU | 0 | 1 | 1 | 2 | 2 | 3 | 2 | 11 |
| backhaul | 0 | 0 | 0 | 1 | 3 | 5 | 5 | 14 |
| device-compute | 2 | 3 | 4 | 7 | 3 | 5 | 8 | 32 |
| device-energy | 0 | 1 | 1 | 2 | 0 | 0 | 1 | 5 |
| memory-KV | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 3 |

| C6 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | Tổng |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| none | 2 | 1 | 5 | 3 | 4 | 5 | 7 | 27 |
| compute-only | 0 | 1 | 2 | 3 | 2 | 6 | 1 | 15 |
| radio-only | 0 | 0 | 0 | 1 | 2 | 0 | 3 | 6 |
| radio-and-compute | 0 | 1 | 0 | 4 | 1 | 1 | 2 | 9 |

Các bài đi từ lựa chọn bitrate, độ phân giải và model ở một camera đến điều khiển đồng thời ở nhiều UE. Điều khiển băng thông application xuất hiện ở 6 hàng, RB/slot scheduling ở 5 hàng. [S1-008 · CASVA](https://doi.org/10.1109/INFOCOM48880.2022.9796875), [S1-007 · AccMPEG](https://proceedings.mlsys.org/paper_files/paper/2022/hash/853f7b3615411c82a2ae439ab8c4c96e-Abstract.html), [S1-013 · BiSwift](https://doi.org/10.1109/INFOCOM52122.2024.10621392), [S1-014 · JCAB](https://doi.org/10.1109/TNET.2021.3106937), [S1-015 · SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao), [S1-016 · ARMA](https://doi.org/10.1145/3711875.3729139).

Trong các bài radio-and-compute, [S1-015 · SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao), [S1-016 · ARMA](https://doi.org/10.1145/3711875.3729139), [S1-012 · Pendulum](https://doi.org/10.1109/INFOCOM59046.2026.11571217) đều có RAN và GPU thật, nhưng action khác nhau. SMEC/ARMA đổi lịch tài nguyên, Pendulum điều chỉnh bitrate và backbone dưới ràng buộc resource. [S1-055 · MecARHandoff](https://doi.org/10.1109/MetaCom62920.2024.00032), [S1-038 · BatchEarly](https://doi.org/10.1109/JSAC.2023.3242724), [S1-037 · BatchCo](https://doi.org/10.1109/TWC.2022.3192613) đưa contention hai tầng vào mô hình hoặc mô phỏng chính sách.

### Chỉ mục hàng theo quyết định và tài nguyên

| C3 | n | Các ID |
| --- | --- | --- |
| config | 26 | S1-001, S1-003, S1-004, S1-005, S1-006, S1-007, S1-008, S1-009, S1-010, S1-011, S1-012, S1-013, S1-014, S1-016, S1-018, S1-027, S1-034, S1-035, S1-036, S1-040, S1-041, S1-042, S1-043, S1-045, S1-051, S1-052 |
| model-select | 15 | S1-001, S1-004, S1-005, S1-009, S1-012, S1-014, S1-016, S1-018, S1-022, S1-023, S1-024, S1-038, S1-044, S1-048, S1-050 |
| frame-filter | 16 | S1-001, S1-002, S1-005, S1-006, S1-010, S1-011, S1-013, S1-027, S1-029, S1-043, S1-044, S1-047, S1-048, S1-049, S1-052, S1-057 |
| split-point | 8 | S1-018, S1-020, S1-035, S1-036, S1-037, S1-039, S1-042, S1-051 |
| offload-target | 10 | S1-014, S1-019, S1-026, S1-031, S1-032, S1-033, S1-044, S1-055, S1-056, S1-057 |
| UL-radio-sched | 5 | S1-015, S1-016, S1-017, S1-025, S1-058 |
| bandwidth-share | 6 | S1-013, S1-014, S1-025, S1-038, S1-039, S1-049 |
| GPU-sched | 14 | S1-002, S1-015, S1-016, S1-019, S1-020, S1-021, S1-022, S1-023, S1-024, S1-027, S1-037, S1-038, S1-039, S1-046 |
| batching | 8 | S1-002, S1-018, S1-019, S1-020, S1-027, S1-037, S1-038, S1-046 |
| GPU-partition | 5 | S1-018, S1-019, S1-020, S1-022, S1-024 |
| placement-replica | 9 | S1-020, S1-021, S1-026, S1-028, S1-031, S1-046, S1-053, S1-054, S1-056 |
| admission-drop | 7 | S1-008, S1-015, S1-017, S1-037, S1-038, S1-040, S1-049 |
| migration-handover | 5 | S1-026, S1-053, S1-054, S1-055, S1-058 |
| energy-power | 3 | S1-014, S1-037, S1-039 |
| other:<text> | 29 | S1-002, S1-003, S1-004, S1-021, S1-023, S1-024, S1-025, S1-029, S1-030, S1-032, S1-033, S1-034, S1-035, S1-036, S1-039, S1-040, S1-041, S1-042, S1-043, S1-044, S1-045, S1-047, S1-048, S1-049, S1-050, S1-051, S1-052, S1-056, S1-057 |

| C4 | n | Các ID |
| --- | --- | --- |
| UL-radio | 42 | S1-001, S1-003, S1-005, S1-006, S1-007, S1-008, S1-009, S1-010, S1-011, S1-012, S1-013, S1-014, S1-015, S1-016, S1-017, S1-025, S1-027, S1-029, S1-030, S1-031, S1-032, S1-033, S1-034, S1-035, S1-036, S1-037, S1-038, S1-039, S1-040, S1-041, S1-042, S1-043, S1-045, S1-048, S1-049, S1-050, S1-052, S1-053, S1-055, S1-056, S1-057, S1-058 |
| DL-radio | 13 | S1-015, S1-017, S1-025, S1-028, S1-029, S1-030, S1-031, S1-032, S1-033, S1-050, S1-055, S1-056, S1-058 |
| edge-GPU | 41 | S1-001, S1-002, S1-003, S1-005, S1-006, S1-007, S1-009, S1-010, S1-011, S1-012, S1-013, S1-014, S1-015, S1-016, S1-018, S1-019, S1-020, S1-021, S1-022, S1-023, S1-024, S1-026, S1-027, S1-028, S1-029, S1-034, S1-035, S1-036, S1-037, S1-038, S1-039, S1-043, S1-044, S1-045, S1-046, S1-048, S1-050, S1-051, S1-052, S1-054, S1-057 |
| edge-CPU | 11 | S1-002, S1-004, S1-015, S1-026, S1-030, S1-031, S1-033, S1-053, S1-054, S1-055, S1-056 |
| backhaul | 14 | S1-004, S1-019, S1-020, S1-026, S1-028, S1-031, S1-044, S1-046, S1-050, S1-051, S1-053, S1-054, S1-055, S1-057 |
| device-compute | 32 | S1-001, S1-003, S1-005, S1-006, S1-007, S1-010, S1-011, S1-014, S1-018, S1-025, S1-029, S1-030, S1-031, S1-032, S1-033, S1-034, S1-035, S1-036, S1-037, S1-039, S1-040, S1-041, S1-042, S1-043, S1-044, S1-045, S1-048, S1-049, S1-051, S1-052, S1-056, S1-057 |
| device-energy | 5 | S1-014, S1-032, S1-037, S1-039, S1-057 |
| memory-KV | 3 | S1-021, S1-044, S1-046 |

| C6 | n | Các ID |
| --- | --- | --- |
| none | 27 | S1-001, S1-004, S1-005, S1-006, S1-007, S1-008, S1-009, S1-011, S1-029, S1-030, S1-032, S1-034, S1-035, S1-036, S1-041, S1-042, S1-043, S1-044, S1-045, S1-048, S1-050, S1-051, S1-052, S1-053, S1-054, S1-056, S1-057 |
| compute-only | 15 | S1-002, S1-003, S1-010, S1-018, S1-019, S1-020, S1-021, S1-022, S1-023, S1-024, S1-026, S1-027, S1-028, S1-033, S1-046 |
| radio-only | 6 | S1-013, S1-017, S1-025, S1-040, S1-049, S1-058 |
| radio-and-compute | 9 | S1-012, S1-014, S1-015, S1-016, S1-031, S1-037, S1-038, S1-039, S1-055 |

## 2. Kỹ thuật và độ sát hệ thống

| C13 × C3 | config | model-select | frame-filter | split-point | offload-target | UL-radio-sched | bandwidth-share | GPU-sched | batching | GPU-partition | placement-replica | admission-drop | migration-handover | energy-power | other:<text> |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| rule | 12 | 10 | 13 | 1 | 8 | 3 | 2 | 10 | 4 | 4 | 8 | 2 | 5 | 0 | 17 |
| optimization | 15 | 8 | 6 | 8 | 5 | 3 | 5 | 10 | 8 | 4 | 4 | 5 | 2 | 3 | 16 |
| DRL | 2 | 1 | 1 | 2 | 0 | 1 | 2 | 3 | 1 | 1 | 0 | 2 | 1 | 2 | 1 |
| bandit-online | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| supervised-predictor | 14 | 3 | 6 | 4 | 0 | 2 | 1 | 3 | 2 | 0 | 1 | 3 | 1 | 0 | 12 |
| control-theory | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| game-market | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LLM-based | 0 | 1 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| DT-based | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| search-profiling | 14 | 10 | 10 | 3 | 3 | 0 | 3 | 7 | 3 | 3 | 2 | 1 | 0 | 2 | 12 |

| Kiểu đánh giá | n | Hàng |
| --- | --- | --- |
| C7 real-RAN | 8 | S1-012, S1-015, S1-016, S1-017, S1-028, S1-030, S1-032, S1-058 |
| C8 real-GPU | 34 | S1-001, S1-002, S1-003, S1-005, S1-006, S1-007, S1-009, S1-010, S1-011, S1-012, S1-013, S1-015, S1-016, S1-018, S1-019, S1-020, S1-021, S1-022, S1-023, S1-024, S1-027, S1-028, S1-029, S1-036, S1-043, S1-044, S1-045, S1-046, S1-050, S1-051, S1-052, S1-054, S1-057, S1-058 |
| C7 real-RAN và C8 real-GPU | 5 | S1-012, S1-015, S1-016, S1-028, S1-058 |
| C14 chỉ analysis-sim | 10 | S1-031, S1-035, S1-037, S1-038, S1-039, S1-040, S1-041, S1-042, S1-048, S1-049 |
| C14 gồm testbed | 45 | S1-001, S1-002, S1-003, S1-004, S1-005, S1-006, S1-007, S1-009, S1-010, S1-011, S1-012, S1-013, S1-014, S1-015, S1-016, S1-017, S1-018, S1-019, S1-020, S1-021, S1-022, S1-023, S1-024, S1-026, S1-027, S1-028, S1-029, S1-030, S1-032, S1-033, S1-034, S1-036, S1-043, S1-044, S1-045, S1-046, S1-050, S1-051, S1-052, S1-053, S1-054, S1-055, S1-056, S1-057, S1-058 |
| C14 gồm trace-emulation | 18 | S1-001, S1-003, S1-006, S1-007, S1-008, S1-009, S1-010, S1-012, S1-013, S1-017, S1-019, S1-025, S1-027, S1-029, S1-043, S1-046, S1-053, S1-057 |
| C14 gồm deployment | 0 | — |

[S1-008 · CASVA](https://doi.org/10.1109/INFOCOM48880.2022.9796875), [S1-013 · BiSwift](https://doi.org/10.1109/INFOCOM52122.2024.10621392) dùng DRL cho cấu hình hoặc chia bandwidth dựa trace. [S1-039 · Decoupling](https://doi.org/10.1109/TMC.2022.3183098), [S1-037 · BatchCo](https://doi.org/10.1109/TWC.2022.3192613), [S1-058 · TARMM](https://arxiv.org/abs/2604.24501) lần lượt dùng DRL cho split/channel/power, policy arrival và handover O-RAN. Nhóm GPU dùng profiling, optimization/rule và testbed, ví dụ [S1-027 · ARISE](https://doi.org/10.1145/3643832.3661894), [S1-021 · Gemel](https://www.usenix.org/conference/nsdi23/presentation/padmanabhan), [S1-020 · PPipe](https://www.usenix.org/conference/atc25/presentation/kong), [S1-022 · RAVAS](https://doi.org/10.1145/3583740.3628443), [S1-023 · RECL](https://www.usenix.org/conference/nsdi23/presentation/khani). Đối chiếu độ sát thực nghiệm phải giữ từng tầng độc lập. Ví dụ TARMM có OTA và GPU perception, nhưng học handover/radio, còn SMEC đánh giá chính sách trong testbed riêng và dùng các mạng thương mại để đo premise.

### Phương pháp × môi trường đánh giá

| C13 × C7 | none | avg-rate | trace | slot-sim | real-RAN |
| --- | --- | --- | --- | --- | --- |
| rule | 16 | 4 | 9 | 1 | 6 |
| optimization | 7 | 14 | 6 | 1 | 3 |
| DRL | 1 | 2 | 2 | 0 | 1 |
| bandit-online | 1 | 0 | 0 | 0 | 0 |
| supervised-predictor | 5 | 7 | 7 | 0 | 1 |
| control-theory | 0 | 0 | 0 | 0 | 1 |
| game-market | 0 | 0 | 0 | 0 | 0 |
| LLM-based | 1 | 0 | 0 | 0 | 0 |
| DT-based | 0 | 1 | 0 | 0 | 0 |
| search-profiling | 12 | 4 | 6 | 0 | 1 |

| C13 × C8 | const | profiled | real-GPU | batch-model |
| --- | --- | --- | --- | --- |
| rule | 1 | 7 | 27 | 0 |
| optimization | 1 | 10 | 15 | 2 |
| DRL | 0 | 1 | 3 | 1 |
| bandit-online | 0 | 1 | 0 | 0 |
| supervised-predictor | 0 | 5 | 11 | 0 |
| control-theory | 0 | 0 | 0 | 0 |
| game-market | 0 | 0 | 0 | 0 |
| LLM-based | 0 | 0 | 1 | 0 |
| DT-based | 0 | 1 | 0 | 0 |
| search-profiling | 1 | 4 | 18 | 0 |

| C13 × C14 | analysis-sim | trace-emulation | testbed | deployment |
| --- | --- | --- | --- | --- |
| rule | 7 | 11 | 34 | 0 |
| optimization | 18 | 9 | 20 | 0 |
| DRL | 3 | 2 | 3 | 0 |
| bandit-online | 0 | 0 | 1 | 0 |
| supervised-predictor | 8 | 10 | 14 | 0 |
| control-theory | 0 | 1 | 1 | 0 |
| game-market | 0 | 0 | 0 | 0 |
| LLM-based | 0 | 0 | 1 | 0 |
| DT-based | 1 | 1 | 0 | 0 |
| search-profiling | 5 | 8 | 20 | 0 |

## 3. Khi nào gain lớn hoặc nhỏ

**Tải dồn và contention.** Với AR động ở SMEC, tỷ lệ đúng SLO là **91,2%**, so với Tutti **60,4%**, Default **59,3%**, ARMA **16,4%**. Hình 13–16 ghi đồng thời tải radio/compute dao động. Với AR tải tĩnh, cách Tutti khoảng 8 điểm phần trăm. ARMA ở testbed riêng báo **97,2%** đúng SLO với 4 UE, và tail accuracy **0,68** so với **0,63** của DC. Hai đo đạc dùng benchmark khác nhau. [S1-015 · SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao), [S1-016 · ARMA](https://doi.org/10.1145/3711875.3729139).

**Băng thông và cảnh.** Pendulum ở BDD cảnh đổi nhanh đạt **0,71 mIoU** so với DDS **0,49** và EAAR **0,48**. Bộ Game cho **0,81** so EAAR **0,17**. Ở MOT cảnh đổi vừa, các baseline giảm bitrate dưới 3 Mbps cho accuracy tương đương. CASVA giảm mean upload lag tới **85,96%** so Offline trong latency-first theo trace LTE, còn Offline giữ accuracy cao hơn ở một số test delivery-first (§V-B). Hai bài lấy hai outcome khác nhau. [S1-012 · Pendulum](https://doi.org/10.1109/INFOCOM59046.2026.11571217), [S1-008 · CASVA](https://doi.org/10.1109/INFOCOM48880.2022.9796875).

**Xử lý GPU và deadline/accuracy.** ARISE đo **1,7–6,9×** số client tại accuracy SLA với traffic 5G dùng để emulation. Dynamic batching thiếu phối hợp bị các request đến lệch nhau. PPipe báo **32,2–75,1%** thêm throughput ở SLO attainment 99% trên mô phỏng cụm 100 GPU và **16,7–52,8%** trên cụm thật 16 GPU (§7.1–7.3). Cấu hình 12:4 GPU cao/thấp có mức tăng giảm xuống **5,64%** trong phép thử độ nhạy (§7.6). [S1-027 · ARISE](https://doi.org/10.1145/3643832.3661894), [S1-020 · PPipe](https://www.usenix.org/conference/atc25/presentation/kong).

**Di động và chất lượng ứng dụng mới.** Comp-HO đưa tải edge vào chọn đích; kết quả chính sách đến từ ns-3, OTA dùng cho đặc trưng latency. TARMM có lợi ích RTT và freeze dưới handover/tải RAN, phép thử app riêng không có hai queue đồng thời. DemandToken cho **+13 điểm phần trăm** đạt target tại **60 MHz** và đạt mốc 85% với **95 MHz** so **175 MHz**. Điểm mạnh nhất xuất hiện ở bandwidth trung gian trong mô hình request ảnh. [S1-055 · MecARHandoff](https://doi.org/10.1109/MetaCom62920.2024.00032), [S1-058 · TARMM](https://arxiv.org/abs/2604.24501), [S1-049 · DemandToken](https://arxiv.org/abs/2612.12334).

Đã ghi gain có locator cho **58** hàng. Có **31** hàng báo hoặc minh họa vùng so sánh nhỏ, trade-off đảo chiều hoặc mất lợi ích. Các mẫu số, tập dữ liệu, testbed, E2E hay upload-only và định nghĩa accuracy khác nhau. Các mốc trên là kết quả do từng bài báo; không gộp effect size hay khoảng tin cậy giữa bài.

## 4. Baseline và oracle

| Mục | n | Các ID |
| --- | --- | --- |
| Có ít nhất một luật đơn giản trong C15 | 49 | S1-001, S1-002, S1-003, S1-004, S1-005, S1-006, S1-007, S1-008, S1-009, S1-010, S1-011, S1-012, S1-013, S1-014, S1-015, S1-016, S1-017, S1-018, S1-019, S1-021, S1-022, S1-023, S1-024, S1-025, S1-026, S1-027, S1-029, S1-031, S1-034, S1-035, S1-036, S1-037, S1-038, S1-039, S1-040, S1-041, S1-042, S1-043, S1-044, S1-045, S1-046, S1-048, S1-049, S1-051, S1-052, S1-053, S1-055, S1-057, S1-058 |
| Có oracle hoặc upper bound trong C16 | 11 | S1-005, S1-009, S1-011, S1-012, S1-014, S1-017, S1-021, S1-023, S1-024, S1-037, S1-038 |
| C15 chưa xác nhận | 1 | S1-047 |

Các baseline hẹp về phạm vi so sánh. [S1-008 · CASVA](https://doi.org/10.1109/INFOCOM48880.2022.9796875) §V-A, PDF tr.7–8 dùng Offline và ABR-U chuyển từ Pensieve, nên phép thử mạnh ở cấu hình một camera, chưa cho so với phương án joint radio/GPU. [S1-009 · DAO](https://doi.org/10.1145/3503161.3548249) §5.1.3, PDF tr.6 có Constant, DASH và Perfect Model. Perfect Model là cận biết trước bandwidth, baseline khả thi gần nhất là DASH thiết kế cho người xem. [S1-024 · Ekya](https://www.usenix.org/conference/nsdi22/presentation/bhardwaj) §6, PDF tr.9–11 lấy Uniform/No Retrain làm đối chứng chính cho gain 29%. Các đối sánh thiết kế thêm trong §6.4 cải thiện phạm vi so sánh.

Tránh gọi cả nghiên cứu yếu chỉ vì có luật đơn giản. [S1-013 · BiSwift](https://doi.org/10.1109/INFOCOM52122.2024.10621392) §VI–VII có AccDecoder và Reducto ngoài even split. [S1-027 · ARISE](https://doi.org/10.1145/3643832.3661894) §6.3–6.5 có Clipper-like, Chameleon-like, ARISE-α và Static đã tune offline. [S1-015 · SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao) §7.1 giữ early drop cho mọi baseline, đối chiếu Tutti và ARMA. [S1-049 · DemandToken](https://arxiv.org/abs/2612.12334) §VII-D có channel/demand alternatives bên cạnh Equal Allocation.

## 5. Hạn chế lặp lại

Các nhóm dưới đây đếm hàng duy nhất trong từng theme, có thể chồng lấn. Dòng ghi quan sát AI chỉ phản ánh thiết lập tác giả đã mô tả. `C10 = none` là bài không đánh giá metric chất lượng thuộc codebook cho workload được mã hóa.

| Theme | n | ID | Locator |
| --- | --- | --- | --- |
| Tác giả nêu compute/latency profile khó tổng quát sang tải nền hoặc app khác | 3 | S1-012, S1-016, S1-015 | Pendulum §VIII, ARMA §9.2, SMEC §8. |
| Quan sát AI: xu hướng dùng link trace/tốc độ giả lập, không có MAC scheduler chia PRB trong thuật toán | 10 | S1-008, S1-007, S1-009, S1-014, S1-013, S1-027, S1-037, S1-038, S1-039, S1-043 | Các mục System Model và Evaluation trong từng hàng. |
| Quan sát AI: nhiều request/video stream đi vào GPU nhưng khâu client uplink không được điều độ chung | 7 | S1-021, S1-018, S1-020, S1-022, S1-023, S1-024, S1-046 | Các mục Design/Evaluation, PPipe §7.1–7.3 và ModServe §5. |
| Tác giả nêu giới hạn extension và handover/di động hệ thống thật | 3 | S1-015, S1-055, S1-028 | SMEC §8, Comp-HO §V–VIII, XRRendering §V. |
| Quan sát AI: có mobility/handover hoặc chuyển state, chưa đo cả hàng đợi RAN và GPU trong cùng pha di động | 4 | S1-055, S1-053, S1-058, S1-054 | Các mục testbed và workload trong từng hàng. Motion trong FluxShard là nguồn khác. |
| Quan sát AI: benchmark VLM ảnh, clip hàng loạt hoặc cloud serving có phạm vi khác camera live nhiều UE | 7 | S1-049, S1-048, S1-052, S1-051, S1-045, S1-046, S1-044 | Các mục Evaluation trong từng hàng. |
| C10 none | 9 | S1-015, S1-031, S1-037, S1-046, S1-050, S1-054, S1-055, S1-056, S1-058 | C10 của từng hàng. Ví dụ SMEC §7 báo QoS deadline, ARMA §8.2 báo thêm tracking accuracy. |

## 6. Tổ hợp đếm được và ô thưa

Mỗi ô đếm công trình có đồng thời hai nhãn. Cắt theo C11/C14 cho phép một bài đi vào nhiều ô. `nr` và `na` không dùng để tạo ô trống. `other:<text>` gom mã tự do, giá trị chi tiết có trong CSV. Bảng ô 0/1 dưới mỗi ma trận liệt kê toàn bộ nhãn thuộc miền đã nêu. Các ô 0 cùng lý do có thể chung một dòng. Một ô trống chỉ cho biết chưa tìm được công trình phù hợp trong phần tài liệu đã kiểm.

### C3 × C4

| C3 × C4 | UL-radio | DL-radio | edge-GPU | edge-CPU | backhaul | device-compute | device-energy | memory-KV |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| config | 23 | 0 | 21 | 1 | 2 | 19 | 1 | 0 |
| model-select | 9 | 1 | 14 | 1 | 3 | 6 | 1 | 1 |
| frame-filter | 13 | 1 | 14 | 1 | 2 | 12 | 1 | 1 |
| split-point | 5 | 0 | 7 | 0 | 2 | 7 | 2 | 0 |
| offload-target | 7 | 5 | 5 | 5 | 6 | 7 | 3 | 1 |
| UL-radio-sched | 5 | 4 | 2 | 1 | 0 | 1 | 0 | 0 |
| bandwidth-share | 6 | 1 | 4 | 0 | 0 | 4 | 2 | 0 |
| GPU-sched | 6 | 1 | 14 | 2 | 3 | 2 | 2 | 2 |
| batching | 3 | 0 | 8 | 1 | 3 | 2 | 1 | 1 |
| GPU-partition | 0 | 0 | 5 | 0 | 2 | 1 | 0 | 0 |
| placement-replica | 3 | 3 | 6 | 5 | 7 | 2 | 0 | 2 |
| admission-drop | 7 | 2 | 3 | 1 | 0 | 3 | 1 | 0 |
| migration-handover | 3 | 2 | 2 | 4 | 4 | 0 | 0 | 0 |
| energy-power | 3 | 0 | 3 | 0 | 0 | 3 | 3 | 0 |
| other:<text> | 21 | 7 | 18 | 5 | 5 | 22 | 3 | 2 |

<details><summary>Tất cả ô 0 hoặc 1 và bằng chứng về độ thưa</summary>

| C3 | C4 | n | ID | Vì sao thưa trong mẫu | Bằng chứng |
| --- | --- | --- | --- | --- | --- |
| config | edge-CPU | 1 | S1-004 | Chưa biết | Hàng duy nhất S1-004 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| config | device-energy | 1 | S1-014 | Chưa biết | Hàng duy nhất S1-014 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| config | DL-radio, memory-KV | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| model-select | DL-radio | 1 | S1-050 | Chưa biết | Hàng duy nhất S1-050 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| model-select | edge-CPU | 1 | S1-004 | Chưa biết | Hàng duy nhất S1-004 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| model-select | device-energy | 1 | S1-014 | Chưa biết | Hàng duy nhất S1-014 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| model-select | memory-KV | 1 | S1-044 | Chưa biết | Hàng duy nhất S1-044 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| frame-filter | DL-radio | 1 | S1-029 | Chưa biết | Hàng duy nhất S1-029 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| frame-filter | edge-CPU | 1 | S1-002 | Chưa biết | Hàng duy nhất S1-002 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| frame-filter | device-energy | 1 | S1-057 | Chưa biết | Hàng duy nhất S1-057 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| frame-filter | memory-KV | 1 | S1-044 | Chưa biết | Hàng duy nhất S1-044 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| split-point | DL-radio, edge-CPU, memory-KV | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| offload-target | memory-KV | 1 | S1-044 | Chưa biết | Hàng duy nhất S1-044 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| UL-radio-sched | edge-CPU | 1 | S1-015 | Chưa biết | Hàng duy nhất S1-015 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| UL-radio-sched | backhaul | 0 | — | Không cần trong các triển khai tham chiếu | [S1-015 · SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao), [S1-016 · ARMA](https://doi.org/10.1145/3711875.3729139) thiết lập mục tiêu RAN/MEC cục bộ. Chưa biết lý do ở hệ khác. |
| UL-radio-sched | device-compute | 1 | S1-025 | Chưa biết | Hàng duy nhất S1-025 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| UL-radio-sched | device-energy | 0 | — | Không cần trong các triển khai tham chiếu | [S1-015 · SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao), [S1-016 · ARMA](https://doi.org/10.1145/3711875.3729139) thiết lập mục tiêu RAN/MEC cục bộ. Chưa biết lý do ở hệ khác. |
| UL-radio-sched | memory-KV | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| bandwidth-share | DL-radio | 1 | S1-025 | Chưa biết | Hàng duy nhất S1-025 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| bandwidth-share | edge-CPU, backhaul, memory-KV | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| GPU-sched | DL-radio | 1 | S1-015 | Chưa biết | Hàng duy nhất S1-015 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| batching | edge-CPU | 1 | S1-002 | Chưa biết | Hàng duy nhất S1-002 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| batching | device-energy | 1 | S1-037 | Chưa biết | Hàng duy nhất S1-037 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| batching | memory-KV | 1 | S1-046 | Chưa biết | Hàng duy nhất S1-046 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| batching | DL-radio | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| GPU-partition | device-compute | 1 | S1-018 | Chưa biết | Hàng duy nhất S1-018 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| GPU-partition | UL-radio, DL-radio, edge-CPU, device-energy, memory-KV | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| placement-replica | device-energy | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| admission-drop | edge-CPU | 1 | S1-015 | Chưa biết | Hàng duy nhất S1-015 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| admission-drop | device-energy | 1 | S1-037 | Chưa biết | Hàng duy nhất S1-037 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| admission-drop | backhaul, memory-KV | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| migration-handover | device-compute, device-energy, memory-KV | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| energy-power | DL-radio, edge-CPU, backhaul, memory-KV | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |

</details>

### C6 × C7

| C6 × C7 | none | avg-rate | trace | slot-sim | real-RAN |
| --- | --- | --- | --- | --- | --- |
| none | 8 | 8 | 9 | 0 | 2 |
| compute-only | 11 | 0 | 3 | 0 | 1 |
| radio-only | 0 | 3 | 1 | 0 | 2 |
| radio-and-compute | 0 | 4 | 1 | 1 | 3 |

<details><summary>Tất cả ô 0 hoặc 1 và bằng chứng về độ thưa</summary>

| C6 | C7 | n | ID | Vì sao thưa trong mẫu | Bằng chứng |
| --- | --- | --- | --- | --- | --- |
| none | slot-sim | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| compute-only | real-RAN | 1 | S1-028 | Chưa biết | Hàng duy nhất S1-028 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| compute-only | avg-rate, slot-sim | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| radio-only | trace | 1 | S1-013 | Chưa biết | Hàng duy nhất S1-013 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| radio-only | none, slot-sim | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| radio-and-compute | none | 0 | — | Không áp dụng theo mã | C7 none chỉ là bandwidth cố định/không có mô hình radio; kiểm C4/C6 trước khi diễn giải. |
| radio-and-compute | trace | 1 | S1-014 | Chưa biết | Hàng duy nhất S1-014 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| radio-and-compute | slot-sim | 1 | S1-055 | Khó kiểm cùng lúc | [S1-055 · MecARHandoff](https://doi.org/10.1109/MetaCom62920.2024.00032) §V–VIII: có hạn chế testbed, chính sách chỉ được kiểm ở ns-3. |

</details>

### C1 × C6

| C1 × C6 | none | compute-only | radio-only | radio-and-compute |
| --- | --- | --- | --- | --- |
| det-seg-track | 11 | 10 | 1 | 4 |
| AR-XR | 4 | 2 | 2 | 2 |
| VLM-LLM-video | 6 | 1 | 1 | 0 |
| remote-render-gaming | 0 | 2 | 0 | 0 |
| teleop-vehicle | 1 | 0 | 0 | 0 |
| generic-DNN | 4 | 0 | 1 | 3 |
| other:<text> | 1 | 0 | 1 | 0 |

<details><summary>Tất cả ô 0 hoặc 1 và bằng chứng về độ thưa</summary>

| C1 | C6 | n | ID | Vì sao thưa trong mẫu | Bằng chứng |
| --- | --- | --- | --- | --- | --- |
| det-seg-track | radio-only | 1 | S1-013 | Chưa biết | Hàng duy nhất S1-013 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| VLM-LLM-video | compute-only | 1 | S1-046 | Chưa biết | Hàng duy nhất S1-046 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| VLM-LLM-video | radio-only | 1 | S1-049 | Chưa biết | Hàng duy nhất S1-049 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| VLM-LLM-video | radio-and-compute | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| remote-render-gaming | none, radio-only, radio-and-compute | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| teleop-vehicle | none | 1 | S1-053 | Chưa biết | Hàng duy nhất S1-053 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| teleop-vehicle | compute-only, radio-only, radio-and-compute | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| generic-DNN | radio-only | 1 | S1-040 | Chưa biết | Hàng duy nhất S1-040 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| generic-DNN | compute-only | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| other:<text> | none | 1 | S1-001 | Chưa biết | Hàng duy nhất S1-001 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| other:<text> | radio-only | 1 | S1-017 | Chưa biết | Hàng duy nhất S1-017 là bằng chứng có triển khai/mô hình. Locator ở TABLE; không đủ suy ra nguyên nhân hiếm. |
| other:<text> | compute-only, radio-and-compute | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |

</details>

### C11 × C14

| C11 × C14 | analysis-sim | trace-emulation | testbed | deployment |
| --- | --- | --- | --- | --- |
| static | 9 | 0 | 6 | 0 |
| load-change | 9 | 7 | 22 | 0 |
| channel-fast | 2 | 10 | 13 | 0 |
| content-drift | 3 | 14 | 26 | 0 |
| mobility-handover | 3 | 3 | 6 | 0 |
| bursty-arrivals | 5 | 3 | 5 | 0 |
| none-reported | 0 | 0 | 0 | 0 |

<details><summary>Tất cả ô 0 hoặc 1 và bằng chứng về độ thưa</summary>

| C11 | C14 | n | ID | Vì sao thưa trong mẫu | Bằng chứng |
| --- | --- | --- | --- | --- | --- |
| static | trace-emulation, deployment | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| load-change | deployment | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| channel-fast | deployment | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| content-drift | deployment | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| mobility-handover | deployment | 0 | — | Khó triển khai | [S1-015 · SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao), [S1-055 · MecARHandoff](https://doi.org/10.1109/MetaCom62920.2024.00032) §8 và §V–VIII nêu chuyển trạng thái/đo đa cell; lý do toàn ngành vẫn chưa biết. |
| bursty-arrivals | deployment | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |
| none-reported | analysis-sim, trace-emulation, testbed, deployment | 0 | — | Chưa biết | Không thấy tổ hợp trong các hàng đã mã hóa. Mã nguồn gần nhất theo trục ở bảng trên. |

</details>

### C1 = VLM-LLM-video × C4

| C4 | n | ID | Giải thích ô 0 hoặc 1 |
| --- | --- | --- | --- |
| UL-radio | 5 | S1-045, S1-048, S1-049, S1-050, S1-052 | — |
| DL-radio | 1 | S1-050 | Chưa biết. Chỉ có một thiết lập phù hợp, xem locator C4. |
| edge-GPU | 7 | S1-044, S1-045, S1-046, S1-048, S1-050, S1-051, S1-052 | — |
| edge-CPU | 0 | — | Chưa biết. Không thấy trong hàng đã đọc; các bài chủ yếu test link, GPU serving hoặc nén token. |
| backhaul | 4 | S1-044, S1-046, S1-050, S1-051 | — |
| device-compute | 6 | S1-044, S1-045, S1-048, S1-049, S1-051, S1-052 | — |
| device-energy | 0 | — | Chưa biết. Không thấy trong hàng đã đọc; các bài chủ yếu test link, GPU serving hoặc nén token. |
| memory-KV | 2 | S1-044, S1-046 | — |

Nhánh VLM cho thấy vài thành phần đã có bằng chứng đo riêng. [S1-049 · DemandToken](https://arxiv.org/abs/2612.12334) chia băng thông wireless trong mô hình; [S1-050 · LiveVLM](https://arxiv.org/abs/2609.13986) có demo camera/phone/transport với GPU thật; [S1-046 · ModServe](https://doi.org/10.1145/3772052.3772254) có trace LMM và GPU cluster. Trong mẫu, tổ hợp **VLM + C6 radio-and-compute** có **0** hàng. Chưa biết nguyên nhân độ thưa. ARMA §9 và Pendulum §VIII nêu cần mở rộng từ latency model CNN sang VLM.

## 7. Artifact công khai

Các link là artifact được xác nhận từ bài hoặc trang công bố của tác giả. Scope ghi theo nguồn. Không dùng việc công khai code để suy ra có trace vô tuyến đồng bộ hoặc profile GPU sẵn.

| ID | Phạm vi artifact | Link |
| --- | --- | --- |
| S1-002 | mã RegenHance | [Artifact](https://github.com/mi150/RegenHance) |
| S1-004 | mã và cấu hình AWS Lambda | [Artifact](https://github.com/STAR-Tsinghua/ServerlessVideoAnalytics) |
| S1-005 | mã, cấu hình và dữ liệu được mô tả trong repo | [Artifact](https://github.com/michaeldwong/madeye) |
| S1-007 | mã và gói artifact MLSys | [Artifact](https://zenodo.org/records/6047842) |
| S1-011 | mã lọc camera | [Artifact](https://github.com/reducto-sigcomm-2020/reducto) |
| S1-015 | mã RAN/edge và evaluation scripts | [Artifact](https://github.com/smec-project) |
| S1-019 | mã PipelineScheduler | [Artifact](https://github.com/tungngreen/PipelineScheduler) |
| S1-020 | mã partition/serving, simulator và cấu hình | [Artifact](https://github.com/JonnyKong/PPipe) |
| S1-021 | mã và bộ dữ liệu phục vụ benchmark | [Artifact](https://github.com/artpad6/gemel_nsdi23) |
| S1-024 | mã GPU scheduling/retraining | [Artifact](https://github.com/edge-video-services/ekya) |
| S1-029 | mã scheduling/tracking | [Artifact](https://github.com/JonnyKong/AccuMO) |
| S1-032 | dữ liệu đo multi-user AR LTE/mmWave | [Artifact](https://github.com/NUWiNS/pam2022-5G-mmwave-multi-user-ar-data) |
| S1-033 | mã đồng bộ SLAM | [Artifact](https://github.com/network-lab2/slam-share) |
| S1-034 | mã feature alignment | [Artifact](https://github.com/SongjieXie/feature-alignment-TOC) |
| S1-036 | mã TOCOM-TEM | [Artifact](https://github.com/shaojiawei07/TOCOM-TEM) |
| S1-039 | mã MAHPPO | [Artifact](https://github.com/Hao840/MAHPPO) |
| S1-040 | mã VDDIB-SR | [Artifact](https://github.com/shaojiawei07/VDDIB-SR) |
| S1-044 | mã và benchmark được dẫn từ trang NSDI | [Artifact](https://github.com/I-ESC/Project-Ava) |
| S1-054 | mã state migration video analytics | [Artifact](https://github.com/lolo-pop/State-Migration-for-VA) |

Phạm vi tái sử dụng. Trace mmWave/LTE nằm ở [S1-032 · CloudAR](https://link.springer.com/chapter/10.1007/978-3-030-98785-5_8). Profile và công cụ tái đo GPU/serving có thể truy tiếp từ [S1-020 · PPipe](https://www.usenix.org/conference/atc25/presentation/kong), [S1-021 · Gemel](https://www.usenix.org/conference/nsdi23/presentation/padmanabhan), [S1-019 · OCTOPINF](https://doi.org/10.1109/PERCOM64205.2025.00032). Không thấy trong các hàng này một bộ trace công khai ghi đồng thời UL service, handover và queue edge per-frame cho cùng nhiều UE. Sổ K2 có thêm trace UL, xem mục dữ liệu công khai để chọn đúng loại timestamp. [Bảng K2](../../2026-12-11_p3_transient/K2/TABLE.md).

## Giới hạn và khả năng kiểm tra lại

Sàng theo snapshot chỉ mục và từ khóa của 23 venue, với 3053 lượt tiêu đề do dblp trả. Có 429, 503, timeout, 404/403/420 và truy vấn trả dữ liệu null; [SEARCH_LOG.md](SEARCH_LOG.md) ghi fallback và độ nhiễu của kết quả sort theo ngày. Có công trình sát bài toán chưa có PDF OA truy cập được qua kênh đã thử, quan trọng nhất là Tutti, Sonata, Logan và các bài joint của Qian. [PAYWALLED.md](PAYWALLED.md).

Ranh giới evidence mạnh nhất hiện có là hệ thống live video cùng cấp tài nguyên radio và compute trong một testbed có deadline. Các kết quả ghép mobility, VLM video liên tục, tranh chấp đa UE và chất lượng tác vụ còn thưa trong mẫu. Các cột mã hóa lệ thuộc lần đọc đã ghi. Báo cáo này chưa có kiểm tra độc lập của lane review gộp.

Ba câu tự kiểm khi đọc bảng

1. Trong các hàng có cả RAN thật và GPU thật, công trình nào điều độ hai tài nguyên và công trình nào chỉ dùng một phía làm đầu vào?
2. Vì sao gain về SLO của SMEC, gain mIoU của Pendulum và gain số client của ARISE cần đọc theo từng điều kiện?
3. Khi đọc một ô VLM thưa, bằng chứng nào thuộc mô hình wireless, serving GPU hoặc video live và bằng chứng nào còn thiếu?
