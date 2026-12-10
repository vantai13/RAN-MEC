**Người soạn** Claude, 10/12/2026. Bổ sung cho `briefs/BRIEF_COMMON.md` (luật chung vẫn áp dụng đầy đủ) dành cho ba lane cổng 0.

# Hiện tượng đang kiểm (H-AMP)
Trên mạng di động thật, một sự cố vô tuyến ngắn (HARQ hoặc RLC retransmission, RRC release, chờ grant uplink, tải chéo, kênh xấu tạm thời) làm bộ điều khiển tắc nghẽn của video tương tác (ví dụ GCC trong WebRTC) hạ target bitrate, và FPS hoặc độ phân giải giảm theo. Sau khi đường truyền hồi, bitrate và chất lượng hồi rất chậm, có thể hàng chục giây. Nếu sự cố lặp vài lần mỗi phút thì phiên gọi nằm dưới dung lượng khả dụng một phần lớn thời gian.

Nguồn khởi đầu: QCON (NSDI 2026) Hình 1 và 4, Domino (IMC 2025, DOI 10.1145/3730567.3764434) §5–6, Teleop5G (IEEE/ACM ToN 2026, DOI 10.1109/TON.2026.3686751) §6, RemoteUAV (IMC 2022, DOI 10.1145/3517745.3561465) §4.2.1. Hồ sơ đã có: `L1_smec/`, `L2_qcon/`, `L3_survey/`, `V1_check/`.

Lane của bạn chỉ thu thập và tính bằng chứng. Không đề xuất phương pháp.
