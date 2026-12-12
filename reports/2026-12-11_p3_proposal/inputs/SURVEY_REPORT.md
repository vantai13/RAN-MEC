# Báo cáo tổng hợp: khảo sát bài toán "nhiều thiết bị gửi video qua uplink dùng chung tới GPU edge dùng chung" (11/12/2026)

Claude tổng hợp lúc 21:50 ngày 11/12/2026, theo yêu cầu của tác giả: "khảo sát thật kĩ bài toán đó đi xem ngta đã làm gì và có kỉ thuật gì các thứ, điểm hạn chế bài toán đó ở đâu mà tôi có thể khai thác hay tôi có thể tích hợp gì vào Digital Twin, 6G, LLM, RL, Worldmodel, ... những vấn đề đang quan tâm hiện nay của bài toán".

**Bước trong quy trình của bạn:** bước 1, tìm rộng và hiểu bài toán. Báo cáo này chưa đề xuất hệ thống và chưa thiết kế thí nghiệm.

**Đầu vào:**
- Ba lane Codex: [S1 bài toán lõi](S1/REPORT.md), [S2 hướng tích hợp](S2/REPORT.md), [S3 xu hướng, chuẩn, tài nguyên](S3/REPORT.md).
- Một lane Gemini độc lập: [G6](G6/ANSWER.md).
- Review độc lập R15: [REVIEW.md](R15/REVIEW.md), [bảng Excel](R15/SURVEY.xlsx), [ô thưa](R15/sparse_cells.md).
- Kiểm của Claude: [G6](G6/CLAUDE_CHECK.md), [S1 và S2](CLAUDE_CHECK_S1.md).

Mọi số đếm dưới đây lấy từ [bảng gộp](R15/merged.csv): 211 công trình và nguồn, trong đó 108 bài thuộc bài toán lõi. Claude đã tự đếm lại các số then chốt và ra cùng kết quả.

## 1. Trả lời ngắn
1. **Người ta đã làm tới đâu.**
   - Phần lớn công trình tối ưu **một tầng**:
     - cấu hình video (độ phân giải, fps, model, lọc frame) với băng thông cố định;
     - hoặc GPU phục vụ nhiều luồng mà không điều độ uplink.
   - Chỉ **4 hệ thống** mô hình cả radio lẫn GPU, có ràng buộc giữa nhiều người dùng, và chạy trên RAN thật + GPU thật: SMEC, ARMA, Pendulum, EdgeSync. Trong đó chỉ **SMEC và ARMA** điều độ trực tiếp cả uplink lẫn GPU.
2. **Kỹ thuật chính:**
   - đo profile rồi tìm cấu hình;
   - tối ưu hóa (Lyapunov, MILP, xấp xỉ);
   - mô hình dự đoán học có giám sát;
   - luật heuristic.

   DRL ít (13/108 bài, đa số mô phỏng hoặc trace). LLM và DT gần như chưa làm bộ điều khiển trong bài toán này (2 và 1 bài).
3. **Hạn chế còn khai thác được** (từ ô trống của bảng và từ chính các bài):
   - **VLM** cộng với ràng buộc chéo radio–GPU giữa nhiều người dùng: **0/12 bài**. ARMA và Pendulum tự ghi việc mở rộng sang VLM là việc tương lai.
   - **GPU dùng chung, có tranh chấp:** Pendulum và ARMA giả định GPU riêng và thời gian inference cố định.
   - **Chất lượng tác vụ:** SMEC chỉ đo deadline.
   - **Di động:** chỉ một bài đo cả hàng đợi RAN và hàng đợi GPU khi người dùng di chuyển, và chỉ trên ns-3.
   - **Tín hiệu deadline mới của 3GPP** (Delay Status Report, PDU set): chưa hệ thống nào dùng cho bộ lập lịch GPU.
4. **Đang quan tâm hiện nay (2024–2026):**
   - LLM/VLM ở edge tăng mạnh nhất: số tên bài 7 → 23 → 50;
   - AI-RAN (GPU dùng chung giữa RAN và AI) mới nổi;
   - phối hợp radio–compute theo cả độ trễ lẫn chất lượng là thách thức được 11 survey nêu;
   - hội đồng chương trình đòi testbed thật và so trung thực với luật đơn giản.
5. **Tích hợp:**
   - **AI-RAN** có đo thật, nhưng workload là LLM văn bản hoặc ML chung, chưa phải video nhiều camera.
   - **DT** có đo thật, nhưng là twin của RAN, chưa có twin cho deadline + chất lượng của uplink–GPU.
   - **LLM làm bộ điều khiển** chỉ dùng được ở thang giây trở lên.
   - **RL** đa số chỉ mô phỏng.
   - **World model** chưa có hệ thống nào đo thật trong lĩnh vực này.

## 2. Người ta đã làm tới đâu: bản đồ theo nhánh
Năm của 108 bài lõi: 2020: 2, 2021: 5, 2022: 7, 2023: 15, 2024: 19, 2025: 28, 2026: 32. Hai bài 2020 là nguồn gốc được dùng trực tiếp.

| Nhánh | Họ làm gì | Hệ thống tiêu biểu | Thường thiếu gì |
|---|---|---|---|
| A. Thích nghi cấu hình video | Chọn độ phân giải, fps, QP, model; lọc frame ở camera | [Reducto](https://doi.org/10.1145/3387514.3405874) (SIGCOMM '20, nguồn gốc), [JCAB](https://doi.org/10.1109/TNET.2021.3106937) (ToN '21), AccMPEG (MLSys '22), CASVA (INFOCOM '22) | Băng thông theo trace hoặc cố định, không có bộ lập lịch RAN; một camera hoặc chia băng thông đơn giản |
| B. Phân bổ băng thông + compute nhiều người | Bài toán tối ưu chung, chủ yếu mô phỏng | JCAB, các bài TWC/JSAC/TMC | Mô hình tốc độ trung bình (Shannon), thời gian inference cố định |
| C. Edge inference có biết RAN | Lập lịch RB theo deadline, chia ngân sách trễ giữa RAN và edge | [SMEC](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao) (NSDI '26), [ARMA](https://doi.org/10.1145/3711875.3729139) (MobiSys '25), [Pendulum](https://doi.org/10.1109/INFOCOM59046.2026.11571217) (INFOCOM '26), [EdgeSync](https://doi.org/10.1109/PERCOMWORKSHOPS65533.2025.00079) (PerCom Wksp '25), [TARMM](https://arxiv.org/abs/2604.24501) (arXiv '26) | Xem mục 4 |
| D. GPU phục vụ nhiều luồng | Batching, chia GPU, gộp model, học liên tục, chống quá tải | Ekya (NSDI '22), Gemel, RECL (NSDI '23), Jellyfish (RTSS '22; bản tạp chí Real-Time Systems '24), [ARISE](https://doi.org/10.1145/3643832.3661894) (MobiSys '24), [PPipe](https://www.usenix.org/conference/atc25/presentation/kong) (ATC '25), OCTOPINF | Uplink coi như cho trước; mỗi client một trace băng thông riêng |
| E. AR/XR nhiều người | Offload frame AR, render từ xa, batching theo SLA | ARISE, Comp-HO (MetaCom '24), XR edge rendering | Phần lớn một người hoặc downlink; nhiều người thì mô phỏng |
| F. Split computing, truyền feature | Nén feature theo tác vụ thay cho video | TOCVideo (TWC '24), các bài task-oriented communication | Một camera, tốc độ trung bình, không có hàng đợi phục vụ |
| G. VLM/LLM xử lý video ở edge | Chọn token hoặc frame gửi lên, phục vụ VLM, agent video | [AVA](https://www.usenix.org/conference/nsdi26/presentation/yan) (NSDI '26), [DemandToken](https://arxiv.org/abs/2612.12334) (arXiv 12/2026), [LiveVLM](https://arxiv.org/abs/2609.13986) (arXiv 09/2026), [ModServe](https://doi.org/10.1145/3772052.3772254) (SoCC '25) | 0/12 bài có ràng buộc chéo radio–GPU giữa nhiều người dùng |
| H. Di động, handover | Chọn edge đích, đặt trước tài nguyên khi handover | Comp-HO, TARMM, EdgeWarp | Chưa đo cùng lúc hàng đợi RAN và GPU khi di chuyển |

**Mức độ thật của đánh giá trong 108 bài lõi:**
- 75 bài có testbed; 25 bài chỉ phân tích hoặc mô phỏng.
- 15 bài dùng RAN thật; 58 bài dùng GPU thật.
- Về ràng buộc giữa người dùng: 39 bài chỉ ràng buộc qua compute, 9 chỉ qua radio, **13 qua cả hai**, 38 không có, 9 chưa rõ.

## 3. Kỹ thuật và khi nào hệ thống giúp
**Kỹ thuật** (một bài có thể dùng nhiều): luật 54, tối ưu hóa 54, đo profile và tìm cấu hình 38, dự đoán học có giám sát 35, DRL 13, LLM 2, DT 1.

**Thước đo:**
- độ trễ trung bình 50 bài, tỷ lệ trễ deadline 31, độ trễ đuôi 10;
- chất lượng là độ chính xác 57 bài; **26 bài không đo chất lượng**.

**Khi nào hệ thống giúp nhiều** (theo từng bài, điều kiện khác nhau nên không gộp):
- **Tải radio và tải GPU cùng dao động.** SMEC đạt 91,2% đúng SLO với AR tải động, so với 60,4% của Tutti (NSDI '26 §7.3). Khi tải tĩnh, cách biệt chỉ còn khoảng 8 điểm phần trăm.
- **Cảnh thay đổi nhanh, nút cổ chai luân phiên giữa mạng và GPU.** Pendulum đạt mIoU 0,71, so với 0,49 của DDS trên BDD (INFOCOM '26 §VII).
- **Nhiều client gửi lệch nhau làm batching kém.** ARISE phục vụ được nhiều hơn 1,7–6,9 lần số client ở cùng SLA độ chính xác, trên trace 5G (MobiSys '24 §6.4).
- **Đường truyền tranh chấp.** EdgeSync đạt ≥ 93% request trong SLO, so với 65–85% của các baseline, với 7 client trên LTE (§VII).

**Khi nào hệ thống ít giúp:**
- 31/58 bài S1 có báo vùng gain nhỏ hoặc đảo chiều.
- Kết quả phát lại của ta ([P3-TR §8–8b](../2026-12-11_p3_transient/REPORT.md)) và Gemini G6 cùng cho thấy: nếu chỉ đếm frame trễ, các luật đơn giản đã gỡ phần lớn thiệt hại. Các luật đó là bỏ frame cũ, hạ cấu hình tĩnh, và EDF hoặc bỏ job quá hạn ở GPU.
- **Chỉ 3/108 bài so với EDF hoặc bỏ job quá hạn.** Baseline đơn giản phổ biến nhất là cấu hình tĩnh (69 bài). Chỉ 17 bài báo oracle hoặc cận trên.

## 4. Hạn chế còn khai thác được
Mỗi dòng là một ô trống hoặc một hạn chế có bằng chứng. Ô trống chỉ có nghĩa là chưa thấy trong các nguồn đã kiểm, chưa phải "chưa ai làm".

| # | Hạn chế | Bằng chứng | Mức chắc chắn |
|---|---|---|---|
| L1 | **VLM + nhiều người dùng tranh cả uplink lẫn GPU** chưa có bài nào | Bảng gộp: 12 bài VLM/LLM video, 0 bài có ràng buộc radio-và-compute (tính thêm một bài VLM ảnh tĩnh thì 0/13). ARMA §9.1 (tr. 12) mô hình độ trễ VLM gồm encoder + TTFT + số từ × TPOT, rồi để việc này cho tương lai. Pendulum §VIII (tr. 9) nêu VLM và có đường cong nhu cầu của Qwen3-VL, nhưng chưa đánh giá. Gần nhất là [R15-019](https://arxiv.org/abs/2602.23722) (arXiv 02/2026): VLM trên testbed AI-RAN với 20 client, MIG cố định, chỉ đo hit rate và độ trễ, không đo chất lượng, không có tranh chấp uplink nhiều camera | Cao (Claude đã kiểm PDF ARMA và Pendulum) |
| L2 | **GPU dùng chung có tranh chấp** (tác vụ nền, nhiều model, VRAM hoặc KV cache) trong các hệ thống radio–compute | Pendulum tr. 9: "We leave precise inference latency modeling and control in such scenarios to future work". ARMA §9: edge dành riêng, độ trễ inference cố định theo model | Cao |
| L3 | **Deadline và chất lượng cùng lúc** trên RAN thật | SMEC chỉ đo SLO độ trễ. Trong 13 bài radio-và-compute, 6 bài có thước đo chất lượng; chỉ Pendulum và ARMA làm trên RAN thật | Cao |
| L4 | **Di động với cả hai hàng đợi** | Bài radio-và-compute duy nhất xử lý di động là Comp-HO, và chính sách chỉ được kiểm trên ns-3 (§V–VIII) | Trung bình (phủ nhánh H mỏng) |
| L5 | **AI-RAN với workload video hoặc VLM** | Beaver và YinYangRAN chia GPU giữa vRAN và LLM văn bản hoặc ML chung. AoRA chỉ đọc được abstract (ACM trả 403). R15-019 là bài gần nhất | Trung bình |
| L6 | **Tín hiệu deadline của 3GPP chưa được nối tới GPU** | Delay Status Report (TS 38.321 §5.4.9, Rel-19) và PDU set/PSDB (TS 23.501 §5.7.7) đã có. SMEC và ARMA dùng BSR hoặc ước lượng riêng (S3 §3) | Trung bình |
| L7 | **Không có dữ liệu công khai đồng bộ theo frame**: grant uplink → hàng đợi GPU → chất lượng | S3 §4. Gần nhất là log SMEC, nhưng probe uplink và job GPU dùng chỉ mục riêng | Cao |
| L8 | **Baseline EDF hoặc bỏ job quá hạn gần như vắng mặt** (3/108) | Bảng gộp, cột C15 | Cao. Đây là rủi ro cho mọi hướng: hệ thống mới phải thắng luật này |

## 5. Tích hợp DT, 6G/AI-RAN, LLM, RL, world model
Theo S2 (61 nguồn), đã qua R15 kiểm mức trưởng thành 8/8 ô.

| Hướng | Đã làm được thật | Còn là tầm nhìn hoặc mô phỏng | Chỗ nối với bài toán này |
|---|---|---|---|
| Digital Twin (6 đo / 3 mô phỏng / 1 tầm nhìn) | Twin của RAN: Colosseum, OpenTwin (kiểm chính sách trước khi triển khai), twin trace thương mại | Twin cho edge service, độ trung thực chưa kiểm | Chưa có twin dự báo deadline + chất lượng của uplink–GPU trước khi đổi cấu hình |
| 6G / AI-RAN (7 / 2 / 1) | Chia GPU giữa vRAN và AI: [Beaver](https://arxiv.org/abs/2610.02522) giữ p99.9 lớp vật lý uplink 1,467 ms dưới deadline 1,5 ms, miss < 0,1%, giữ 74% thông lượng Llama-70B (Claude đã kiểm PDF); YinYangRAN (INFOCOM '24); ScaleRAN, Eunoia | Điều phối AI-and-RAN trong O-RAN (mô phỏng) | Workload video hoặc VLM nhiều camera trên GPU của trạm (L1, L5) |
| LLM/VLM là workload (4 / 4 / 1) | EdgeShard, EdgeLoRA, CE-CoLLM | Chia lớp qua không dây (mô phỏng) | L1: VLM nhận video qua uplink dùng chung |
| LLM là bộ điều khiển (6 / 1 / 1) | Intent và cấu hình mạng (Confucius, NetConfEval, AgentRAN); LLM sinh bộ phân loại nhẹ chạy nhanh hơn khoảng 384 lần so với gọi LLM trực tiếp (S2-035) | — | Chỉ hợp ở thang giây–phút, không quyết định theo từng frame |
| RL (3 / 5 / 1) | xApp RL trên testbed O-RAN (PandORA, REAL, OpenRAN Gym) | Offload và chia tài nguyên MEC (đa số mô phỏng) | Nhiều bài RL thua hoặc ngang luật đơn giản khi đem ra thật (G6 dẫn Puffer, Genet, Mowgli; Claude chưa đọc) |
| World model (0 / 6 / 1) | — | Mô phỏng hoặc phát lại; StarWorld giảm 76% sai số dự đoán QoE trên trace | Non nhất; chưa có bằng chứng vòng kín |
| Truyền thông ngữ nghĩa (4 / 3 / 1) | Demo lái xe từ xa, robot | Truyền feature theo tác vụ (mô phỏng) | Gần nhánh F và G (token thị giác) |

## 6. Đang quan tâm hiện nay
**Số tên bài theo năm** ở 16 hội nghị và tạp chí lớn, đếm bằng regex trên DBLP. Đây là ước lượng thô; bốn nguồn DBLP chưa đủ dữ liệu 2026.

| Chủ đề | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| LLM/VLM ở edge | 0 | 0 | 2 | 7 | 23 | 50 |
| Edge inference / serving | 7 | 14 | 24 | 40 | 52 | 65 |
| Truyền thông ngữ nghĩa / theo tác vụ | 2 | 4 | 21 | 13 | 35 | 40 |
| Network/edge DT | 0 | 0 | 36 | 13 | 15 | 27 |
| Video analytics | 13 | 23 | 15 | 21 | 34 | 18 |
| Split computing | 3 | 0 | 5 | 7 | 12 | 15 |
| XR offloading | 2 | 3 | 5 | 6 | 10 | 5 |
| AI-RAN có GPU | 0 | 0 | 0 | 0 | 1 | 4 |
| World model | 0 | 0 | 0 | 0 | 0 | 1 |

**Thách thức được nhiều survey nêu** (S3, 20 survey, 95 mục gộp thành 17 nhóm):
- phối hợp radio–compute theo độ trễ và chất lượng: 11 survey;
- mở rộng theo số người dùng và model: 10;
- bảo mật và cách ly: 10;
- phối hợp nhiều bộ điều khiển: 8;
- thích nghi với tải, kênh, nội dung: 7.

**Workshop 2025–2026** ở MobiCom, MobiSys, SIGCOMM, INFOCOM có chủ đề XR, Open/AI RAN, foundation model trên thiết bị di động ([S3/WORKSHOPS.md](S3/WORKSHOPS.md)).

**Hội đồng chương trình đòi** (ý kiến G6, chưa kiểm):
- testbed thật (srsRAN, OAI, Aerial);
- so trung thực với luật đơn giản;
- workload mới;
- triển khai được trong ranh giới 3GPP/O-RAN;
- độ trễ đuôi và năng lượng.

## 7. So với dự đoán Claude khóa trước ([CLAUDE_VIEW.md](CLAUDE_VIEW.md), sha256 8ce067c9…)
| Dự đoán | Kết quả |
|---|---|
| E1. Hơn nửa bài lõi chỉ mô phỏng với tốc độ trung bình | **Sai.** 75/108 có testbed, 25 chỉ mô phỏng (mẫu nghiêng về venue hệ thống) |
| E2. Tối đa 5 hệ thống radio + GPU nhiều người trên RAN thật | **Đúng:** 4 |
| E3. Phần lớn không so với luật đơn giản và không có oracle | **Sai một nửa.** 88/108 có ít nhất một luật đơn giản, nhưng đa số chỉ là cấu hình tĩnh; chỉ 3 bài so với EDF hoặc bỏ job quá hạn. Phần oracle đúng: 17/108 |
| E4. VLM + uplink nhiều người còn mỏng (≤ 3 bài) | **Đúng:** 0 bài có ràng buộc chéo |
| E5. AI-RAN mới nổi; RAN + video inference trên một GPU còn mỏng | **Đúng:** 1 bài gần nhất (R15-019) |
| E6. DT, LLM, world model chủ yếu là tầm nhìn hoặc mô phỏng | **Sai với DT và LLM điều khiển** (có hệ thống đo thật, nhưng ngoài bài toán này); **đúng với world model** |

## 8. Vấn đề trong vòng này và cách xử lý
| Vấn đề | Cách xử lý |
|---|---|
| Codex từ chối công cụ tìm bài khi chạy nền | Cấp quyền từng lần chạy bằng cờ `-c`, chạy lại 3 lane lúc 20:28; ghi vào bộ nhớ |
| Gemini bị từ chối lệnh hai lần | Chạy lần ba ở chế độ sandbox |
| Codex hết credit lúc 20:57 | Dừng, báo tác giả, chờ đổi tài khoản; Claude không làm thay |
| Script khởi chạy ghi đè log của lần chạy S2 lúc 20:28 | File kết quả còn nguyên; đã sửa script để giữ log cũ |
| S3-089 ghép nhan đề và PDF của hai bài Colosseum | R15 sửa trong bảng gộp |
| Các lane bỏ sót 11/18 bài Gemini nêu, nhất là nhánh GPU phục vụ nhiều luồng | R15 bổ sung và mã hóa 32 bài, gồm 13 bài nhánh D |
| Gemini nói quá một số (Beaver "không trễ lần nào") | Claude kiểm PDF: miss < 0,1% |

## 9. Trạng thái bằng chứng
- **Loại bằng chứng:** khảo sát tài liệu, đọc theo mục (AI-T) cho phần lớn bài, có review độc lập.
- **Danh tính:** 24/33 MATCH, 8 sửa được, 1 sai (đã sửa). Claude kiểm thêm 38/38 mã của G6 và các bài trích trong báo cáo này.
- **Mã hóa:** 171/204 ô đồng thuận (83,8%). Cột yếu nhất là "vùng gain" (64,3%), nên các con số gain trong mục 3 chỉ dùng kèm bài và điều kiện của nó.
- **Độ phủ:**
  - **Tốt** cho nhóm radio + GPU trên testbed thật. Bốn hệ thống này được ba nguồn độc lập cùng tìm ra (S1, G6, R15).
  - **Chưa bão hòa** cho nhánh GPU phục vụ nhiều luồng và nhánh VLM: R15 vẫn tìm thêm được bài.
  - Ô "VLM × radio-và-compute = 0" đứng qua cả S1 và R15, nhưng vẫn chỉ là "chưa thấy trong nguồn đã kiểm".
- **Chưa đọc toàn văn:** AoRA (ACM 403) và các bài trong [S1](S1/PAYWALLED.md), [S2](S2/PAYWALLED.md), [S3](S3/PAYWALLED.md), [R15](R15/PAYWALLED.md) PAYWALLED cần bạn tải qua trường.

## 10. Bài học
- Một bảng tiêu chí chung cho mọi lane giúp gộp và đọc ô trống được ngay. Nhưng độ phủ phải kiểm bằng một nguồn độc lập: G6 lộ ra các lane sót 11/18 bài.
- Cột "khi nào gain lớn" khó mã hóa nhất (64,3%). Khi trích kết quả phải giữ đúng đại lượng và điều kiện của từng bài.
- Baseline của lĩnh vực chủ yếu là cấu hình tĩnh. Luật mạnh nhất mà ta đã đo (EDF hoặc bỏ job quá hạn) hiếm khi được so. Hướng nào cũng phải vượt luật này trước.

## 11. Bước tiếp theo (vẫn trong bước 1, rồi sang bước 2 khi bạn chọn)
1. **Bạn đọc 5 bài cốt lõi:** SMEC, ARMA, Pendulum (nhóm radio + GPU), AVA (VLM video agent), Beaver (AI-RAN). Mỗi bài chỉ cần đọc phần mô hình hệ thống, đánh giá và hạn chế.
2. **Nếu cần chắc hơn về ô trống L1–L2,** chạy thêm một lane tìm riêng hai nhánh D (GPU nhiều luồng) và G (VLM), tới khi hai lượt tìm liên tiếp không thêm bài.
3. **Khi bạn chọn một hạn chế để khai thác** (ví dụ L1 + L2, hoặc L5), sang bước 2 của quy trình: dựng hệ thống đơn giản và hệ thống của người ta (SMEC-style EDF + bỏ frame cũ), chạy để tìm điểm yếu trong vùng mà hạn chế đó xảy ra.

## 12. Nên đọc
1. SMEC (NSDI '26): §2–3 (vì sao SLO trễ trên 5G MEC), §7.3 (AR tải động), §8 (hạn chế).
2. ARMA (MobiSys '25): §4–7 (chia ngân sách trễ RAN–GPU), §9.1 (mô hình độ trễ VLM).
3. Pendulum (INFOCOM '26): §II (nút cổ chai luân phiên mạng–GPU), §VIII (VLM, GPU tranh chấp).
4. Beaver (arXiv 2610.02522): cơ chế chia GPU theo slot giữa vRAN và LLM.
5. [R15-019](https://arxiv.org/abs/2602.23722): VLM trên testbed AI-RAN, bài gần L1 + L5 nhất.

## 13. Câu hỏi cho bạn (tối đa 3)
1. Trong các hạn chế L1–L7, bạn thấy hạn chế nào gần với hệ thống bạn muốn đề xuất nhất, và vì sao?
2. Bốn hệ thống SMEC, ARMA, Pendulum, EdgeSync khác nhau ở chỗ nào: cái gì được điều độ, và cái gì được giả định cố định?
3. Vì sao baseline "EDF hoặc bỏ job quá hạn" (L8) quan trọng với bất kỳ hệ thống nào bạn đề xuất trong bài toán này?
