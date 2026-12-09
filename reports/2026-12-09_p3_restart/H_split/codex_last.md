Đã hoàn thành H_SPLIT trên raw pilot V4. T khớp **504/504 dòng của runner** trên 7 cell, gồm W100, W200 và từng nhánh. Đối chiếu độc lập từ raw khớp **20/20 dòng W200 có trọng số**.

### Phân rã W200

T–O là tổng số frame đúng hạn có trọng số. Bốn cột chênh lệch tính bằng **frame/HO**. S, E và B dùng cùng 144 cấu hình L0–L5.

| Miền | HO | Frame offered | T → S → E → B → O copy | Cận O | S−T | E−S | B−E | O−B |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| CarMap chính | 6 | 441 | 302,083 → 303,083 → 308,793 → 309,361 → 309,787 | 309,858 | 0,166667 | 0,951667 | 0,094667 | 0,071000 |
| Sensitivity toàn bộ | 8 | 602 | 503,384 → 503,384 → 510,181 → 510,546 → 515,716 | 530,000 | 0,000000 | 0,849625 | 0,045625 | 0,646250 |
| Sensitivity riêng CarMap | 4 | 334 | 290,651 → 290,651 → 293,296 → 293,509 → 294,716 | 308,000 | 0,000000 | 0,661250 | 0,053250 | 0,301750 |

Ở CarMap chính, **E−S chiếm 5,710/7,704 frame, tương đương 74,1%** khoảng cách đến điểm oracle khả thi. Đây là mức chọn cấu hình hồi cứu theo episode. Pilot có hai seed, lead và thứ tự hint/A3 theo radio tham chiếu giống nhau ở cả 14 episode, còn raw thiếu RSRP/SINR tại hint. Hiệu quả của policy nhân quả và kết quả trên decision run vẫn chưa được xác nhận.

Oracle mở rộng cho cùng điểm khả thi và cận với oracle copy trong pilot. Khi mở tập S/E/B lên 192 cấu hình của runner, phần O−B ở sensitivity toàn bộ giảm từ **0,646250** xuống **0,601875 frame/HO**, do L1-ew tăng điểm ở cell EMP.

### Lệnh đã chạy và kết quả lưu

```bash
python3 -B split.py ../ladder/pilot_v4/replay/raw --verify-only
python3 -B split.py ../ladder/pilot_v4/replay/raw --output pilot_v4
```

Cả hai lệnh đều **PASS**. Phép thử cố ý sửa điểm runner trả mã thoát `1` và không xuất CSV. Phép thử đầu vào raw-only với nhãn `test` cũng đạt.

- Bàn giao [split.py](split.py) và [REPORT.md](REPORT.md).
- Số liệu [phân rã từng cell và nhánh](pilot_v4/decomposition.csv), [T/S theo arm](pilot_v4/static_by_arm.csv), [điểm từng episode](pilot_v4/episodes.csv) và [bảng đặc trưng E](pilot_v4/e_features.csv).
- Kiểm chứng [log đối chiếu T](verify_t.log), [log chạy](split.log), [log phép kiểm](checks.log) và [lưới cấu hình pilot](../ladder/pilot_v4/replay/grid.csv).