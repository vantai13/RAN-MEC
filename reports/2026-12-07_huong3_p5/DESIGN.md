# P5 · Chứng nhận từ block service ở cùng byte và mức rủi ro

Người phụ trách **Doan Van Tai**, 07/12/2026. Đây là đánh giá P5 trong FIFO tổng hợp trên các episode mới, với cấp hiệu chỉnh và đánh giá lấy mẫu độc lập theo cùng quy luật. P4 đã đóng nhánh tối ưu cut cho codec cũ. Thiết kế này kiểm cách sử dụng thông tin block theo Eq. (13) của v04. Dự báo đặt trước là block+cap có thể thu hồi một phần thông tin thời gian của block-only, nhưng phải trả một record cho cap. So sánh với per-slot floor có thể đổi theo deadline.

## Môi trường và thông tin có sẵn

Giữ 48 slot arrival, 60 slot service, 1 ms/slot và ngưỡng trễ 5% của benchmark. Tái dùng trình sinh planning arrival bound, backlog và required count, lấy họ, tải, dư service và radius bằng PRNG riêng. Tập calibration 240 ca, evaluation 600 ca với các seed và chỉ số mới. Native service là planning floor cộng jitter nguyên từ −2 đến +1, trừ thêm hai gói trong một đoạn fade ngắn ở một phần ca, clip dưới ở 0. Hard cap là max của planning floor cộng một gói, hợp lệ theo quy luật sinh. Offset thật lấy từ trình sinh. Ngoài phần giao với 60 slot native, cả phép sinh và verifier dùng service bằng 0. Tất cả lựa chọn encoder dùng planning inputs trước khi đọc native service thực. Các nhãn dùng FIFO từng packet với cùng trace cho mọi nhánh.

## Mã và mức rủi ro

Hai header 20 byte tiếp tục mô tả boundary, clock set, count floor và backlog. Edge gửi một bucket và một đoạn peak trên 48 slot, tổng hai record 4 byte. RAN dùng hết phần ngân sách còn lại.

- Slot floor: chia DP theo planning slack rồi dùng min mỗi đoạn. Mỗi record 4 byte có endpoint và floor từng slot. Residual cấp episode là mức thiếu lớn nhất của floor so với native service ở mọi slot, chặn dưới ở 0.
- Block only: chia đều native timeline thành số block bằng số record RAN. Mỗi record 4 byte có endpoint và tổng reserve. Residual là mức thiếu tổng lớn nhất trên mọi block, chặn dưới ở 0.
- Block + cap: cùng kiểu block, dành thêm một record 4 byte để gửi cap áp dụng đồng nhất toàn cửa sổ, nên còn ít hơn một block ở cùng byte. Hiệu chỉnh các tổng block riêng. Với query I, cộng các giá trị max(0, g_W − h nhân số slot trong W nằm ngoài I) qua các block.
- Full realized service: dùng native capacity đã biết sau ca và offset thật, arrival contract full và backlog đầu. Đây là tham chiếu chẩn đoán không giới hạn byte.

Dùng split conformal rank ceil((240+1)*0.9)=217 cho từng arm và mức byte trước khi mở evaluation. Mỗi episode chỉ có một residual trong mỗi arm, vì vậy mức rủi ro mục tiêu 10% là sự kiện bất kỳ slot hay block nào vi phạm contract. Dưới exchangeability, bảo đảm là marginal theo calibration và episode mới cho từng arm riêng. Báo tần suất violation thực nghiệm kèm số nguyên, và đồng thời tách tỷ lệ duyệt sai trên ca noncompliant khỏi xác suất đồng thời duyệt sai. Robust verifier dùng toàn bộ tập clock offset của ca; không dùng offset thật, trừ full reference và phép chấm validity.

## Cách đọc

Điểm chính 64 byte, 8 ms. Quét 64/80/96/128 byte và deadline 4/8/12 ms, báo đủ arm. So số ca compliant được duyệt tại cùng byte và cùng target miscoverage, công bố violation thực nghiệm của từng arm. Khi vi phạm thực khác nhau, tránh đọc cơ học như cùng realized risk. Tính số ca được duyệt và contract hợp lệ trên cùng giao các episode nơi mọi arm hợp lệ. Ngưỡng 5 điểm phần trăm dùng để đọc mức vật chất, giữ riêng coverage, effect từ việc hy sinh một block cho cap, và số retained capacity. Chẩn đoán block+cap miễn phí với cùng boundaries của block-only quyết định liệu gain bị chặn bởi cấu trúc hay byte, chỉ là oracle về giao diện và báo riêng. Audits dùng định lý tightness interval cho disjoint blocks, kiểm exhaustive toy với các cap và total nhỏ, kiểm validity toàn bộ query của một tập cố định, đối chiếu FIFO từng packet và đánh số byte của từng arm. Kết quả tổng hợp chỉ áp dụng tại protected queue trong mô hình FIFO có capacity biết nghĩa, không thay thế phép đo LTE ở P6.
