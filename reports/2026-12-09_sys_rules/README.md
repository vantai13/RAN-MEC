**Người soạn** Claude, 09/12/2026 17:00. Tác giả yêu cầu: 3 agent độc lập đọc 5 bài hệ thống gần và rank cao, rút quy luật xây dựng bài toán và hệ thống thực nghiệm, rồi cải thiện skill và thiết kế lại bài toán. Tác giả chưa đọc.

## Thiết lập độc lập
- Workspace riêng ngoài Git: `~/papers/r2/sysrules/agent_1` (Codex, default tier), `agent_2` (Gemini 4 Neon high, plan mode, chỉ được đọc thư mục của mình), `agent_3` (phiên Claude mới qua Agent tool, không có ngữ cảnh hội thoại). Mỗi workspace có bản sao 5 bài (PDF và text có mốc trang) và cùng brief trung lập. Brief không nhắc dự án của tác giả hay ý kiến của Claude. Agent không thấy output của nhau.
- Vòng A (`BRIEF_A.md`): giải phẫu từng bài, quy luật chung có locator, quy trình cho người mới, anti-pattern. Vòng B (`BRIEF_B.md` cùng `PROBLEM_NOW.md`) chỉ chép vào workspace sau khi vòng A của agent đó đã lưu. Chấm bài toán hiện tại theo quy luật của chính agent, đề xuất 2 tới 3 cách làm lại.
- Claude khóa quan điểm trước (`CLAUDE_VIEW_system.md`, hash trong `claude_view.sha256`).

## 5 bài (PDF ngoài Git, hash trong `~/papers/r2/sysrules/papers.sha256`)
| ID | Bài | Venue |
|---|---|---|
| P1 | Enabling SLO-Aware 5G Multi-Access Edge Computing with SMEC | USENIX NSDI 2026 |
| P2 | QCON: Seamless QoE-Aware 5G Streaming via Multi-Connectivity | USENIX NSDI 2026 |
| P3 | Application-Level Service Assurance with 5G RAN Slicing (Zipper) | USENIX NSDI 2024 |
| P4 | EdgeRIC: Empowering Realtime Intelligent Optimization and Control in NextG Cellular Networks | USENIX NSDI 2024 |
| P5 | Towards End-to-End Latency Guarantee in MEC Live Video Analytics with App-RAN Mutual Awareness (ARMA) | ACM MobiSys 2025, DOI 10.1145/3711875.3729139 |

Lý do chọn: hội nghị hệ thống hàng đầu, 2024–2026, cùng vùng RAN và edge, có PDF chính thức trong máy (đã chọn ở khảo sát S2 ngày 08/12). EdgeWarp (SEC 2025) gần bài toán cũ nhất nhưng không đưa vào để tránh kéo agent về bài toán hiện tại.

## Lịch sử chạy
- 16:52 agent_1 Codex lỗi đăng nhập (refresh token revoked), log giữ ở `agent_1/out/run_failed_auth_1652.log`. Chạy lại 16:54 sau khi tác giả đăng nhập lại.
- 16:52 agent_2 Gemini và agent_3 Claude bắt đầu.
- 17:00 agent_2 Gemini xong vòng A (stdout lưu thành `agent_2/out/A_RULES.md`, sha ceea819d…). 17:04 agent_1 Codex xong vòng A (`A_RULES.md` sha 7655fb46…). Hash ở `~/papers/r2/sysrules/phaseA_outputs.sha256`.
- 17:03 Gemini vòng B lần 1 dừng ngay, không có output: plan mode từ chối một lệnh shell ngoài danh sách cho phép. Log giữ ở `agent_2/out/gemini_B_err_try1_1703.log`. Chạy lại với danh sách lệnh chỉ-đọc rộng hơn (`gemini_B_settings.json`).
- 17:06 Codex vòng B bắt đầu. Claude kiểm ngẫu nhiên 15 trích dẫn số và câu của agent_1 và agent_2 với text bài gốc: khớp cả 15.
- 17:08 agent_3 Claude xong vòng A (`A_RULES.md` sha 2145fcb0…), nhận vòng B lúc 17:08 qua SendMessage (cùng agent, vẫn chỉ đọc workspace của mình).
- 17:10 Gemini và Codex xong vòng B (`agent_2/out/B_EVAL.md` chép từ stdout, `agent_1/out/B_EVAL.md`). Hash ở `phaseB_outputs.sha256`.
- 17:13 Claude tra nhanh (WebSearch, lookup, chưa đọc kỹ, chưa chạy thử) khả năng làm handover hoàn toàn bằng phần mềm. srsRAN Project: tài liệu chính thức ghi srsUE ở 5G SA không hỗ trợ handover (docs.srsran.com, tutorial "srsRAN gNB with srsUE"). Handover qua ZMQ chỉ có tài liệu cho LTE (srsRAN 4G handover app note). OAI: tài liệu handover-tutorial.md (nhánh develop) mô tả handover F1 và N2 chạy với rfsimulator. nrUE không gửi measurement report nên handover kích bằng lệnh telnet. Hệ quả: đề xuất "srsRAN ZMQ hai gNB" trong B_EVAL của Gemini không khả thi như viết. Nếu cần handover 5G trong stack phần mềm thì xem OAI rfsim, kích handover theo thời điểm lấy từ trace hoặc mô hình.
- 17:27 agent_3 xong vòng B (`agent_3/out/B_EVAL.md`, sha ea619fb6…). 17:40 Claude viết `SYNTHESIS.md` và skill `~/research-skills/skills/tai-paper/10_system_problem.md` (thêm dòng vào SKILL.md và một dòng cổng ở đầu `09_method_loop.md`, chưa commit repo skill). Không chạy thí nghiệm nào.
