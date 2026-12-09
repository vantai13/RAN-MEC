# Thẻ kiểm tiền đề R3A-c, tốc độ copy thay đổi theo từng lần (09/12/2026, 02:00, viết trước khi tính)

Người viết Claude (Codex hết credit). Tác giả chưa đọc. Đây là phép kiểm tiền đề, không xây phương pháp và không phải xác nhận.

## Câu hỏi
Tách headroom ở R3A-b cho thấy trong mô hình tất định, phần do thích nghi theo từng seed chỉ khoảng 0,57 frame (cận hindsight). Nếu tốc độ copy của backhaul thay đổi theo từng lần handover mà không biết trước, có mở ra chỗ cho phương pháp thích nghi không? Kết quả chỉ để tác giả chọn giữa các hướng ở ROUND_3, không tự mở hướng mới.

## Thiết lập
- Code `code_c/` là bản chép `code_b/`, chỉ khác `p3m/mobility.py`. Hệ số tốc độ copy mỗi episode là lognormal, trung bình 1, hệ số biến thiên cv, tất định theo seed. Mức cv 0,25 và 0,5 là **giả định** để sàng tiền đề, chưa lấy từ nguồn đo. Tốc độ bẩn trang (dirty rate) giữ nguyên, nên copy chậm thì vòng copy bẩn dài hơn.
- Cell là 25 loss cell vùng copy dài ở W200 như R3A-b. Test là 191 cặp (cell, seed) đã dùng ở R3A-b, seed 38200 tới 38209 (đã thấy ở mức tất định). Train là 10 seed 18000 tới 18009 của mỗi cell.
- Menu tĩnh gồm h thuộc {0, 20, …, 320} ms sau anchor và luật commit {now, r1, r2, r3} như `analysis/decompose_headroom.py`. Các luật r1 tới r3 vốn đã phản ứng với tiến độ copy (commit khi xong vòng k), nên "tĩnh" ở đây nghĩa là tham số cố định, luật vẫn nhân quả theo copy.
- A_train là lựa chọn menu tốt nhất theo tổng frame đạt trên train của từng cell (hòa thì chọn h nhỏ hơn, rồi theo thứ tự now, r1, r2, r3). B là lựa chọn tĩnh tốt nhất theo test (hindsight). C là lựa chọn tốt nhất theo từng seed (hindsight). Chỉ tính frame đạt ở W200, bỏ qua đối thủ.
- Chạy cv 0, 0,25, 0,5 trên cùng code. Hàng cv 0 phải tái lập B và C của R3A-b trên 25 cell (kiểm tính đúng).

## Luật đọc
- Tiền đề GO cho hướng mô hình hóa backhaul ngẫu nhiên nếu ở cv 0,5 cả hai điều sau đúng. Thứ nhất, C trừ A_train ít nhất 1 frame ở ít nhất 9/25 cell. Thứ hai, trung bình C trừ A_train ở cv 0,5 lớn hơn ở cv 0 ít nhất 0,5 frame, tức phần tăng đến từ biến thiên tốc độ copy.
- Ngược lại là NO-GO cho kênh này. GO chỉ là điều kiện cần, vì C là cận hindsight và phương pháp nhân quả chỉ lấy được một phần.

## Dự đoán (để có thể sai)
- Claude đoán C trừ A_train ở cv 0,5 tăng khoảng 0,5 tới 1 frame so với cv 0. Khả năng GO khoảng 35%. Lý do là ở 50 MB qua 1 Gb/s vòng copy đầu khoảng 400 ms, dài hơn giới hạn giữ 320 ms, nên khi copy nhanh hơn trung bình mới có lợi khi handover sớm. Luật commit theo vòng copy đã tự thích nghi một phần.
- Hàng cv 0 tái lập B 71,39 và C 71,96 đúng tới 0,01.

## DEVIATION 01 (02:07, trước khi đọc bất kỳ dòng kết quả cv nào)
- Lượt GCP đầu (02:02) dừng ở cv 0,5 lúc 02:05 với lỗi `Mobility trajectory does not cover the full cohort and drain`. Quỹ đạo vô tuyến chỉ phủ 1.500 ms sau anchor. Khi copy chậm, cận "commit sớm phải đóng băng toàn bộ state" kéo mốc cuối ra ngoài quỹ đạo. Không thể kéo dài quỹ đạo mà giữ nguyên mô hình tất định, vì các mẫu fading được rút theo độ dài quỹ đạo.
- Sửa bằng sàn hệ số 0,72 (`COPY_FACTOR_FLOOR` trong `code_c/p3m/mobility.py`). Đã kiểm trên cả 25 cell với 10 seed train và 10 seed test rằng hệ số 0,72 không gây lỗi (cell khó nhất cần ít nhất 0,70). Ở cv 0 không có gì đổi.
- Hệ quả. Phân phối là lognormal bị chặn dưới. Theo tính toán của Claude, khoảng 11% episode ở cv 0,25 và khoảng 32% ở cv 0,5 nằm ở sàn, nên cv hiệu dụng nhỏ hơn danh nghĩa và trung bình hơi lớn hơn 1. Bảng tóm tắt in trung bình, cv hiệu dụng và tỷ lệ ở sàn. Luật đọc và ngưỡng giữ nguyên.
- Lượt đầu ở cv 0 không bị ảnh hưởng và được dùng nguyên. Output cv 0,25 và 0,5 của lượt đầu giữ lại với tên cũ, không dùng để đọc. Lượt chạy lại ghi ra `menu_cv*_floor.jsonl`.
