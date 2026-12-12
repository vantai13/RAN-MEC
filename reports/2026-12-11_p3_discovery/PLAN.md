**Người soạn** Claude, 11/12/2026, theo ủy quyền của tác giả. Nguyên văn: "oke tôi đồng ý, bạn hãy quét thật nhiều có thể chạy trên hệ thống gcp giao cho codex và gemini thực hiện nhiều agent cũng được nếu thực hiện song song được … bạn hãy coi bài SMR tôi đã làm có chạy quét nhiều mới ra hiện tượng … bạn hãy thực hiện đi". Tác giả chưa đọc; câu hỏi dưới đây là bản nháp UNCONFIRMED.

# Paper 3, giai đoạn khám phá (E0–E1), 11/12/2026

## Thứ tự làm việc
Câu hỏi → quét khám phá trên hệ thống hiện có → hiện tượng → cơ chế → mới đến thiết kế (`tai-paper` SKILL.md, "Order of work"). Giai đoạn này **không đề xuất phương pháp, controller hay hệ thống nào**. Một lối thoát đơn giản không loại hiện tượng ở giai đoạn này; nó chỉ được xét khi chọn loại đóng góp.

## Câu hỏi ban đầu (UNCONFIRMED, chờ tác giả viết lại bằng lời của mình)
Ứng dụng edge tương tác qua mạng di động (AR/XR, video tương tác, điều khiển từ xa) mất QoS (trễ deadline, giảm FPS hoặc bitrate) ở đâu, khi nào và do thành phần nào (radio, mạng, GPU, đầu cuối)? Các mô hình độ trễ thường dùng để ra quyết định RAN–MEC có dự đoán và quyết định đúng những trường hợp đó không?

## Lane
| Lane | Agent | Nguồn | Máy | Đầu ra |
|---|---|---|---|---|
| D1 phía ứng dụng | Codex | SMEC (48 log), Wheels IMC23, RealTime Uplink 4G/5G, IMC22 Remote Piloting, Midband SIGCOMM24 | laptop, GCP nếu một bước > 20 phút | `D1/REPORT.md`, `PHENOMENA.csv` |
| D2 phía RAN | Codex | Domino PDC (4 cell), Domino DCI, CellReplay | laptop + GCP (giải nén 4,5 GB) | `D2/REPORT.md`, `PHENOMENA.csv` |
| D3 mô hình so với tham chiếu | Codex | Engine slot P3-math (M10_v23) + hàng đợi GPU hiệu chỉnh từ SMEC | GCP n2-highcpu-32, ≤ 24 worker | `D3/REPORT.md`, `PHENOMENA.csv` |
| G1 hiện tượng đã biết | Gemini Neon xhigh | Khảo sát 46 nguồn (L3), hồ sơ SMEC/QCON, 5 bài hệ thống | laptop, chỉ đọc | `G1/KNOWN.md` |

Code và dữ liệu thô ở `~/papers/r2/p3disc/<lane>/` (ngoài Git). Báo cáo ở thư mục này.

## Bài học SMR áp vào đây
1. So quyết định của mô hình đang được dùng với một tham chiếu tốt hơn, đo bằng regret của quyết định, không chỉ sai số dự đoán (D3).
2. Quét rộng có nguồn: Sobol nhiều chiều cộng lưới đầy đủ theo vài tỉ lệ không thứ nguyên. Hiện tượng SMR chỉ hiện ở một vùng con.
3. Giữ mọi vùng: có lợi, có hại, không đáng kể, chưa phân giải. Không loại theo kết quả.
4. Pilot regime nặng nhất trước. Seed tách theo vai trò.
5. Dữ liệu thật để tìm giới hạn của mô hình (SMR: tính dừng, tie, trace lặp).

## Sau khi các lane xong
1. Review độc lập mỗi lane (agent khác lane đó).
2. Claude kiểm số và gộp thành danh sách hiện tượng có nhãn: đã biết (theo G1) hay chưa xác nhận trong nguồn đã kiểm.
3. Báo cáo giai đoạn, tối đa 3 câu hỏi cho tác giả. Tác giả chọn hiện tượng để làm E2 (cơ chế).

## Ngân sách và dừng
- Mỗi lane Codex tối đa 5 giờ. VM n2-highcpu-32 bật trong lúc chạy, sau đó về `n2-custom-12-49152` TERMINATED.
- Codex hết lượt thì lane dừng, giữ file dở, báo tác giả. Claude không làm thay.
- "Không có tín hiệu" là một kết quả hợp lệ, báo kèm bản đồ phủ. Không mở rộng sang vùng tham số không có nguồn để tìm tín hiệu.
