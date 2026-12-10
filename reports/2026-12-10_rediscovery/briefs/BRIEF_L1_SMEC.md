**Người soạn** Claude, 10/12/2026. Lane L1. Thư mục output `~/brainstorm_idea/r2/reports/2026-12-10_rediscovery/L1_smec/`. Đọc `briefs/BRIEF_COMMON.md` trước.

# L1. Hồ sơ sâu về SMEC (NSDI 2026)

## Đầu vào có sẵn
- Bài: `~/papers/r2/sysrules/_src/P1_SMEC_NSDI26.pdf` và `.txt`.
- Repo artifact đã tải: `~/papers/r2/sys5/smec/` (README, `measurements/`, `visualization/`). Thêm bản ở `~/papers/r2/ranmec/smec_full/`.
- Phân tích log thương mại đã làm ngày 08/12, dùng lại, không làm lại: `~/brainstorm_idea/r2/reports/2026-12-08_ranmec_lever/A_smec/` (chỉ dùng `inventory.md`, `file_inventory.csv`, `decomposition.csv`, `join_audit.csv` và mục 1–2 của `REPORT.md`). Không chép các kết luận về chính sách ở mục khác.
- Mã nguồn công khai ở GitHub org `smec-project` (đọc qua web hoặc clone vào `~/papers/r2/rediscovery/smec/code/`, thư mục rỗng mới).

## Việc phải làm
1. **Sáu bài học**, mỗi mục có locator trang.
   - (a) Kiến trúc và luồng dữ liệu. Vẽ bằng chữ đường đi của một request từ ứng dụng trên UE qua RLC/MAC, BSR, scheduler gNB, core, edge server, GPU, rồi trở về. Thông tin nào đi qua ranh giới nào, ai sở hữu thành phần nào, cái gì không được sửa.
   - (b) Động lực và đo đạc. Thất bại nào ở người dùng được đo, đo ở đâu, bao nhiêu, theo phân vị nào, kéo dài hay lặp bao lâu.
   - (c) Nguyên nhân gốc. Bằng chứng nào tách được nguyên nhân (thí nghiệm có kiểm soát hay tương quan).
   - (d) Thiết kế. Từng thành phần trả lời nguyên nhân nào, thang thời gian của từng vòng điều khiển.
   - (e) Thực nghiệm. Testbed gì (srsRAN phiên bản, LTE hay 5G, SDR, số UE thật, GPU), workload, baseline và cách chỉnh, chỉ số, ablation.
   - (f) Vấn đề còn lại. Phần SLO còn trượt sau SMEC theo từng app và workload, tác giả quy nó cho nguyên nhân gì, và những gì §8 và các mục thảo luận tự nêu là chưa giải.
2. **Bảng giả định.** Liệt kê mọi giả định của SMEC (ví dụ hợp tác giữa nhà mạng và edge, nhận diện request từ BSR, một cell, UE đứng yên hay di động, kiểu chia GPU, số UE, loại ứng dụng, kênh, TDD, đơn vị thời gian). Với mỗi giả định ghi locator, rồi tìm bằng chứng (nguồn ngoài, chuẩn 3GPP hoặc O-RAN, đo thương mại) cho biết giả định đó có giữ trong triển khai thương mại không. Không có bằng chứng thì ghi "chưa kiểm được".
3. **Tái lập một kết quả có ý nghĩa** từ dữ liệu artifact. Chọn một số trong mục đo thương mại của bài (ví dụ tỉ lệ trượt SLO của AR ở cell bận, hoặc mức tăng trượt khi có tranh chấp GPU) và tính lại từ log bằng script riêng của bạn. Ghi số bài báo, số bạn tính, chênh lệch, và lý do chênh nếu có. Script để trong `L1_smec/code/`.
4. **Đuôi kéo dài trong log thương mại.** Từ log thương mại (không phải testbed), mô tả các đợt trượt SLO theo thời gian: đợt trượt kéo dài bao lâu, lặp bao thường xuyên, phân bố độ dài đợt, và phần trượt do mạng so với do compute theo `decomposition.csv`. Đây là phần mô tả dữ liệu, không suy ra cơ chế khi dữ liệu không đủ. Ghi rõ những trường dữ liệu bị thiếu (ví dụ không có BSR, PRB, cell ID).
5. **Khả năng tái lập trên máy không có SDR.** Mã của `smec-project` chạy được với srsRAN ZMQ hoặc emulator không. Cần phần cứng gì. Ghi theo tài liệu và mã, không chạy.
6. **Trích dẫn xuôi.** Tìm mọi bài trích SMEC (bản NSDI 2026 và mọi bản arXiv trước đó). Với mỗi bài, một dòng nói nó làm gì liên quan tới SMEC và có gỡ giả định nào ở mục 2 không.

## Cấu trúc REPORT.md
Mục 1 tóm tắt 10 dòng. Mục 2 sáu bài học. Mục 3 bảng giả định. Mục 4 tái lập. Mục 5 đợt trượt trong log thương mại. Mục 6 khả năng tái lập. Mục 7 trích dẫn xuôi. Mục 8 hạn chế của hồ sơ này.
