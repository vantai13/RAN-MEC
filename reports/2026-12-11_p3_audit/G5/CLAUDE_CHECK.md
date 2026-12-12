# Claude kiểm G5 (Gemini Neon, tài khoản 1, xong 17:06:38 ngày 11/12/2026)

Kiểm lúc 17:10, so với file đầu vào trong `~/papers/r2/p3audit/G5_ws/in/` (bản sao báo cáo gốc) và PDF SMEC.

| Ý của G5 | Nguồn đã mở | Nhãn |
|---|---|---|
| SMEC Dallas-Busy +40,8 pp; nhẹ (Nanjing) +0,67 pp, CI [−2,87; +3,49] | `R_1111_discovery.md:72` | KHỚP |
| E2E p95 91→239 ms | `R_0812_deep_read.md:85` | KHỚP |
| 8.861/9.012 frame trễ, chuỗi 737 | `R_1111_discovery.md:42,71` (1 phiên) | KHỚP; G5 không nói "1 phiên" |
| H-JB trung vị 369–412 ms, cell 100 MHz gần trống, jitter P95 ≈ 6 ms | `R_1012_rediscovery.md:26` | KHỚP |
| RTT 5G cơ sở P95 20,9 ms | `R_1012_gate0.md:28` (37,6 ms khi có tải nền) | KHỚP |
| H-AMP 24,97×; FDD 44/283, 49/474; TDD 0/130, 4/444 | `R_1012_rediscovery.md:25`, `R_1111_discovery.md:75` | KHỚP; ngưỡng 30 s là post hoc (G5 không nói) |
| SMEC: 7% (Dallas), 20% (Nanjing) yêu cầu vượt SLO lúc 2 giờ sáng, mạng ít hoạt động | PDF SMEC (`~/papers/r2/prior/nsdi26-zhang-xiao-SMEC.pdf`), §2.2 đoạn "Results" (pdftotext dòng 127–133): "even without compute resource contention … 7%, 20% and 47% … during low network activity periods (measured at 2am)" | KHỚP. Đây là **phản ví dụ một phần** cho nhận định "chỉ có tác động khi nghẽn": miss tồn tại cả lúc mạng vắng. SMEC chưa tách nguyên nhân của phần này trong câu đó |
| "Weak-signal hovering around 8 Mbps" | `R_1113_transient.md:37` ("dao động quanh tốc độ ứng dụng") | KHỚP về ý |

Chưa kiểm (chỉ dùng làm đầu mối, không đưa vào kết luận):
- Opensignal 99,1–99,6% availability (G5 tự ghi "unchecked");
- Alibaba PAI GPU 25–50%, ~4% (G5 tự ghi "unchecked");
- Hassan SIGCOMM 2022 §5.1 khoảng cách handover 0,4 / 0,13 / 0,35 km (chưa mở PDF lượt này).

Đánh giá: 8/8 số mẫu khớp nguồn. Hai chỗ G5 bỏ điều kiện (1 phiên; ngưỡng post hoc). Kết luận "Partly supported" của G5 là ý kiến một agent, chờ A1 (Codex, kiểm từ dữ liệu) để so.
