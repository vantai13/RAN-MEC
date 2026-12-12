# Tiếp tục P1 sau lượt dừng máy

**Người thực hiện** Doan Van Tai. Triển khai và phân tích có hỗ trợ của Codex.

Giữ nguyên khóa `CHOICES.md` và báo cáo gate. Trước lần chạy lại, lưu bốn CSV R3 cũ, mã R3 cũ và log ở `raw/r3_before_correction/` và `logs/r3_before_correction/`. Lưu bộ bảng chấm cũ tại `raw/pre_resume_scoring/`.

Sửa R3 sau khi đã xem kết quả cũ theo `CLAUDE_NOTE.md`. Bộ thu của Salsify lấy max(0, chênh timestamp nhận − source grace) trước EWMA α = 0,1. Bản đầu đưa cả mẫu âm vào EWMA, nên chênh đến dồn gói có thể triệt tiêu mẫu dương trước đó hoặc kích hoạt nhánh ngân sách vô hạn. Sửa đúng phép chặn mẫu, giữ cùng grace theo source, clock 1 ms, startup rung thấp, budget liên tục và lựa chọn rung theo brief. Ở upstream, bộ gửi thay 0 bằng 1 µs và chia nguyên. Bản replay giữ xấp xỉ đã công bố ở `IMPLEMENTATION.md` để kiểm riêng tác động của phép chặn. [Bộ thu, dòng 55–83 và 308–315](https://github.com/excamera/alfalfa/blob/23afb288d9ddd1ab35053232e0d9c5cded92f428/src/salsify/salsify-receiver.cc#L55-L83) · [Bộ gửi, dòng 160–169](https://github.com/excamera/alfalfa/blob/23afb288d9ddd1ab35053232e0d9c5cded92f428/src/salsify/salsify-sender.cc#L160-L169).

Chạy lại bốn ô primary của R3, xếp lại policy theo khóa và đối chiếu với lượt trước. Selection giống từng byte, giữ nguyên raw sensitivity và Part B. Tách thêm một lượt instrument R5 đếm epoch restart ở nơi xảy ra sự kiện, tái lập đủ bốn CSV R5 từng byte sau giải nén. Thêm chẩn đoán residual giữ cố định epoch ở cùng release rồi đổi riêng rung và backlog. Các chẩn đoán dùng quy tắc trong CHOICES và không tham gia chọn policy.

Phân loại hậu kiểm về priority inversion dùng ngưỡng urgency mặc định τ = 0,1 SLO của SMEC §5.3 để đếm lượt mobile burst được EDF nhận và chạy trước good job đang chờ với slack dự báo <10 ms. Giữ nguyên toàn bộ lịch và số đếm priority đã khóa. [SMEC §5.3, p. 1766](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=9)

## Tái lập

Từ thư mục mã P1, dùng các input đã kiểm SHA-256. Các lệnh run_a đọc lại tệp đã có, nên tái lập byte ở thư mục mới cần bắt đầu với thư mục raw trống của chính bản sao thử. Để chấm lại artifact hiện có, chạy analyze.py và verify.py bằng Python isolated mode.

```bash
bash build.sh
./test_t0
./test_p1 inputs/test.down.txt
python3 -I edge.py --test
python3 -I run_a.py primary --workers 4
python3 -I run_a.py cplus --workers 4
python3 -I run_a.py sensitivity --workers 4
python3 -I run_a.py residual --workers 4
python3 -I run_a.py r5-epochs --workers 4
python3 -I edge.py --workers 4
python3 -I analyze.py
python3 -I verify.py
python3 -I report_tables.py
```
