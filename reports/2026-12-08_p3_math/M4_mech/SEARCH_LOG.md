# M4 · Nhật ký tìm kiếm và kiểm chứng

**Người phụ trách** Doan Van Tai. Tra cứu có hỗ trợ Codex theo [brief M4](../briefs/M4_mech.md), 08/12/2026.

## Câu hỏi và phạm vi

Kiểm tra nguồn gốc của sáu mục trong brief để quyết định cơ chế, mốc số liệu và baseline nào có thể đưa vào slot model. Ưu tiên công trình 2021–2026, tiếng Anh, chọn thêm bài gốc cũ cho công thức và dùng bản tiêu chuẩn Rel-18 có locator. Đã đọc `COMMON.md`, `PROBLEM_v1.md`, báo cáo M2 và `CLAUDE_CHECK.md`. Lượt trước còn `codex_last.md` rỗng và bản nguồn đã tải. Dùng lại PDF, text và code có nội dung phù hợp. Giữ nguyên tệp của lượt trước. [Log lượt trước](../logs/M4_mech_run1.log)

## Truy vấn và số sàng lọc

Bảng đếm riêng ứng viên thực sự xét cho mỗi nhóm. Các ID giữ lại trỏ đến [SOURCES.md](SOURCES.md), trong đó tiêu chuẩn dùng xuyên mục được đếm một lần. Các hit ngoài nhóm hoặc bản mirror trùng được bỏ từ danh sách. Với web search, nhà cung cấp không trả tổng hit khả dụng, nên số sàng lọc là các ứng viên có quyết định đọc trong bảng này. Bảng MCP ở dưới dùng số của chính API và có thể chồng với danh sách xét tay.

| Nhóm | Truy vấn hoặc lookup | Công cụ | Xét / giữ trong nhóm | Quyết định |
|---|---|---|---:|---|
| 1. GOP/IDR | `cloud gaming cloud VR keyframe I P frame size ratio 60 fps measurement GOP 3GPP IEEE realistic HEVC cloud XR video frames intra refresh`; `"How to Model Cloud VR" "I-frame" "P-frame" average frame size table 2024`; `cloud gaming I frame P frame size ratio sunshine moonlight measure 'keyframes' size dataset 60 fps bitrate video gaming eye trace`; `Chiariotti Temporal Characterization and Prediction of VR Traffic keyframe intra refresh IDR 60 fps arxiv`; `IEEE 802.11 mentor minimum requirements XR traffic modeling 11-19 cloud gaming 11-20 VR gaming simulation model` | Web, ETSI/3GPP, RFC Editor, IEEE Mentor, GitHub SHA, OpenAlex DOI, PDF; lần ngược từ TR 26.926 §6.5.1.1 sang VR2-5 | 17 / 13 | K1–K13. Bốn ứng viên ngoài ledger: How to Model Cloud VR (full text không tải được), Virtual Reality Gaming on the Cloud: A Reality Check (nhãn I/P suy đoán từ nhóm kích thước), Realistic HEVC (preprint thử GOP/IR ở 90 fps trong Fig. 2, khác điều kiện mục tiêu), TS 22.870 Rel-20 §9.17.1 (use-case illustration chồng vai trò với K1) |
| 2–3, 5. GTP-U/Rel-18/timer | `5G GTP-U End Marker buffering delay measurement new path in-order PSA UPF relocation milliseconds NG-RAN handover hold timer`; `3GPP 38.331 discardTimerExt-r18 ms0dot5 38.323 PDU set discard PSIHI srsran discard timer low latency`; `srsRAN project pdcp discard_timer 5qi 82 85 default qos template 10 50 srsRAN config`; lookup phiên bản các TS ghi trong brief | Web, ETSI PDF, GitHub SHA, `pdftotext -layout`, grep theo clause và từ khóa | 14 / 11 | G1–G6 và P1–P5. Đã xét thêm TS 36.300 (LTE), TS 28.552 và TS 28.558 (KPI GTP RTT/one-way, không đo hold). B5 dùng xuyên mục và được đếm ở nhóm kế tiếp |
| 4. Baseline | `Sadiq Madan Sampath Downlink Scheduling for Multiclass Traffic in LTE EXP rule 2009 5 0.99 PDF log`; `Basukala Ramli Sandrasegaran 2009 Performance analysis EXP/PF M-LWDF authors pdf DOI 0.01 average delay 2009`; lookup `scheduler_time_qos.cpp` và `gNB_scheduler_dlsch_default_policies.c` | Web, tác giả/publisher/institutional repository, GitHub SHA, `pdftoppm` kiểm công thức | 9 / 6 | B1–B6. So thêm bài Piro LTE-Sim (biến thể triển khai), Shakkottai–Stolyar EXP fluid và HDR 2001 (text extraction hỏng font; đã có nguồn per-RB và EXP/PF đọc rõ) |
| 6. Signaling | `E2AP experimental E2 RIC control request latency ms round trip FlexRIC measured E2 2024 srsRAN`; `5G near-RT RIC measured E2 latency indication control EdgeRIC TC-RAN SMEC edge Ran communication latency scheduling`; `"Benchmarking Model" "Traffic Influence" Oracle NEF latency milliseconds`; lookup NEF/SMEC/E2 specs | Web, ETSI, USENIX, EURECOM, Oracle docs. GitHub organization và commit metadata SMEC để định vị repo, paper được dùng cho claim về đường đo | 11 / 7 | S1–S7. Xét thêm FlexRIC ping benchmark, RIC-O demo, TC-RAN và Towards Quantum-Safe O-RAN. Các endpoint/cấu hình của bốn ứng viên này không bổ sung đo release plan app→gNB |

Tổng ledger giữ **37 nguồn** trong **51 ứng viên xét tay**, đếm mỗi chuẩn, công trình, repo hoặc bộ trace một lần theo các ID kể trên. Một số PDF của lượt trước có trong thư mục nguồn nhưng ngoài ledger này.

| Lượt MCP `paper_search.search_papers` | Truy vấn | Hit duy nhất đã xem | Giữ thêm |
|---|---|---:|---:|
| OpenAlex, Crossref, DBLP | `cloud gaming cloud VR video I-frame P-frame size intra refresh keyframes trace` | 6 (4/2/0; không lỗi) | 1 (K9, đọc bản xuất bản từ kho đại học) |
| OpenAlex, Crossref, DBLP | `5G GTP-U End Marker handover packet buffering delay measurement user plane path switch` | 8 (4/4/0; không lỗi) | 0 (handover nói chung, đo e2e hoặc mô hình khác; thiếu interval hold do marker) |

## Lỗi, xử lý và điểm dừng

- Lượt trước hết quota trước khi ghi báo cáo. Log chứa các lần tải IEEE Xplore của bài *How to Model Cloud VR* DOI 10.1109/OJCOMS.2024.3409472 bị lỗi, trang HTML lưu rỗng. OpenAlex xác nhận metadata. Web preview cho hướng phân bố I/P, nhưng full PDF chưa có trong bộ nguồn và không dùng để kết luận có số. VR2-5 là đường dữ liệu gốc dùng để tính một tỷ lệ có điều kiện.
- Lần đầu tải TC-RAN lỗi rồi tải lại được, tài liệu không được dùng để gán delay truyền plan. Đường đo trước đó là user-plane latency. Một path mã srsRAN `du_manager_params.cpp` từng lỗi; đường `configs/qos.yml` và scheduler policy ở SHA đã ghim cung cấp các giá trị cần thiết.
- Kiểm phụ OpenAirInterface chỉ áp dụng cho default DL của commit đã ghim. Không dùng kết quả tìm trên fork hoặc code LTE để suy ra NR DL mặc định. Code SMEC không cần chạy để kiểm kết luận kiến trúc, vì §§3.4, 5.1 và 7.6.1 của bài mô tả rõ đường đi và đại lượng đo.
- Dừng sau khi mỗi mục có nguồn đúng phạm vi hoặc ghi rõ khoảng trống. Đã lần theo procedure đến các bước phát/nhận marker và N4 release, đối chiếu KPI GTP transport và truy vấn đo hold. Còn thiếu trace timestamp đã đồng bộ xác định fresh packet, marker và release thực tế. Tỷ lệ restart production và trễ app→scheduler vẫn chưa xác nhận trong nguồn đã kiểm. Không dùng RTT hay sai số ước lượng thay cho các latency này.
- Lệnh chính khi đối chiếu là `curl -fLsS`, `pdftotext -layout`, grep theo clause, `pdftoppm` cho Eq. (15) của Sadiq, Eqs. (2)–(7) của Basukala và Fig. 8 của FlexApp, `unzip -l` và `python3 M4_mech/calc_vr2.py /home/vantai/papers/r2/p3math/M4/vr2-5_0.zip`. Kết quả tái lập và kiểm YAML xem ở [VALIDATION.log](VALIDATION.log).
