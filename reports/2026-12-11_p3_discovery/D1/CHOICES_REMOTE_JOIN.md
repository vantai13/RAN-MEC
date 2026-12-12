# Bổ sung khóa ghép Remote Piloting

Doan Van Tai · 11/12/2026 · Codex, brief D1. Ghi sau kiểm kê và trước khi tính outcome căn mốc SCReAM.

Kiểm tra năm ở các hàng đầu chưa đủ để kết luận hai file thuộc các ngày rời nhau. Fig.4b gắn UTC cho trường `start_ts`. Mã Fig.9 ghép provider, pi và timestamp gần nhất trong một giây. Trong SQLite cục bộ, `day=220323R`, `flight=1`, `pi=5`, `provider=P2`, hướng up, một recording 10:50:53.726–10:58:04.932 UTC. Dùng cùng provider, pi, ngày UTC suy từ mã day và hai mốc HO nằm trong span recording. Chỉ chấp nhận khi các HO được ghép có đúng một nhãn flight không rỗng bên CSV. Giữ count, độ phủ và các HO chưa ghép trong event table. Phân tích ghép chỉ cho mẫu SCReAM transport.

Thêm RTT >100 ms và queue delay >50 ms làm proxy harm với ngưỡng từ bảng ngân sách gốc. Áp dụng quy tắc sự kiện, baseline good, phục hồi hai mẫu và censor của CHOICES.md. Không ghép playback/FPS nếu DB thiếu. Khi khoảng HO ngắn hơn cadence SCReAM, tỷ số được giữ dưới dạng tỷ số transport lấy mẫu trên khoảng báo hiệu, với precision hạn chế. Giữ log trước và sau khi áp dụng phần ghép.

[Fig.4b và UTC](https://github.com/hendrikcech/imc22-remote-piloting/blob/7f114e40657343f19fd03a16ff5bf85080938a0b/figures/04b-het_duration.py) · [Fig.9 và điều kiện ghép](https://github.com/hendrikcech/imc22-remote-piloting/blob/7f114e40657343f19fd03a16ff5bf85080938a0b/figures/09-latency_handover_analysis.py)
