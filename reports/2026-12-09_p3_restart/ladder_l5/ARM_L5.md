# L5 ReSync-slot

Doan Van Tai phụ trách nghiên cứu. Codex triển khai ngày 09/12/2026 theo brief L5_RESYNC.

## Luồng thực thi

1. L5 dùng cùng hint và cùng cặp A3/TTT với L4. Khi HO hoặc radio link failure đến trước hint, L5 bắt đầu checkpoint tại HO. Hint sai chỉ được phát hiện khi HO tiết lộ đích. [Wrapper và dispatch](code/p3m/ladder.py#L80) · [Lập plan](code/p3m/resync_slot.py#L179)
2. START mở khoảng freeze nguồn. Checkpoint chụp tại cuối khoảng freeze. Chuẩn bị container đích bắt đầu song song. Archive đi trước trên link. Đích bắt đầu restore và nguồn bắt đầu forward FIFO khi archive đã đến. Mỗi input vào FIFO replay khi đã nhận đủ byte. §III-A/B, Hình 3–4, tr. 21047–21048. [Hai FIFO](code/p3m/resync_slot.py#L90)
3. Mốc ready là biên đầu tiên sau restore mà mọi input đã phát hành trước biên đó được replay. Nguồn vẫn phục vụ sau checkpoint và trước HO. Tại HO, plan ngừng lấy input phía nguồn, đợi hết watermark trước HO, rồi phục vụ ở đích. Input mới ở đích chờ sau watermark. §III-A/B/E, tr. 21047–21051. [Ready và drain](code/p3m/resync_slot.py#L77) · [Mốc chuyển đích](code/p3m/resync_slot.py#L179)
4. Bộ chấm giữ nguyên clock release, deadline, radio interruption và cross-edge path. Hai break ứng dụng dùng khoảng nửa mở, hợp nhất khi chạm hoặc chồng nhau. Frame đã vào catch-up vẫn có thể bị giữ ở break sau. Epoch được gắn theo release so với commit. [Departures và ingress](code/p3m/mobility.py#L348)
5. Hint sai dừng archive/FIFO ở đúng biên HO, tính cả phần payload chưa truyền xong. Fallback gọi cùng Cold của L1. Nếu checkpoint đang giữ nguồn, Cold bắt đầu khi checkpoint kết thúc. Byte sai đích đã nằm trong tổng copy và chỉ được cộng một lần vào inter-edge MB. [Tiến độ](code/p3m/resync_slot.py#L65) · [Fallback](code/p3m/resync_slot.py#L199) · [Hạch toán](code/runs/ladder.py#L69)

## Giả định

| Nhãn | Ánh xạ dùng trong pilot |
|---|---|
| A1 | Archive nén hệ số 1, dùng toàn bộ `ep.model.mb`. Tốc độ MB/ms là `ep.model.gb_s / 8` từ đường Cold hiệu dụng v1, đã gồm phần xử lý theo MB của calibration v1. Archive và FIFO input chia cùng ngân sách tuần tự. §III-B, Hình 4, tr. 21048. |
| A2 | Freeze checkpoint và restore mỗi pha trả `ep.model.overhead_ms` một lần. Chi phí tách riêng cho source setup, create và final local switch bằng 0 trong panel vì thiếu profile theo pha. Hàng đợi forward bắt đầu ở biên archive hoàn tất. 172 ms ở đối chứng lab bao gồm final replay và HO. Pilot chấm radio gap riêng theo ladder. §III-B, tr. 21047–21048 và §V-C, tr. 21056. |
| A3 | M10 ladder có release và byte của frame downlink được bảo vệ, cùng dirty-page rate tổng hợp. Một frame release với byte thực trong trace là proxy cho một input uplink gây cập nhật state. Input trong checkpoint được giữ để replay sau checkpoint. Dirty-page rate phục vụ L1–L4 và oracle copy theo v1. Kích thước dirty page và lưu lượng rival không tạo input replay. Kiểm thêm hệ số byte 0,5 và 2 với knobs đã chọn trên train. §III-E, tr. 21049–21051 và §VI, tr. 21057. |
| A4 | `λ` bằng fps danh định của cell. Mỗi input cần một đơn vị công replay. `μ/λ ∈ {1.5, 3, 10}` là giả định cho workload ladder. FIFO dùng ngân sách 0,5 ms/slot và cho công dư sang item kế tiếp trong slot. Cảnh báo capacity dùng byte item lớn nhất trong cửa sổ nhân fps làm cận bảo thủ cho kích thước trung bình, kết hợp với `μ > λ`. Pilot dùng tiến độ hữu hạn kể cả khi điều kiện này thiếu. §III-E, tr. 21049–21051. |
| A5 | HO ladder là tín hiệu kết thúc source input. Đích khởi phát output khi restore và drain xong. Khoảng radio gap bám engine. RLF dùng cùng radio event. Fallback sai đích và việc tuần tự hóa hai checkpoint là quy tắc ladder. §III-A/B, tr. 21047–21048, §III-D, tr. 21049 và §V-D, tr. 21056–21057. |
| A6 | CPU ứng dụng được biểu diễn bằng thời gian checkpoint/restore, đường Cold hiệu dụng và công replay. Source application ngoài freeze dùng logic sẵn có của engine. Pilot đo CPU-s của simulator riêng. Byte đường vòng và RLC FIFO được hạch toán theo v1. Link tải archive/input trong ReSync nối tiếp hai FIFO, còn độ trễ gói đi vòng theo penalty v1. Runtime CRIU, FS, socket, retransmission và sai lệch state giữa hai replica nằm ngoài mô hình. §III-B/E, tr. 21047–21051 và §VI, tr. 21057–21058. |

## L5-coord

Nhánh sensitivity dùng logic START qua ngoại suy nhân quả và timer reset của Algorithm 1. Dùng ngưỡng 2,5 dB, TTT 0,5 s, horizon 13 s và cửa sổ 2 s của Bảng IV. Dữ liệu là chênh RSRP lịch sử toàn tuyến mô phỏng M10 được lấy mỗi 20 ms. Fit OLS có thể bắt đầu từ hai timestamp, rồi dùng cửa sổ trượt đầy đủ. Predictor chỉ đọc mẫu đến tick START. §III-C, Algorithm 1, tr. 21048–21049 và §V-D, Bảng IV, tr. 21056–21057. [Predictor](code/p3m/resync_slot.py#L142)

**A7.** RSRP làm proxy RSSI. Dùng hằng số 13 s của Bảng IV ở bước horizon thay cho lookup workload riêng. Sau ready, chênh lệch quan sát dưới −6 dB liên tục 3 s hủy attempt và tính byte đã gửi. Sau khi hủy, dùng L1 ở HO. Mô hình hai cell có một candidate MEH quan sát được, nên nhánh này dùng đích do bộ dự báo chọn và bỏ qua cờ đúng của hint L4. §III-C, Algorithm 1 và §V-D, Bảng IV.

**A8.** Coordinator có thể START trước crop của M10. Khi đó checkpoint vẫn nằm trên clock toàn tuyến, nhưng chỉ replay các frame có trong trace tải của M10. Hint chung có lead dài hơn phần warm-up của crop cũng chịu giới hạn này, ví dụ mức 500 ms ngoài pilot. Khảo sát này giữ radio, link, profile, overhead và khoảng input của ladder. Bảng IV dùng SUMO, ns-3 và thời gian migration 6,5–8,0 s, còn nhánh này lấy thời gian migration từ hai FIFO slot. §V-D, tr. 21056–21057.

## Tuning, oracle và telemetry

Cả hai nhánh có 8 cặp radio nhân 3 hệ số replay, thành 24 cấu hình mỗi nhánh. Train 18000–18009 chọn số frame đạt W200 cao nhất, tiếp theo là số frame rival đạt cao nhất, rồi thứ tự lưới cố định. Pilot 88100–88101 chấm W100 và W200. Oracle chính dùng 112 lựa chọn L0–L4/REF, 24 lựa chọn L5 và menu hold/commit v1. Copy-based oracle dùng bộ ứng viên v1. L5-coord và hai phép đổi kích thước input nằm ngoài hai menu. [Knobs](code/p3m/ladder.py#L28) · [Tuning và ghi raw](code/runs/ladder.py#L98)

Mỗi plan L5 ghi START, snapshot, archive, restore, ready, input watermark, drain, tổng item, phần công replay, byte hữu ích và byte sai. `ready_at` ghi ready đầu tiên đến HO. `drain_at` có thể nằm sau HO hoặc sau horizon mô phỏng. `complete` xác nhận drain hoặc fallback kết thúc trong horizon. Fallback ghi payload Cold theo quy ước tính trọn của L1. Deadline chấm theo cùng horizon ngay cả khi một cấu hình mở rộng có fallback chưa xong. Giá trị slot nhân 0,5 để ra ms. [Schema](code/p3m/resync_slot.py#L22) · [Phép đo runtime](code/runs/ladder.py#L124)

[PDF ReSync, Scheuer et al., IEEE TMC 25(11)](/home/vantai/papers/r2/p3restart/paywalled/ReSync_Coordinated_Live-Migration_for_Stateful_Containers_in_Mobile_Edge_Computing.pdf) · [Đặc tả slot](../resync_spec/RESYNC_SPEC.md)
