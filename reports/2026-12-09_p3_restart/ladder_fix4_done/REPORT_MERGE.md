**Người thực hiện** Codex (job L_MERGE, theo brief do Claude soạn). Tác giả chưa đọc.

# L_MERGE · ReSync-slot trên ladder FIX3

Doan Van Tai phụ trách nghiên cứu. Pilot v4 ngày 09/12/2026 dùng 7 cell và train 18000 đến 18009, chấm pilot 88100 và 88101. Đây là lượt kiểm tích hợp và đo chi phí trước decision run.

## A. Triển khai

| Thành phần | Thay đổi |
|---|---|
| L5 và hai nhánh hint | Ghép từng hunk từ bản L5 trên v1 vào giao diện FIX3. L5 dùng 8 cặp A3/TTT nhân μ/λ bằng 1,5, 3 và 10, với 24/24 cấu hình được tune chung luật với các arm khác. Lead tính từ HO thực của chính cặp radio, gồm HO do RLF. Hai nhánh dùng chung công việc trước HO. Sau HO, nhánh đúng drain watermark trước khi mở dịch vụ đích, còn nhánh sai dừng gửi, ghi byte đã gửi rồi dùng Cold của L1. Trọng số đúng Fig. 9 theo lớp là 929/1.000 driving, 924/1.000 miscellaneous và 977/1.000 train. Main dùng lead 100 ms. [Lưới và dispatch](code/p3m/ladder.py#L49) · [Hint theo HO](code/p3m/ladder.py#L119) · [Plan L5](code/p3m/resync_slot.py#L191) · [EdgeWarp §6.3 Fig. 9](https://doi.org/10.1145/3769102.3770610) |
| Shared link | Thứ tự theo slot là state gồm archive, FIFO input ReSync, FIFO handover RLC, rồi payload remote. Archive giữ goodput hiệu dụng đã fit. FIFO input nối tiếp archive và nhường phần byte dư của mỗi slot cho lưu lượng còn lại. Ưu tiên cùng luồng di trú làm mốc nhận input và drain nhất quán với lần chấm lại link sau khi biết lượng FIFO RLC tại HO. Thứ tự tương đối state, FIFO RLC, payload của FIX3 được giữ. Hạch toán gồm cả phần input hoặc archive truyền dở ở HO sai đích, cộng vào inter-edge đúng một lần. [Lịch FIFO](code/p3m/resync_slot.py#L65) · [Link và ngân sách byte](code/p3m/ladder_link.py#L36) · [Log byte](code/runs/ladder.py#L74) |
| Hai break | Checkpoint giữ nguồn trong khoảng nửa mở đầu tiên. Break cuối chặn tại commit đến thời điểm replay drain hoặc Cold sẵn sàng. Hợp hai khoảng khi chạm hoặc chồng lên nhau. Deadline và catch-up dùng clock release cũ, epoch xác định theo release so với commit. Link, ingress, remote byte và khóa memo đều nhận lịch tương ứng. Generic copy oracle vẫn sinh một break cho mỗi plan của chính nó. [Schema Plan](code/p3m/mobility.py#L66) · [Departures và ingress](code/p3m/mobility.py#L358) · [Remote byte](code/p3m/ladder.py#L264) · [Memo scorer](code/p3m/coupling.py#L259) |
| Oracle | Copy oracle chấm trước các plan mới và dùng đúng 168 cấu hình cùng lưới hold/commit của FIX3. Oracle mở rộng chấm thêm 24/24 plan L5 trên từng episode, nhánh và W. Điểm khả thi là max của điểm copy khả thi và điểm L5 lớn nhất. Cận trên là max của cận copy và điểm L5 lớn nhất. Bằng cận thì chứng nhận exact, còn chênh thì báo menu khả thi cùng cận. L5-coord và hai probe tỷ lệ byte input 0,5 và 2 là sensitivity ngoài xếp hạng và miền oracle. [Copy oracle](code/p3m/ladder_oracle.py#L82) · [Cận mở rộng](code/p3m/ladder_oracle.py#L135) · [Assert từng nhánh](code/runs/ladder.py#L130) |
| Raw và quyết định | Ghi cả hai oracle, hai nhánh hint, probe input, blocking và freeze theo episode. Rescorer đọc lại cùng schema. Decision run lọc panel rồi mới chia shard. Hai panel có run ID, log và checksum riêng. [Raw và tuning](code/runs/ladder.py#L130) · [Stage và blocking](code/runs/ladder.py#L271) · [Rescorer](code/runs/ladder_rescore.py#L15) · [Pipeline](gcp/pipeline_ladder.sh#L25) · [Run plan](RUN_PLAN.md#L5) |
| Kiểm chứng | Thêm test hai break, hint theo RLF, sai đích khi checkpoint còn chạy, slot contention, coordinator và phân hoạch 2 panel. Recount từ raw bằng thư viện chuẩn, dựa trên biến thể FIX3 của V_ladder/recount.py. [Kiểm L5](tests/test_resync_slot.py#L23) · [Kiểm panel](tests/test_ladder.py#L242) · [Recount](pilot_v4/recount.py#L111) · [Bit identity](pilot_v4/recount.py#L242) |

Mô hình L5 dùng archive toàn bộ state, overhead checkpoint và restore theo Cold đã fit, kích thước frame downlink làm proxy cho input uplink và tốc độ replay theo fps danh định. Thứ tự ưu tiên link và mapping tải là giả định của ladder. Với START trước crop, phần tải trước slot 0 nằm ngoài trace. Cấu trúc checkpoint và FIFO bám ReSync §III-A/B/E, Hình 3 và 4, trang 21047 đến 21051. [ARMS](ARMS.md#L29) · [Giả định và nguồn](../ladder_l5/ARM_L5.md)

## B. Lệnh thực thi và kiểm chứng

```bash
bash -n gcp/pipeline_ladder.sh
sha256sum -c --quiet gcp/code.sha256
rsync -a --relative --exclude=__pycache__ code tests gcp/code.sha256 gcp/m10_params.sha256 gcp/pipeline_ladder.sh dt4n-gcp:p3restart/ladder/
ssh dt4n-gcp 'cd ~/p3restart/ladder && LADDER_MODE=pilot LADDER_WORKERS=7 LADDER_NO_POWEROFF=1 LADDER_RUN_ID=pilot_v4_merge bash gcp/pipeline_ladder.sh'
```

Cú pháp Python 3.10 PASS 58/58 tệp mã và test đã quét. Cú pháp Bash PASS. VM `dt4n-research-01` có 32 vCPU. Pipeline dùng 7 workers và chạy pytest PASS 118/118 trong 20,72 s. Probe VM đi qua 1.344/1.344 plan L5 và L5-coord trên các mức lead của 14 cell sweep với seed 88100. Lệnh CLI decision được xác thực qua lớp gọi đã mock, đủ 4/4 shard mỗi panel với 324 và 461 cell. Probe dùng lưới và đường link trên seed pilot. [Log pipeline](pilot_v4/pipeline.log) · [Log preflight](pilot_v4/decision_preflight.log)

Suite hiện có trong `code/screen` cũng PASS 35/35 trong 39,65 s trên VM, nâng tổng hai suite lên 153/153. Dùng cùng fixture và Python với lệnh `python3 -m pytest -q -p no:cacheprovider --basetemp "$PWD/gcp/runs/pilot_v4_merge/pytest_screen" code/screen`. SHA-256 của log bổ sung khớp giữa VM và bản tải về. [Pytest screen](pilot_v4/pytest_screen.log)

Sau khi replay đủ 7/7 cell, runner thoát mã 0, mất 450,292 s wall và 1.934,66 CPU-s cộng trên 7 cell. Chạy hai lệnh dưới đây trên VM trong `~/p3restart/ladder` với bản sao raw FIX3 đặt dưới run directory.

```bash
python3 -B gcp/runs/pilot_v4_merge/recount.py gcp/runs/pilot_v4_merge/data --baseline gcp/runs/pilot_v4_merge/baseline --output gcp/runs/pilot_v4_merge
PYTHONPATH=code ~/p3math/M10_v23/.venv/bin/python3 -m runs.ladder_rescore gcp/runs/pilot_v4_merge/data gcp/runs/pilot_v4_merge/rescored
```

- **Bit-identity PASS.** Sau khi chiếu raw mới lên schema FIX3, khớp đúng 9.408/9.408 dòng ứng viên legacy trên hai seed pilot và 56.448/56.448 tính cả train, 63/63 lựa chọn train legacy, 84/84 chữ ký radio, 56/56 điểm và cận oracle copy, 28/28 chứng chỉ tìm kiếm. So sánh cả plan và telemetry legacy trong các dòng ứng viên. [Đối chiếu raw](pilot_v4/bit_identity.json) · [Snapshot FIX3](../ladder_fix3_done/pilot_v3/replay/raw/)
- **Recount PASS.** Chọn lại 77/77 cấu hình train gồm hai biến thể REF trên 7 cell. Kiểm 72.576/72.576 dòng ứng viên, 112/112 dòng probe input, 798/798 dòng summary, 9.408/9.408 đối chiếu dominance copy và 10.752/10.752 đối chiếu dominance mở rộng, gồm 1.344/1.344 đối chiếu trên toàn bộ 24 cấu hình L5 qua 56 lượt. Hai oracle đều exact ở 44/56 lượt nhánh và cửa sổ, có cận ở 56/56. [Recount log](pilot_v4/recount.log) · [Mã đếm](pilot_v4/recount.py)
- **Rescore PASS sau đối chiếu giá trị.** Lượt `cmp` dừng ở sai khác biểu diễn MB. Đối chiếu field xác nhận 2.114/2.114 dòng, 58.002/58.002 trường trong giới hạn số học đã kiểm, gồm 37 trường MB lệch tối đa 10⁻¹⁵ MB. Các trường điểm, lựa chọn và chứng chỉ khớp chính xác. Kiểm SHA-256 trên VM và sau rsync khớp 18/18 file pipeline và 16/16 file kiểm chứng. [Log cmp](pilot_v4/rescore_cmp.log) · [Đối chiếu field](pilot_v4/rescore_verify.log) · [Checksum pipeline](pilot_v4/results.sha256) · [Checksum kiểm chứng](pilot_v4/derived.sha256)
- Agent rà soát độc lập đọc raw bằng thư viện chuẩn, tính lại 77/77 lựa chọn tune, 228/228 dòng aggregate và 2/2 dự phóng panel. Tại 2.016/2.016 cặp đúng và sai của L5, agent xác nhận lịch checkpoint cùng byte archive và input trước HO trùng nhau giữa hai nhánh và nằm trong dung lượng link. [Dữ liệu aggregate](pilot_v4/aggregate.csv) · [Dự phóng](pilot_v4/decision_projection.csv)
- Claude rà số cuối và xác nhận recount, scope pilot, gap và dự phóng khớp. Đã sửa cách ghi mẫu số 1.344 đối chiếu L5 và làm rõ radio stress nằm trong sensitivity. Chênh giữa CPU-s đo theo cell và tổng CPU-s theo episode được giải thích ở mục D. [Log rà cuối](pilot_v4/claude_review.log)

## C. Kết quả pilot

Miền CarMap chính gồm 3 cell × 2 seed thành 6 HO. Sensitivity gồm 4 cell × 2 seed thành 8 HO. Bảng điểm ghi frame đạt trên frame offered, theo thứ tự kỳ vọng có trọng số, hint đúng, hint sai. Mỗi arm dùng cấu hình đã chọn trên train W200. Best theo giai đoạn chọn hồi cứu trên các rung đã tune, một rung chung cho hai nhánh của mỗi cell và cửa sổ. Bảng chi phí lấy W200 có trọng số. Blocking chia theo mẫu số HO có di trú ghi trong bảng. Freeze sớm và byte chia theo toàn bộ 6 hoặc 8 HO. [Aggregate](pilot_v4/aggregate.csv) · [Blocking và byte từng episode](pilot_v4/replay/episode_blocking.csv)

### CarMap miền chính

| Giai đoạn và arm | W100 · trọng số / đúng / sai | W200 · trọng số / đúng / sai |
|---|---|---|
| 1 · L0 | 249/392 · 249/392 · 249/392 | 275/441 · 275/441 · 275/441 |
| 1 · L1 | 233/392 · 233/392 · 233/392 | 264/441 · 264/441 · 264/441 |
| 1 · L2 | 249/392 · 249/392 · 249/392 | 280/441 · 280/441 · 280/441 |
| 1 · Best | 267/392 · 267/392 · 267/392 | 295/441 · 295/441 · 295/441 |
| 2 · L3 | 230/392 · 230/392 · 230/392 | 261/441 · 261/441 · 261/441 |
| 2 · Best | 267/392 · 267/392 · 267/392 | 295/441 · 295/441 · 295/441 |
| 3 · L1-ew | 216/392 · 216/392 · 216/392 | 247/441 · 247/441 · 247/441 |
| 3 · L4 | 267,328/392 · 270/392 · 233/392 | 298,328/441 · 301/441 · 264/441 |
| 3 · L1 cùng radio L4 | 233/392 · 233/392 · 233/392 | 264/441 · 264/441 · 264/441 |
| 3 · L1-ew cùng radio L4 | 216/392 · 216/392 · 216/392 | 247/441 · 247/441 · 247/441 |
| 3 · Best | 270,432/392 · 271/392 · 263/392 | 301,012/441 · 303/441 · 275/441 |
| 4 · L5 | 260,053/392 · 262/392 · 235/392 | 291,053/441 · 293/441 · 266/441 |
| Best published L0 đến L5 | 271,503/392 · 272/392 · 265/392 | 302,083/441 · 304/441 · 277/441 |
| REF | 246,559/392 · 247/392 · 241/392 | 277,559/441 · 278/441 · 272/441 |
| REF-A3 | 246,559/392 · 247/392 · 241/392 | 277,559/441 · 278/441 · 272/441 |
| REF-timer | 253,417/392 · 254/392 · 246/392 | 284,417/441 · 285/441 · 277/441 |
| L5-coord · sensitivity | 234/392 · 234/392 · 234/392 | 265/441 · 265/441 · 265/441 |
| Oracle copy khả thi | 278,787/392 · 279/392 · 276/392 | 309,787/441 · 310/441 · 307/441 |
| Cận oracle copy | 278,858/392 · 279/392 · 277/392 | 309,858/441 · 310/441 · 308/441 |
| Oracle mở rộng khả thi | 278,787/392 · 279/392 · 276/392 | 309,787/441 · 310/441 · 307/441 |
| Cận oracle mở rộng | 278,858/392 · 279/392 · 277/392 | 309,858/441 · 310/441 · 308/441 |

| Arm | Blocking ms/HO di trú và mẫu số | Freeze sớm ms/HO | Inter-edge MB/HO | Lãng phí MB/HO |
|---|---:|---:|---:|---:|
| 1 · L0 | NA trên 0/6 | 0 | 3,798 | 0 |
| 1 · L1 | 125,5 trên 6/6 | 0 | 4,06 | 0 |
| 1 · L2 | 169,167 trên 6/6 | 0 | 6,255 | 0 |
| 1 · Best | 85,5 trên 2/6 | 0 | 3,64 | 0 |
| 2 · L3 | 125,5 trên 6/6 | 0 | 4,054 | 0 |
| 2 · Best | 85,5 trên 2/6 | 0 | 3,64 | 0 |
| 3 · L1-ew | 165,667 trên 6/6 | 0 | 4,06 | 0 |
| 3 · L4 | 42,506 trên 6/6 | 0 | 4,986 | 0,282 |
| 3 · L1 cùng radio L4 | 125,5 trên 6/6 | 0 | 4,06 | 0 |
| 3 · L1-ew cùng radio L4 | 165,667 trên 6/6 | 0 | 4,06 | 0 |
| 3 · Best | 39,301 trên 4/6 | 0 | 4,195 | 0,173 |
| 4 · L5 | 65,533 trên 6/6 | 25 | 4,675 | 0,211 |
| Best published L0 đến L5 | 46,036 trên 4/6 | 8,333 | 4,298 | 0,182 |
| REF | 122,832 trên 6/6 | 0 | 7,701 | 0,257 |
| REF-A3 | 122,832 trên 6/6 | 0 | 7,701 | 0,257 |
| REF-timer | 174,832 trên 6/6 | 0 | 10,054 | 0,257 |
| L5-coord · sensitivity | 112,583 trên 6/6 | 25 | 7,845 | 3,617 |
| Oracle copy khả thi | 29,31 trên 3/6 | 0 | 3,659 | 0 |
| Oracle mở rộng khả thi | 29,31 trên 3/6 | 0 | 3,659 | 0 |

### Sensitivity

| Giai đoạn và arm | W100 · trọng số / đúng / sai | W200 · trọng số / đúng / sai |
|---|---|---|
| 1 · L0 | 191/535 · 191/535 · 191/535 | 209/602 · 209/602 · 209/602 |
| 1 · L1 | 401/535 · 401/535 · 401/535 | 453/602 · 453/602 · 453/602 |
| 1 · L2 | 377/535 · 377/535 · 377/535 | 429/602 · 429/602 · 429/602 |
| 1 · Best | 415/535 · 415/535 · 415/535 | 465/602 · 465/602 · 465/602 |
| 2 · L3 | 401/535 · 401/535 · 401/535 | 453/602 · 453/602 · 453/602 |
| 2 · Best | 415/535 · 415/535 · 415/535 | 465/602 · 465/602 · 465/602 |
| 3 · L1-ew | 383/535 · 383/535 · 383/535 | 435/602 · 435/602 · 435/602 |
| 3 · L4 | 427,956/535 · 430/535 · 401/535 | 479,956/602 · 482/602 · 453/602 |
| 3 · L1 cùng radio L4 | 401/535 · 401/535 · 401/535 | 453/602 · 453/602 · 453/602 |
| 3 · L1-ew cùng radio L4 | 380/535 · 380/535 · 380/535 | 432/602 · 432/602 · 432/602 |
| 3 · Best | 437,296/535 · 439/535 · 415/535 | 487,296/602 · 489/602 · 465/602 |
| 4 · L5 | 442,1/535 · 445/535 · 405/535 | 494,1/602 · 497/602 · 457/602 |
| Best published L0 đến L5 | 453,384/535 · 456/535 · 420/535 | 503,384/602 · 506/602 · 470/602 |
| REF | 385,019/535 · 388/535 · 347/535 | 437,019/602 · 440/602 · 399/602 |
| REF-A3 | 385,019/535 · 388/535 · 347/535 | 437,019/602 · 440/602 · 399/602 |
| REF-timer | 365,941/535 · 368/535 · 339/535 | 417,941/602 · 420/602 · 391/602 |
| L5-coord · sensitivity | 401/535 · 401/535 · 401/535 | 453/602 · 453/602 · 453/602 |
| Oracle copy khả thi | 463,716/535 · 464/535 · 460/535 | 515,716/602 · 516/602 · 512/602 |
| Cận oracle copy | 473/535 · 473/535 · 473/535 | 530/602 · 530/602 · 530/602 |
| Oracle mở rộng khả thi | 463,716/535 · 464/535 · 460/535 | 515,716/602 · 516/602 · 512/602 |
| Cận oracle mở rộng | 473/535 · 473/535 · 473/535 | 530/602 · 530/602 · 530/602 |

| Arm | Blocking ms/HO di trú và mẫu số | Freeze sớm ms/HO | Inter-edge MB/HO | Lãng phí MB/HO |
|---|---:|---:|---:|---:|
| 1 · L0 | NA trên 0/8 | 0 | 3,598 | 0 |
| 1 · L1 | 113,875 trên 8/8 | 0 | 3,635 | 0 |
| 1 · L2 | 179,25 trên 8/8 | 0 | 6,556 | 0 |
| 1 · Best | 111,333 trên 6/8 | 0 | 3,439 | 0 |
| 2 · L3 | 113,875 trên 8/8 | 0 | 3,635 | 0 |
| 2 · Best | 111,333 trên 6/8 | 0 | 3,439 | 0 |
| 3 · L1-ew | 138,5 trên 8/8 | 0 | 3,633 | 0 |
| 3 · L4 | 70,885 trên 8/8 | 0 | 5,347 | 0,25 |
| 3 · L1 cùng radio L4 | 113,875 trên 8/8 | 0 | 3,635 | 0 |
| 3 · L1-ew cùng radio L4 | 138,5 trên 8/8 | 0 | 3,635 | 0 |
| 3 · Best | 64,883 trên 6/8 | 0 | 3,884 | 0,097 |
| 4 · L5 | 62,223 trên 8/8 | 23,75 | 4,367 | 0,197 |
| Best published L0 đến L5 | 44,863 trên 6/8 | 6,25 | 4,071 | 0,154 |
| REF | 119,447 trên 8/8 | 0 | 6,988 | 0,261 |
| REF-A3 | 119,447 trên 8/8 | 0 | 6,988 | 0,261 |
| REF-timer | 183,95 trên 8/8 | 0 | 11,892 | 0,186 |
| L5-coord · sensitivity | 113,875 trên 8/8 | 23,75 | 7,2 | 3,565 |
| Oracle copy khả thi | 34,738 trên 7/8 | 0 | 5,39 | 0 |
| Oracle mở rộng khả thi | 34,738 trên 7/8 | 0 | 5,39 | 0 |

Tại W200 miền chính, rung L5 đạt 291,053/441 so với L4 đạt 298,328/441, giảm 7,275 frame trên 6 HO. Thêm L5 vào Best published làm tăng 1,071 frame trên 6 HO, tập trung ở CarMap 2,30 MB, nơi L5 đạt 66,503/107 so với Best giai đoạn 3 đạt 65,432/107. Gap từ Best published mới đến điểm khả thi và cận trên lần lượt là 7,704/6 và 7,775/6 frame/HO. [Summary miền chính](pilot_v4/replay/summary_main.csv)

Tại W200 sensitivity, L5 đạt 494,1/602 so với L4 đạt 479,956/602, tăng 14,144 frame trên 8 HO. Best published tăng 16,088 frame trên 8 HO, toàn bộ đến từ SimApp 100% với 135,088/161 so với 119/161 của Best giai đoạn 3. Hai khoảng cách tới điểm khả thi và cận lần lượt là 12,332/8 và 26,616/8 frame/HO. Mô hình SimApp đã trượt đối chiếu hiệu chuẩn 3/3 tỷ số Fig. 13 theo biên ±10% ở FIX3. [Summary sensitivity](pilot_v4/replay/summary_sensitivity.csv) · [Hiệu chuẩn](CALIBRATION.md)

Oracle mở rộng cải thiện điểm khả thi ở 0/56 lượt và cho cùng cận trên ở 56/56 lượt. Điều này bao quát đúng 24 cấu hình L5 theo mỗi lượt. Trong 12/56 lượt, điểm khả thi và cận vẫn cách nhau vì phần lưới hold/commit copy chưa đóng chứng chỉ exact. [Kết quả từng cell](pilot_v4/replay/) · [Recount](pilot_v4/recount.log)

## D. Chi phí và bàn giao

| Panel theo thứ tự chạy | Cell | CPU-s dự phóng | Giờ trên 32 vCPU | Giờ với 30 workers |
|---|---:|---:|---:|---:|
| `main_carmap` | 324 | 235.688,06 | 2,27 | 2,42 |
| `sensitivity` | 461 | 368.734,19 | 3,56 | 3,79 |
| Tổng | 785 | 604.422,25 | 5,83 | 6,22 |

Miền chính đo 18,676 CPU-s/train episode trên 30 episode và 27,034 CPU-s/pilot episode trên 6 episode, với pilot episode nặng nhất 46,808 CPU-s. Cell nặng nhất toàn pilot là radio stress CarMap 5,40 MB thuộc sensitivity. Worker đo 449,511 CPU-s cho cell, gồm 449,458 CPU-s của 12 episode và 0,053 CPU-s ngoài vòng replay episode. Trung bình 32,423 CPU-s/train episode trên 10 và 62,614 CPU-s/pilot episode trên 2, với pilot episode nặng nhất 83,459 CPU-s. Dự phóng nhân theo 10 train và 20 chấm mỗi cell, với hiệu suất giả định 90%. SimApp chiếm 286.408,93 trên 368.734,19 CPU-s của sensitivity, dựa trên một cell có 2 pilot episode. EMP cũng dựa trên một cell có 2 pilot episode. [Timing từng cell](pilot_v4/episode_cost.csv) · [Dự phóng theo panel](pilot_v4/decision_projection.csv)

- [Source L5](code/p3m/resync_slot.py#L191), [link](code/p3m/ladder_link.py#L48), [scorer](code/p3m/coupling.py#L259), [runner](code/runs/ladder.py#L130), [tests](tests/test_resync_slot.py#L23) và [ARMS](ARMS.md#L29).
- [Manifest pilot](pilot_v4/replay/grid.csv), [raw 7 cell](pilot_v4/replay/raw/), [aggregate](pilot_v4/aggregate.csv), [log VM](pilot_v4/pipeline.log), [log recount](pilot_v4/recount.log) và [checksum](pilot_v4/results.sha256). Pilot dùng bảng Markdown và CSV. Biểu đồ không được tạo.
- [Run plan](RUN_PLAN.md#L5) và [pipeline GCP](gcp/pipeline_ladder.sh#L25) chuẩn bị main trước sensitivity với các run ID riêng. Decision seeds 88000 đến 88019 dành cho lượt do Claude mở.

## E. Kết luận

Pilot xác nhận L5 đã đi qua shared link và bộ chấm hai break của FIX3, với bit-identity trên các arm cũ, cận cho cả hai oracle và thống kê riêng theo nhánh. Tín hiệu giai đoạn 4 ở CarMap chính là 1,071 frame trên 6 HO khi chọn hồi cứu Best published. Kết quả sensitivity phụ thuộc nhiều vào một cell SimApp với mô hình chưa đạt kiểm hiệu chuẩn. Hai seed pilot chỉ hỗ trợ kết luận mô tả. Hiệu quả trên seed decision và sai số của proxy input uplink còn cần kiểm chứng.
