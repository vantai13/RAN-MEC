# Lưới L_LADDER

Ngày 09/12/2026. Doan Van Tai phụ trách nghiên cứu. Codex lập cấu hình theo brief L_LADDER.

## Miền chính

7 profile × 2 môi trường × 3 tốc độ × 2 nhịp × 3 budget × 3 old-path penalty tạo 756 cell. Miền chính dùng các profile và xác suất hint có nguồn cùng các giả định radio và đường truyền của harness cũ. Đây là tổ hợp cấp mô hình. Chưa có phép đo đồng thời radio, link, state và XR trên cả 756 tổ hợp.

| Profile | State MB thập phân | Dynamic trên toàn state | Nguồn |
|---|---:|---:|---|
| CarMap | 2,30 | 4,1% | EdgeWarp §6.4.1 Table 4 |
| CarMap | 4,30 | 47,1% | EdgeWarp §6.4.1 Table 4 |
| CarMap | 5,40 | 57,3% | EdgeWarp §6.4.1 Table 4 |
| EMP | 0,46 | 100% | EdgeWarp §6.4.2 Table 5 |
| SimApp | 3,00 | 20% | EdgeWarp §6.5.2 Fig. 13 |
| SimApp | 3,00 | 60% | EdgeWarp §6.5.2 Fig. 13 |
| SimApp | 3,00 | 100% | EdgeWarp §6.5.2 Fig. 13 |

| Trục | Mức và cách áp dụng | Nguồn |
|---|---|---|
| State writes | 50 cập nhật/s trên mỗi dynamic object. Harness quy đổi 50 × dynamic MB mỗi giây, chặn dirty-set ở dynamic MB | EdgeWarp §6.5.2 cho SimApp. Với CarMap và EMP, rate là ngoại suy của mô hình R1A. |
| Link | 1 Gb/s, hai copy path có cùng cận serialization | Brief và MOSE §V.B, 1 Gb/s khả dụng trong testbed. |
| Radio | UMa 500 m, UMi 200 m, NLOS, 3/30/60 km/h, slot 0,5 ms | R2A PARAMS, TR 38.901 Tables 7.2-1 và 7.4.1-1, M10. Ba vận tốc là các mức của harness. |
| XR | 60/90 fps, budget từ release 10/15/20 ms. UMi CG 30 Mb/s, UMa VR 45 Mb/s danh định. Rival 8 Mb/s mỗi luồng, 1 rival mỗi site, tải đích 0,9. Giữ bitrate khi đổi fps | R2A PARAMS, M10 M2_params/params.yaml, TR 38.838 Tables 5.3.1-1 và 5.4.1-1. Budget từ release là cách áp dụng của harness. |
| Edge path | 3 ms một chiều cộng X 2/5/10 ms khi qua site, catch-up 120 fps | R2A PARAMS, R1A PARAMS và M10 G3. Các mức X là giả định cũ, 20 ms dành cho sensitivity. |
| HO và RLF | Interruption 20 ms, cap 320 ms, Qout proxy −6 dB, T310 và recovery 100 ms | R2A PARAMS và TS 38.331 §5.3.7, §5.3.10. Interruption, cap, Qout và recovery là mức đại diện của harness. |
| Hint | Driving 92,9%, train 97,7%, miscellaneous 92,4% đúng trên handover tại lead 100 ms. Mẫu số theo lớp chưa được in | EdgeWarp §6.3 Fig. 9. Gán driving tại 30/60 km/h, miscellaneous tại 3 km/h. Gán lớp là quy ước của harness. Train class chỉ vào sensitivity. |
| Lead | Mốc hint là 100 ms trước A3 danh định 3 dB/40 ms trên trace seed. Lead tới HO thực tế thay đổi theo quỹ đạo, timer và RLF | EdgeWarp §6.3 và §6.5.1, R2A PARAMS. |

Nguồn của bảng. [EdgeWarp](https://doi.org/10.1145/3769102.3770610) · [MOSE](https://doi.org/10.1109/TNSM.2025.3579051) · [TR 38.901](https://www.etsi.org/deliver/etsi_tr/138900_138999/138901/19.03.00_60/tr_138901v190300p.pdf) · [R2A PARAMS](../../2026-12-08_p3_loop/R2A_coupling/PARAMS.md) · [R1A PARAMS](../../2026-12-08_p3_loop/R1A_commit/PARAMS.md)

Nhãn sourced_profiles yêu cầu đúng cả cặp size và dynamic, link 1 Gb/s, lead danh định 100 ms, X ≤10 ms và ghi đều. Ngưỡng 30 MB/s của R2A được thay bằng profile cụ thể vì nguồn mới báo tới 100% dynamic. Hint Bernoulli tái lập biên xác suất Fig. 9. Tương quan giữa lỗi hint và radio chưa có dữ liệu, nên replay giả thiết các random stream riêng. Shadow, fading và frame generator giữ theo R2A qua seed chung. [Miền thực thi](code/p3m/ladder.py#L45) · [Cấu hình runner](code/runs/ladder.py#L24)

## Sensitivity

35 cell gồm 7 đổi riêng link lên 10 Gb/s, 7 đổi riêng X lên 20 ms, 20 kiểm lead và lớp hint ở CarMap 5,4 MB và 1 stress 4 rival/site, X 20 ms, interruption 50 ms. Lead Fig. 12 là 5/10/50/75/100/200/500 ms. Ngoài 100 ms, giữ xác suất Fig. 9 làm giả định sensitivity để đọc tác động riêng của lead. Nguồn mô phỏng 49 MEC server ở §5.1 dùng link liên MEC 10 Gb/s. CORMO-RAN §IV báo NIC 10 Gb/s và tốc độ dành cho SM-MR hoặc SM-MD là 1 hoặc 5 Gb/s. [EdgeWarp](https://doi.org/10.1145/3769102.3770610) · [Nguồn 10 Gb/s §5.1](https://doi.org/10.1186/s13638-020-01805-2) · [CORMO-RAN](https://research.chalmers.se/publication/553297/file/553297_Fulltext.pdf)

## Cohort và metric

Hai cửa sổ đều bắt đầu tại anchor trừ 50 ms và kết thúc ở biên chung bảo phủ radio và state cộng W. W200 là chính và W100 là phụ. W là phần kéo dài sau biên chung. Với cùng cell và seed, mọi arm dùng cùng release, frame size, deadline và cohort. Đơn vị episode là một lần radio handover, kể cả khi L0 giữ edge nguồn. Báo frame đạt hạn trên mỗi handover và miss trên toàn bộ frame sinh ra trong cohort. [Cohort](code/p3m/mobility.py#L221)

Cột overhead trong manifest giữ schema Cell cũ. Hai đường copy của ladder lấy overhead và goodput thực thi từ kết quả fit. [Import hệ số](code/p3m/ladder.py#L10) · [Hiệu chuẩn](CALIBRATION.md)

Blocking đo từ HO tới state hoàn tất, bằng 0 nếu xong trước HO và để trống với L0. Service freeze đo riêng. Inter-edge MB gồm state, byte nhầm đích, byte copy dở, payload remote và byte FIFO chuyển cell còn tồn của cohort. Payload/FIFO được cộng volume. Harness dùng penalty path cố định và chuyển FIFO tức thời tại HO, nên các byte này chưa tranh hàng đợi với state copy. Scheduler tính airtime cạnh tranh theo slot. Rival loss lấy số frame đạt của L1 đã tune trừ số đạt của arm, chia rival offered chung, đổi sang điểm phần trăm rồi trung bình theo seed. Giá trị âm là cải thiện cho rival. RLF là tổng sự kiện qua các episode của dòng. [Metrics](code/runs/ladder.py#L68) · [FIFO và slot scheduler](code/p3m/coupling.py#L145)
