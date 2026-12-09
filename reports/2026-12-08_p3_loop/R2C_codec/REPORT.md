**Người thực hiện** Codex (job R2C, theo brief do Claude soạn). Tác giả chưa đọc.

Doan Van Tai phụ trách nghiên cứu. Báo cáo đang cập nhật số liệu sau khi hoàn tất lưới thu gọn.

## Mục tiêu

Đo phần mất thêm do dependency của frame XR khi đổi replica trong bảo trì và thử bộ tiền xử lý refresh tại encoder đích. Cấu hình radio tại cả hai replica dùng EDF-drop-530 của M10. Cohort được đóng tại trigger bảo trì.

## Công trình gần nhất

Chen et al. thích nghi intra refresh theo tỷ lệ mất gói và motion. Maura et al. và Korneev et al. đo đánh đổi IR trong cloud VR. ARMA đưa thông tin RAN cho điều khiển ở mức GoP trong video analytics. TS 23.501 và TS 38.300 mô tả PSI và discard theo độ quan trọng của PDU set. Tổ hợp định kích thước refresh sau đổi replica theo RAN cùng PSI là **not confirmed in the sources checked**. [Đọc có định vị](PRIOR.md)

## Mô hình và thay đổi code

M10 G3 với break presync 7 ms và path 3 ms dùng chung. B3 trả thêm 3.110.400 byte cho một DPB tham chiếu và break tổng 114 ms. Mô hình dùng I/P, một chuỗi dự đoán với P disposable xen kẽ trong GoP hữu hạn và 24 vùng refresh. Frame *met* khi đủ PDU tới release deadline. Frame *usable* còn cần toàn bộ nội dung tham chiếu có thể giải mã. PLI dùng thời gian một RTT tính từ lúc phát hiện, gộp khi có lệnh chờ. Với 0,5 ms mỗi slot, deadline đúng bằng release + B_app − 1 slot.

Cohort dùng lookback 50 ms. Sau trigger, thời gian quan sát bao gồm cả chu kỳ refresh dài nhất hoặc break B3 cùng thời gian ổn định, cộng W bằng 100 hoặc 200 ms. Từng seed và window dùng đúng một no-cutover control với cấu hình incumbent. Một radio trace và một workload đối thủ dùng chung cho mọi arm. Báo cáo dùng model offered bitrate 30 hoặc 45 Mb/s. Cùng mức danh định, các arm có thể dời byte trong thời gian quan sát. Phần dư hạch toán ở 256 frame sau mọi deadline đo; CSV lưu cả byte thực trong cohort và byte của phần bù. Mô hình chưa đo chất lượng hình ảnh tại cùng bitrate. [Codec](code/p3m/codec.py) · [Cấu hình và runner](code/runs/r2c.py) · [Sổ tham số](PARAMS.md)

## Baseline và cách tune

B0 khởi động lạnh và phát I tại takeover, sau đó đáp PLI bằng I. B1 luôn refresh và phân bổ byte intra trong frame có kích thước không đổi. B2 chia toàn bộ refresh takeover theo K cố định. B3 giữ một ref từ nguồn, trả chi phí copy và tránh I do bản thân sự kiện takeover. B1 có sáu period 2/3/4/6/8/12 frame. B2 có sáu K 2/3/4/5/6/8. B0 và B3 cố định như brief. Tham số ở code/runs/r2c.py dòng 41–51, cold reset và chọn IDR ở code/p3m/codec.py dòng 310–364, transfer B3 ở dòng 99–104. Cả bốn baseline được chạy với cùng hai rule PSI khi đối chiếu M2. M2 và M1 ghép chung estimator và triplet để tách phần lợi ích của discard.

EDF dùng trọng số 0,5/1/2/4/8 và lựa chọn chung theo RF cell trên train 18000–18009, có sàn tỷ lệ rival đạt hạn trong 1 điểm phần trăm so với weight 1. Mỗi baseline có knob chọn theo số frame usable trên train, rồi theo rival, BE và chi phí khi hoà. Incumbent là B1, B2 hoặc B3 tốt nhất theo cùng quy tắc. Test dùng 28000–28009. CI ghép cặp 2.000 lần cấp seed. OR dùng ba mức cap nhìn được solo capacity tương lai và chọn witness mạnh nhất trong menu có cả arm đã chạy. Cận ngoài độc lập bỏ tranh chấp và dependency, chỉ giữ điều kiện khả thi riêng từng frame. [Runner](code/runs/r2c.py) · [Chấm và thống kê](code/runs/r2c_score.py)

## Kết quả theo vùng

Tập premise local bao phủ 71/972 physical cell của factorial và 142/1.944 window cell. Trong 1.420 cặp seed–window test, 1.122 đạt tải và 298 được báo riêng. Có 134/142 window cell với ít nhất một seed khả thi. Cả 134/134 ô này có incumbent mất ít nhất 0,5 usable frame mỗi cutover. Mẫu có cả 60 và 90 fps, 1 và 4 rival, ba profile radio và mọi mức của I/P, GoP, RTT. Các yếu tố codec được xoay cùng nhau ngoài lát nominal, nên các trung bình biên không kiểm soát hoàn toàn tương tác.

| RAN/profile | Ô khả thi / ô chạy | Cặp seed–window khả thi / chạy | L_met B0 | L_usable B0 | ΔL B0 | Incumbent cách OR menu tối đa 0,5 / loss cell |
|---|---:|---:|---:|---:|---:|---:|
| UMi CG | 48/48 | 384/480 | 4,67 | 16,79 | 12,13 | 40/48 |
| UMa VR | 46/46 | 338/460 | 3,21 | 16,59 | 13,38 | 45/46 |
| n78 SMEC | 40/48 | 400/480 | 0,41 | 1,23 | 0,82 | 4/40 |
| Chung | 134/142 | 1.122/1.420 | 2,89 | 12,08 | 9,18 | 89/134 |

Các cột L và ΔL là trung bình theo ô, đơn vị frame mỗi cutover. Có 90/134 ô với CI 95% của ΔL có cận dưới lớn hơn 0. Incumbent mất trung bình 0,93 và trung vị 1,00 usable frame mỗi cutover. Khoảng cách tới cận ngoài còn trên 0,5 tại cả 134 loss cell, nên kết quả OR theo menu chưa chứng nhận gần tối ưu. [Bảng theo vùng](results/premise_v3_regions.csv) · [CI theo ô](results/premise_v3_cells.csv) · [Kiểm độc lập](results/premise_verify_v3.json)

| Arm | Met/cutover | Usable/cutover | Rival XR met | BE B/cutover | Byte encoder thực trong cohort |
|---|---:|---:|---:|---:|---:|
| Shared control | 26,92 | 26,32 | 77,88% | 2.764.969 | 1.741.886 |
| B0 | 24,03 | 14,24 | 79,11% | 2.809.447 | 2.489.201 |
| Incumbent đã tune | 26,89 | 25,39 | 77,90% | 2.764.933 | 1.742.183 |

Bảng là trung bình 134 ô khả thi. Rival là tỷ lệ frame XR đạt deadline, tính theo frame trong từng ô rồi lấy trung bình các ô. BE là số byte của PDU giao xong trên cohort cố định. Độ chênh byte của B0 tương ứng với các burst I-frame, trong khi các arm chia sẻ profile bitrate dài hạn đã hạch toán. [Điểm từng arm](results/premise_v3_arms.csv) · [Chẩn đoán](results/premise_diagnostics_v3.json)

Pilot v2 hoàn tất 200 episode trong 43,04 s wall và 58,37 CPU-s. Tuning weight hoàn tất 1.800 episode trong 122,00 s wall và 358,96 CPU-s. Premise train có 9.940 episode, gồm 290 cặp đã khôi phục mà chỉ sửa phần hạch toán cuối phiên. Premise test chạy 5.690 episode trong 414,71 s wall và 1.221,43 CPU-s. Đã kiểm 12.780 dòng raw held-out. Cả 11.360 dòng cutover nằm trong cận ngoài và mọi cặp đều có đúng một shared control. Ca làm dừng train v2 có dư nợ hạch toán 7.741.526 B ở B0 so với giới hạn cũ 6.000.000 B, sau đó khôi phục từ các cặp đã lưu. Đối chiếu M1/M2 đang chạy trên 18 physical cell đã khóa trước bước held-out, gồm 34/36 window cell khả thi và 284/360 cặp seed–window đạt tải. Kiểm độc lập tái tính 134/134 trung bình, trung vị, CI và 22/22 dòng theo vùng từ CSV. [Nhật ký thử](TRIALS.md)

## Cơ chế và dự đoán phụ

Trong 134 ô khả thi, ΔL trước trigger góp 0,48 frame mỗi cutover và sau trigger góp 8,70. ΔL biên tăng từ 3,08 qua 9,74 đến 12,71 frame mỗi cutover cho I/P 2/4/6, lần lượt trên 22/88/24 ô. Riêng mức I/P 2 gần với tham số của TR 38.838, 16/22 ô vẫn vượt hoặc bằng 0,5. Lưới cục bộ chỉ có hai cặp ô mà chỉ khác I/P khi so 2 với 4 hoặc 4 với 6, và không có cặp chỉ khác I/P 2 với 6. ΔL biên theo RTT 10/30/60 ms lần lượt là 3,67/10,24/11,03 trên 24/90/20 ô. Theo tải 0,7/0,9/1,0, trung bình biên là 10,36/8,50/8,85 trên 40/46/48 ô. Trong các nhóm giữ nguyên profile và tham số codec, mức 1,0 trừ 0,7 cho trung bình +0,46 ở 20 cặp ô và dương tại 12/20, còn 0,9 trừ 0,7 là +0,43 ở 20 cặp và dương tại 11/20. Khi giới hạn tiếp vào seed khả thi ở cả hai tải, kiểm độc lập cho 1,0 trừ 0,7 trung bình +0,55 trên 20 cặp với 8 dương, 10 hòa và 2 âm. B1 giảm phần khuếch đại xuống trung bình 0,89, với chỉ 1/134 ô có trị tuyệt đối dưới 0,5. Trong 127 ô dùng đúng B1-k2 làm shared control, cả 127/127 đều còn từ 0,56 đến 1,00 frame. Reset lạnh và cần hai frame đúng hạn để phủ 24 vùng giải thích mất thêm khoảng một frame trong mô hình. Dự đoán B1 xấp xỉ 0 theo ngưỡng 0,5 chưa được xác nhận trên lưới này. [Chẩn đoán theo yếu tố](results/premise_diagnostics_v3.json)

## Nhãn

Tiền đề local chưa kích hoạt KILL. ΔL dưới 0,5 ở 32/134 ô khả thi. Incumbent cách OR theo menu không quá 0,5 ở 89/134 loss cell, tương ứng 66,42%, thấp hơn ngưỡng nghiêm hơn 2/3 đúng một window cell. W = 100 ms có 44/67 ô gần OR theo menu và W = 200 ms có 45/67. Quyết định theo toàn bộ 134 ô đã đăng ký. Nhãn cuối chờ so sánh M1 và M2.

## Những gì chưa làm

Lưới đầy đủ 972 physical cell và 1.944 window cell vượt ngân sách bước local 20 phút. Kế hoạch đầy đủ ở RUNPLAN. Chưa dùng seed xác nhận và chưa kiểm bằng encoder XR thật.

## Bước tiếp theo đề xuất

Chấm premise và các biến thể local theo ngưỡng đã giữ nguyên. [RUNPLAN](RUNPLAN.md)

## Lệnh đã thực thi

Các lệnh dùng Python M10, chạy từ R2C_codec/code. Log v1/v2 lưu cả lỗi fixture lúc mới copy, lần dừng đổi cohort và lỗi giới hạn hạch toán. Dưới đây là lệnh cho các kết quả local dùng trong báo cáo, với log theo tên giai đoạn ở results.

```bash
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
P=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23/.venv/bin/python3
timeout 120 "$P" -m pytest -q -p no:cacheprovider tests/test_r2c.py
timeout 240 "$P" -m runs.r2c pilot --workers 2 --out ../results/pilot_v2.csv
timeout 650 "$P" -m runs.r2c weight --workers 3 --out ../results/weight_v2.csv
timeout 1150 "$P" -m runs.r2c premise-train --workers 3 --weight-file ../results/weight_v2.csv --resume-raw ../results/premise_train_v2.partial.csv --resume-timing ../results/premise_train_v2.timing.csv --out ../results/premise_train_v3.csv
timeout 1150 "$P" -m runs.r2c premise-test --workers 3 --weight-file ../results/weight_v2.csv --premise-train ../results/premise_train_v3.csv --out ../results/premise_test_v3.csv
timeout 120 "$P" -m runs.r2c_score --premise ../results/premise_test_v3.csv --train ../results/premise_train_v3.csv --prefix ../results/premise_v3
timeout 120 "$P" -m runs.r2c_verify ../results/premise_test_v3.csv ../results/premise_v3_cells.csv
```

## Phần Claude tiếp nhận, M1 và M2 trên GCP và nhãn (09/12/2026)

**Người thực hiện** Claude, tiếp nhận sau khi workspace Codex hết credit lúc khoảng 23:59 ngày 08/12. Không đổi code, lưới hay ngưỡng của Codex. Tác giả chưa đọc.

**Đã chạy.** Lượt method-train cục bộ của Codex dừng ở 100/180 cặp cell–seed khi hết credit. Runner chỉ hỗ trợ resume cho premise-train, nên Claude chạy lại toàn bộ trên VM n2-highcpu-32 với đúng lệnh trong REPORT (`--design method-local`, `weight_v2.csv`, premise v3) nhưng ghi ra tên mới `method_train_v3c.csv` và `method_test_v3c.csv`. File partial của Codex giữ nguyên. Hai bước thoát mã 0 lúc 00:23 và 00:25. Checksum hai phía khớp. Chấm bằng `runs.r2c_score` vào tiền tố `results/final_v3c`. Script ghi đủ bảy CSV rồi lỗi ở dòng in tóm tắt cuối vì kiểu int64 không ghi được ra JSON. Log lỗi giữ ở `results/final_v3c_score_attempt1_int64_print.log`. Claude không sửa script mà tính lại phần tóm tắt từ `final_v3c_comparisons.csv`, kết quả ở [claude_final_v3c_summary.txt](results/claude_final_v3c_summary.txt).

**Kết quả.** Lưới method-local có 17 physical cell, mỗi cell đều là loss cell ở cả hai W. Mỗi cell có 3 dòng so sánh chính cho M1 (ba cách ước lượng capacity mean, p25 và granted) và 6 dòng cho M2 (thêm hai luật PSI guard và timer, so với incumbent có và không có cùng timer). Incumbent chủ yếu là B1 always-on intra refresh với chu kỳ 2 frame.
| W | Loss incumbent trung bình | Loss phương pháp trung bình | Gain trung bình | Dòng có CI dưới 0 / trên 0 | Cell có ít nhất một dòng đạt luật |
|---|---|---|---|---|---|
| 100 | 0,945 | 5,788 | −4,844 | 108/153 và 42/153 | 1/17 |
| 200 | 0,936 | 6,856 | −5,919 | 108/153 và 42/153 | 2/17 |

Theo profile ở W200, gain trung bình là −11,67 frame ở UMa VR (6 cell), −5,82 ở UMi CG (6 cell) và +0,86 ở n78 SMEC (5 cell). Ở n78, phương pháp gỡ gần trọn khoảng 1 usable frame mà B1 còn mất, nhưng khi chỉ có một đối thủ thì dịch vụ đối thủ giảm 1,6 tới 8,8 điểm phần trăm. Các cell đạt luật đều là n78 có bốn đối thủ, hai cell ở W200 và một cell ở W100.

**Cơ chế, ghi là giả thuyết.** B1 đã xoá phần lớn ΔL (9,18 frame ở B0 còn khoảng 0,94 ở B1). Refresh có giới hạn theo capacity RAN chia phần intra sau takeover ra nhiều frame. Ở UMa và UMi, capacity thấp làm K lớn, nên nhiều frame dự đoán phải chờ vùng chưa refresh. Ở n78 capacity cao nên refresh xong trong một hai frame. Claude chưa kiểm giả thuyết này bằng số K thực tế từng cell.

**Nhãn KILL.** Đã thử đủ hai reformulation mà brief yêu cầu (ước lượng capacity p25 và granted, hai luật PSI). Phương pháp thua incumbent đã tune trên phần lớn lưới, và tỷ lệ cell đạt là 2/17 ở W200, dưới một phần ba. Trần lý thuyết của bất kỳ phương pháp nào so với B1 cũng chỉ khoảng 0,94 frame mỗi cutover, vì đó là toàn bộ loss còn lại của B1.

**Đính chính sau phản biện G2 (Claude, 09/12/2026).** Khoảng 1,6 tới 8,8 điểm phần trăm ở câu W200 trộn số W100 (−8,77). Trong hai cell "đạt luật", B0 (bị loại khỏi nhóm incumbent theo brief) chỉ mất 0 và 0,2 frame, nên phương pháp hơn B0 0 và 0,1 frame. Chỉ xét W200 thì 45/67 ô gần oracle, vượt 2/3. Hai điểm này làm nhãn KILL chắc hơn. Chi tiết ở `../G2_round2/CLAUDE_CHECK.md`.
