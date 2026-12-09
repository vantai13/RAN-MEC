**Người thực hiện** Codex (job R2B, theo brief do Claude soạn). Tác giả chưa đọc.

# R2B | Chuyển replica theo readiness và fence hai epoch

**Người phụ trách** Doan Van Tai.

## Mục tiêu

Đo liệu chọn frame takeover theo readiness quan sát được và mở fence khi frame cũ đã giao đủ hoặc hết hạn có giảm frame XR trễ ở cùng ngân sách GPU so với takeover theo cap cố định hay không. Bước 1 so headroom của oracle tại 2, 5, 10, 20 và 40 GPU-ms. Bước 2 đo các arm online và hai reformulation nếu lưới local còn headroom.

## Công trình gần nhất

CSM dùng dual rendering và chuyển session có điều phối. Falcon dùng dual routing, replay có chặn output và marker thứ tự. TS 23.548 cho phép source và target PSA kết nối đồng thời và nhắc đến ranh giới video frame khi chọn thời điểm chuyển. Chưa xác nhận được tổ hợp deadline từng frame, readiness quan sát được và fence theo trạng thái giao frame trong các nguồn đã kiểm. CSM còn thiếu full text. [PRIOR](PRIOR.md) · [CSM cần đọc](PAYWALLED.md)

## Mô hình và thay đổi code

Bộ chạy giữ radio, traffic XR và EDF-drop-530 của M10. R1A cung cấp state-transfer timeline và G3 stop-and-copy. R1B cung cấp G6 End Marker và phần kiểm clock. Target đã đặt nóng cài snapshot rồi catch up với input từ mốc snapshot. Phân phối Beta đặt CV của residual replay và warm-up, với thời gian danh định từ lượng input trong khoảng truyền. Bản sao cùng logical ID đi qua old/new path riêng. Tuỳ arm, PSA cho cả hai đi tiếp, chỉ cho output đương nhiệm đi tiếp, hoặc chuyển bản có cơ hội đạt deadline sớm nhất. Old path nhận thêm delay X nếu frame phát từ trigger.

Fence M2 lấy manifest epoch cũ sau 1 ms, hoàn tất PDUs theo ACK trong mô hình sau 1 ms, và cho phép hết hạn tại deadline + 1 slot. Nó mở khi mọi frame cũ đứng trước đã nhận đủ hoặc hết hạn. Phần model đã cho thêm reform dùng cận peak TBS để xác định frame cũ không thể giao đúng hạn ngay khi bản đó đến PSA. Slot simulator sử dụng CQI và trace chung theo seed. Controller online chỉ dùng CQI đã báo trước slot quyết định. [Mô hình](code/p3m/dualexec.py) · [Slot simulator](code/p3m/sim.py) · [Tham số](PARAMS.md)

Cohort gồm frame có release từ 50 ms trước trigger đến hết cận thời gian thay đổi cộng W, cùng IDs trong mọi arm. Điều kiện met là giao đủ PDU trước hoặc đúng slot `release + B_app − 1`. Mỗi seed có một control chung. Load attainability dùng cờ M10 và capacity pre-trigger. Rival XR tính theo frame, BE tính theo byte của packet phát trong cohort. GPU-ms chính là phần thời gian đặt thêm một GPU target khi source vẫn chạy, gồm cả replay. CSV giữ riêng thời gian hai bên có thể xuất frame. Duplicate đến gNB và duplicate byte đã qua air được đo riêng. [Cấu hình](code/runs/r2b_config.py) · [Chấm điểm](code/runs/r2b_score.py)

## Baseline và cách tune

| Arm | Logic và knob |
|---|---|
| B1 | Dùng R1A `decide` chọn commit theo residual truyền 0,5/2/5 ms hoặc số vòng 1/3, sau đó dùng G3 có break và catch-up. Mã tại `p3m/migration.py:115`, `p3m/traffic.py:113`. [State timeline](code/p3m/migration.py) |
| B3 | Commit tại fixed cap hoặc hard trigger limit, cap tính từ snapshot install. Tune cap và chọn cho cả hai copy qua gNB, chỉ giữ output nguồn đến cap, hoặc dedup ở PSA bằng cận khả thi vật lý. Hai lựa chọn sau giữ baseline mạnh khi EDF-drop gom byte cùng logical frame. Mã tại `p3m/dualexec.py:191`. [B3](code/p3m/dualexec.py) |
| B3h | Fixed cap kèm G6 marker. Tune cap và hai mức hold tại hoặc trên nominal của cell. Mã tại `p3m/dualexec.py:203` và `p3m/dualexec.py:232`. [Arm grid](code/runs/r2b_config.py) |
| B3t | Fixed cap kèm early release bằng timer cấu hình từ first-new ingress. Tune cap và timer 0 hoặc H/2. Mã tại `p3m/dualexec.py:205` và `p3m/dualexec.py:234`. [Arm grid](code/runs/r2b_config.py) |
| M1 | Chọn frame đầu có readiness và dự báo CQI/TDD kịp deadline. Nếu không có frame như vậy, commit ở cap. Giữ baseline marker G6 khi kiểm phần readiness. Tune cap và margin 0/0,5/1 ms. [Readiness gate](code/p3m/dualexec.py) |
| M2 | Takeover như M1 và thêm dedup cùng release theo drain/expiry. M2q đổi CQI estimator sang median 4 ms. M2e bổ sung terminal proof theo peak TBS. Dùng cùng lưới cap/margin như M1. [Fence và reform](code/p3m/dualexec.py) |
| OR | Hindsight chọn mốc takeover và thời điểm mở chung cho epoch, duyệt timer mỗi 0,5 ms trong 0–20 ms, marker, rule drain và các lựa chọn copy. Mỗi seed tôn trọng cùng trần peak GPU-ms. Kiểm riêng envelope có thêm B1. [Oracle](code/runs/r2b.py) |

Chọn knob trên 18000–18009, giữ khi chấm 28000–28009. Với mỗi method, tìm fixed baseline hoặc mix hai baseline mạnh nhất dưới ngân sách overlap trung bình quan sát trên train. Giữ trọng số khi sang explore và ghi chênh lệch overlap thực. CSV frontier cho phép kiểm thêm quan hệ dominance theo protected loss, rival loss, overlap và byte trùng. [Train và matching](code/runs/r2b.py)

## Kết quả theo vùng

Premise core hoàn tất 14/14 cell với 123/140 cặp seed đạt tải. Tại cả W100 và W200, 4/4 loss cell source-anchored và 5/5 loss cell sensitivity có gain oracle dưới 0,5 frame/cutover tại tất cả năm ngân sách. Gain lớn nhất của cụm reviewer là 1/3 frame/cutover. Cụm reviewer có 72/80 cặp seed đạt tải. [Premise theo vùng](results/scored_premise/regions.csv) · [Từng budget](results/scored_premise/summary.csv)

Online trên 8/8 cell của cụm reviewer cho 0/4 loss cell có cận dưới CI dương cho từng arm M1, M2, M2q và M2e ở từng W. Cả ba biến thể fence có gain cao nhất 4/9 frame/cutover, ở ngoài nhóm loss cell. Sweep hold và replay đang chạy. [Reviewer theo vùng](results/scored_reviewer/regions.csv) · [Nhật ký](TRIALS.md)

## Cơ chế và dự đoán phụ

Đã chuẩn bị sweep CV trong hai trigger, sweep hold theo X, và so hai reformulation trên cùng cap/margin để đo cơ chế. Kết quả xác nhận sẽ dựa trên các seed explore ghép.

## Nhãn theo R2_COMMON §5

Chờ chấm các tranche local và kiểm tra oracle. Các pilot dùng một train và một explore seed trên mỗi cell chỉ để định thời và kiểm đường chạy.

## Những gì chưa làm

Lưới Descartes vượt giới hạn laptop 20 phút. [RUNPLAN](RUNPLAN.md) ghi lệnh GCP và input SHA-256. Thí nghiệm hiện là slot simulation với residual replay và tín hiệu ACK giả định. Full text CSM và calibration rerender/replay XR vẫn thiếu.

## Bước tiếp theo đề xuất

Hoàn tất phần thử local, chấm cả W100 và W200, rồi đối chiếu định lượng với tiêu chí giữ hoặc loại trong brief.

## Phần Claude tiếp nhận và nhãn cuối (09/12/2026)

**Người thực hiện** Claude, tiếp nhận sau khi workspace Codex hết credit lúc khoảng 23:59 ngày 08/12. Không đổi code, ngưỡng hay lưới của Codex. Tác giả chưa đọc.

**Hai sweep cơ chế bị ngắt.** Khi Codex dừng, sweep hold và sweep replay đang chạy cũng dừng theo. Sweep hold có 9 cell đủ dữ liệu, sweep replay có 1 cell. Claude chấm phần hold đã có bằng chính `runs.r2b_score` của job vào thư mục mới [claude_scored_hold_partial](results/claude_scored_hold_partial/), log ở `results/claude_scored_hold_partial.log`. Phần replay quá ít nên không chấm.

**Kết quả premise.**
| Phần | Cell | Cặp seed đạt tải | Loss cell | Loss cell có OR gain dưới 0,5 ở cả 5 ngân sách |
|---|---|---|---|---|
| Premise core, CV 0 tới 1 | 14 | 123/140 | 9 ở mỗi W | 9/9 ở W100 và W200 |
| Sweep hold, CV 1, 9 cell đã có | 9 | 81/90 | 5 ở mỗi W | 5/5 ở W100 và W200 |

Nguồn số là `results/scored_premise/regions.csv` dòng `all` và `results/claude_scored_hold_partial/regions.csv`. Kiểm oracle không có lần đảo cận nào.

**Phương pháp online.** Trên 8 cell của cụm reviewer, M1, M2, M2q và M2e đều có 0/4 loss cell với cận dưới CI dương ở cả hai W (`results/scored_reviewer/regions.csv`).

**Dự đoán cơ chế 2 trên sweep hold.** Gain thêm của fence so với M1 cùng knob tăng theo hold, trung bình 0 ở hold 0, 0,222 frame ở hold 5 ms và 1,0 frame ở hold 10 ms. Nhưng M1 so với fixed cap lại giảm theo hold, từ 0 tới 0,16 frame ở hold 0 xuống −0,84 tới −0,94 frame ở hold 10 ms. Cộng hai hiệu trung bình này theo từng mức hold và X cho M2 so với fixed cap trong khoảng 0 tới 0,17 frame. Đây là phép cộng xấp xỉ của Claude, chưa được chấm thành một contrast riêng. Fence chỉ sửa phần mà takeover sớm tự gây ra khi có hold. Số lấy từ `results/claude_scored_hold_partial/mechanism.csv`, trung bình theo X.

**Nhãn KILL** theo phép thử tiền đề của brief. Tỷ lệ loss cell có OR gain dưới 0,5 ở mọi ngân sách là 9/9, vượt ngưỡng 2/3. Phạm vi của nhãn là lưới core 14 cell và cụm reviewer. Lưới Descartes đầy đủ cần khoảng 10^7 tới 10^8 CPU-s theo RUNPLAN nên không chạy. Claude không coi việc thiếu lưới đầy đủ là lý do giữ hướng này, vì oracle với cùng ngân sách overlap đã không vượt được fixed cap đã tune.
