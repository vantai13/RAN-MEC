**Người thực hiện** Codex (job H_SPLIT, theo brief do Claude soạn). Tác giả chưa đọc.

# H_SPLIT · Phân rã khoảng cách đến oracle trong pilot V4

## Kết quả W200

Ở CarMap chính, T đạt **302,083/441** và oracle copy đạt **309,787/441** trên 6 handover (HO). Trong 7,704 frame chênh lệch, tuning tĩnh đóng góp 1,000 frame, chọn cấu hình theo episode đóng góp 5,710 frame, biết nhánh đóng góp 0,568 frame và mở rộng tập hành động đóng góp 0,426 frame. E đạt 308,793/441. Mức E−S bằng 74,1% khoảng cách đến điểm khả thi của oracle. Tỷ lệ này đo bằng hindsight trên hai seed pilot.

Sensitivity toàn bộ có 8 HO, gồm 4 CarMap, 2 EMP và 2 SimApp. E−S bằng 6,797/8 frame/HO, trong đó 4,152 frame đến từ SimApp 100%. Cận W200 của sensitivity cao hơn điểm oracle đã tìm 14,284 frame, gồm 13,213 frame ở radio stress, 1,000 ở SimApp và 0,071 ở link 10 Gb/s. Mô hình SimApp là cấu hình sensitivity theo phân vùng của runner. [Báo cáo pilot](../ladder/REPORT_MERGE.md) · [CSV phân rã](pilot_v4/decomposition.csv)

## Cách tính và đối chiếu

- **T** tái lập tuning từng arm trên W200 từ 10 seed train 18000–18009. Trên hai seed đánh giá 88100 và 88101, chọn arm tốt nhất trong L0–L5 đã tune cho từng cell và cửa sổ, chung cho hai nhánh. Bước chọn arm của T dùng điểm trên các seed đánh giá, đúng như runner. Xác nhận cấu hình đã tune, cấu hình thắng, số frame đạt, số offered và số HO trước khi công bố bảng phân rã.
- **S** chọn một cấu hình cố định theo điểm kỳ vọng trên các seed đánh giá của cell. CSV ghi S riêng cho từng arm và chung cho L0–L5. **E** chọn một cấu hình theo điểm kỳ vọng cho mỗi episode, dùng cấu hình đó ở cả hai nhánh. **B** chọn theo nhánh trong cùng tập cấu hình. Cả ba tối đa hóa frame đúng hạn, sau đó dùng số frame rival đúng hạn và thứ tự grid của runner để phá hòa.
- Fig. 9 được áp dụng qua trọng số đã lưu, với xác suất nhánh đúng 0,929 cho driving và 0,924 cho miscellaneous trong pilot. Một dòng kỳ vọng cộng hai nhánh trong mỗi episode rồi chia cho số HO gốc. Điểm T, S và E tại các dòng đúng/sai là điểm có điều kiện của lựa chọn theo kỳ vọng. Vì vậy S−T hoặc E−S có thể âm trên một nhánh.
- **O copy** và **O mở rộng** dùng điểm khả thi và cận trên đã lưu, theo từng seed, nhánh và cửa sổ. O mở rộng hợp nhất hành động của O copy với 24 cấu hình L5. Trong pilot, cả điểm khả thi lẫn cận trùng ở 56/56 cặp episode–nhánh–cửa sổ. Có 12/56 cặp còn dư giữa điểm khả thi và cận. [Raw pilot](../ladder/pilot_v4/replay/raw/) · [Runner](../ladder/code/runs/ladder.py) · [Oracle](../ladder/code/p3m/ladder_oracle.py)

### Hai tập cấu hình

Bảng chính dùng cùng 144 cấu hình L0–L5 cho S, E và B. CSV có thêm tập 192 cấu hình xếp hạng của runner, gồm L0–L5, L1-ew và REF. L5-coord và các dòng input sensitivity thuộc phép đo phụ. Tập 192 khớp S và E lưu trong bảng headroom của runner theo từng cell, cửa sổ và nhánh.

O copy chứa cả L1-ew và REF cùng lưới tự do hold/commit. Vì vậy O−B của bảng chính có thể gồm lợi ích từ các arm bổ sung. Với tập 192, `extended_minus_b` đo phần thêm ngoài tập cấu hình runner. Với tập copy riêng 168 cấu hình, `copy_hold_commit` bằng O copy trừ B tối ưu trên đúng 168 cấu hình. Ở W200, mức sau bằng 0,426/6 frame/HO tại CarMap chính và 11,283/8 tại sensitivity. Khi cho B dùng cả L5, phần dư ngoài tập 192 ở sensitivity là 4,815/8 frame/HO. Với CarMap chính, phần dư này vẫn là 0,426/6. Trong pilot, chênh lệch S/E/B giữa tập 144 và tập 192 chỉ xuất hiện ở EMP, nơi L1-ew tăng 0,355 frame kỳ vọng ở cả hai cửa sổ. [CSV phân rã](pilot_v4/decomposition.csv)

## Tổng theo miền và nhánh

T đến O và cận copy là tổng số frame đạt. Bốn cột chênh lệch là frame/HO, cùng mẫu số HO trên dòng. Offered là số frame trong cohort chung. Cận mở rộng và điểm khả thi mở rộng trùng các cột copy ở toàn bộ bảng pilot.

### W200

| Miền hoặc cell | Nhánh | HO | Offered | T → S → E → B → O copy | Cận copy | S−T | E−S | B−E | O−B |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| CarMap chính | Kỳ vọng | 6 | 441 | 302,083 → 303,083 → 308,793 → 309,361 → 309,787 | 309,858 | 0,166667 | 0,951667 | 0,094667 | 0,071 |
| CarMap chính | Đúng | 6 | 441 | 304 → 305 → 310 → 310 → 310 | 310 | 0,166667 | 0,833333 | 0 | 0 |
| CarMap chính | Sai | 6 | 441 | 277 → 278 → 293 → 301 → 307 | 308 | 0,166667 | 2,5 | 1,333333 | 1 |
| Sensitivity toàn bộ | Kỳ vọng | 8 | 602 | 503,384 → 503,384 → 510,181 → 510,546 → 515,716 | 530 | 0 | 0,849625 | 0,045625 | 0,64625 |
| Sensitivity toàn bộ | Đúng | 8 | 602 | 506 → 506 → 513 → 513 → 516 | 530 | 0 | 0,875 | 0 | 0,375 |
| Sensitivity toàn bộ | Sai | 8 | 602 | 470 → 470 → 474 → 479 → 512 | 530 | 0 | 0,5 | 0,625 | 4,125 |
| Sensitivity riêng CarMap | Kỳ vọng | 4 | 334 | 290,651 → 290,651 → 293,296 → 293,509 → 294,716 | 308 | 0 | 0,66125 | 0,05325 | 0,30175 |
| Sensitivity riêng CarMap | Đúng | 4 | 334 | 292 → 292 → 295 → 295 → 295 | 308 | 0 | 0,75 | 0 | 0 |
| Sensitivity riêng CarMap | Sai | 4 | 334 | 273 → 273 → 271 → 274 → 291 | 308 | 0 | −0,5 | 0,75 | 4,25 |

### W100

| Miền hoặc cell | Nhánh | HO | Offered | T → S → E → B → O copy | Cận copy | S−T | E−S | B−E | O−B |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| CarMap chính | Kỳ vọng | 6 | 392 | 271,503 → 272,432 → 277,793 → 278,361 → 278,787 | 278,858 | 0,154833 | 0,8935 | 0,094667 | 0,071 |
| CarMap chính | Đúng | 6 | 392 | 272 → 273 → 279 → 279 → 279 | 279 | 0,166667 | 1 | 0 | 0 |
| CarMap chính | Sai | 6 | 392 | 265 → 265 → 262 → 270 → 276 | 277 | 0 | −0,5 | 1,333333 | 1 |
| Sensitivity toàn bộ | Kỳ vọng | 8 | 535 | 453,384 → 453,384 → 458,181 → 458,617 → 463,716 | 473 | 0 | 0,599625 | 0,0545 | 0,637375 |
| Sensitivity toàn bộ | Đúng | 8 | 535 | 456 → 456 → 461 → 461 → 464 | 473 | 0 | 0,625 | 0 | 0,375 |
| Sensitivity toàn bộ | Sai | 8 | 535 | 420 → 420 → 422 → 428 → 460 | 473 | 0 | 0,25 | 0,75 | 4 |
| Sensitivity riêng CarMap | Kỳ vọng | 4 | 297 | 260,651 → 260,651 → 261,296 → 261,58 → 262,716 | 271 | 0 | 0,16125 | 0,071 | 0,284 |
| Sensitivity riêng CarMap | Đúng | 4 | 297 | 262 → 262 → 263 → 263 → 263 | 271 | 0 | 0,25 | 0 | 0 |
| Sensitivity riêng CarMap | Sai | 4 | 297 | 243 → 243 → 239 → 243 → 259 | 271 | 0 | −1 | 1 | 4 |

## Phân rã từng cell

Mỗi cell đóng góp 2 HO trong mỗi dòng. CSV lưu cả các mức tính trực tiếp theo frame/HO, mẫu số frame và HO, số nhánh còn hở cận và phân rã cho tập 192 cấu hình. [CSV phân rã](pilot_v4/decomposition.csv) · [T và S theo arm](pilot_v4/static_by_arm.csv) · [Điểm và cấu hình từng episode](pilot_v4/episodes.csv)

### CarMap chính · W200

| Miền hoặc cell | Nhánh | HO | Offered | T → S → E → B → O copy | Cận copy | S−T | E−S | B−E | O−B |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| CarMap 2,30 MB | Kỳ vọng | 2 | 107 | 66,503 → 67,432 → 67,432 → 67,574 → 68 | 68 | 0,4645 | 0 | 0,071 | 0,213 |
| CarMap 2,30 MB | Đúng | 2 | 107 | 67 → 68 → 68 → 68 → 68 | 68 | 0,5 | 0 | 0 | 0 |
| CarMap 2,30 MB | Sai | 2 | 107 | 60 → 60 → 60 → 62 → 68 | 68 | 0 | 0 | 1 | 3 |
| CarMap 4,30 MB | Kỳ vọng | 2 | 161 | 75 → 75 → 76 → 76 → 76 | 76 | 0 | 0,5 | 0 | 0 |
| CarMap 4,30 MB | Đúng | 2 | 161 | 75 → 75 → 76 → 76 → 76 | 76 | 0 | 0,5 | 0 | 0 |
| CarMap 4,30 MB | Sai | 2 | 161 | 75 → 75 → 76 → 76 → 76 | 76 | 0 | 0,5 | 0 | 0 |
| CarMap 5,40 MB | Kỳ vọng | 2 | 173 | 160,58 → 160,651 → 165,361 → 165,787 → 165,787 | 165,858 | 0,0355 | 2,355 | 0,213 | 0 |
| CarMap 5,40 MB | Đúng | 2 | 173 | 162 → 162 → 166 → 166 → 166 | 166 | 0 | 2 | 0 | 0 |
| CarMap 5,40 MB | Sai | 2 | 173 | 142 → 143 → 157 → 163 → 163 | 164 | 0,5 | 7 | 3 | 0 |

### CarMap chính · W100

| Miền hoặc cell | Nhánh | HO | Offered | T → S → E → B → O copy | Cận copy | S−T | E−S | B−E | O−B |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| CarMap 2,30 MB | Kỳ vọng | 2 | 95 | 62,503 → 63,432 → 63,432 → 63,574 → 64 | 64 | 0,4645 | 0 | 0,071 | 0,213 |
| CarMap 2,30 MB | Đúng | 2 | 95 | 63 → 64 → 64 → 64 → 64 | 64 | 0,5 | 0 | 0 | 0 |
| CarMap 2,30 MB | Sai | 2 | 95 | 56 → 56 → 56 → 58 → 64 | 64 | 0 | 0 | 1 | 3 |
| CarMap 4,30 MB | Kỳ vọng | 2 | 142 | 66 → 66 → 67 → 67 → 67 | 67 | 0 | 0,5 | 0 | 0 |
| CarMap 4,30 MB | Đúng | 2 | 142 | 66 → 66 → 67 → 67 → 67 | 67 | 0 | 0,5 | 0 | 0 |
| CarMap 4,30 MB | Sai | 2 | 142 | 66 → 66 → 67 → 67 → 67 | 67 | 0 | 0,5 | 0 | 0 |
| CarMap 5,40 MB | Kỳ vọng | 2 | 155 | 143 → 143 → 147,361 → 147,787 → 147,787 | 147,858 | 0 | 2,1805 | 0,213 | 0 |
| CarMap 5,40 MB | Đúng | 2 | 155 | 143 → 143 → 148 → 148 → 148 | 148 | 0 | 2,5 | 0 | 0 |
| CarMap 5,40 MB | Sai | 2 | 155 | 143 → 143 → 139 → 145 → 145 | 146 | 0 | −2 | 3 | 0 |

### Sensitivity toàn bộ · W200

| Miền hoặc cell | Nhánh | HO | Offered | T → S → E → B → O copy | Cận copy | S−T | E−S | B−E | O−B |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| CarMap link 10 Gb/s | Kỳ vọng | 2 | 161 | 151 → 151 → 153,645 → 153,858 → 153,929 | 154 | 0 | 1,3225 | 0,1065 | 0,0355 |
| CarMap link 10 Gb/s | Đúng | 2 | 161 | 151 → 151 → 154 → 154 → 154 | 154 | 0 | 1,5 | 0 | 0 |
| CarMap link 10 Gb/s | Sai | 2 | 161 | 151 → 151 → 149 → 152 → 153 | 154 | 0 | −1 | 1,5 | 0,5 |
| CarMap radio stress | Kỳ vọng | 2 | 173 | 139,651 → 139,651 → 139,651 → 139,651 → 140,787 | 154 | 0 | 0 | 0 | 0,568 |
| CarMap radio stress | Đúng | 2 | 173 | 141 → 141 → 141 → 141 → 141 | 154 | 0 | 0 | 0 | 0 |
| CarMap radio stress | Sai | 2 | 173 | 122 → 122 → 122 → 122 → 138 | 154 | 0 | 0 | 0 | 8 |
| EMP 0,46 MB | Kỳ vọng | 2 | 107 | 77,645 → 77,645 → 77,645 → 77,645 → 80 | 80 | 0 | 0 | 0 | 1,1775 |
| EMP 0,46 MB | Đúng | 2 | 107 | 78 → 78 → 78 → 78 → 80 | 80 | 0 | 0 | 0 | 1 |
| EMP 0,46 MB | Sai | 2 | 107 | 73 → 73 → 73 → 73 → 80 | 80 | 0 | 0 | 0 | 3,5 |
| SimApp 100% | Kỳ vọng | 2 | 161 | 135,088 → 135,088 → 139,24 → 139,392 → 141 | 142 | 0 | 2,076 | 0,076 | 0,804 |
| SimApp 100% | Đúng | 2 | 161 | 136 → 136 → 140 → 140 → 141 | 142 | 0 | 2 | 0 | 0,5 |
| SimApp 100% | Sai | 2 | 161 | 124 → 124 → 130 → 132 → 141 | 142 | 0 | 3 | 1 | 4,5 |

### Sensitivity toàn bộ · W100

| Miền hoặc cell | Nhánh | HO | Offered | T → S → E → B → O copy | Cận copy | S−T | E−S | B−E | O−B |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| CarMap link 10 Gb/s | Kỳ vọng | 2 | 142 | 134 → 134 → 134,645 → 134,929 → 134,929 | 135 | 0 | 0,3225 | 0,142 | 0 |
| CarMap link 10 Gb/s | Đúng | 2 | 142 | 134 → 134 → 135 → 135 → 135 | 135 | 0 | 0,5 | 0 | 0 |
| CarMap link 10 Gb/s | Sai | 2 | 142 | 134 → 134 → 130 → 134 → 134 | 135 | 0 | −2 | 2 | 0 |
| CarMap radio stress | Kỳ vọng | 2 | 155 | 126,651 → 126,651 → 126,651 → 126,651 → 127,787 | 136 | 0 | 0 | 0 | 0,568 |
| CarMap radio stress | Đúng | 2 | 155 | 128 → 128 → 128 → 128 → 128 | 136 | 0 | 0 | 0 | 0 |
| CarMap radio stress | Sai | 2 | 155 | 109 → 109 → 109 → 109 → 125 | 136 | 0 | 0 | 0 | 8 |
| EMP 0,46 MB | Kỳ vọng | 2 | 95 | 69,645 → 69,645 → 69,645 → 69,645 → 72 | 72 | 0 | 0 | 0 | 1,1775 |
| EMP 0,46 MB | Đúng | 2 | 95 | 70 → 70 → 70 → 70 → 72 | 72 | 0 | 0 | 0 | 1 |
| EMP 0,46 MB | Sai | 2 | 95 | 65 → 65 → 65 → 65 → 72 | 72 | 0 | 0 | 0 | 3,5 |
| SimApp 100% | Kỳ vọng | 2 | 143 | 123,088 → 123,088 → 127,24 → 127,392 → 129 | 130 | 0 | 2,076 | 0,076 | 0,804 |
| SimApp 100% | Đúng | 2 | 143 | 124 → 124 → 128 → 128 → 129 | 130 | 0 | 2 | 0 | 0,5 |
| SimApp 100% | Sai | 2 | 143 | 112 → 112 → 118 → 120 → 129 | 130 | 0 | 3 | 1 | 4,5 |

## Dấu hiệu trước quyết định và cấu hình thắng E

Để mô tả thứ tự sự kiện bằng cùng một radio tham chiếu đã cố định, bảng dùng hint của L0 A3 3 dB, TTT 0 ms và A3 anchor lưu theo episode. Lead là giá trị cấu hình. Hint trong mô phỏng được đặt theo HO thực của từng cấu hình radio. Hiệu thời điểm giữa hint tham chiếu và anchor trong CSV là phép đo hồi cứu. Khi hint đến trước, thông tin quan sát được tại hint là anchor chưa xảy ra. RSRP và SINR tại hint vắng trong raw, vốn chỉ lưu hash radio và các mốc. Chênh lệch RSRP/SINR giữa các cấu hình thắng chưa được xác định.

Các cấu hình thắng dưới đây giống nhau ở W100 và W200 cho tập L0–L5. Số trong ngoặc là số cấu hình đồng hạng sau hai tiêu chí protected và rival, trước khi dùng thứ tự grid.

| Cell | State (MB) | Tốc độ (km/h) và lớp hint | Lead (ms) và thứ tự | RSRP / SINR tại hint | E seed 88100 | E seed 88101 |
|---|---:|---|---|---|---|---|
| CarMap 2,30 MB | 2,3 | 30 · driving | 100 · hint trước A3 | Thiếu / thiếu | `L4:3/0` (1) | `L4:3/0` (2) |
| CarMap 4,30 MB | 4,3 | 3 · misc | 100 · hint trước A3 | Thiếu / thiếu | `L0:3/0` (1) | `L0:4/40` (99) |
| CarMap 5,40 MB | 5,4 | 60 · driving | 100 · hint trước A3 | Thiếu / thiếu | `L0:4/0` (1) | `L4:3/40` (2) |
| CarMap link 10 Gb/s | 5,4 | 60 · driving | 100 · hint trước A3 | Thiếu / thiếu | `L0:4/0` (1) | `L4:3/40` (3) |
| CarMap radio stress | 5,4 | 60 · driving | 100 · hint trước A3 | Thiếu / thiếu | `L4:3/0` (1) | `L4:3/0` (1) |
| EMP 0,46 MB | 0,46 | 30 · driving | 100 · hint trước A3 | Thiếu / thiếu | `L4:3/0` (1) | `L4:3/0` (1) |
| SimApp 100% | 3 | 3 · misc | 100 · hint trước A3 | Thiếu / thiếu | `L5:3/0/10` (1) | `L5:5/64/10` (2) |

Lead và thứ tự giống nhau trên 14/14 episode pilot khi dùng cấu hình tham chiếu. Ở W200, hint của cấu hình E thắng nằm ở thời điểm khác hint tham chiếu trong 6/14 episode. Các trường quan sát được trong bảng giống nhau giữa hai seed trong mỗi cell, trong khi cấu hình thắng đổi ở CarMap 4,30 MB, CarMap 5,40 MB chính, CarMap link 10 Gb/s và SimApp. Ở CarMap 4,30 MB seed 88101, 99 cấu hình đồng hạng sau cả hai tiêu chí. Khác biệt về state size và tốc độ xuất hiện giữa các cell cùng với khác biệt về điều kiện radio và workload. Bảng chỉ mô tả các lựa chọn hồi cứu. [CSV đặc trưng và đồng hạng](pilot_v4/e_features.csv)

## Chạy lại và kiểm chứng

Từ thư mục H_split, dùng Python 3.10 trở lên. Lệnh thứ nhất chạy riêng bước kiểm T. Lệnh thứ hai tạo bốn CSV. Cùng giao diện nhận raw của decision run hoặc thư mục chứa các shard. Khi có CSV runner đi kèm, script đối chiếu trực tiếp. Khi chỉ có raw, script đối chiếu các cấu hình đã tune được lưu, rồi tái lập T trên seed đánh giá. Tham số `--reference-dir` trỏ đến thư mục CSV runner nếu chúng được lưu riêng.

```bash
python3 -B split.py ../ladder/pilot_v4/replay/raw --verify-only
python3 -B split.py ../ladder/pilot_v4/replay/raw --output pilot_v4
```

- Bước T đạt 77/77 đối chiếu cấu hình đã tune và 504/504 dòng runner. Bảng kiểm tổng hợp khớp thêm 84/84 giá trị ở `aggregate.csv`.
- Các phép kiểm xác nhận tổng bốn phần bằng O−T, B trội hơn hoặc bằng E ở từng nhánh và cận hợp lệ. Phép thử tăng giả lập 1 frame trong CSV tham chiếu ở cell cuối trả mã thoát 1 và thư mục đầu ra thử nghiệm rỗng. Phép thử `test` dạng raw-only dùng một cell pilot đổi nhãn và seed để kiểm giao diện.
- Một phiên Codex độc lập tính lại từ 7 file raw, khớp 20/20 dòng W200 có trọng số, 160/160 chênh lệch và 28/28 dòng đặc trưng W200. Bước đối chiếu của Claude vẫn còn mở.
- Chạy bằng Python 3.14.5 trên máy cục bộ với raw pilot hiện có. Cấu hình nguồn là metadata từng raw cell và `grid.csv`. Các phép thử ở đây là đọc lại và chấm raw. Decision run chưa được kiểm chứng trong job này. Không tạo biểu đồ hoặc cấu hình mô phỏng mới. [Script](split.py) · [Log kiểm T](verify_t.log) · [Log chạy](split.log) · [Log phép kiểm](checks.log) · [Lưới pilot](../ladder/pilot_v4/replay/grid.csv)

## Kết luận

Ở W200 CarMap chính, E−S là thành phần lớn nhất trong phân rã đến điểm oracle khả thi. E là cận hindsight cho phép chọn theo episode trong tập cấu hình đã xét, dựa trên điểm của cả hai nhánh từ raw. Độ bao phủ của đặc trưng trước quyết định và hiệu quả một policy nhân quả vẫn chưa được xác định trên pilot này. B−E lượng hóa lợi ích của biết nhánh sớm trong cùng tập cấu hình. Cận trên và điểm khả thi của oracle cho hai mốc tham chiếu riêng, đặc biệt ở radio stress.
