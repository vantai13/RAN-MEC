# M3_HEDGE · Đặc tả có thể tái chạy

Doan Van Tai phụ trách. Đặc tả theo brief M3_HEDGE ngày 09/12/2026. Điểm và cấu hình ở đây thuộc giai đoạn khám phá.

## Thông tin và thời điểm quyết định

Mỗi cell có p đã biết trước lúc cấu hình. Trường hợp Fig. 9 lấy p theo lớp hint của cell. Ở p khác, p là tham số của sweep. Tại hint, dùng thời điểm và đích dự đoán do harness cấp rồi chạy base đã chọn với A3/TTT đã chọn. M3 biết đích thật và trạng thái đúng sai tại HO. Không có input về cell đoán sai thứ ba. Nếu không có hint speculative trước HO, tiếp tục phản ứng gốc của base. Nếu hint đúng, tiếp tục chính xác plan gốc. Nếu hint sai, ngừng luồng speculative và dùng fallback đã chọn trên train.

## Menu và tuning

- Hai base là L4 EdgeWarp và L5 ReSync-slot với tham số hiệu chuẩn v5b. Chọn một cấu hình của mỗi base từ đầy đủ 24 cấu hình của arm bằng W200 train 18000–18009 với trọng số Fig. 9.
- Mỗi base có năm fallback theo thứ tự Cold, stay tại nguồn, pre-copy 1, 2 hoặc 3 vòng đến đích thật. Sau nhánh sai, nếu checkpoint L5 còn giữ nguồn thì đợi nó kết thúc trước khi bắt đầu pre-copy thật. Mỗi vòng theo L2 với giới hạn vòng hoặc residual bằng 0, chi phí pha lấy Cold theo họ ứng dụng. Dùng cùng M02 link scorer, epoch và deadlines của ladder.
- H deploy chọn một trong 10 cấu hình bằng frame đúng hạn W200 kỳ vọng theo p, sau đó frame rival đúng hạn và thứ tự L4 rồi L5, với thứ tự fallback nêu trên. Hai lựa chọn riêng theo base có tên `H-L4` và `H-L5`. T tune L0–L5 trên cùng train ở cùng p và giữ lưới dựa trên v5b. Cả hai giữ nguyên cấu hình cho W100 và hai nhánh.
- CV dành 18000–18003 chọn base rồi chọn fallback bằng 5 trong 6 seed còn lại, chấm seed thứ sáu. Menu deploy và CV gộp tối đa 20 cấu hình mới mỗi cell. Khi khai thác dữ liệu nhiều cell, so theo cùng tập HO và ghi danh tính base, fallback và cấu hình radio đã chọn.

## Tái lập

Từ thư mục job, lệnh sau chấm raw M3 hiện có. Raw phải có cả train và tập chấm được truyền làm tham số. Đầu ra gồm lựa chọn từng seed và nhánh, điểm W100/W200, tổng hợp và chi phí.

```bash
nice -n 10 python3 -B score_raw.py results/gcp/m3_explore_01/data/raw results/replay_scores {58000..58009}
```

Khi có một tập đánh giá mới đã được cấp riêng, truyền đường dẫn raw và danh sách seed tương ứng cho cùng lệnh. Số liệu oracle nếu có được đọc từ cell có chứng chỉ đã ghi. Phương án H dùng speculative prefix và reactive suffix nên đối chiếu với O_union trên miền đã được chấm. [Scorer](score_raw.py) · [Menu và tuning](code/runs/hedge_score.py#L101) · [Plan](code/p3m/hedge.py#L11)
