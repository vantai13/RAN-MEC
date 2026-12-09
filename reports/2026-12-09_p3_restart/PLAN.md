# Paper 3 làm lại từ đầu · Kế hoạch (09/12/2026)

Claude soạn theo yêu cầu của tác giả ngày 09/12/2026: "hướng duy nhất là bắt đầu lại từ đầu là cái hướng tốt tính từ từ đầu tới mang tính khả thi hiệu quả, có tiềm năng (chớ không phải là hướng có kết quả tốt nhất), rồi cái baseline từ dễ tới cái mới nhất (có thể cái gần đây nhất nếu có) rồi so với oracle, các baseline này công bằng có ngày khác hay paper khác đã dùng ... hãy thực hiện lại cho tôi đi".

Tác giả ủy quyền cho AI chọn hướng theo tiêu chí trên. Mọi lựa chọn trong thư mục này là AI chọn theo ủy quyền, tác giả có thể đổi.

## Nguyên tắc mới (thay cho cách làm của loop 08/12)
1. Một hướng duy nhất. Gặp kết quả yếu thì tìm nguyên nhân ở phương pháp, mô hình, baseline hay pipeline, rồi sửa hoặc thêm thành phần. Không loại rồi mở hướng mới.
2. Baseline là phương pháp đã công bố hoặc cơ chế chuẩn, xếp từ đơn giản tới mới nhất. Mỗi baseline ghi nguồn, trạng thái xuất bản đã kiểm, và các paper khác đã dùng nó làm baseline. Cấu hình tĩnh tune theo từng cell chỉ là tham chiếu và ablation, không phải ngưỡng để loại.
3. Thước đo ba tầng. So với cách làm chuẩn và phương pháp đã công bố thì phải hơn rõ. So với tham chiếu tĩnh tune theo cell thì ngang bằng trong khoảng ±0,5 frame là chấp nhận được nếu có lợi thế khác đo được. Oracle là cận trên. Thước cụ thể sẽ ghi trong thẻ trước khi chạy, tác giả có thể sửa.
4. Mô hình phải chứa đúng loại bất định mà phương pháp khai thác, với phân phối lấy từ nguồn đo. Pipeline kiểm trước khi đọc kết quả gồm dòng "baseline tốt nhất theo test", mọi chi phí tính cho mọi arm, oracle thắng mọi chính sách đơn giản, chấm lại độc lập.

Ghi chú xung đột. Skill tai-paper (`09_method_loop.md`, `03_experiments.md`) đặt mức TỐT là hơn baseline mạnh nhất 20 tới 30%. Yêu cầu ngày 09/12 của tác giả mới hơn, nên thư mục này theo nguyên tắc 3 ở trên. Skill chưa sửa.

## Các pha
| Pha | Nội dung | Ai làm | Đầu ra |
|---|---|---|---|
| 1 | Chấm lại các hướng ứng viên theo bộ tiêu chí cố định, ba agent độc lập | Claude (khóa trước), Codex D, Gemini D | `CLAUDE_VIEW.md`, `D_codex/`, `D_gemini/`, `DIRECTION.md` |
| 2 | Thang baseline cho hướng đã chọn, từ đơn giản tới mới nhất, có nguồn và danh sách paper đã dùng | Codex (tra cứu), Claude kiểm | `BASELINES.md` |
| 3 | Sửa mô hình và pipeline, cài baseline và oracle, chạy và tách headroom | Codex code và chạy, GCP nếu trên 20 phút, Claude kiểm | `ladder/` |
| 4 | Báo cáo giai đoạn, review độc lập, chờ tác giả trước khi thiết kế phương pháp | Claude, Gemini hoặc Codex review | `REPORT_STAGE1.md` |

Pha 4 dừng trước khi thiết kế phương pháp, vì phương pháp phải xuất phát từ chỗ baseline mới nhất còn cách oracle và nguyên nhân của khoảng cách đó.

## Bộ tiêu chí chọn hướng (thang 1 tới 5, mỗi ô phải có bằng chứng)
| Mã | Tiêu chí | 1 | 5 |
|---|---|---|---|
| K1 | Độ lớn vấn đề ở tham số thực tế có nguồn | Dưới 1% chỉ số người dùng thấy, hoặc chưa đo | Trên 10 điểm SLO hoặc trên 10% frame |
| K2 | Tần suất xảy ra trong triển khai thực tế | Hiếm | Liên tục |
| K3 | Khả thi trong khoảng hai tuần (mô hình, tham số có nguồn, dữ liệu, compute) | Thiếu dữ liệu hoặc mô hình cốt lõi | Có sẵn mô hình và nguồn |
| K4 | Có thang baseline (chuẩn, phương pháp công bố 2021 tới 2026 cài được, oracle định nghĩa được) | Không có phương pháp công bố cài được | Nhiều phương pháp, mô tả đủ chi tiết |
| K5 | Chỗ cho phương pháp (khoảng cách giữa baseline mới nhất và oracle, có bất định lúc chạy mà cấu hình tĩnh không bắt được) | Baseline mới nhất đã sát oracle | Còn khoảng cách rõ, có bất định thật |
| K6 | Tiềm năng và xu hướng (số bài 2022 tới 2026 ở venue tốt, vấn đề mở được nêu) | Ít ai làm | Nhiều bài mới, vấn đề mở được nêu rõ |
| K7 | Rủi ro prior, chấm ngược | Prior đã phủ | Prior gần nhất để lại chỗ rõ |

Hướng có K3 hoặc K5 bằng 1 bị đánh dấu đỏ dù tổng cao.
