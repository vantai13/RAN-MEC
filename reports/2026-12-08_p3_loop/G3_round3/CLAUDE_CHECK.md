# Claude kiểm phản biện G3 của Gemini (09/12/2026, khoảng 02:45)

Người kiểm Claude, đối chiếu từng điểm với file. Gemini 4 Neon xhigh chạy từ 02:24 tới 02:31, 2.774 từ, đầu ra [gemini_out.md](gemini_out.md). Gemini báo đã kiểm 10 nhóm số trong R3A REPORT và thấy khớp. Claude kiểm lại các điểm làm thay đổi kết luận hoặc chỉ ra lỗi.

| Điểm của Gemini | Kiểm thế nào | Kết quả |
|---|---|---|
| REPORT viết M_HOLD và M_RIV không thắng S_WAIT hay B2A ở cell nào, nhưng M_RIV thắng S_WAIT ở 1/25. Luật của thẻ là thắng đồng thời cả hai | `R3A_rivalhold/results/r3a_b_methods_scored/claude_r3a_summary.md` dòng 8 | ĐÚNG. Đã sửa câu trong REPORT |
| Trong 9/25 cell M_HOLD đạt §5 vẫn có cell đối thủ mất quá 1 pp, chỉ đạt nhờ điều khoản frontier | Đọc cột `M_HOLD_keep` và `M_HOLD_comp_inc` ở hai file cells | ĐÚNG. R3A có 2 cell như vậy (−1,38 và −1,65 pp), R3A-b còn 1 (−1,65 pp) |
| Nhãn đúng cho phương pháp giữ thích nghi và điểm dừng airtime là KILL, chỉ giữ tĩnh lâu kèm commit tách rời là REFORM hẹp | So với luật `R2_COMMON.md` và số so với S_WAIT | ĐỒNG Ý. KILL_LIST đã có hai dòng vòng 3. ROUND_3 ghi rõ cách đọc này |
| Phép kiểm độ nhạy định nghĩa tải hứa trong `CLAUDE_VIEW_R3.md` chưa làm | Đọc `CLAUDE_VIEW_R3.md` mục 3 | ĐÚNG. Ghi là việc còn mở |
| Ở vòng 2, cap của M_SAFE là (40, 100, 200) ms, không phải 320 ms như B2 | `code_b/p3m/readiness.py` dòng 13 | ĐÚNG. Đã sửa câu trong REPORT. Bất cân xứng nằm ở nhãn `wait_cap` so với `cap_fallback` |
| B2A cũng chịu luật "natural trước" vì gọi `static_radio`, `rival_rank` vẫn đặt `base[0]` lên đầu | `coupling.py` dòng 38 tới 43, `runs/r2a.py` dòng 153 | ĐÚNG. Baseline tĩnh có thể còn mạnh hơn số đã đo |
| Khi gợi ý sai, B2 bắt đầu copy lúc handover, còn M_SAFE và B2A bắt đầu từ anchor | `coupling.py` dòng 56 và 57, `readiness.py` dòng 51 tới 54 | ĐÚNG. Ghi vào REPORT |
| Oracle trong raw bị cắt (bước 8 ms, 8 lần chấm thêm), nên OR trừ C bằng 0,04 không chứng minh ngoài menu không còn gì | `gcp/pipeline_r3a_b.sh` và 8 cell có C lớn hơn OR | ĐÚNG. Đã ghi vào REPORT |
| Menu không lọc RLF | Claude chạy `analysis/premise_followup.py` | KHÔNG ẢNH HƯỞNG. 0 hành động trong 68 × 191 gây RLF |
| Menu bỏ qua đối thủ, nên lựa chọn giữ 320 ms rồi commit sau vòng 1 có thể vượt −1 pp | Cùng script, chấm đối thủ cho A_train | ĐÚNG MỘT PHẦN. A_train mất 0,83 pp so với incumbent, quá 1 pp ở 9/25 cell. S_WAIT_P cũng mất 0,82 pp, quá 1 pp ở 8/25. Chi phí đến từ giữ UE, không riêng luật commit |
| A_train dùng cả 10 seed train, runner chỉ dùng seed có tải đạt được | `runs/r2a.py` dòng 132, cùng script | ĐÚNG. Lựa chọn đổi ở 13/25 cell, nhưng A_train hơn S_WAIT_P 1,91 frame thay vì 1,84, kết luận giữ nguyên |
| R3A-c là phép kiểm yếu (sàn cắt đuôi chậm, cùng 10 hệ số cho mọi cell, mẫu nhanh hơn trung bình 22%, ở 50 MB copy vẫn dài hơn cap) | `code_c/p3m/mobility.py`, `results/r3a_c/claude_premise_summary.txt` | ĐÚNG. NO-GO chỉ áp cho mức biến thiên và mẫu này, chưa loại được backhaul có đuôi chậm nặng. Claude đã ghi giới hạn trong REPORT, nay ghi rõ hơn trong ROUND_3 |
| Với cv 0,5 chỉ 10/191 cặp (5,2%) nằm ở sàn, trong khi Claude ước khoảng 32% | Cùng file | ĐÚNG. 32% là xác suất theo phân phối, còn 10 seed test chỉ có 1 seed rơi vào sàn |
| Ở 57 cell ít seed (chủ yếu UMi), S_WAIT kém M_HOLD 6,78 frame | `claude_r3a_summary.md` của R3A-b dòng 80 | ĐÚNG về số. Ở đó M_HOLD trừ incumbent là −0,23, nên giữ thích nghi chỉ tránh được thiệt hại của giữ tĩnh, không thêm gì so với incumbent. CI yếu vì phần lớn cell có 1 seed |
| Phương án (d), sửa R2C bằng phạt RD cho IR luôn bật. ΔL của B0 là 12,13 và 13,38 frame | `R2C_codec/REPORT.md` dòng 31 và 32 | ĐÚNG về số. Đây là hướng 2 của G2 mà Claude chưa làm vì cần đường cong bitrate theo chu kỳ refresh từ nguồn đọc được. Gemini tự ghi rủi ro là B2 tĩnh có thêm bước QP có thể lấy gần hết phần còn lại. Đưa vào danh sách cho tác giả chọn |

## Các tham chiếu Gemini ghi "unverified"
Clark và cộng sự (NSDI 2005), Liu và cộng sự (HPDC 2011), Ouyang và cộng sự, Wang và cộng sự (TMC 2019), Yan và cộng sự (NSDI 2020), Salsify (NSDI 2018). Claude chưa tra các bài này trong phiên. Không dùng chúng làm bằng chứng cho tới khi kiểm DOI và nội dung.
