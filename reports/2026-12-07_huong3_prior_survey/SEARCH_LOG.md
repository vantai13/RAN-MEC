# Nhật ký sàng lọc hướng 3 · 07/12/2026

Người phụ trách **Doan Van Tai**. Câu hỏi tìm nguồn là liệu prior đã cùng kiểm một cutover đã cho giữa hai replica MEC, qua envelope biên RAN–edge có xét pha, ở cùng chi phí trao đổi và cùng mức duyệt sai. Trục phụ là tính hợp lệ của cận trước phản hồi giao vận. [Brief phân công](BRIEF.md)

## Thư viện trước Web

- Đọc `AGENTS.md`, `r2/HANDOFF.md`, bản kế hoạch hướng 3, prior A/B, báo cáo 6G và log RQ-A đã có. Thư viện được lọc ra 56 dòng metadata theo từ khóa networking, twin, edge, SLA và di trú. Sàng bản ghi theo mã, tên, năm, DOI/arXiv và dấu có PDF. Bản sàng local nằm tại `/tmp/r2-h3-prior-20261207/local/CORPUS_FILTER.tsv` trong phiên này.
- Xem tám nguồn PDF local qua `pdftotext -layout`, dùng `-f` và `-l` cho đoạn cần đọc. Ding (tr. 3–6), Buzcu (§IV–VI), PREDICT (§II–III), WCL Do-Duy/Huynh (§II–III), SMEC (tr. 12–14), Stress2Twin (tr. 9, 13–14), OpenTwin (tr. 1–4, 10–11) và Aether (tr. 1–3, 6–7). Mức AI-T theo phạm vi các mục được dùng. Mức đọc của tác giả chưa được ghi nhận. `rg --files` kiểm các cụm DOI/tên tệp trong `~/papers`, `~/brainstorm_idea`, các thư mục paper của dự án liên quan và `/mnt/c/Papers`. Tên tệp khác từ khóa có thể bị sót.
- Bản sao brief gửi agent có SHA-256 `83a9a502354746c70746d56b10c8bd726fdbbd81576bfa031ebe82ee5bf0e632`. Mỗi job đọc một bản sao riêng trong `/tmp/r2-h3-prior-20261207/`.

## Các job chạy song song

| Job | Thao tác và trạng thái | Kết quả được dùng |
|---|---|---|
| Gemini Hydrogen | `agy -p … --model gemini-4-hydrogen-xhigh --mode auto --sandbox --print-timeout 240s`. CLI hạ từ auto về mặc định vì tài khoản không có auto. Lượt retry trả báo cáo, local trước, rồi ghi 4 lượt `search_web`. Có một lượt packet chỉ phân tích. | Nêu SMEC §8 về admission, downlink feedback và inter-cell handover, đối chiếu OpenTwin, EdgeWarp và ReSync. Codex kiểm lại các nguồn dùng trong báo cáo. |
| Gemini Neon | Cùng lệnh với `gemini-4-neon-xhigh`. Lượt tra độc lập hết 4 phút, stdout rỗng. Lượt chỉ đọc packet dùng `--print-timeout 80s` có phản biện đủ. | Falk và Becker/Fidler làm yếu claim giữ thời gian và transient backlog. Dùng đối chứng service curve time-variant cùng byte. Những baseline theo lịch lặp cần điều kiện tương thích với cutover đơn, vì thế không coi mọi đề xuất của agent là yêu cầu thiết kế. |
| Claude | `claude -p --permission-mode plan --no-session-persistence ...` lượt đầu đặt tham số CLI sai làm prompt bị hiểu thành luật quyền. Retry bằng stdin hết timeout 270 s. Lượt `claude -p --no-session-persistence --tools ""` thành công với packet. Claude Sonnet chạy qua `agy -p … --model claude-sonnet-5-5-high --sandbox --print-timeout 145s` có báo cáo local và 4 lượt `search_web`. | Xác định IET, Kim và SMEC là các mốc khác nhau về cận, giao vận và hệ thống. Codex kiểm độc lập các nguồn. Trong phản biện packet, pre-copy không thuộc scope chuyển phiên mới, và byte mô tả khác ngân sách tài nguyên feedback của Hamscher. Cận hợp lệ có điều kiện và tỷ lệ false-safe đo trên tập ca là hai đại lượng khác nhau. |
| Codex | Dùng `pdftotext`, `pdfinfo`, `rg`, Web Search, OpenAlex, Crossref, Unpaywall, `curl -I -L` và `python3` đọc/sàng/kiểm header, tổng hợp từ các lượt trên. | Xác minh Khaldi và Stress2Twin làm mạnh nhất phần trùng về quyết định. Falk và Sun làm mạnh nhất phần trùng về phương pháp mô tả theo thời gian. |

Gemini Hydrogen báo bốn lượt dưới đây. Số đếm là grounding entries do agent báo, có thể trùng URL hoặc chỉ có redirect. Không cộng vào số bài duy nhất của Codex.

| Loại | Chuỗi truy vấn `search_web` của Hydrogen | Grounding |
|---|---|---:|
| Keyword | `"5G" "MEC" ("service relocation" OR "service migration" OR "session" "relocation") ("RAN" OR "O-RAN") ("SLO" OR "admission" OR "cutover" OR "proactive") 2024..2026` | 6 |
| Keyword | `"digital twin" ("MEC" OR "edge") ("service migration" OR "relocation" OR "handover") ("SLO" OR "latency" OR "admission" OR "what-if" OR "pre-deployment") ("RAN" OR "5G" OR "6G") 2024..2026` | 5 |
| Keyword | `("Application Context Relocation" OR "MEC" "service relocation" OR "UPF relocation" OR "edge migration") ("5G" OR "O-RAN") ("MobiCom" OR "NSDI" OR "SIGCOMM" OR "INFOCOM" OR "CoNEXT" OR "Transactions on Mobile Computing" OR "JSAC") 2024..2026` | 4 |
| Lookup | `"2605.24662" OpenTwin OR "Application-Level Service Assurance with 5G RAN Slicing" Zipper OR "ReSync: Coordinated Live-Migration" OR "2412.10927" EdgeWarp OR "10.1109/TMC.2024.3394839"` | 9, ở 4 cụm |

Claude Sonnet qua Antigravity báo bốn lượt. Q1 và Q2 không trả bản ghi định danh được. Q3 trả một tựa thiếu DOI, tác giả và venue nên loại. Q4 nhận diện một abstract có DOI, trùng nguồn IET Codex đã có. Số đếm riêng từng query không có vì công cụ gộp kết quả.

| Loại | Chuỗi truy vấn `search_web` của Claude | Giữ |
|---|---|---:|
| Keyword | `network calculus handover OR service migration OR mode switching time-varying service curve arrival curve backlog across phase transition delay bound 5G MEC` | 0 |
| Keyword | `network calculus TCP window flow control ACK feedback delay bound closed-loop arrival curve cellular 5G` | 0 |
| Keyword | `network calculus admission control 5G edge computing deterministic latency guarantee shaper token bucket admission test abstract` | 0 |
| Lookup | `10.1049/cmu2.70182 Stochastic Delay Bound Prediction Enabled by Network Calculus in TSN-5G Cross-Domain Networks abstract` | 1 đã biết |

Các stdout dùng để tổng hợp lưu tại `/tmp/r2-h3-prior-20261207/output/hydrogen_retry.stdout`, `neon_packet.stdout`, `claude_agy.stdout` và `claude_packet.stdout`. Các phân tích packet của Neon và Claude không được tính như lượt tìm độc lập.

## Các batch Codex đã sàng

Web ưu tiên 2024–2026 bằng query và hậu kiểm thủ công, mở rộng sang prior cũ làm đúng cơ chế. Cột kết quả đếm các mục hiển thị đã xem title/snippet hoặc trạng thái mở, gồm URL lặp và trang nhiễu. Số này đo phạm vi sàng, không đo độ phủ lĩnh vực. Kết quả giữ được ghi theo mã/tên để tránh cộng lặp giữa keyword và lookup. Các cụm dưới đây rút gọn chuỗi cho dễ đọc.

| Batch | Loại | Truy vấn hoặc seed | Mục xem | Giữ hoặc xác nhận |
|---|---|---|---:|---|
| W1 | Keyword và lookup | Service curve reconfiguration transient delay, time-dependent min-plus Fidler, multi-domain NC admission/topology abstraction, DOI `10.1049/cmu2.70182` | 25 | IET TSN–5G, Falk, Becker/Fidler, Zippo/Stea để theo tiếp |
| W2 | Keyword và lookup | End-to-End Service Delivery with QoS Guarantee, bivariate service/startup outage, 2025–2026 pre-migration MEC DT, tên bài TCP của Kim | 24 | Kim, Chu, Bozkaya, xác nhận Falk, Becker/Fidler, SMEC |
| W3 | Keyword và lookup | Tên Bozkaya kèm PDF, tên Falk kèm `3356411`, tên Zippo/Stea, 6G MEC pre-check NC | 19 | Hamscher, DOI Falk và Zippo/Stea, MDPI secure DT migration sàng loại do mục tiêu authorization/state |
| W4 | Lookup | Mở ScienceDirect Bozkaya, Springer Chu, DROPS Hamscher, ACM Falk | 4 | Chu và Hamscher xem abstract chính thức. ScienceDirect và ACM open lỗi |
| W5 | Lookup và keyword | DOI Bozkaya OA, DOI Kim kho tác giả, Hamscher TCP, ETSI MEC 021 relocation | 18 | ETSI và Hamscher. Chưa tìm được PDF Kim hoặc Bozkaya |
| W6 | Lookup | Bozkaya tên/DOI institutional, Falk Stuttgart repository, Becker/Fidler title/DOI | 18 | Xác nhận publisher và tên Bozkaya. Không xem là thêm coverage |
| W7 | Lookup và keyword | EdgeWarp service predict hai bước, ReSync checkpoint, Bozkaya/Aras WCNC 2025 | 22 | EdgeWarp ACM SEC và preprint gộp. WCNC metadata. Không nâng mức đọc ReSync |
| W8 | Lookup | ReSync tên và PDF tác giả, Ding và Buzcu arXiv | 15 | ReSync publisher và publication list đồng tác giả, không có PDF tác giả ở đó. Ding arXiv |
| W9 | Lookup | Buzcu arXiv, PREDICT DOI, tìm ReSync trong publication list, ETSI ESTIMED handover | 5 | Buzcu bản arXiv, ETSI §7.2. IEEE PREDICT không mở qua web, có PDF local |
| W10 | Keyword | SWAN/zUpdate transient congestion, 2024–2026 latency-verified reconfiguration, 6G NDT pre-rollout MEC certification | 28 | Khaldi, MITO, Agudelo và nhánh TSN reconfiguration. SWAN mốc nền cũ |
| W11 | Lookup và keyword | Khaldi IEEE 11489257, MITO IEEE 11723263, dynamic TSN NC, Agudelo 2604.14787 | 19 | Abstract MITO/Agudelo và supplement Khaldi. Blog TSN chỉ dùng làm đầu mối |
| W12 | Lookup | Mở IEEE 11489257, arXiv Stress2Twin, tìm bản tác giả Khaldi | 20 | Khaldi IEEE+dblp, Stress2Twin định danh và khớp bản local |
| W13 | Lookup | Khaldi DOI/kho trường, MITO DOI, Falk Stuttgart | 15 | Falk và Khaldi xác minh routes. Sun arXiv lộ qua mục Falk trích dẫn |
| W14 | Lookup | Sun 2611.36953 và tiêu đề absolute-time calculus | 19 | Sun abstract arXiv chính thức, bản trùng gộp |
| W15 | Lookup | OpenTwin 2605.24662, Zipper USENIX, Khaldi DOI + Plymouth | 22 | OpenTwin và Zipper chính thức, không có đường kho trường Khaldi xác minh được |

OpenAlex M1 dùng `service migration cutover pre validation network digital twin 5G multi-access edge computing admission control` lọc từ `2024-01-01` tới `2026-12-07`, `max_results=8`. Trả 2, giữ 0 ứng viên đọc mới. Salim 2026 đã có trong hồ sơ trước, trọng tâm xác thực và state transfer. M2 tìm đúng tên Khaldi, trả 3, giữ xác thực 1; Aether là prior local, B5GEMINI chỉ làm mốc nền. Crossref lookup DOI Bozkaya trả 1 record khớp. Unpaywall MCP tra 6 DOI (`109798`, `2005.10.004`, `cmu2.70182`, `3356411`, `TMC.2026.3716750`, `OJCOMS.2026.3686199`), trả 0 record mỗi query. Ngay cả một số nguồn OA đã biết cũng trả rỗng, vì thế dùng publisher/arXiv thay và không suy access status từ kết quả rỗng.

## Kiểm PDF qua HTTP HEAD

Thực thi `curl -sS -I -L --max-time 15 -o /dev/null -w ...`, qua `python3` để kiểm độc lập từng đường. HEAD 200 kiểu PDF là tín hiệu endpoint đáp ứng, không thay cho tải và kiểm nội dung. Không bỏ kiểm chứng TLS. Lỗi `python` vắng trên PATH đã xử lý bằng `python3`.

| Nguồn | Endpoint kiểm từ máy | Kết quả |
|---|---|---|
| Khaldi | `ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=11489257`, đường `iel8` và trang bản tác giả trên RG | IEEE 418, RG 403. OpenAlex và dblp gắn OA. Chưa nhận PDF qua đường thử |
| Falk | `dl.acm.org/doi/pdf/10.1145/3356401.3356411`, `www2.informatik.uni-stuttgart.de/.../INPROC-2019-22.pdf` | ACM 403, Stuttgart curl 60/TLS. Host `www` chuyển về trang khoa HTML. Bản tác giả có trong web index |
| Bozkaya | `sciencedirect.com/science/article/pii/S1389128623002438/pdfft` | 403, không xác minh được bản OA thay thế |
| Kim | `sciencedirect.com/science/article/pii/S1389128605003361/pdfft` | 403, publisher có phần mua PDF, chưa xác minh bản OA thay thế |
| ReSync | `ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=11622883` | 418. CSDL và trang tác giả xác thực bài, chưa xác minh PDF thay thế |
| IET TSN–5G | `onlinelibrary.wiley.com/doi/pdfdirect/10.1049/cmu2.70182` | 403, publisher HTML gắn OA |
| Sun, Agudelo, Becker/Fidler, Odin | `arxiv.org/pdf/2611.36953`, `2604.14787`, `1506.04657`, `2509.13511` | 200 `application/pdf` từng nguồn |
| Chu 2025 | `link.springer.com/content/pdf/10.1007/s10922-025-09909-0.pdf` | 200 `application/pdf` sau redirect |
| Hamscher 2025 | PDF `LIPIcs.ECRTS.2025.18` trên Dagstuhl volume 335 | 200 `application/pdf` |

**Điểm dừng.** Đã có ba ứng viên mới có khả năng thay đổi framing hoặc baseline là Khaldi, Falk và Sun. MITO, Agudelo, Chu và Hamscher chỉ dùng ở lớp sàng liên quan đợt này. Chưa tuyên bố bão hòa tìm kiếm. Không tải PDF mới. Không chạy thí nghiệm hoặc đổi RQ đang dùng. [Báo cáo tổng hợp](REPORT.md)
