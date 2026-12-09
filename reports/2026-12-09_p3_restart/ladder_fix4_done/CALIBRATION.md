# Hiệu chuẩn L_FIX

Codex, 09/12/2026, theo brief L_FIX. Tác giả phụ trách Doan Van Tai.

## Giao thức ghi trước khi fit

Fit CarMap trên ba hàng Table 4 và EMP độc lập trên ba hàng Table 5. Giữ toàn bộ Fig. 13 ngoài fit. Mỗi họ có hai đường riêng, cold và BlockingSync. Từng đường có overhead cố định không âm và chi phí xử lý trên mỗi MB không âm, ngoài serialization 8 ms/MB ở 1 Gb/s. Fit bằng least squares có ràng buộc không âm. Cold và CarMap dùng phần dư tương đối so với từng ô quan sát. EMP BlockingSync dùng phần dư tuyệt đối tính theo ms vì giá trị 0,04 ms gần sàn và chia riêng cho ô này sẽ lấn át hai ô còn lại. Điểm kiểm vẫn là ±10% từng ô, gồm 0,04 ms. Chỉ cần một ô của một họ trượt, cả họ chuyển sang sensitivity. Fig. 13 kiểm ở 20%, 60% và 100% với ngưỡng mô tả ±10% cho tỷ số. SimApp luôn gắn nhãn ngoại suy ngoài Redis và chuyển sensitivity nếu trượt. Không dùng bất cứ giá trị Fig. 13 nào để đổi tham số sau khi xem kết quả.

Chuẩn CarMap dùng 100 ms lead và trung bình hỗn hợp 97/100 đúng cùng 3/100 fallback cold. Dùng 82,4 ms ở Table 4. Văn bản §6.4.1 in 82,3 ms. EMP dùng 100 ms và hint đúng làm giả định có lợi cho mô hình. §6.4.2 không nêu lead hay phần đúng riêng của Table 5, và §6.4 gắn default với cửa sổ 100 ms. Nếu lấy 3/100 fallback, chỉ riêng cold làm sàn trung bình khoảng 2,31 ms cho hàng 0,46 MB. [EdgeWarp, §6.3, §6.4.1, §6.4.2, Tables 4 và 5](https://doi.org/10.1145/3769102.3770610).

Tại lead, các key tổng hợp cỡ tối đa 1 kB được xếp theo tốc độ cập nhật tăng dần. Background lấy snapshot một lượt theo thứ tự đó, có chi phí xử lý 12 ms/MB ngoài serialization, xấp xỉ goodput đã dùng ở pilot v1 và bằng 50 MB/s tại 1 Gb/s. Key hoàn tất được tính từ lúc truyền xong, còn tuổi snapshot được tính từ lúc bắt đầu key. Key chưa tới hoặc gửi dở phải gửi trọn tại HO. Với key đã nhận, tính xác suất dirty theo Poisson độc lập bằng 1 − exp(−rate × tuổi snapshot). Cộng byte kỳ vọng của các key dirty và byte chắc chắn chưa nhận để tạo residual. Background dừng ở HO và byte truyền dở vẫn tính volume. Giả định lượt quét đơn và Poisson thay cho dữ liệu timestamp từng key. §4.4 mô tả thứ tự theo update rate, mốc last sync lấy trước khi truyền một key, và BlockingSync gửi key còn thiếu hoặc đã sửa. [EdgeWarp, §4.4, Figure 6 và Table 2](https://doi.org/10.1145/3769102.3770610).

Static có rate 0. Với dynamic, dùng giả định 20 cập nhật/s/key cho CarMap và 50 cho EMP. Chưa tìm thấy update rate theo key của ứng dụng thật trong §6.4.1 hoặc §6.4.2. Fig. 12 cho chu kỳ upload 1 s trong thí nghiệm CarMap. Chu kỳ này đo frame upload. Table 5 thay số frame mỗi xe giữ tại server, chưa cho lịch ghi. SimApp dùng 50 cập nhật/s/key theo §6.5.2. Dùng đường cold và BlockingSync từ fit CarMap để dự báo SimApp tại 1 Gb/s, lead giả định 100 ms, hint đúng. Redis so với Memcached, pha cập nhật, số key và throughput background đều là nguồn sai khác có thể có. [EdgeWarp, §6.4, Fig. 12 và §6.5.2](https://doi.org/10.1145/3769102.3770610).

Arm L2, L3, REF và menu generic dùng cùng cold theo họ ứng dụng. Giữ dirty rate aggregate 50 × dynamic MB/s của mô hình iterative copy v1 để hạn chế số yếu tố đổi giữa hai pilot. Đường EdgeWarp dùng tiến trình key riêng. 1 MB là 10^6 byte. Đổi sang slot 0,5 ms bằng làm tròn lên chỉ khi replay.

## Kết quả trên GCP

Phần giao thức ở trên khớp byte với bản lưu trên GCP trước khi xuất CSV hiệu chuẩn. [Giao thức trước fit](pilot_v2/calibration_protocol_pre_fit.md).

| Họ và nguồn | MB | Dynamic | Cold gốc → mô hình, ms | Sai số cold | EdgeWarp gốc → mô hình, ms | Sai số EdgeWarp | Số ô trong ±10% |
|---|---:|---:|---:|---:|---:|---:|---:|
| CarMap, Table 4, fit | 2,30 | 4,1% | 82,40 → 82,60 | 0,24% | 6,80 → 6,81 | 0,11% | 2/2 |
| CarMap, Table 4, fit | 4,30 | 47,1% | 134,20 → 132,70 | 1,12% | 45,50 → 44,55 | 2,08% | 2/2 |
| CarMap, Table 4, fit | 5,40 | 57,3% | 158,90 → 160,26 | 0,85% | 62,80 → 63,99 | 1,90% | 2/2 |
| EMP, Table 5, fit | 0,46 | 100% | 77 → 72,55 | 5,78% | 0,04 → 21,62 | 53.954% | 1/2 |
| EMP, Table 5, fit | 0,71 | 100% | 89 → 101,13 | 13,63% | 28 → 33,33 | 19,04% | 0/2 |
| EMP, Table 5, fit | 0,95 | 100% | 145 → 128,57 | 11,33% | 59 → 44,53 | 24,52% | 0/2 |

Mỗi sai số dùng giá trị gốc của cùng ô làm mẫu số. Nhóm CarMap đạt 6/6 ô sau fit. Cold có overhead 24,985 ms và xử lý 17,050 ms/MB ngoài link. BlockingSync có 1,892 ms và 32,896 ms/MB. EMP đạt 1/6 ô. Cold có 19,964 ms và 106,322 ms/MB. BlockingSync có 0 ms và 39,409 ms/MB. [Bảng và log hiệu chuẩn](pilot_v2/calibration.csv) · [Tham số fit](pilot_v2/calibration.log) · [EdgeWarp §6.4.1–6.4.2, Tables 4 và 5](https://doi.org/10.1145/3769102.3770610).

Cold EMP tuyến tính không thể đạt cả ba hàng trong biên này. Interpolation của cận dưới 69,3 và 130,5 ms tại 0,46 và 0,95 MB cho ít nhất 100,52 ms tại 0,71 MB. Cận trên ở hàng giữa là 97,90 ms. Với một lượt background và 50 cập nhật/s, hàng EMP 0,46 MB còn khoảng 0,456 MB tại HO. Chỉ serialization 1 Gb/s của residual này đã cần khoảng 3,65 ms, cao hơn 0,04 ms của §6.4.2 Table 5. Sàn nguồn 0,04 ms tương đương tối đa 0,005 MB tại link này nếu overhead bằng 0. Muốn tái lập số đo cần dữ liệu về lịch cập nhật và thời điểm key được đồng bộ lại gần HO, cùng đường xử lý cold theo cấu hình số frame của EMP. Chuyển EMP sang `emp_model_sensitivity`. [EdgeWarp §4.4 và §6.4.2 Table 5](https://doi.org/10.1145/3769102.3770610).

| SimApp 3 MB, Fig. 13 | Cold/EdgeWarp gốc, ms đọc từ trục log | Tỷ số gốc | Cold/EdgeWarp dự báo, ms | Tỷ số dự báo | Sai số tỷ số |
|---|---:|---:|---:|---:|---:|
| 20% dynamic | ≈91/31 | 2,9×, văn bản | 100,14/23,93 | 4,18× | +44,3% |
| 60% dynamic | ≈90/39 | ≈2,31×, hình | 100,14/70,89 | 1,41× | −38,8% |
| 100% dynamic | ≈89/53 | 1,7×, văn bản | 100,14/119,32 | 0,84× | −50,6% |

Mẫu số sai số là tỷ số gốc từng hàng. Dùng đường fit CarMap và giá trị kỳ vọng residual làm dự báo điểm để đối chiếu median nguồn. Đây là 0/3 tỷ số trong ±10% trên tập giữ ngoài fit. Hướng sai thay đổi theo tỷ phần dynamic. Khi dynamic thấp, lượt quét hoàn thành hết static nên dự báo blocking quá thấp. Khi dynamic cao, snapshot cũ cộng đường BlockingSync Redis đã fit có thời gian trên MB lớn hơn cold làm dự báo blocking quá cao. Fig. 13 dùng modified Memcached, còn Table 4 dùng modified Redis. Cả ba profile SimApp vào `sim_model_sensitivity` và không đổi tham số. Nguồn không cho bảng median số tuyệt đối. Các số ms dùng đọc vạch median theo trục log từ bản render trang PDF 12. [Bản render](pilot_v2/source/edgewarp-12.png) · [EdgeWarp §6.5.2, Fig. 13 và đoạn tiếp theo ở trang PDF 13](https://doi.org/10.1145/3769102.3770610).
