**Người thực hiện** Codex (job L5_RESYNC, theo brief do Claude soạn). Tác giả chưa đọc.

# Pilot L5 ReSync-slot

Doan Van Tai phụ trách nghiên cứu. Ngày thực hiện 09/12/2026.

## A. Triển khai

L5 bắt đầu từ hint chung với L4, hoặc bắt đầu phản ứng ở HO nếu radio chuyển trước hint. Plan chạy checkpoint, archive, restore, FIFO forward và FIFO replay. Bộ chấm tính cả freeze tại checkpoint và break cuối trong khi đợi watermark trước HO. Nếu hint sai, attempt cũ dừng gửi tại HO, giữ phí byte đã gửi và gọi cùng Cold của L1. Cấu trúc hai FIFO tham chiếu ReSync §III-A/B/E, Hình 3–4, tr. 21047–21051. Hành vi sai đích là quy tắc của ladder. [Mô hình](code/p3m/resync_slot.py) · [Các giả định A1–A8 và vị trí nguồn](ARM_L5.md)

Mỗi input dùng release và kích thước frame downlink trong model M10 làm proxy cho input uplink gây cập nhật state. Archive bằng toàn bộ kích thước profile, đường archive và FIFO dùng chung tốc độ hiệu dụng của Cold v1. Checkpoint và restore mỗi pha trả cùng một overhead v1. Hệ số replay 1,5, 3 và 10 lần fps được tune cùng các cặp radio trên train. L5-coord dùng Algorithm 1 và các mốc predictor trong Bảng IV với RSRP toàn tuyến của ladder. §III-C, Algorithm 1, tr. 21048–21049 và §V-D, Bảng IV, tr. 21056–21057. [Arm](ARM_L5.md) · [Runner](code/runs/ladder.py)

Oracle copy-based giữ 112 lựa chọn L0–L4 và REF cùng menu hold và commit v1. Oracle mở rộng thêm 24 cấu hình L5 trước khi chọn tốt nhất theo từng episode và cửa sổ. L5-coord và các phép đổi byte proxy là sensitivity riêng. [Menu và luật chọn](code/p3m/ladder.py#L188) · [Tập ứng viên thực chạy](code/runs/ladder.py#L136)

## B. Chạy và kiểm

Pilot dùng 7 worker trên VM `dt4n-research-01` có 32 vCPU. Venv trên VM thực tế dùng Python 3.14.5, NumPy 2.5.3 và SciPy 1.18.1. Train 18000–18009 qua 7 cell thành 70 episode. Pilot 88100–88101 qua cùng 7 cell thành 14 episode. Các dải seed dành riêng trong brief chưa được chạy. Lưới, RAN, cohort, L4 và menu copy lấy từ v1. [Cấu hình 7 cell](pilot/replay/grid.csv) · [Log pipeline](pilot/pipeline.log)

Các lệnh chính đã thực thi trên VM. Pipeline đặt `PYTHONPATH` và biến đầu vào M10. Dòng pytest trong script dùng bản sao fixture có checksum bên trong thư mục job.

```bash
ssh dt4n-gcp
cd ~/p3restart/ladder_l5
bash run_pilot.sh
~/p3math/M10_v23/.venv/bin/python3 -m pytest -q -p no:cacheprovider --basetemp "$PWD/pilot/pytest" tests
/usr/bin/time -v ~/p3math/M10_v23/.venv/bin/python3 -u -m runs.ladder --mode pilot --workers 7 --output pilot/replay
~/p3math/M10_v23/.venv/bin/python3 -m runs.ladder_rescore pilot/replay pilot/rescored
~/p3math/M10_v23/.venv/bin/python3 audit_pilot.py baseline_v1 pilot/replay
cmp pilot/v1_original_plan_hashes.jsonl pilot/v1_resync_plan_hashes.jsonl
sha256sum -c --quiet pilot/results.sha256
```

- **Test PASS 96/96** trong 19,54 s. Có archive-only khi input bằng 0, replay vô hạn, FIFO tính byte truyền dở, wrong hint và Cold fallback, RLF trước hint, hai break tách và chồng nhau, common random numbers, cùng test oracle chấm đủ menu trên một ca. Bốn lượt chuẩn bị đã giữ log. Một lỗi tham số shell và hai lỗi thiếu fixture đã được sửa. Pilot thử tiếp theo dừng trước khi có cell hoàn tất do kiểu Boolean NumPy khi ghi JSON. Test cuối kiểm cả serialize plan. [Pytest](pilot/tests.log) · [Lượt chuẩn bị](preflight/) · [Lượt lỗi ghi JSON](preflight/attempt_04/replay.log)
- **Bit-identity PASS cho outcomes.** Raw pilot v1 và raw mới khớp 18.816/18.816 dòng outcome L0–L4 và REF, 42/42 lựa chọn train legacy và 28/28 dòng copy oracle. Toàn bộ trường sau chuẩn hóa khớp ở 18.406/18.816 dòng legacy. 410 dòng còn lại chỉ chênh telemetry byte dấu phẩy động, tối đa 3,55 × 10⁻¹⁵ MB. Raw v1 chạy trên laptop và toàn bộ 84/84 digest radio chứa số thực khác trên VM. So riêng code v1 nguyên bản với code mới trên cùng VM thì 84/84 fingerprint radio, input, plan và ingress khớp ở 9.408 plan. [Bản audit](pilot/audit.json) · [Fingerprint v1](pilot/v1_original_plan_hashes.jsonl) · [Fingerprint L5](pilot/v1_resync_plan_hashes.jsonl)
- **Oracle PASS 3.808/3.808** đối chiếu ứng viên chính, gồm 672/672 đối chiếu L5 qua 14 episode và hai cửa sổ. Chênh lệch nhỏ nhất là 0 frame. Menu hold và commit có 994 plan hợp lệ. Cận solo tỉa 936 plan và chấm slot 58 plan. Rescore từ raw khớp byte 4/4 CSV. Checksum 26/26 file kết quả khớp trên VM và máy local. [Audit](pilot/audit.json) · [Rescore](pilot/rescore.log) · [Checksums](pilot/results.sha256)
- Một agent Codex khác kiểm độc lập raw và đối chiếu 1.101 trường summary. Agent cũng so FIFO với tham chiếu từng slot bằng số hữu tỉ, khớp 150/150 lịch ở các biên slot được kiểm. Reviewer xác nhận 410 dòng chênh telemetry đều thuộc REF.
- Lượt rà số cuối của Claude xác nhận phạm vi bit-identity và đối chiếu riêng 1/28 ca thắng của L5 đã tune với 2/28 ca thắng khi chọn hồi cứu trên grid. [Log rà cuối](preflight/claude_oracle_reconciliation.log)

## C. Kết quả

### Miền chính

5 cell × 2 seed pilot thành 10 handover. W100 có 630 frame protected và W200 có 709 frame. W là phần mở rộng của cohort dùng chung sau mốc `last_change` của cell, theo định nghĩa ladder. Cột frame/HO chia cho 10. Các cột chi phí dùng W200. Blocking là thời gian từ HO tới hết break ứng dụng, trung bình trên plan di trú. Khi oracle chọn giữ edge nguồn, chỉ các plan có di trú đi vào mẫu số blocking. Freeze sớm báo riêng. Hai khoảng có thể chồng nhau và radio gap vẫn được chấm theo engine. [CSV miền chính](pilot/rescored/summary_main.csv)

| Giai đoạn | W100 đạt / offered | W100 frame/HO | W200 đạt / offered | W200 frame/HO | Blocking ms/HO | Freeze sớm ms/HO | Inter-edge MB/HO | Lãng phí MB/HO |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| L0 giữ edge nguồn | 316/630 | 31,6 | 346/709 | 34,6 | NA | 0 | 3,393 | 0 |
| L1 Cold | 407/630 | 40,7 | 458/709 | 45,8 | 102,80 | 0 | 3,129 | 0 |
| L2 Pre-copy | 421/630 | 42,1 | 472/709 | 47,2 | 145,50 | 0 | 5,195 | 0 |
| L3 MOSE | 418/630 | 41,8 | 469/709 | 46,9 | 118,70 | 0 | 3,833 | 0 |
| L4 EdgeWarp v1 | 457/630 | 45,7 | 508/709 | 50,8 | 35,90 | 0 | 3,121 | 0 |
| L5 ReSync-slot | 424/630 | 42,4 | 475/709 | 47,5 | 26,75 | 25,00 | 3,952 | 0 |
| REF static | 424/630 | 42,4 | 475/709 | 47,5 | 96,10 | 0 | 6,572 | 0 |
| Oracle copy-based | 478/630 | 47,8 | 528/709 | 52,8 | 30,57 trên 7/10 | 0 | 2,715 | 0 |
| Oracle mở rộng | 479/630 | 47,9 | 530/709 | 53,0 | 14,14 trên 7/10 | 5,00 | 3,067 | 0 |
| L5-coord, sensitivity | 411/630 | 41,1 | 462/709 | 46,2 | 95,05 | 25,00 | 6,095 | 2,862 |

L5 đạt thêm 17/709 frame so với L1 và ít hơn L4 33/709 frame. L5 và REF cùng tổng 475/709. So với L4, L5 giảm blocking trung bình 9,15 ms/HO, thêm freeze checkpoint 25 ms/HO và dùng thêm 0,831 MB/HO. Trong 1.416 frame rival, L5 đạt 1.392, L4 và L1 cùng đạt 1.395. Trên W200, best published chọn hồi cứu trong các arm đã tune vẫn đạt 510/709 khi thêm L5. Tìm cấu hình tĩnh hồi cứu đạt 518/709, rồi chọn theo seed đạt 530/709. [Headroom W100 và W200](pilot/rescored/headroom_main.csv)

### Hai cell sensitivity của v1

2 cell × 2 seed thành 4 handover. W100 có 297 frame protected, W200 có 334. Cột chi phí dùng W200. [CSV sensitivity](pilot/rescored/summary_sensitivity.csv)

| Giai đoạn | W100 đạt / offered | W100 frame/HO | W200 đạt / offered | W200 frame/HO | Blocking ms/HO | Freeze sớm ms/HO | Inter-edge MB/HO | Lãng phí MB/HO |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| L0 | 144/297 | 36,00 | 161/334 | 40,25 | NA | 0 | 4,081 | 0 |
| L1 | 229/297 | 57,25 | 261/334 | 65,25 | 141,00 | 0 | 5,452 | 0 |
| L2 | 222/297 | 55,50 | 254/334 | 63,50 | 207,50 | 0 | 9,188 | 0 |
| L3 | 236/297 | 59,00 | 268/334 | 67,00 | 168,75 | 0 | 7,262 | 0 |
| L4 | 263/297 | 65,75 | 295/334 | 73,75 | 50,75 | 0 | 5,453 | 0 |
| L5 | 247/297 | 61,75 | 279/334 | 69,75 | 58,00 | 25,00 | 6,149 | 0 |
| REF | 235/297 | 58,75 | 267/334 | 66,75 | 165,25 | 0 | 12,170 | 0 |
| Oracle copy-based | 265/297 | 66,25 | 297/334 | 74,25 | 54,50 trên 3/4 | 0 | 5,216 | 0 |
| Oracle mở rộng | 265/297 | 66,25 | 297/334 | 74,25 | 54,50 trên 3/4 | 0 | 5,216 | 0 |
| L5-coord, sensitivity | 229/297 | 57,25 | 261/334 | 65,25 | 141,00 | 25,00 | 10,852 | 5,400 |

### Từng cell ở W200

Mỗi hàng gồm 2 handover. Giá trị trong các cột arm là tổng frame đạt trên offered cùng hàng. Chia số đạt cho 2 để ra frame/HO. [Chi tiết cả hai cửa sổ và knobs](pilot/audit.json)

| Cell | Offered | L0 | L1 | L2 | L3 | L4 | L5 | REF | Oracle copy-based | Oracle mở rộng | L5-coord |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CarMap 2,30 MB | 107 | 46 | 55 | 63 | 63 | 63 | 62 | 62 | 68 | 68 | 59 |
| CarMap 4,30 MB | 161 | 75 | 64 | 69 | 69 | 73 | 67 | 69 | 76 | 76 | 64 |
| CarMap 5,40 MB | 173 | 162 | 142 | 152 | 142 | 162 | 158 | 150 | 166 | 168 | 142 |
| EMP 0,46 MB | 107 | 9 | 78 | 76 | 76 | 80 | 80 | 78 | 80 | 80 | 78 |
| SimApp 100% dynamic | 161 | 54 | 119 | 112 | 119 | 130 | 108 | 116 | 138 | 138 | 119 |
| CarMap 5,40 MB, link 10 Gb/s | 161 | 151 | 139 | 146 | 146 | 154 | 151 | 145 | 156 | 156 | 139 |
| CarMap 5,40 MB, radio stress | 173 | 10 | 122 | 108 | 122 | 141 | 128 | 122 | 141 | 141 | 122 |

### Ca vượt oracle copy-based

L5 đã tune vượt oracle copy-based ở đúng 1/28 cặp episode và cửa sổ, hòa 5/28 và thấp hơn 22/28. Ca vượt là CarMap 5,4 MB, UMa, 60 km/h, 90 fps, link 1 Gb/s, seed 88101 tại W200. L5 đạt 83/87, copy oracle 82/87, oracle mở rộng 84/87. L5 tune chọn A3 5 dB, TTT 64 ms và μ bằng 10λ. Cùng A3 và TTT đó, L4 đạt 80/87 với 62 ms blocking. L5 trả checkpoint 25 ms, bắt kịp lần đầu 173 ms trước HO và xả watermark cuối 1 ms sau HO, trong khoảng radio gap 20 ms. Copy oracle chọn L4 với cặp radio khác. [Raw cell CarMap 5,4 MB](pilot/replay/raw/main_carmap54_uma_v60_f90_d20_x10_b1_h100_driving.jsonl.gz)

Khi xét hồi cứu đủ 24 cấu hình L5 mỗi episode, có 2/28 cặp vượt oracle copy-based. Cả hai thuộc cùng cell và seed 88101 ở hai cửa sổ. Oracle mở rộng chọn L5 với A3 3 dB, TTT 160 ms và μ bằng 10λ. Với cấu hình đó, replay watermark xong 6,5 ms trước HO và break ứng dụng cuối bằng 0 ms. W100 tăng từ 74/78 lên 75/78, W200 từ 82/87 lên 84/87. Cùng cặp radio này, L4 đạt 72/78 và 81/87 với break 62 ms. Mốc oracle copy-based chỉ bao họ copy đã có trong v1. Khi thêm ReSync, scorer biểu diễn được plan với checkpoint sớm và final drain ngắn, nên oracle mở rộng bao đúng lợi ích quan sát được. Hai lựa chọn L5 còn lại của oracle là các ca hòa ở SimApp seed 88101. [Đối chiếu từng episode](pilot/audit.json)

### Replay, coordinator và thời gian chạy

- Train chọn μ bằng 10λ ở 7/7 cell L5. Có 14/14 hint dùng sớm và đúng ở pilot, 3/14 ca ready tới HO và 14/14 ca drain xong trong horizon. Wrong hint được kiểm bằng test cưỡng bức. Thay hệ số byte input từ 1 sang 0,5 và 2 giữ nguyên số frame đạt ở 14/14 cặp cell và cửa sổ cho mỗi hệ số. Miền chính trung bình dùng 3,544, 3,952 và 4,768 MB/HO tương ứng trên 10 handover. [Độ nhạy theo cell](pilot/audit.json)
- L5-coord START trước crop ở 14/14 handover đã tune và hủy trước HO ở 13/14. Trên toàn grid pilot, START trước crop ở 336/336 cấu hình và hủy ở 312/336. Freeze 25 ms xảy ra ngoài crop trong các ca này. Byte đã gửi ở attempt bị hủy vẫn được tính. Trace frame chỉ có từ crop M10, nên thời gian replay từ START tới lúc vào crop chưa có tải quan sát để kiểm. Các giá trị predictor lấy từ §III-C, Algorithm 1 và §V-D, Bảng IV. [Giới hạn A7 và A8](ARM_L5.md)
- L5 đã tune tốn trung bình **0,179532 CPU-s/episode** trên 14 episode pilot, median 0,161422 và dải 0,111840 đến 0,276936 CPU-s. Mỗi episode ghi nhận một lượt chấm slot riêng cho cấu hình đã tune. Tính cả grid 24 plan, mean là 2,421589 CPU-s/episode train trên 70 episode và 2,887722 CPU-s/episode pilot trên 14 episode. Số đo gồm tạo plan và chấm ứng viên sau khi input và các arm legacy đã được chuẩn bị. Cả runner dùng 929,105 CPU-s của worker và 225,515 s wall. Đồng hồ ngoài báo 226,33 s và peak RSS 110.468 KiB theo GNU time. [Runtime theo episode](pilot/audit.json) · [Timing theo cell](pilot/replay/timing.csv) · [Log chạy](pilot/replay.log)

## D. File bàn giao

- [Module L5](code/p3m/resync_slot.py), [scorer mobility](code/p3m/mobility.py), [ladder](code/p3m/ladder.py), [runner](code/runs/ladder.py) và [test](tests/test_resync_slot.py).
- [Raw 7 cell gzip](pilot/replay/raw/), [grid](pilot/replay/grid.csv), [summary chính](pilot/rescored/summary_main.csv), [summary sensitivity](pilot/rescored/summary_sensitivity.csv), [aggregate JSON](pilot/aggregate.json) và [audit JSON](pilot/audit.json).
- [Pipeline](run_pilot.sh), [log](pilot/pipeline.log), [checksums](pilot/results.sha256), [đặc tả arm](ARM_L5.md), [ghi chú merge](MERGE.md) và [diff](merge_l5.patch). Pilot dùng bảng, chưa tạo biểu đồ.

## E. Kết luận

**TỆ nếu mục tiêu là vượt L4 theo số frame đúng deadline trên pilot này.** L5 giảm blocking trung bình miền chính, song ít hơn L4 33/709 frame ở W200 và trả freeze sớm cùng byte replay. Kết quả xác nhận scorer chấm được cả hai break và oracle bao đủ các plan L5. Hai seed mỗi cell cho kết quả mô tả. Chưa có dữ liệu uplink hoặc replay CPU thực để xác nhận độ lớn hiệu ứng. Khi ghép L_FIX, giữ epoch ứng dụng theo release và thêm đủ 24 cấu hình L5 vào oracle mới. [Ghi chú merge](MERGE.md)
