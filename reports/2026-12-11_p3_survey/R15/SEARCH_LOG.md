# R15 · Nhật ký tìm và sàng

Doan Van Tai · 11/12/2026 (UTC+7).

Câu hỏi tìm kiếm là công trình nào trong G, C, D và AI-RAN có bằng chứng liên quan đến uplink, nhiều stream, edge compute, deadline và chất lượng. Bằng chứng có thể thay đổi mã ô, phạm vi đọc kết quả, hoặc danh sách thiếu. Dùng ALL_R2, K2, S2_ran_app, inventory PDF r2 và các lane làm tập tra trùng.

Thư mục raw và PDF nằm ở ~/papers/r2/p3survey/R15. Số sàng là lượt nhan đề hoặc kết quả hiển thị theo query, có trùng giữa query. Web trả kết quả theo lô, nên số lượt web chỉ có ở cấp lô.

## DBLP venue sweeps

| Ngày | ID | Loại | Tool | Bộ lọc | Lượt nhan đề | Giữ được từ lượt quét |
| --- | --- | --- | --- | --- | ---: | --- |
| 2026-12-11 | S-NSDI | author/venue | DBLP SPARQL live (200) | 2023–2026, S-NSDI.rq | 11 | R15-008. R15-007 và R15-006 từ lookup G6. |
| 2026-12-11 | S-SIGCOMM | author/venue | DBLP SPARQL live (200) | 2023–2026, S-SIGCOMM.rq | 6 | R15-017, R15-022. AoRA gộp S2-061. |
| 2026-12-11 | S-MobiSys | author/venue | DBLP SPARQL live (200) | 2023–2026, S-MobiSys.rq | 17 | R15-014, R15-018, R15-023. |
| 2026-12-11 | S-MobiCom | author/venue | DBLP SPARQL live (200) | 2023–2026, S-MobiCom.rq | 14 | R15-015. Logan ghi ở danh sách cần toàn văn. |
| 2026-12-11 | S-EuroSys | author/venue | DBLP SPARQL live (200) | 2023–2026, S-EuroSys.rq | 7 | R15-009, xuất hiện cả trong G6. |
| 2026-12-11 | S-INFOCOM | author/venue | DBLP SPARQL live (200) | 2023–2026, S-INFOCOM.rq | 56 | Các hàng cùng scope đã ở lane hoặc được giữ làm ứng viên. |
| 2026-12-11 | S-TMC | author/venue | DBLP SPARQL live (200) | 2023–2026, S-TMC.rq | 95 | R15-012 đến từ handoff. Các khớp còn lại được đối chiếu với S1–S3. |
| 2026-12-11 | S-JSAC | author/venue | DBLP SPARQL live (200) | 2023–2026, S-JSAC.rq | 12 | Giữ nguồn trong lane nếu đã có. Phần lớn khớp còn lại tập trung link hoặc task đơn. |

Mẫu lọc nhan đề nằm trong từng tệp SPARQL. Lượt thử 24 trang TOC riêng trả HTTP 202/500. SPARQL trực tiếp trả HTTP 200 ở cả tám stream. Bản XML cục bộ 89 MB bị cắt giữa file và thất bại khi chạy gzip -t. R15 dùng kết quả SPARQL.

## Keyword, citation và lookup

| Ngày | ID | Nhánh | Loại và tool | Query hoặc bộ lọc | Sàng | Giữ và ghi chú |
| --- | --- | --- | --- | --- | ---: | --- |
| 2026-12-11 | F-G1 | G | keyword, scholar_search/search_papers | live video chat visual language models wireless uplink evidence video encoding edge, 2023–2026, tối đa 20 | 20 | 0 thêm. Các kết quả còn lại tập trung codec, video QA hoặc mô hình VLM. |
| 2026-12-11 | F-G2 | G | keyword, scholar_search/search_papers | video camera multimodal inference serving edge client camera frame scheduling communication, 2023–2026, tối đa 20 | 20 | 0 thêm. Có survey video-LLM và paper computer vision bên ngoài scope điều khiển UL/edge. |
| 2026-12-11 | F-C1 | C | keyword, scholar_search/search_papers | application RAN joint scheduling edge GPU uplink 5G video analytics latency, 2023–2026, tối đa 20 | 20 | 0 thêm. Eunoia có ở S2, còn phần lớn khớp là RAN hoặc edge compute đơn tầng. |
| 2026-12-11 | F-C2 | C | keyword, scholar_search/search_papers | wireless MEC live video analytics time deadline uplink offloading multi camera GPU, 2023–2026, tối đa 20 | 20 | 0 thêm. MadEye đã có. Các paper MEC tổng quát chưa xác nhận pipeline vision nhiều stream. |
| 2026-12-11 | F-D1 | D | keyword, scholar_search/search_papers | continuous learning multi camera video analytics edge GPU workload scheduling, 2023–2026, tối đa 20 | 20 | 2 thêm. R15-025, R15-026. Ekya đã có. REVAMP²T ngoài cửa sổ mặc định. |
| 2026-12-11 | F-D2 | D | keyword, scholar_search/search_papers | GPU batching multiple real-time camera stream deadline inference on edge, 2023–2026, tối đa 20 | 20 | 0 thêm. Kết quả gồm cơ chế GPU tổng quát và benchmark perception, không xác nhận multi-stream video ở edge. |
| 2026-12-11 | F-AI1 | AIRAN | keyword, scholar_search/search_papers | sharing GPU vRAN layer 1 AI inference hardware colocation AI-RAN, 2023–2026, tối đa 20 | 20 | 0 thêm. Beaver đã có. Các nhan đề còn lại về accelerator hoặc colocation ngoài RAN. |
| 2026-12-11 | F-AI2 | AIRAN | keyword, scholar_search/search_papers | rate guarantee GPU inference 5G network slicing edge shared accelerator AI-and-RAN, 2023–2026, tối đa 20 | 20 | 0 thêm. Chủ yếu network slicing/control và workload không xác nhận GPU cùng PHY. |
| 2026-12-11 | T-D1 | D | keyword, paper_search/search_crossref | GPU multi-stream video analytics resource scheduling across cameras edge inference, 2023–2026, tối đa 20 | 20 | 5 giữ (R15-027, R15-029–032). Octopus đã có. |
| 2026-12-11 | T-D2 | D | keyword, paper_search/search_crossref | multi-camera video analytics shared edge GPU batching accuracy adaptive real-time, 2023–2026, tối đa 20 | 20 | 1 giữ (R15-028). DualRT đã có. |
| 2026-12-11 | T-D3 | D | keyword, paper_search/search_crossref | deadline-aware inference serving edge gpu multi-tenant batching video analytic multi-camera, 2023–2026, tối đa 20 | 20 | 0 thêm sau khi loại SEEB-GPU đã giữ và các hệ inference chung chưa xác nhận bằng chứng workload video nhiều stream. EdgeServing để kiểm thêm. |
| 2026-12-11 | T-D4 | D | keyword, paper_search/search_crossref | multi-tenant real-time computer vision inference Jetson GPU video streams continuous learning shared edge scheduling, 2023–2026, tối đa 20 | 13 | 0 thêm. Zero-Copy lặp từ T-D2. Các hệ GPU Serving còn lại không xác nhận bài toán video nhiều stream hoặc UL. |
| 2026-12-11 | T-AI1 | AIRAN | keyword, paper_search/search_crossref | baseband GPU ML workload coexistence vRAN 5G inference accelerator colocated shared, 2023–2026, tối đa 20 | 20 | Rate-Assured đã ở R15. Có ứng viên Bypassing the CPU chuyển kiểm tra D. |
| 2026-12-11 | T-AI2 | AIRAN | keyword, paper_search/search_crossref | AI-on-RAN slice GPU inference orchestration time sensitive Open RAN 5G MEC, 2023–2026, tối đa 20 | 20 | Có ứng viên Next-Gen AI-on-RAN và O-RAN/MEC. Giữ lại hồ sơ ứng viên kiểm sâu hơn. |
| 2026-12-11 | Q-G1 | G | keyword, curl Crossref | edge streaming video vision language model multimodal live camera inference serving, 2023–2026, rows=20 | 0 | HTTP 429. Dùng scholar, DBLP và web. |
| 2026-12-11 | Q-G2 | G | keyword, curl Crossref | wireless device edge vision language model video inference visual token streaming offloading, 2023–2026, rows=20 | 0 | HTTP 429. Dùng scholar, DBLP và web. |
| 2026-12-11 | Q-C1 | C | keyword, curl Crossref | 5G MEC video analytics application RAN uplink radio resource scheduling inference deadline, 2023–2026, rows=20 | 0 | HTTP 429. Dùng scholar, DBLP và web. |
| 2026-12-11 | Q-C2 | C | keyword, curl Crossref | wireless video analytics network contention scheduling edge compute uplink multiple users frame inference, 2023–2026, rows=20 | 20 | Các khớp được đối chiếu với metadata và bảng nguồn. |
| 2026-12-11 | Q-D1 | D | keyword, curl Crossref | edge GPU video analytics multi stream inference serving workload scheduling deadline batching multiple cameras, 2023–2026, rows=20 | 0 | HTTP 429. Dùng scholar, DBLP và web. |
| 2026-12-11 | Q-D2 | D | keyword, curl Crossref | multi-tenant edge video stream deep neural networks shared GPU continuous learning scheduling inference, 2023–2026, rows=20 | 20 | Các khớp được đối chiếu với metadata và bảng nguồn. |
| 2026-12-11 | Q-AI1 | AI | keyword, curl Crossref | AI-and-RAN AI-RAN GPU sharing vRAN co-location baseband mobile inference, 2023–2026, rows=20 | 0 | HTTP 429. Dùng scholar, DBLP và web. |
| 2026-12-11 | Q-AI2 | AI | keyword, curl Crossref | GPU sharing AI-on-RAN accelerated 5G RAN edge inference co scheduling GPU partition, 2023–2026, rows=20 | 0 | HTTP 429. Dùng scholar, DBLP và web. |
| 2026-12-11 | M1 | G | keyword, paper_pilot | edge streaming video vision language model camera serving wireless inference, Crossref newest 2023–2026 | 20 | 0 giữ. Kết quả newest nghiêng về xuất bản cuối tháng 12 và không liên quan. |
| 2026-12-11 | M2 | AIRAN | backward, scholar_search | AoRA DOI 10.1145/3718958.3750517, 20 references | 19 | Rà related work vRAN và edge-serving. Không lấy metadata tham chiếu thay nguồn gốc. |
| 2026-12-11 | M3 | G/C/D | keyword, paper_search DBLP | video analytics edge inference, max_results=20 | 0 | Phản hồi rỗng. Dùng SPARQL. |
| 2026-12-11 | M4 | AIRAN | lookup, paper_search Crossref | AoRA DOI 10.1145/3718958.3750517 | 1 | Xác nhận DOI, tác giả, trang và venue. |
| 2026-12-11 | M5 | C | lookup, paper_pilot | SMEC PDF tr.11–12 | 2 trang PDF | Xác nhận baseline, testbed và mốc AR tải động. |
| 2026-12-11 | M6 | AIRAN | lookup, paper_pilot | AoRA inspect_open_access_pdf qua DOI | 0 | 403 từ ACM. Dùng abstract KAIST và chương trình SIGCOMM. |
| 2026-12-11 | M7 | AIRAN | forward, scholar_search | YinYangRAN DOI 10.1109/INFOCOM52122.2024.10621380, 20 citations | 20 | Các công trình về co-location gồm hàng đã có S2 và các nhánh kề RAN. |
| 2026-12-11 | M8 | G | keyword, paper_search | streaming vision language model edge live video inference, arXiv/OpenAlex | 0 | arXiv 429 qua ba lượt. OpenAlex trả 0. Dùng web, DBLP và scholar. |
| 2026-12-11 | W1 | nhiều nhánh | keyword + lookup, web | G: VLM camera; C: RAN-aware uplink; D: multi-tenant GPU; AI-RAN co-location; Elf/EMP/LimitNet/Jellyfish; SHEPHERD/Zipper/Remembrall; VideoLLM/Orion/dApps | 30 | R15-013, R15-016, R15-020. Các nguồn còn lại gồm bài đã có và nguồn ngoài phạm vi. |
| 2026-12-11 | W2 | nhiều nhánh | lookup, web | AoRA, Elf, EMP, Jellyfish, LimitNet, VideoLLM-online, MOSAIC/RA-MOSAIC, Wireless VR | 25 | Nguồn author PDF và gợi ý bản mở rộng Jellyfish. |
| 2026-12-11 | W3 | nhiều nhánh | keyword, web | EdgeSync video contention; live VLM camera systems; VLM edge offload SplitVideo | 27 | EdgeSync và ứng viên EQAVC. Loại tài liệu sản phẩm và model-only. |
| 2026-12-11 | W4 | nhiều nhánh | lookup, web | AoRA; Orion; SHEPHERD/Remembrall; dApps published version | 25 | Nguồn PDF gốc cho G6. |
| 2026-12-11 | W5 | nhiều nhánh | lookup, web | CoVSpec, LiveVLM, Progressive Semantic Communication, CollabVLM, FluxShard, Beaver | 22 | Xác nhận technical paper IBC và abstract ICTC. Các kết quả gồm preprint lặp và mirrors bị loại. |
| 2026-12-11 | W6 | nhiều nhánh | lookup, web | Altarazi, DSD, StarWorld, Edge-Based Video Analytics, survey Gong, Hybrid AI RAN | 22 | Chưa xác nhận bản xuất bản khác ở các nguồn đã kiểm. |
| 2026-12-11 | W7 | nhiều nhánh | lookup, web | Yeregui 5G PHY; EDAF; Colosseum; Wireless VR; RA-MOSAIC; AoRA PDF; EdgeSync DOI | 21 | Thêm hồ sơ publication và phân biệt hai Colosseum. |
| 2026-12-11 | W8 | nhiều nhánh | lookup, web | 5G rate-assured; Ouroboros; Pantheon; Logan; Uirapuru; PacketGame/AdaInf; EdgeCloudAI; EQAVC; RAN-LLM; Cloud-RAN; communication allocation | 23 | R15-014 đến R15-017 và R15-022/023 qua xác minh nguồn. |
| 2026-12-11 | W9 | nhiều nhánh | lookup, web | EdgeSync DOI; CollabVLM DOI; LiveVLM IBC; EDAF; Colosseum; RA-MOSAIC; EMP; rate-assured; Ouroboros; EQAVC; Jellyfish journal | 20 | Xác nhận tác giả EQAVC và bản Real-Time Systems. |
| 2026-12-11 | W10 | nhiều nhánh | lookup, web | Colosseum Bonati; EdgeSync DOI; IBC; ICTC; Rate-Assured; Ouroboros; HKU FullText | 30 | DOI EdgeSync tại DBLP, nguồn NYCU và kỹ thuật IBC. |
| 2026-12-11 | W11 | nhiều nhánh | lookup + keyword, web | HKU, NYCU, MSWiM, MobiSys, arXiv 2602.23722, Octopus; INAR-VL; RA-MOSAIC; RAN-LLM; Ouroboros; rate-assured | 24 | R15-018, R15-019. Một số publisher trả lỗi web. |
| 2026-12-11 | W12 | nhiều nhánh | lookup, web | HKU, NYCU, KAIST, Octopus abstract; Octopus PDF; RAN-LLM; PacketGame; AdaInf | 25 | Giữ abstract gốc hoặc PDF tác giả. |
| 2026-12-11 | W13 | nhiều nhánh | lookup, web | GLOBECOM Progressive Semantic Communication; Ouroboros; EQAVC; ICTC; RA-MOSAIC; EdgeSync | 19 | Phân biệt acceptance và bản kỷ yếu. |
| 2026-12-11 | W14 | nhiều nhánh | lookup, web | EQAVC DOI/abstract; rate assured abstract; Ouroboros DOI | 14 | R15-024 lưu abstract ở PDF tr.1. |
| 2026-12-11 | W15 | nhiều nhánh | lookup, web | Simu5G year, publications/README; AoRA track; rate-assured track; EQAVC DOI | 18 | Làm rõ reference emulation 2021 và simulator source 2020. |
| 2026-12-11 | W16 | nhiều nhánh | lookup, web | Cross-Camera WMA; DualRT; REVAMP2T; Resource-Constrained Video-LLMs; Simu5G | 19 | Hai bài D phù hợp. REVAMP2T có preprint 2019. |
| 2026-12-11 | W17 | nhiều nhánh | lookup, web | Communication/Multi-DNN; WCNC video frame; TCCN edge coordination; spatial-temporal ICC; resource elastic; SEEB-GPU; GPU-centric offload | 18 | Kiểm ứng viên từ vòng keyword sau cùng. |

## Bàn giao, lỗi tải và lý do dừng

- Kiểm 18 tên từ G6 và 7 dòng handoff. Workbook Kiem_tra ghi kết quả theo từng tên.
- Lookup định danh có 33 hàng. HTTP 429 trong Crossref và 202/500 trong DBLP API được bù bằng arXiv, trang kỷ yếu, DOI trực tiếp và web exact-title. Hồ sơ curl nằm trong raw/curl_status.tsv.
- Full text gặp 403 ở AoRA, Ouroboros, DualRT và một số trang publisher. EQAVC có abstract kỷ yếu qua web, curl báo lỗi xác minh chứng chỉ. EMP đã lấy từ trang đồng tác giả sau lỗi chứng chỉ ở URL UMN. Orion đã đọc được sau lượt tải đầu nhận PDF lỗi.
- G và C có hai query scholar 20 nhan đề không thêm công trình sau khi đối chiếu tài liệu đã giữ. AIRAN có hai query scholar 20 nhan đề không thêm bằng chứng trực tiếp cho GPU chạy cả PHY và app vision. Trường hợp còn sát scope được ghi trong danh sách ứng viên.
- D sàng thêm T-D3 (20) và T-D4 (13), không thêm hàng sau khi xét phạm vi và trùng. Một số ứng viên cần thêm abstract hoặc toàn văn để xác nhận scope.
- A, B và sim-testbed được kiểm theo danh sách G6, handoff và bản Colosseum phục hồi từ audit. R15 tập trung lượt keyword vào G, C, D và AIRAN.

## Số sàng theo nhánh trọng tâm

Bảng dưới chỉ cộng lượt keyword theo nhánh từ scholar và Crossref. Các lượt DBLP và web dùng nhiều nhánh, ghi ở trên.

| Nhánh | Lượt nhan đề keyword đã sàng | Hàng R15 trong nhánh |
| --- | ---: | ---: |
| G | 40 | 4 |
| C | 60 | 3 |
| D | 133 | 13 |
| AIRAN | 80 | 3 |

Nguồn để tái kiểm nằm trong audit_inputs.json, sheet Kiem_tra, và các raw result giữ ở thư mục scratch.
