# Các arm của L_FIX

Ngày 09/12/2026. Doan Van Tai phụ trách nghiên cứu. Codex cập nhật đối chiếu cấp slot theo brief L_FIX.

Mọi arm dùng cùng tám cặp A3 offset và TTT, theo dB và ms. Các cặp là (3, 0), (3, 40), (4, 40), (5, 64), (3, 80), (3, 160), (3, 256), (3, 320). Lọc L3 fc4, hysteresis 1 dB, nhịp đo 20 ms và cap anchor cộng 320 ms theo harness cũ. Tất cả điểm tại cap được chấm. RLF có thể ép chuyển trước cap. EDF-drop-530 dùng weight 1 cho toàn bộ arm và copy-based oracle. [TS 38.331 §5.5.3.2, §5.5.4.4 và TimeToTrigger](https://www.etsi.org/deliver/etsi_ts/138300_138399/138331/18.01.00_60/ts_138331v180100p.pdf) · [Lưới radio](code/p3m/ladder.py#L26) · [Hàm A3](code/p3m/coupling.py#L36)

## Giai đoạn 1 · Các đối chứng cơ bản

**L0 No migration.** Khi A3 và RLF kích hoạt radio handover, ứng dụng vẫn ở edge nguồn. Lưu lượng gửi sau HO chịu penalty qua site. Tám cấu hình radio, quan sát RSRP và trạng thái radio. ShareOn §IV.D Fig. 6 dùng đối chứng no migration. Li et al. 2019 §III.A và §IV.B dùng đối chứng giữ ứng dụng ở fog gốc, kể cả khi giao tiếp qua cell mới. [Code L0](code/p3m/ladder.py#L144) · [ShareOn](https://winlab.rutgers.edu/~sumitm/documents/Sumit_container_migration.pdf) · [Li et al.](https://research.chalmers.se/publication/509196/file/509196_Fulltext.pdf)

**L1 Reactive stop-and-copy, follow me.** Khi radio bắt đầu handover và biết đích thật, đóng băng state, gửi đủ state theo đường Cold đã fit theo họ ứng dụng rồi phục vụ ở đích. Tám cấu hình radio. MOSE §II.A định nghĩa Cold, §V.B Tables I–II và §VI.A Table III dùng Cold làm đối chứng. EdgeWarp §6.2 Fig. 8 dùng coordinated reactive. ReSync §V.C Fig. 15 dùng Cold, với trigger chủ động riêng trong panel cộng handover penalty. [Code L1](code/p3m/ladder.py#L86) · [MOSE](https://doi.org/10.1109/TNSM.2025.3579051) · [EdgeWarp](https://doi.org/10.1145/3769102.3770610) · [ReSync](https://doi.org/10.1109/TMC.2026.3716750)

**L2 Reactive iterative pre-copy.** Khi radio tiết lộ đích, bắt đầu snapshot và giữ phục vụ từ nguồn qua đường cũ. Dùng snapshot hoàn tất và residual quan sát được để chốt sau 1, 2 hoặc 3 vòng, có thể chốt sớm khi residual bằng 0. Lúc chốt, đóng băng và gửi dirty residual. Tám cặp radio nhân ba giới hạn vòng thành 24 cấu hình. Clark et al. §2.1 và §4 định nghĩa pre-copy. MOSE §V.B Tables I–II và §VI.A Table III dùng Iterative PreCopy. ReSync §V.C Fig. 15 dùng Pre-copy một vòng sau khi đo bão hòa checkpoint. Trigger của L2 là reactive theo brief. [Code L2](code/p3m/ladder.py#L149) · [Clark et al.](https://www.usenix.org/conference/nsdi-05/live-migration-virtual-machines) · [MOSE](https://doi.org/10.1109/TNSM.2025.3579051) · [ReSync](https://doi.org/10.1109/TMC.2026.3716750)

## Giai đoạn 2 · MOSE

**L3 MOSE-MD.** Thực thi nhánh giảm downtime trong Fig. 5 và §IV.A.3, trang 4831–4832. Dùng size, dirty-set, dirty rate và tốc độ link để tính cận tổng thời gian. Khi predump cộng final stop-and-copy vượt target, chuyển Cold. Nếu đạt, chọn số vòng tối đa trong target. Một predump là PreCopy với I bằng 0, còn nhiều vòng là Iterative PreCopy. Có 24 cấu hình từ tám cặp radio và target tổng thời gian 50/100/200 ms. Dùng profile trước HO và tiến độ snapshot khi chạy. Đây là logic chọn MOSE-MD trên copy model của harness với dirty-set aggregate và overhead chung tại final stop. Việc tái lập PAM theo CPU, CRIU, COAT và nhánh MOSE-MR cần dữ liệu khác. CORMO-RAN §IV dùng MOSE cho SM-MD và SM-MR, rồi đánh giá các arm với SDL ở §V. [Code L3](code/p3m/ladder.py#L104) · [MOSE](https://doi.org/10.1109/TNSM.2025.3579051) · [CORMO-RAN](https://research.chalmers.se/publication/553297/file/553297_Fulltext.pdf)

## Giai đoạn 3 · EdgeWarp

**L4 EdgeWarp hai pha.** Khi nhận hint, nguồn duyệt key theo tốc độ cập nhật tăng dần. Key đã nhận có xác suất dirty dựa trên tuổi snapshot tại HO. Key truyền dở hoặc chưa truyền nằm trong blocking residual. Có tám cặp radio. Hint sai truyền lại từ cold ở đích thật và tính byte background lãng phí đúng một lần. Thiếu lead dùng cold. §4.3 và §6.3 mô tả bộ dự báo và độ đúng theo trace. §4.4 mô tả metadata theo key và residual. CarMap dùng đường fit Table 4. EMP và SimApp chỉ dùng làm sensitivity do kết quả Table 5 và Fig. 13. [Mô hình và hiệu chuẩn](CALIBRATION.md) · [EdgeWarp §4.3–4.4, §6.3–6.5](https://doi.org/10.1145/3769102.3770610).

## Giai đoạn 4 · ReSync và CSM

L5 ReSync-slot và CSM-slot dành cho lượt sau. Stub `resync_plan` được giữ. Hai cơ chế chuyển tiếp và replay input hoặc chạy hai renderer có thể đạt nhiều frame hơn copy-based oracle của lượt này. [ReSync-slot](../resync_spec/RESYNC_SPEC.md) · [CSM-slot](../resync_spec/CSM_SPEC.md) · [Stub](code/p3m/ladder.py).

## REF và copy-based oracle

**REF static.** Tham chiếu ablation của họ S_WAIT_P, một cấu hình cho mỗi cell. Menu ghép hold 0/80/160/320 ms với ready, thêm first tại hold 80 ms, tổng 40 lựa chọn. Ready chờ snapshot đã cài đặt rồi commit khi residual cần tối đa 2 ms truyền hoặc đã xong ba vòng. First chốt từ lúc có snapshot đầu tiên và đã tới HO. Dùng A3, hint và progress, tính byte lãng phí nếu hint sai. Trạng thái used-by không áp dụng. [Code REF](code/p3m/ladder.py#L127) · [S_WAIT_P](code/p3m/readiness.py#L42)

## Tuning và tập ứng viên của copy-based oracle

112 cấu hình trước khi hợp nhất các trace score giống nhau. Mỗi arm và cell chọn trên 10 seed train bằng W200 trung bình cao nhất, sau đó ít mất rival hơn, cuối cùng theo thứ tự khai báo từ cấu hình đơn giản. Radio dùng cùng tám cặp, L2/L3 thêm ba lựa chọn, REF có năm lựa chọn ablation. Trong train, L1 canonical (3, 0) tạo hằng số so sánh rival trên cùng seed. Kết quả held-out dùng L1 đã tune. W100 dùng lại điểm được train trên W200. [Code tuning](code/runs/ladder.py#L96)

Copy-based oracle tối đa số frame đạt hạn, riêng cho W200 và W100, trên hợp của 112 cấu hình và tối đa 72 cặp hold/commit. Hold tính sau anchor từ 0 đến 320 ms bước 40 ms. Commit so với HO thực tế tại −80, −40, 0, 20, 40, 80, 120, 200 ms, có lọc mốc ngoài đoạn copy khả thi. Copy-based oracle biết trước đích, hint, quỹ đạo radio và rival, thời điểm HO/RLF, toàn bộ arrival và deadline, tiến độ copy và hàng đợi mỗi lịch gây ra. Trong menu riêng, copy-based oracle mở copy với đích thật ở min của anchor, hint và HO. Link, scheduler, outage và volume vẫn được tính. Cận solo chỉ tỉa nhánh không thể tăng mục tiêu chính, các điểm bằng nhau giữ phương án hiện hành. Tập ứng viên nhập trực tiếp cả 112 plan đã thực thi của L0 đến L4 và REF, gồm mọi pair radio và mọi knob copy tương ứng. L4 chuyển đúng cùng Plan key-level vào scorer và tập ứng viên. Code yêu cầu đúng tập khóa trước khi tối ưu và assertion kiểm dominance trên cả 112 cấu hình ở từng episode và cửa sổ.

Best published chọn hồi cứu trong 5 điểm đã tune của L0–L4. Best static hindsight chọn một điểm cho mọi seed chấm trong 112 cấu hình. Best per seed hindsight chọn riêng cho từng seed cùng menu đó. Copy-based oracle thêm menu hold/commit. Ba bước hồi cứu được tính riêng theo cửa sổ. [Copy-based oracle](code/p3m/ladder.py#L181) · [Headroom](code/runs/ladder.py#L177)
