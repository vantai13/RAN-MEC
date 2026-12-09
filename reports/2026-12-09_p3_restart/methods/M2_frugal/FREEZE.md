# Định nghĩa ứng viên M2

Doan Van Tai phụ trách nghiên cứu. Codex, ngày 09/12/2026, theo brief M2_FRUGAL.

Mỗi cell dùng 24 cấu hình. Lấy tám cặp A3 offset dB và TTT ms theo thứ tự `(3,0), (3,40), (4,40), (5,100), (3,80), (3,160), (3,256), (3,320)`. Trong mỗi cặp xét theo thứ tự ngưỡng margin `−1, 0, +1 dB`. Margin lấy chênh RSRP neighbor và serving của mẫu L3 khả dụng gần nhất, trừ offset và hysteresis 1 dB. [Menu, ngưỡng và mốc đo](code/p3m/frugal.py#L10)

Quyết định một lần tại hint do ladder cấp. Nếu margin lớn hơn ngưỡng thì khởi động L4 từ hint, kể cả nhánh cuối cùng bị tiết lộ là sai. L4 giữ background, residual và Cold fallback của ladder. Nếu margin không vượt ngưỡng hoặc HO đến trước khi có hint thì dùng L1 tại HO. Tại hint dùng radio đã quan sát và thời điểm hint. Tại HO biết đích thật để tiếp tục L4 hoặc bắt đầu L1. Link vật lý, thứ tự state → input → RLC FIFO → payload và hiệu chuẩn cold theo profile thực thi như ladder. [Chọn hành động](code/p3m/frugal.py#L29) · [Hai arm](code/p3m/ladder.py#L230) · [Thứ tự link](code/p3m/ladder_link.py#L54)

Tune cấu hình M2, mỗi arm baseline và Tλ theo cùng hàm trên 10 seed train 18000–18009 của từng cell. Tối đa hóa kỳ vọng W200 của frame đạt hạn trừ λ nhân inter-edge MB. Phá hòa bằng nhiều rival frame đạt hạn hơn và thứ tự lưới nhỏ hơn. Trọng số đúng lấy từ Fig. 9 theo lớp trace của cell. T lấy λ = 0 và chọn trong L0 đến L5. Tλ chọn từ cùng các arm tại λ của M2. Lựa chọn W200 áp dụng luôn cho W100. [Hàm mục tiêu và phá hòa](code/runs/frugal_score.py#L138)

Mức λ mặc định của ứng viên là 0 frame/MB. Tám mức đã xét là 0, 0,125, 0,25, 0,5, 1, 2, 4, 8. Điều kiện để dùng mức khác là trên CarMap chính train LOSO W200 có giảm MB và đạt T trừ 0,5 frame/HO. Chọn mức tiết kiệm MB nhiều nhất trong các mức đủ điều kiện, phá hòa theo chênh frame và λ nhỏ hơn. Trên raw v5b chưa có mức đủ điều kiện. [Luật chọn λ](code/runs/frugal_score.py#L381) · [Bằng chứng train](results/saved_train/audit.json)

Lệnh bên dưới dành cho người chạy confirmation. Cần raw JSONL nén chứa train và eval trên cùng tập cell, đủ cửa sổ, nhánh và menu từ ladder, kèm snapshot hint của L4. Chỉ định danh sách seed xác nhận trong mảng Bash `m2_confirm_seeds`. Thiết lập `m2_python` trỏ vào Python của venv M10, `m2_raw` trỏ vào thư mục raw, `m2_out` trỏ vào thư mục kết quả mới. Xuất `frozen_choices.csv` tại λ cố định, cùng `summary.csv`, `cell_scores.csv` và phân rã oracle nếu có chứng chỉ.

```bash
PYTHONPATH=code "$m2_python" -B -m runs.frugal_score "$m2_raw" "$m2_out" --split confirmation --seeds "${m2_confirm_seeds[@]}" --frozen-lambda 0
```
