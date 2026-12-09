# Công trình gần nhất · R2C

Doan Van Tai phụ trách. Codex tổng hợp theo brief R2C. Câu hỏi tra cứu là liệu đã có hệ thống đồng thời đổi replica edge, định kích thước refresh theo dung lượng RAN và dùng độ quan trọng PDU set để hạn chế mất frame giải mã được.

| Nguồn và mức đọc | Thiết kế đã xác nhận | Phần R2C chưa xác nhận trong nguồn |
|---|---|---|
| Chiariotti et al., IEEE TMC 2024, [DOI](https://doi.org/10.1109/TMC.2023.3282689), AI-T §III, RiftCat | Đo và dự báo traffic VR. RiftCat dùng periodic intra refresh để giảm dao động kích thước. | Quyết định tại replica switch, PSI và deadline giải mã qua cutover. |
| Maura et al., [arXiv:2601.16950v1](https://arxiv.org/abs/2601.16950), preprint, AI-T §II, §III, §IV-A hình 2 | Tạo trace HEVC I/P và intra refresh trên ALVR, so GoP 30 và 90 với intra refresh ở nhiều bitrate. Đo VMAF, thời gian frame và ảnh hưởng nhiều người dùng Wi-Fi. | GDR ở target replica, ước lượng ngắn hạn của NR và PSI. |
| Zhao et al., [arXiv:2109.10114v1](https://arxiv.org/abs/2109.10114), preprint, AI-T §II–III | Testbed cloud VR và thống kê frame trong các mạng và encoder mode khác nhau. | Điều khiển refresh khi đổi renderer hoặc phản hồi PSI. |
| Casasnovas et al., [arXiv:2402.00540v2](https://arxiv.org/abs/2402.00540), AI-T §2.1–2.2, §7 hình 15 | Unity/WebRTC, PLI/FIR, infinite GoP với IR và cadence 60/90 fps. RTT cục bộ báo khoảng 5 ms ở 60–90 fps. | Feed-forward từ gNB và đổi replica bảo trì. |
| Yi et al., ARMA, MobiSys 2025, [PDF tác giả](https://daehyeok.kim/assets/papers/arma-mobisys25.pdf), AI-T §3, §5, §6 | Tách deadline app/RAN cho analytics và chọn bitrate/DNN theo GoP với phản hồi RAN; trao đổi qua E2. | Kích hoạt GDR ở target và discard bằng PSI để giữ chuỗi decode. |
| Shen et al., PriorityFEC, [arXiv:2610.21390v4](https://arxiv.org/abs/2610.21390v4), preprint, AI-T §I, §III–IV | Chuyển KV-cache theo utility, deadline và ACK-sliding streaming FEC. | Đối tượng là KV cache của LLM. Chưa xác nhận quyết định video/GDR theo RAN hoặc PSI. |
| Zhang và Kim, SMEC, NSDI 2026, [USENIX](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao), AI-T §3–5 | SLO scheduling tách rời RAN và compute với thông tin tiêu chuẩn. | Cài hoặc chia refresh ở encoder của replica mới. |
| Ahmad et al., EdgeWarp, SEC 2025, [DOI](https://doi.org/10.1145/3769102.3770610), AI-T §6.4.1 bảng 4 | Presync CarMap cho 6,8 ms blocking ở cấu hình 2,3 MB. | DPB của encoder XR, GDR và PSI tại cutover. |
| Korneev et al., IEEE OJCOMS 2024, [DOI](https://doi.org/10.1109/OJCOMS.2024.3409472), AI-T hình 1 và 6 | Intra refresh theo cột, mô hình traffic và đánh đổi PSNR/bitrate trong cloud VR thông thường. | Đổi replica và dùng PSI. |
| Chen et al., JVCIR 2015, [DOI](https://doi.org/10.1016/j.jvcir.2015.06.018), AI-T §3–4 | Chọn chu kỳ intra refresh thích nghi theo packet-loss rate và motion, dùng constrained inter prediction. Là đối chứng ý tưởng gần M1. | Trigger đổi replica, cap theo dung lượng NR từng cửa sổ deadline, và PSI. |
| Meng et al., Hairpin NSDI 2024, [USENIX](https://www.usenix.org/conference/nsdi24/presentation/meng), AI-T §2 | Khôi phục packet cho streaming tương tác từ edge. | Chia refresh tại encoder target và PSI. |
| Cheng et al., GRACE NSDI 2024, [PDF USENIX](https://www.usenix.org/system/files/nsdi24-cheng.pdf), AI-T §3–4 | Learned codec chịu mất dữ liệu và sửa reference sau packet loss. | GDR thích nghi khi đổi replica edge, phối hợp PSI. |
| 3GPP TS 23.501 V18.5.0 [§5.7.7.4, §5.37.5.2](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/18.05.00_60/ts_123501v180500p.pdf#page=499), TS 38.300 V18.6.0 [§16.15.4](https://www.etsi.org/deliver/etsi_ts/138300_138399/138300/18.06.00_60/ts_138300v180600p.pdf#page=219), AI-T | PSI xếp độ quan trọng PDU set. PSIHI chỉ nhu cầu đủ PDU trong set. GNB được phép discard DL theo PSI khi nghẽn. | Tiêu chuẩn để quyết định kích thước refresh và thuật toán discard cụ thể cho triển khai. |
| [RFC 4585 §6.3.1](https://www.rfc-editor.org/rfc/rfc4585#section-6.3.1), [RFC 7798 §4.3, §8.3](https://www.rfc-editor.org/rfc/rfc7798), AI-T | PLI báo mất đồng bộ hình. HEVC có recovery-point SEI và gradual decoding refresh. | Hằng số RTT và tính khả thi của việc xuất DPB; các giá trị trong mô hình là sweep hoặc giả định. |

Tìm theo bốn họ truy vấn gồm server/encoder switch và state migration, reference recovery sau handover, intra refresh thích nghi và XR PSI. Đã đọc các trích đoạn có định vị ở trên, bắt đầu từ ID L141, L168, L143, L173, L195, L093, L024 trong thư viện. Có tài liệu bằng sáng chế về chuyển mạng sender hoặc live-migrate decoder DPB ở mức metadata/abstract; đó là hai bài toán lân cận đã sàng. Các truy vấn rộng cũng trả về tài liệu không liên quan về scheduling CDN và render pacing; không dùng làm bằng chứng. Kết luận giới hạn trong các nguồn đã đọc: **not confirmed in the sources checked**. Quy tắc KILL by prior chưa kích hoạt.

PDF đã có trong thư viện và bản sao R2C nằm ngoài Git ở `/home/vantai/papers/r2/p3loop/R2C_codec/`.

Trích đoạn và hình có định vị của Korneev et al. đọc qua trang IEEE. Nguồn OpenAlex xác nhận Gold OA, còn hai địa chỉ tải PDF của IEEE trả HTTP 418. Chưa có bản PDF local cho mục này.
