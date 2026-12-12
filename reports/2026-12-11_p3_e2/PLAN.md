**Người soạn:** Claude, 11/12/2026, theo ủy quyền của tác giả.
- Nguyên văn ủy quyền: "oke tôi giao cho bạn toàn quuyêfn, tiếp tục thực hiện đi" (trả lời báo cáo [vòng khám phá](../2026-12-11_p3_discovery/REPORT.md)).
- Tác giả chưa đọc kế hoạch này. Câu hỏi bên dưới là bản nháp UNCONFIRMED.
- Toàn quyền không gồm: đổi vùng (RAN–MEC), push, hoặc thay câu hỏi làm việc của tác giả.

# Paper 3, E2: hiện tượng thật hay do tham chiếu và thước đo? (11/12/2026)

## Vì sao làm bước này trước cơ chế
Khi chuẩn bị E2, Claude đọc lại engine R-slot và phát hiện hai điểm có thể tự tạo ra các hiện tượng M1, M2 và M5.

**1. Luật phát lại đường lên của R-slot** ([slot.cc](../../../../papers/r2/p3disc/D3c/slot.cc), `Direction::slot`):
- mỗi UE và mỗi chiều chỉ có một lần phát lại đang chờ, và UE bị chặn dữ liệu mới cho tới khi lần đó xong;
- lần phát lại giữ nguyên số PRB; nếu MCS lúc đó thấp hơn thì TB bị bỏ (`fail`);
- lần phát lại không thể lỗi lần nữa, và không có lần phát lại thứ hai.

R5 đã thấy: mất frame ở đường lên 23,6% ngay cả khi tải 0,3; khi bỏ giới hạn phát lại thì miss lại tăng vì nghẽn đầu hàng.

**2. Thước đo quality regret** ([D3/CHOICES.md](../2026-12-11_p3_discovery/D3/CHOICES.md) dòng 33):
- tham chiếu chọn mức có nhiều frame đúng hạn nhất, nên chất lượng cao không có giá trị gì;
- vì vậy "luôn chọn 4 Mbps" gần như luôn tối ưu theo thước đo này, trong khi M-common chọn mức cao nhất đạt deadline;
- hai bên đang tối ưu hai mục tiêu khác nhau.

Theo skill (`10_system_problem.md`, red flag "Frames even the bound cannot save"): phải tìm giả định nào tạo ra hiện tượng trước khi xây tiếp trên nó.

## Câu hỏi (nháp, UNCONFIRMED)
1. M1 (gate trung bình chọn sai mức AR khi UL gần tải), M2 (đổi chiều UL–GPU theo thời lượng) và M5 (miss cao ở tải thấp) có còn không, khi:
   - tham chiếu dùng HARQ chuẩn (nhiều process song song, tối đa 4 lần phát lại, phát lại thích nghi);
   - và GPU bỏ job quá hạn như các inference server thật?
2. Với thước đo theo SLO, tức chọn mức cao nhất mà miss ≤ q, M-common sai ở đâu? Một mô hình hàng đợi sách giáo khoa có thoát được lỗi đó không?
3. Hiện tượng nào đã có người báo cáo?

## Lane
| Lane | Agent | Việc | Máy |
|---|---|---|---|
| X1 | Codex | Sửa R-slot thành v2 (cờ HARQ, cờ GPU bỏ job quá hạn; tắt hết cờ thì phải ra đúng từng byte như D3c); chạy lại lưới D3c, hai ca đổi chiều với lát ρ_gpu, và Sobol 16 s nếu còn ngân sách | laptop ≤ 6 worker; GCP qua bắt tay `READY_GCP`/`GCP_UP` |
| X2 | Codex | Chấm lại trên dữ liệu đã lưu: (a) "luôn 4 Mbps" có tầm thường hóa quyết định không; (b) thước đo SLO; (c) lối thoát đơn giản (M/M/1 hoặc Kingman cho radio, kiểm theo trung bình và P95); sau đó chấm lại trên đầu ra X1 | laptop |
| K1 | Codex | Kiểm "đã biết" cho M1, M2, M3, R1–R4; thêm hai dữ kiện hiệu chỉnh: mất gói UL dư sau HARQ/RLC trên 5G thật, và cách inference server xử lý quá tải | laptop, mạng |
| G2 | Gemini Neon xhigh | Phản biện độc lập: hiện tượng nào là của hệ thống thật, của engine hay của thước đo; cách kiểm rẻ nhất. Không thấy dự báo của Claude | chỉ đọc |

Tối đa 3 Codex cùng lúc: X1, X2, K1. Sau đó review độc lập (R6 cho X1, R7 cho X2+K1), Claude kiểm, rồi báo cáo giai đoạn.

## Ngân sách và luật dừng
- **Ngân sách tính toán:**
  - X1: tối đa 40.000 CPU-s;
  - mỗi lane Codex: tối đa 5 giờ;
  - VM bật n2-highcpu-32 chỉ khi X1 tạo `READY_GCP`, sau đó về `n2-custom-12-49152` TERMINATED.
- **Nếu Codex hết lượt:** lane ghi PARTIAL rồi dừng. Claude không làm thay, mà báo tác giả.
- **Nếu không còn ứng viên nào** sau khi sửa tham chiếu và thước đo: đó là kết quả. Không mở rộng vùng tham số để cứu.
  - Bước kế tiếp theo skill (`01_problem.md`, pattern note): đổi nguồn bằng chứng (tự đo, hỏi thầy, trace thương mại).
  - Đổi vùng do tác giả quyết.
- Dự báo của Claude: [CLAUDE_FORECAST.md](CLAUDE_FORECAST.md), có sha256 trước khi giao việc.
