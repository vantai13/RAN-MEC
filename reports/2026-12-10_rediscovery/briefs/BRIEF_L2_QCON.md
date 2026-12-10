**Người soạn** Claude, 10/12/2026. Lane L2. Thư mục output `~/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L2_qcon/`. Đọc `briefs/BRIEF_COMMON.md` trước.

# L2. Hồ sơ sâu về QCON (NSDI 2026)

## Đầu vào có sẵn
- Bài: `~/papers/r2/sysrules/_src/P2_QCON_NSDI26.pdf` và `.txt`.
- Bài nền tảng nó dùng: EdgeRIC `~/papers/r2/sysrules/_src/P4_EdgeRIC_NSDI24.pdf`.
- Tìm repo mã nguồn, dữ liệu đo và trace của QCON nếu có công khai. Tải vào `~/papers/r2/rediscovery/qcon/` (thư mục rỗng mới).

## Việc phải làm
1. **Sáu bài học**, mỗi mục có locator trang.
   - (a) Kiến trúc và luồng dữ liệu. Đường đi của một frame video từ ứng dụng qua RLC, MAC, scheduler, kết nối kép (nếu có), tới bên nhận. µApp chạy ở đâu, đọc gì, ghi gì, thang thời gian. Ai sở hữu thành phần nào, cái gì không được sửa.
   - (b) Động lực và đo đạc. Thất bại nào ở người dùng được đo (FPS, freeze, đuôi), đo trên mạng thương mại nào, khi nào (lái xe, cell bận), bao nhiêu, theo phân vị nào, kéo dài hay lặp bao lâu.
   - (c) Nguyên nhân gốc. Bằng chứng nào tách được nguyên nhân ở tầng RLC/MAC so với tầng ứng dụng hay điều khiển tắc nghẽn.
   - (d) Thiết kế. Thành phần nào trả lời nguyên nhân nào.
   - (e) Thực nghiệm. Testbed, số UE, trace, baseline và cách chỉnh, chỉ số, ablation.
   - (f) Vấn đề còn lại. Phần đuôi còn lại sau QCON, tác giả quy cho gì, những gì phần thảo luận tự nêu là chưa giải.
2. **Bảng giả định.** Mọi giả định của QCON (ví dụ quyền truy cập RAN qua RIC hoặc µApp, kết nối kép LTE và NR, nhận diện frame, một ứng dụng hay nhiều, tải nền, di động). Với mỗi giả định ghi locator, rồi tìm bằng chứng cho biết nó có giữ trong triển khai thương mại không. Không có bằng chứng thì ghi "chưa kiểm được".
3. **Tái lập một kết quả có ý nghĩa** nếu có dữ liệu công khai. Nếu không có dữ liệu thì ghi rõ và thay bằng việc đối chiếu các con số động lực của QCON với ít nhất hai nguồn đo độc lập khác (tìm bài đo WebRTC hoặc video thời gian thực trên 5G khi di động), có locator.
4. **So với SMEC.** Đọc `~/papers/r2/sysrules/_src/P1_SMEC_NSDI26.pdf`. Hai hệ thống cùng dùng thông tin lớp ứng dụng ở RAN nhưng khác chỗ nào (tầng can thiệp, thông tin trao đổi, loại thất bại, loại ứng dụng, giả định sở hữu). Một bảng, mỗi ô có locator.
5. **Trích dẫn xuôi.** Mọi bài trích QCON (và bản arXiv trước đó nếu có). Mỗi bài một dòng nói nó làm gì liên quan và có gỡ giả định nào ở mục 2 không.

## Cấu trúc REPORT.md
Mục 1 tóm tắt 10 dòng. Mục 2 sáu bài học. Mục 3 bảng giả định. Mục 4 tái lập hoặc đối chiếu. Mục 5 so với SMEC. Mục 6 trích dẫn xuôi. Mục 7 hạn chế.
