# R15 · Rà soát độc lập và gộp khảo sát S1–S3

**Doan Van Tai · 11/12/2026**

Bảng gộp có **211 công trình và nguồn**, từ 58 hàng S1, 61 hàng S2, 76 hàng S3 và 32 hàng mã hóa R15. R15 sửa 8 hàng định danh, thay một hàng ghép sai nguồn bằng hồ sơ đã kiểm và thu gọn 15 hàng trùng. S2 thêm AoRA sau khi R15 rút mẫu. R15 dùng snapshot S2 61 hàng khi gộp và snapshot 60 hàng cho hai mẫu ngẫu nhiên. [Bảng gộp](merged.csv) · [Workbook](SURVEY.xlsx) · [Số đếm và checksum đầu vào](metrics.json)

## 1. Định danh

Seed **20261211**. Mỗi lane có 5 hàng peer-reviewed và 5 hàng preprint hoặc survey chưa phản biện trên arXiv. S3 có thêm một standard, một dataset và một tool. R15 kiểm nhan đề, tác giả đầu, năm, venue, DOI hoặc arXiv ID. Với preprint, R15 kiểm thêm nhan đề, tác giả và hồ sơ phiên bản ở nguồn công bố. Năm tạp chí theo năm của số xuất bản nếu có.

| Lane | Số hàng | MATCH | FIXABLE | WRONG | Các sửa đổi chính |
| --- | ---: | ---: | ---: | ---: | --- |
| S1 | 10 | 6 | 4 | 0 | S1-007 dùng nhan đề MLSys. S1-050 có technical paper IBC và chưa xác nhận peer review. S1-051 ghi accepted GLOBECOM 2026 trong PDF. S1-052 có abstract ICTC 2026 B1-4. Hai trường hợp cuối chưa xác nhận kỷ yếu toàn văn. |
| S2 | 10 | 9 | 1 | 0 | S2-060 có bản IEEE CSCN 2026. Giữ arXiv là phiên bản đã đọc. |
| S3 | 13 | 9 | 3 | 1 | S3-059 và S3-077 có bản BMSB và INFOCOM CNERT. S3-087 thiếu version tag cho mốc 2021, nên R15 ghi tài liệu emulation 2021 và nguồn simulator 2020. S3-089 ghép hai bài Colosseum. |
| **Tổng** | **33** | **24** | **8** | **1** | Sheet Kiem_tra có kết quả, nguồn và chỉnh sửa từng hàng. |

S3-089 dẫn arXiv **2110.10617** của Leonardo Bonati, còn PDF trong bảng là **2404.17317** của Michele Polese. R15 đưa bài DySPAN 2021 vào R15-021 và giữ bài tutorial OJCOMS 2024 qua S2-004. [DySPAN](https://doi.org/10.1109/DySPAN52821.2021.9616557) · [OJCOMS](https://doi.org/10.1109/OJCOMS.2024.3447472)

## 2. Mã hóa

Seed **20261212**. R15 mở 20 PDF AI-T của S1 và 8 PDF AI-T của S2. Mỗi ô có giá trị gốc, giá trị R15, trạng thái, locator và đường dẫn PDF. Ô na được tính nếu PDF xác nhận phạm vi ngoài bài toán lõi. Với gain, R15 kiểm đại lượng, baseline và điều kiện mà paper báo cáo.

| Cột | AGREE | DISAGREE | Tỷ lệ | Ví dụ cần chú ý |
| --- | ---: | ---: | ---: | --- |
| C3 | 21/28 | 7 | 75,0% | DAO chọn bitrate và độ phân giải với SSD-500 cố định. MARLIN cấp phổ theo demand trong mô phỏng. [S1-009, S1-025] |
| C4 | 26/28 | 2 | 92,9% | DAO dùng Jetson và server Xeon. S2-021 mô hình hóa truyền embedding qua UL và lược phản hồi DL. |
| C6 | 27/28 | 1 | 96,4% | S2-021 có một device trong Fig. 1. |
| C7 | 25/28 | 3 | 89,3% | OmniSense đặt 17,9 Mbps bằng Linux tc rồi quét các mức cố định. Reducto đo qua LTE/Wi-Fi thật và thử thêm trên Mahimahi. [S1-006, S1-011] |
| C14 | 23/28 | 5 | 82,1% | Ekya chạy trên V100 và có simulator dựng từ log accuracy và GPU-time. [S1-024] |
| C15 | 23/28 | 5 | 82,1% | Baseline SMEC dùng PF và ngưỡng queue 10. OCTOPINF thêm lazy deadline drop cho Distream và Rim. [S1-015, S1-019] |
| gain_regime | 18/28 | 10 | 64,3% | DeVA giảm **RMSE độ sâu** tới 47,48%. JSAS-MTMGS báo accuracy và SLO violation riêng. [S1-001, S1-018] |
| I6, chỉ S2 | 8/8 | 0 | 100% | S2-035 đo stack orchestration trên OAI với RF simulator. S2-052 đánh giá offline trên trace Starlink. |
| **Tổng** | **171/204** | **33** | **83,8%** | Tỷ lệ mô tả mẫu đã kiểm. Nhiều ô cùng thuộc một PDF. |

## 3. Độ phủ và chuyển giao

Tám lượt quét DBLP SPARQL 2023–2026 trả 218 lượt nhan đề. R15 tìm thêm theo từ khóa, tra backward từ AoRA, forward từ YinYangRAN và kiểm bản xuất bản. [Nhật ký tìm kiếm](SEARCH_LOG.md)

| Tập kiểm | Số hàng | Kết quả |
| --- | ---: | --- |
| Danh sách G6 | 18 | Thiếu 12 ở snapshot đầu. Snapshot cuối thiếu 11 vì S2 thêm AoRA. R15 mã hóa 9/11 công trình phù hợp. AutoCast dùng V2V trực tiếp. VideoLLM-online thuộc CVPR và tập trung đánh giá mô hình video. |
| Handoff | 7 | Mã hóa cả 7 hàng. Năm hàng liên kết với S1. MOSAIC có bản MMSys 2023. Wireless VR dùng abstract của HKU, các ô thiếu bằng chứng ghi nr. |
| G · VLM/video | 4 | R15-007 dùng semantic token, R15-018 định tuyến ảnh VQA, R15-019 replay frame robot trên AI-RAN, R15-024 adapt QP theo phản hồi VLM. |
| C · RAN/edge | 3 | R15-012 mô phỏng Wireless VR, R15-013 là EdgeSync, R15-020 là Cloud-RAN cho feature fusion. |
| D · GPU serving | 13 | Jellyfish, MOSAIC, Pantheon, PacketGame, Remembrall, Octopus, Cross-Camera WMA và DualRT đánh giá các dạng compute sharing. Orion và SHEPHERD cung cấp bằng chứng thành phần. Ouroboros, SEEB-GPU và ECOD ở mức metadata. |
| B · Wireless/compute | 5 | EMP, Qian multi-DNN và ICC multi-view có bằng chứng về mô hình hoặc hệ thống. Hai bài WCNC/TCCN cần toàn văn. |
| AIRAN | 3 | AoRA gộp với S2-061. dApps đo vòng điều khiển RAN. Rate-Assured GPU Inference mô tả rate ở MEC, abstract chưa xác nhận dùng chung GPU với PHY. |

EdgeSync xử lý **ít nhất 93%** request trong SLO, so **65–85%** ở các baseline tại **7 client** trên Celona 4G LTE với một RTX 2070. Thiết lập giữ compute capacity đủ tải. Hệ thống căn thời điểm gửi và batch ở tầng ứng dụng. [R15-013, §VII-A–B, Hình 4](https://doi.org/10.1109/PERCOMWORKSHOPS65533.2025.00079)

Jellyfish thử client không đồng nhất với LTE trace. Miss rate là **0,95% với 4 client và 1,62% với 8 client**. Baseline B_M lần lượt **11,78% và 31,94%**. Mã C6 là compute-only vì mỗi client nhận trace băng thông riêng. [R15-002, §7.3, Bảng 2](https://link.springer.com/article/10.1007/s11241-024-09418-4)

## 4. Merge và bảng chéo

R15 gộp nhóm liên thông theo DOI, arXiv ID và nhan đề chuẩn hóa. Các cột lane, source_rows, source_urls và reused_from giữ xuất xứ. Cột block_sources chỉ hàng nguồn của định danh, core coding, integration coding và PDF. R15 chọn khối core có nhiều mã đã xác nhận, ưu tiên mức đọc và S1 khi ngang nhau. Khối integration ưu tiên độ phủ mã, số vai trò có bằng chứng, mức đọc và S2 khi ngang nhau. Cột merge_conflicts ghi các giá trị khác nhau. Cột audit_fixes ghi chỉnh sửa sau rà soát.

| Kết quả | Số lượng | Hàng hoặc điều kiện |
| --- | ---: | --- |
| Nguồn hợp lệ trước gộp | 226 | 195 hàng lane + 32 hàng R15, bỏ hàng S3-089 ghép sai. |
| Hàng thu gọn vì trùng | 15 | Ví dụ SMEC, ARMA, Ekya, ARISE và AoRA. |
| Công trình và nguồn sau gộp | 211 | 2020–2026 lần lượt 4, 8, 7, 26, 41, 53, 72. |
| Bảng chéo | 14 | Có thống kê tổng và theo năm. |
| Ô 0–1 có hai margin ≥3 | 144 | Margin đếm công trình có mã ở cả hai trục. Mỗi ô thưa dẫn các ID cùng hàng hoặc cột. |
| C6 radio-and-compute, RAN thật và GPU thật | 4 | S1-012, S1-015, S1-016, R15-013. Hai bài có cả mã UL-radio-sched và GPU-sched là S1-015 và S1-016. |
| C1 VLM-LLM-video | 12 | 0 có C6 radio-and-compute. R15-019 là hàng có I2 AI-RAN-GPU-share. |

R15-019 dùng video robot phát lại, một frame mỗi request, với Qwen2.5-VL và MIG cố định. Trong cấu hình đến **20 inference client** và DL saturation, tác giả quan sát các timing proxy của DU. Bài đo hit rate và latency. Chất lượng tác vụ và joint UL contention nhiều camera chưa được đo. [R15-019, §§III–V](https://arxiv.org/abs/2602.23722)

## 5. Nhận định về báo cáo từng lane

| Lane | Claim đối chiếu được | Chỉnh phạm vi hoặc cần đọc thêm |
| --- | --- | --- |
| S1 | CSV gốc cho 58 hàng, 9 coupling hai tầng, 8 real-RAN, 34 real-GPU và 3 có cả coupling hai tầng, RAN thật và GPU thật. Có 49 hàng ghi baseline đơn giản, 11 có cận/oracle, 31 ghi no_gain_regime. Trong AR tải động của SMEC, tỷ lệ đúng SLO là 91,2% với SMEC, 60,4% Tutti, 59,3% Default và 16,4% ARMA, khớp §7.3. | Tổng mô tả mã của lane. R15 sửa trace, baseline và gain trong mẫu. Một số gain thiếu kích cỡ hoặc chưa đặt đúng tên đại lượng, như S1-001 và S1-030. Báo cáo cần giữ ranh giới giữa tài nguyên có mặt và tài nguyên được policy điều độ. |
| S2 | REPORT xuất hiện cuối lượt và đủ 61 hàng, gồm 30 measured-system, 24 simulation và 7 vision-position, khớp CSV. WM có 0 measured-system trong 7 hàng. S2-035 đo orchestration warm 384 ms trên stack OAI rfsimulator. | Bảng tóm tắt SEARCH_LOG còn số hàng giữ của lượt trước. S2-021 có một UE gửi embedding qua UL. AoRA báo transport latency từ abstract. Độ trễ E2E và chia GPU với PHY cần toàn văn. Với S2-059, phép đo codec/inference đi cùng mô hình bandwidth. |
| S3 | CSV có 76 hàng, gồm 20 survey, 17 survey peer-reviewed và 15 tài liệu standard/industry. TREND_COUNTS xác nhận edge LLM/VLM có 7, 23, 50 title qua 2024–2026 và video analytics có 21, 34, 18. REPORT nêu bốn stream DBLP chưa phủ đủ 2026. | Title counts là chỉ báo theo regex và venue. So tỷ lệ theo năm cần giữ nhóm venue chung. S3-089 dẫn sai PDF. S3-059 và S3-077 thiếu bản xuất bản. Phát biểu về trace đồng bộ giới hạn trong inventory đã rà, gồm SMEC, EDAF và XGain. |

**Kết luận.** Trong mẫu, các testbed SMEC, ARMA, Pendulum và EdgeSync đo wireless–edge với quyết định và workload khác nhau. Với VLM, R15 xác nhận riêng bằng chứng replay camera trên AI-RAN và thích nghi video dưới uplink giới hạn. Chưa tìm thấy hàng vừa mã hóa VLM-LLM-video vừa xác nhận coupling giữa nhiều UE ở radio và compute trong các nguồn đã rà. Ô 0 mô tả tập công trình có mã xác nhận ở cả hai trục. Ô nr ghi phần còn thiếu bằng chứng. [Ô thưa và ID liên quan](sparse_cells.md) · [Nguồn cần toàn văn](PAYWALLED.md)

### Ba câu đối chiếu khi đọc bảng

1. Công trình nào có cả RAN thật và GPU thật, và công trình nào điều độ trực tiếp cả hai?
2. Ở R15-019, tác giả dùng workload nào để đo hit rate và đo những đại lượng nào?
3. Một ô thưa có bao nhiêu công trình ở mỗi margin, và các công trình ở ô lân cận xác nhận phần nào của bài toán?
