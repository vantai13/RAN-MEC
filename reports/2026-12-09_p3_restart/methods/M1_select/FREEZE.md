# M1_SELECT · Định nghĩa đề xuất giữ cố định

Doan Van Tai phụ trách nghiên cứu. Codex triển khai theo brief M1_SELECT ngày 09/12/2026. Đề xuất giữ luật median một biến để tái lập và kiểm trên panel lớn. Trên CarMap chính, luật và guard có cùng điểm train CV. Luật có ít điều kiện hơn. Kết quả pilot EMP trùng cấu hình tĩnh cùng radio. Chưa có cơ sở dùng selector này để tuyên bố cải thiện trên CarMap hay dùng chế độ chuyển giao để tuyên bố ngang T.

## Trước episode

1. Xếp 144 cấu hình L0–L5 trên 10 seed train 18000–18009 của cell. Thứ tự là tổng protected frame W200 có trọng số Fig. 9, tổng rival frame W200 có cùng trọng số, rồi thứ tự grid ladder. Dùng trọng số đúng 929/1.000 với driving, 924/1.000 với miscellaneous và 977/1.000 với train. Lấy cấu hình T cùng radio r.
2. Giữ r suốt episode. Menu cho phép L0–L5, L1-ew và REF ready tại r khi lưới có cấu hình đó. Có 14 cấu hình tại tám cặp radio chung và bốn cấu hình tại 16 cặp còn lại. REF first với giữ 80 ms và REF anchor timer đổi lịch HO nên nằm ngoài menu. O mở rộng trên pilot bao phủ toàn bộ menu.
3. Trong cùng cell, chọn một biến từ A3 margin, serving SINR hoặc target SINR trừ serving SINR. Chọn support tối thiểu 2 hoặc 3 seed mỗi phía. Chấm sáu tổ hợp bằng leave-one-seed-out trên tập fit. Mỗi fold chọn lại T, radio r và median trên phần fit của fold. Chọn theo tổng protected W200, rồi tổng rival W200 có trọng số, rồi thứ tự ba biến và support 2 trước 3. Fit lại từ đủ 10 seed. Với mỗi bucket, ước lượng trung bình lợi thế so với T của mỗi cấu hình. Thắng theo kỳ vọng protected. T được ưu tiên nếu đồng hạng protected. Các trường hợp đồng hạng còn lại lấy kỳ vọng rival rồi thứ tự grid. Giữ nguyên một cấu hình đã chọn để chấm W100 và W200.

## Khi có hint hoặc HO

Chọn tại hint phát theo clock L0 của r. Khi HO xảy ra trước hint hoặc hint vắng, chọn tại HO với snapshot cùng timestamp nếu có. Luật median lấy bucket thấp khi đặc trưng nhỏ hơn hoặc bằng median train và bucket cao khi lớn hơn. Thiếu đặc trưng hoặc thiếu support ở bất cứ bucket nào thì dùng T. Cơ chế bắt đầu theo lịch chuẩn của arm đã chọn. Các arm dùng hint có thể xử lý đúng hoặc sai khi HO tiết lộ đích. Một lựa chọn arm tại hint dùng chung cho hai nhánh.

Các trường khả dụng là RSRP và SINR của serving site và neighbor được giám sát, A3 margin, thời gian kể từ khi vào A3 còn hiệu lực, lead danh định lúc nhận hint, queue bytes trước enqueue, sự kiện HO và cờ RLF nếu đã đến HO. Thông tin profile, state, dirty rate, môi trường, speed, link, X, overhead và rivals có trước episode. Luật đã giữ chỉ dùng biến chọn trên train. Lead thực, nhãn RLF tương lai, đích thực tiết lộ về sau và snapshot A3 đến sau mốc quyết định nằm ngoài đầu vào. Các hướng suy luận dùng Fig. 9 là kỳ vọng theo mô hình hai nhánh của ladder.

## Fit trên pilot v5b

Cả bảy cell chọn A3 margin, support 2 và có 5/10 seed mỗi phía. Median dưới đây tính theo dB. Mỗi ô lựa chọn dùng cho cả hai nhánh.

| Cell | T và radio r | Median (dB) | Bucket thấp | Bucket cao |
|---|---|---:|---|---|
| CarMap 2,3 MB | `L4:4/0` | −6,342665082 | L4 | L4 |
| CarMap 4,3 MB | `L4:3/0` | −1,015909386 | L4 | L4 |
| CarMap 5,4 MB | `L4:3/0` | −2,621807941 | L4 | L4 |
| CarMap link 10 Gb/s | `L5:3/0/10` | −2,621807941 | L5 10× | L5 10× |
| CarMap radio stress | `L4:3/0` | −2,621807941 | L4 | L4 |
| EMP 0,46 MB | `L4:3/0` | −1,509175749 | L1-ew | L1-ew |
| SimApp 100% | `L5:3/0/10` | −0,613394438 | L5 10× | L5 10× |

[Luật chọn và hyperparameters](code/m1_selectors.py) · [Menu và snapshot](code/m1_data.py) · [Điểm train CV theo cấu hình](artifacts/pilot_v5b_frozen/hyperparameters.csv)

## Lệnh chấm từ raw

Từ thư mục job, đặt `M1_PYTHON` tới Python venv M10, `M1_TRAIN_RAW` tới raw train hoặc raw pilot v5b, `M1_EVAL_RAW` tới raw chấm riêng, `M1_CELL_LIST` tới manifest CSV hoặc danh sách ID và `M1_OUTPUT` tới thư mục kết quả mới. Khi raw train và raw chấm cùng thư mục, truyền đường dẫn đó một lần. Đặt mảng Bash `m1_seeds` bằng seed được phép chấm. Chế độ confirmation chỉ dành cho lượt sau của Claude với raw được phép và cờ `--future-confirmation`. Lượt M1 này chỉ dùng train, pilot lưu sẵn và explore.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 nice -n 10 "$M1_PYTHON" -B code/m1_run.py --raw-dir "$M1_TRAIN_RAW" "$M1_EVAL_RAW" --cells "$M1_CELL_LIST" --evaluation-seeds "${m1_seeds[@]}" --frozen-method rule --output "$M1_OUTPUT"
```

Các dòng `within / M1_frozen` của `episodes.csv` và `scores.csv` là quyết định và điểm của luật. `hyperparameters.csv` ghi biến và support đã chọn từ train.
