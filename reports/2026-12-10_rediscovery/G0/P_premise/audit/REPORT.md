# G0-P · Kiểm độc lập run1 và sàng nguồn Lithuania

Codex thực hiện ngày 10/12/2026 theo phân công của phiên tiếp quản và brief G0-P. Người phụ trách Paper 3 là Doan Van Tai. Trạng thái **giữ H-AMP theo phép sàng Domino, bằng chứng còn hẹp**.

## Kết quả Domino

| Kiểm | T-Mobile 15 MHz FDD | T-Mobile 100 MHz TDD |
|---|---:|---:|
| Đợt có OWD và tính được thời gian hồi | 58 trong 4 phiên | 7, đều từ phiên 0423 |
| Trung vị `T_app / max(T_net, 1 s)` | 24,9745 | 0,367 |
| OWD trên ngưỡng tại ô 50 ms đầu tiên từ mốc t0 | 32/58 | 1/7 |
| `T_net < 1 s`, tức mẫu số khi chấm bằng 1 s | 48/58 | 7/7 |
| `T_app > 30 s` theo định nghĩa run1 | 28/58 | 1/7 |

- Chạy lại chính mã run1 trong thư mục riêng. `episodes.csv`, `sessions.csv`, `summary.json` khớp byte **3/3**, 50,80 s wall và 51,19 CPU-s. Script độc lập đọc lại GCC và gói video dưới offset đồng hồ đã lưu. Mức bitrate tham chiếu, thời gian hồi, cờ kiểm duyệt và mốc OWD khớp **65/65** đợt đủ dữ liệu ở hai cell. Kiểm độc lập này dùng các mốc sự kiện và offset đã lưu, còn bước tìm mốc và căn đồng hồ được tái lập bởi lần chạy nguyên mã.
- Cell 100 MHz có hai phiên đủ căn đồng hồ. Đợt duy nhất ở 0419 rơi ngoài phạm vi OWD, nên kết quả định lượng 100 MHz đến từ một phiên. 15 MHz có 30 đợt uplink và 28 downlink. 100 MHz có 5 và 2. Mỗi tổng số ở bảng chi tiết trong báo cáo Claude cao hơn một ở uplink khi đếm thêm đợt ngoài OWD.
- Ở 15 MHz downlink, **14/28 đợt bắt đầu ở mẫu GCC overuse**, 14 ở mẫu bitrate giảm. Câu tại báo cáo Claude §3 rằng mọi đợt downlink bắt đầu từ target giảm cần đính chính. Nhãn bắt đầu là tín hiệu của GCC. Mốc đó chưa xác định lớp radio nào gây ra đợt.
- Bỏ lần lượt từng phiên 15 MHz, trung vị còn 19,42–36,54. Riêng 32 đợt có OWD cao tại mốc đầu, trung vị là 28,92. Phép nhạy gộp đợt và proxy OWD trong báo cáo gốc vẫn chi phối cách đọc. Mẫu số chặn tại 1 s ở đa số đợt. OWD cũng có thể giảm do chính việc cắt tải của phía gửi. Số 24,97 đo tỉ số theo quy ước của run1 trong bốn phiên, chưa xác nhận độ khuếch đại của một sự cố radio vật lý.
- Brief ban đầu yêu cầu kiểm duyệt ở sự cố kế tiếp. `CHOICES.md` đã ghi gộp sự cố khi đợt trước chưa hồi, mã thực hiện cách gộp đó. Vì vậy kết quả tái lập ở đơn vị **đợt gộp**, có thể gom nhiều tác động vào một khoảng hồi. Không đổi định nghĩa sau khi thấy số; dùng phép nhạy S4 đã lưu khi thảo luận điều này.

[Số liệu độc lập](audit.json) · [Log tái lập](frozen_replay.log) · [Log thời gian](frozen_replay_time.log) · [Kết quả Claude](../REPORT.md)

## Dung lượng và quy nguyên nhân

Cộng riêng các file shadow theo phiên-hướng, khớp **71,40%** với proxy DCI và **48,95%** khi nhân dung lượng với 0,5. Ở hệ số 0,5, hai hướng xuống/lên lần lượt **83,91% / 14,10%** theo tổng thời gian từng hướng. Mã ghép mỗi target vào cả ô giây DCI chứa target, có thể dùng grant phát sau mẫu target. Mã nhân hiệu suất theo các grant của UE với tất cả PRB còn lại, suy rộng cả PRB mà UE chưa thực sự dùng, và mang hiệu suất cũ qua tối đa năm ô giây. DCI bỏ sót và giới hạn công suất uplink làm ước lượng có thể cao hơn dung lượng ứng dụng thật. Đây là proxy mô tả; vế dung lượng ở 100 MHz vẫn chưa chấm được. Dù bỏ vế proxy DCI theo phương án dự phòng của luật đã khóa, vế tỉ số ở 15 MHz vẫn đủ giữ H-AMP trong phép sàng. [Mã dung lượng Claude](../code/capacity_dci.py) · [Bảng theo phiên-hướng](../results/capacity/shadow_by_session.csv)

Đã kiểm mã phân loại tác giả Domino ở snapshot GitHub `64f24011`. `run_all.sh` gọi từng phiên với thư mục `detection_data/`; `data_loader.py` đòi 57 khóa từ các file MAT đồng bộ, và `decision_tree.py` chấm chuỗi qua các cửa sổ trượt. Bốn manifest dữ liệu PDC đang dùng có 0 file trong `detection_data/` và 0 file `events_detection.csv`. Chưa tái lập được nhãn nguyên nhân chính thức từ bộ đầu vào đó. Phép kiểm phụ trong phiên 0417 dùng thời điểm grant đầu tiên của bảy RNTI sau RNTI đầu làm dấu. Có **2/10** đợt nằm trong ±1 s, hoặc **3/10** trong ±2 s. Đây là đồng thời gian, thiếu thông báo RRC và bằng chứng ghép packet để kết luận nguyên nhân. Chưa tách được nguyên nhân HARQ, RLC, chờ grant, tải chéo hay WAN cho từng đợt. [Mã chạy chính thức](https://github.com/PrincetonUniversity/Domino-IMC/blob/64f24011a59b33e7fbff243033512943b88558a8/post_process/detector/run_all.sh) · [Mã nạp feature](https://github.com/PrincetonUniversity/Domino-IMC/blob/64f24011a59b33e7fbff243033512943b88558a8/post_process/detector/data_loader.py)

Đối chiếu Domino §6.2, PDF trang 11–12, thấy hơn 30 s trong 28/58 đợt ở 15 MHz, và 13/58 có `T_app ≤ 1 s` theo run1. Phát biểu “1%” ở bài tính từ anomaly detector và đường hồi nhanh của GCC. Code công bố dùng `loss_based_rate` với biến động trong cửa sổ, run1 dùng thời gian hồi `pushback_target_rate` theo đợt gộp. Đặt cạnh nhau để đối chiếu phạm vi, không chấm khớp/sai trị số 1% từ 13/58. Hình 21 chưa tái lập. [Domino, §6.2](https://doi.org/10.1145/3730567.3764434) · [Mã phát hiện hồi nhanh](https://github.com/PrincetonUniversity/Domino-IMC/blob/64f24011a59b33e7fbff243033512943b88558a8/post_process/detector/decision_tree.py#L288)

## Lithuania · Proxy khám phá ở độ phân giải một giây

Dùng mẫu V1 đã tải, WebRTC uplink VBR 720p/5 Mbps ở Vilnius, 2.444 ô giây thuộc 40 phiên. Bài nguồn §IV-D và §V, PDF trang 10–13, mô tả căn video và KPI radio theo giây. Mã đọc năm cột cần thiết cho mẫu, loại mọi cửa sổ thiếu bin. Mốc gần nhất với sự kiện radio là lần bộ đếm retransmission PCC LTE chạm phân vị 90 theo phiên và vượt nền năm giây. Radio proxy trở lại nền khi có hai ô liền dưới hoặc bằng trung vị nền. So VMAF giảm hơn 5 điểm hoặc thông lượng gửi giảm hơn 20% so với nền trong 0–2 s. Theo dõi tới 5 s. Các mốc là lựa chọn khám phá của Codex, dùng dữ liệu sẵn có, với phân vị tính từ toàn phiên.

| Số đếm | VMAF | Thông lượng gửi |
|---|---:|---:|
| Các đợt HARQ proxy có hai ô trở lại nền | 43/90 | 43/90 |
| Có giảm sau mốc HARQ trong 43 đợt | 5/43 | 2/43 |
| Có hồi trong 5 s trong nhóm có giảm | 3/5 | 0/2 |
| Hồi sau khi radio proxy về nền trong nhóm đã hồi | 1/3 | 0 trường hợp đã hồi |
| Vẫn chưa hồi ở hết cửa sổ 5 s dù radio proxy về nền | 2/5 | 2/2 |

90 đợt đến từ 36 phiên. Không suy độ tin cậy dân số từ 90 đợt lồng trong phiên. Tập này thiếu GCC target, OWD đồng hồ gói và dung lượng khả dụng. Cột HARQ là PCC LTE cho các cấu hình LTE/5G, không đại diện mọi sự cố NR hoặc mạng. VMAF có thể thay đổi do nội dung video. Kết quả cho thấy việc theo dõi trường hợp radio proxy giảm trước chất lượng là khả thi ở cấp giây. Việc xác nhận tỉ số và bóng hồi H-AMP trên nguồn độc lập vẫn **NOT_EVALUABLE** với mẫu hiện có. [Bài Lithuania, §IV–V](https://doi.org/10.1109/ACCESS.2025.3554340) · [Danh mục dữ liệu V1](../../../V1_check/DATASETS.md) · [CSV kết quả](lithuania_proxy_events.csv)

## Lệnh và phạm vi kiểm

Chạy từ `G0/P_premise` bằng Python của môi trường SMR, NumPy 2.5.3 và pandas 3.0.6.

```bash
/home/vantai/state-model-regret/.venv/bin/python -I code/analyze_amp.py \
  /home/vantai/papers/r2/rediscovery/datasets/G0P_Domino_PDC audit/frozen_replay
/home/vantai/state-model-regret/.venv/bin/python -I audit/audit_gate0_p.py \
  /home/vantai/papers/r2/rediscovery/datasets
sha256sum results/run1/{episodes.csv,sessions.csv,summary.json} \
  audit/frozen_replay/{episodes.csv,sessions.csv,summary.json}
```

Cả hai lệnh tính kết thúc exit 0. Kiểm nội bộ trong script dừng nếu tỉ số, mốc hoặc tổng shadow lệch; log cuối và JSON ghi kết quả. Không sửa kết quả run1 và không dùng proxy Lithuania để chấm lại luật Domino. [Mã kiểm](audit_gate0_p.py) · [Log kiểm cuối](audit_with_rnti.log)

Ba câu để đọc kết quả. 24,97 dùng mẫu số gì? Vì sao DCI còn trống không đo được dung lượng ứng dụng? Nguồn thứ hai cần thêm trường gì để kiểm H-AMP cùng định nghĩa?
