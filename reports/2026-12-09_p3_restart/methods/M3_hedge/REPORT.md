**Người thực hiện** Codex (job M3_HEDGE, khám phá theo brief do Claude soạn). Tác giả chưa đọc.

# M3_HEDGE · Đổi phương án di trú khi biết hint sai

Người phụ trách nghiên cứu **Doan Van Tai**. Ngày 09/12/2026.

## Tiền đề trên dữ liệu pilot v5b

Đã chấm bảy cell từ raw pilot v5b. Train dùng leave-one-seed-out trên 18000–18009. Với mỗi fold, chín seed chọn cấu hình từng arm và T theo số frame đúng hạn có trọng số ở W200, rồi đến frame rival đúng hạn và thứ tự lưới. Pilot 88100–88101 dùng đủ mười seed train để chọn. W100 giữ cấu hình W200. Fig. 9 dùng xác suất đúng 0,924 cho miscellaneous, 0,929 cho driving và 0,977 cho train. Mỗi điểm quét dùng đúng các nhánh và cohort đã lưu. Diễn giải áp dụng khi xác suất đổi và phân bố của hai nhánh giữ nguyên.

B chọn hồi cứu trong 144 cấu hình L0–L5, theo từng episode, nhánh và cửa sổ. B có thể chọn cả lịch radio từ trước HO. B_train chọn lịch riêng từng nhánh ở W200 từ train rồi giữ cố định khi chấm. B_retuned_train chỉ chọn trong sáu cấu hình arm đã tune ở p đó. Hai dòng này cũng có thể dùng lịch radio khác nhau giữa hai nhánh. O là điểm khả thi của oracle mở rộng v5b. Cận trên ghi riêng khi tìm kiếm giữ lại ứng viên. [Tuning](code/runs/hedge_score.py#L77) · [Số từng episode](results/premise/episodes.csv) · [Tổng hợp theo miền](results/premise/summary.csv)

### Pilot W200 theo xác suất

Mỗi cột điểm là frame đúng hạn kỳ vọng mỗi HO. CarMap chính có 6 HO và 441 frame offered, sensitivity có 8 HO và 602 frame offered.

| p | T CarMap | B_train | B | O | T sensitivity | B_train | B | O |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,5 | 47,083 | 48,000 | 50,833 | 51,417 | 60,688 | 60,750 | 62,375 | 64,500 |
| 0,6 | 47,700 | 48,433 | 51,000 | 51,467 | 61,375 | 61,425 | 62,850 | 64,600 |
| 0,7 | 48,317 | 48,867 | 51,167 | 51,517 | 62,063 | 62,100 | 63,325 | 64,700 |
| 0,8 | 48,933 | 49,300 | 51,333 | 51,567 | 62,750 | 62,775 | 63,800 | 64,800 |
| 0,9 | 49,550 | 49,733 | 51,500 | 51,617 | 63,438 | 63,450 | 64,275 | 64,900 |
| Fig. 9 | 49,721 | 49,852 | 51,548 | 51,631 | 63,628 | 63,634 | 64,407 | 64,928 |

Ở CarMap chính, khoảng B−T tăng từ 10,962/6 = 1,827 frame/HO tại Fig. 9 lên 22,5/6 = 3,750 tại p = 0,5. B_train−T chỉ tăng từ 0,781/6 = 0,130 lên 5,5/6 = 0,917. Trên train leave-one-seed-out W200 CarMap chính, T/B_train/B tại Fig. 9 đạt 57,083/57,110/58,352 frame/HO trên 30 HO và 2.204 frame offered. Tại p = 0,5, ba điểm là 54,083/54,633/56,900. Điểm B đo phần chênh tối đa trong lưới published đã chấm. Một switch tại HO còn bị ràng buộc bởi lịch radio và truyền speculative đã diễn ra. [Bảng toàn bộ p, W100, W200 và các nhánh](results/premise/summary.csv)

### Nhánh sai trong từng cell tại Fig. 9

Pilot 88100–88101, W200, hai HO trên mỗi dòng. Cột arm dẫn đầu xét các cấu hình đã tune theo kỳ vọng trên train. Các arm đồng hạng đều được giữ. B và O là tổng frame đạt trên cùng mẫu số.

| Cell | T/offered | Arm dẫn đầu | Hơn T (frame/HO) | B | O |
|---|---:|---|---:|---:|---:|
| CarMap 2,3 MB chính | 58/107 | L2 | 1,500 | 61 | 68 |
| CarMap 4,3 MB chính | 64/161 | L0 | 5,500 | 76 | 76 |
| CarMap 5,4 MB chính | 142/173 | L0 | 8,000 | 163 | 163 |
| CarMap 5,4 MB link 10 Gb/s | 139/161 | L0 | 6,000 | 153 | 153 |
| CarMap radio stress | 122/173 | L1, L3, L4, L5 | 0,000 | 122 | 138 |
| EMP 0,46 MB | 73/107 | L1, L3, L4, L5 | 0,000 | 73 | 80 |
| SimApp 100% | 124/161 | L5 | 0,000 | 132 | 141 |

Hai cửa sổ của CarMap chính tại Fig. 9 có các tử số sau. Mỗi cửa sổ có 6 HO mỗi nhánh cùng một bộ frame offered.

| W | Nhánh | Offered | T | B_train | B | O | Cận O |
|---:|---|---:|---:|---:|---:|---:|---:|
| 100 | Đúng | 392 | 270 | 270 | 279 | 279 | 282 |
| 100 | Sai | 392 | 233 | 244 | 269 | 276 | 280 |
| 100 | Kỳ vọng | 392 | 267,328 | 268,109 | 278,290 | 278,787 | 281,858 |
| 200 | Đúng | 441 | 301 | 301 | 310 | 310 | 313 |
| 200 | Sai | 441 | 264 | 275 | 300 | 307 | 311 |
| 200 | Kỳ vọng | 441 | 298,328 | 299,109 | 309,290 | 309,787 | 312,858 |

[Bảng thắng theo cell, W, p và split](results/premise/wrong_per_cell.csv) · [Đối chiếu H_SPLIT](results/premise/v5b_crosscheck.csv)

## Radio và cơ chế triển khai

Radio có hai điểm đo vật lý trên quỹ đạo, tại nguồn và đích thật. Nhánh hint sai thay đích của speculative copy trong mô hình di trú. Harness thiếu RSRP hoặc SINR của một đích đoán sai thứ ba. M3 chỉ dùng nhãn đúng sai lúc HO. Lịch hint được lấy từ harness theo A3/TTT danh định trừ lead, với khả năng RLF ngắt sớm. M3 coi thời điểm hint được cấp là đầu vào của thí nghiệm. [Hai điểm đo](code/p3m/mobility.py#L125) · [Thời điểm hint](code/p3m/ladder.py#L136) · [Kế hoạch L4](code/p3m/ladder.py#L260) · [Abort L5](code/p3m/resync_slot.py#L196)

1. Train chọn một cấu hình L4 và một cấu hình L5 trên đủ 24 cấu hình published mỗi arm tại Fig. 9 ở W200. Trước HO, kế hoạch chạy đúng lịch radio và truyền speculative của base đã chọn.
2. Khi biết hint đúng, giữ nguyên plan. Khi không có hint speculative, cả hai nhánh giữ phản ứng của base. Khi biết hint sai, giữ phần truyền đã diễn ra rồi dùng một trong Cold, giữ ở nguồn, hoặc pre-copy 1, 2 hay 3 vòng. Pre-copy giữ nguồn phục vụ qua đường xuyên site, sau đó commit khi snapshot đã cài và đạt số vòng hoặc residual bằng 0, theo quy tắc L2. Nếu checkpoint atomic của L5 còn dở tại HO, đợi xong trước khi bắt đầu pre-copy thật.
3. Mỗi cell có 10 cấu hình triển khai. CV của M3 dùng 18000–18003 chọn hai base trước, chọn fallback trên năm trong sáu seed 18004–18009 và chấm seed còn lại. Hợp menu CV và menu triển khai tối đa 20 cấu hình mỗi cell. T dùng cùng các seed chấm và cửa sổ. T ở mỗi p chọn theo W200 của train, với cùng thứ tự protected, rival và thứ tự lưới. Mỗi biến thể H theo base giữ cách chọn đó. H chọn đồng thời base và fallback trong 10 cấu hình đã định.
4. Shared link giữ thứ tự state, input replay, FIFO RLC và payload, gồm chuyển tiếp ở site cũ theo M02. Speculative state và replay occupancy giữ nguyên đến abort. Overhead mỗi vòng lấy Cold theo họ ứng dụng, chia checkpoint và install theo slot. Epoch chuyển lúc commit theo release. Hạch toán MB thập phân. Blocking là từ HO tới state sẵn sàng nên có thể chứa thời gian vẫn phục vụ. Final service freeze và early checkpoint freeze báo riêng. Khi chúng chồng nhau, lịch phục vụ dùng hợp hai khoảng đóng băng. Với stay, migration blocking để trống trong raw và đóng góp 0 vào trung bình trên mọi HO. Early freeze của L5 vẫn được tính nếu đã diễn ra.

[Hedged plan](code/p3m/hedge.py#L11) · [Rank và CV](code/runs/hedge_score.py#L111) · [Accounting](code/runs/hedge_replay.py#L32) · [Link M02](code/p3m/ladder_link.py#L54) · [Freeze](code/p3m/mobility.py#L358)

Hedged plan nói chung nằm ngoài tập của oracle copy và oracle mở rộng gốc vì ghép speculative prefix đã mất byte với suffix reactive trên cùng lịch. O_union lấy cực đại của O mở rộng và toàn bộ hedged plan đã chấm, riêng từng seed, nhánh và cửa sổ. Cận của union là cực đại của cận cũ và điểm lớn nhất của hedge được chấm đầy đủ. Đối chiếu O_union chỉ dùng bốn cell đã đánh dấu trong manifest. [Oracle union](code/runs/hedge_replay.py#L59)

## Đối chiếu cơ chế từ raw đã lưu

Có thể phục dựng L4 Cold, stay và L4 pre-copy cùng cặp radio L2 từ raw v5b. L4 gửi speculative trên link đến HO. Payload từ nguồn còn local trước HO. Payload cũ phải vượt site chỉ vào hàng đợi từ HO trở đi, FIFO RLC cũng vào tại HO. Vì vậy phần speculative đã bỏ trước HO chỉ cộng vào đúng số MB gửi sai và inter-edge MB của suffix L0 hoặc L2 cùng lịch radio. Không dùng cách ghép này cho L5 có checkpoint làm đổi lịch departure. Test slot với train seed 18000 đối chiếu arrival từng frame, số frame đạt và byte của cả bốn suffix L4. [Phục dựng](code/runs/hedge_saved.py#L19) · [Kiểm chứng](tests/test_hedge.py#L32)

Ở W200 Fig. 9 đúng 6 HO CarMap chính, L4 full tune Cold/stay chọn Cold trên cả ba cell, nên phương pháp và T cùng đạt 298,328/441. Ép dùng stay tăng nhánh sai từ 264 lên 274/441 ở pilot, nhưng giảm từ 1.540 xuống 1.221/2.204 trên 30 HO train LOSO. Trên train LOSO, tune Cold/stay vẫn kém T 2,485/30 frame kỳ vọng. L4 full cũng bằng T ở cả năm p trên pilot CarMap. Đây là kết quả trên dữ liệu đã lưu.

Bảng dưới dùng 8 cặp radio chia sẻ với L2. Mỗi hàng ghi W200 Fig. 9 theo thứ tự nhánh sai và kỳ vọng, trên 30 HO train LOSO với 2.204 frame offered hoặc 6 HO pilot với 441 frame offered.

| Phương án | Train sai / kỳ vọng | Pilot sai / kỳ vọng | Pilot sai wrong MB/HO | Pilot sai inter-edge MB/HO | Pilot sai blocking ms/HO |
|---|---:|---:|---:|---:|---:|
| L4 Cold cùng radio | 1.512 / 1.685,408 | 261 / 295,328 | 3,867 | 7,920 | 125,500 |
| L4 stay cùng radio | 1.191 / 1.661,922 | 272 / 296,164 | 3,867 | 7,679 | 0 |
| L4 pre-copy 1 vòng | 1.531 / 1.686,732 | 277 / 296,474 | 3,867 | 10,225 | 194,167 |
| L4 pre-copy 2 vòng | 1.479 / 1.682,890 | 272 / 296,114 | 3,867 | 12,293 | 263,000 |
| L4 pre-copy 3 vòng | 1.420 / 1.678,516 | 274 / 296,256 | 3,867 | 14,350 | 331,833 |
| L4 chọn suffix trên train | 1.536 / 1.687,082 | 272 / 296,109 | 3,867 | 9,247 | 159,667 |
| L5 Cold nguyên bản | 1.512 / 1.674,265 | 261 / 291,617 | 3,224 | 7,277 | 125,500 |
| T đủ radio | 1.540 / 1.712,479 | 264 / 298,328 | 3,867 | 7,927 | 125,500 |

L4 một vòng cho CarMap 5,4 MB chính với cùng radio đạt thêm 30/10 frame nhánh sai trên train LOSO và 11/2 trên pilot so với Cold. Radio stress và SimApp 100% chọn Cold cho L4. Ở radio stress, L4, T và B cùng 122/173 frame khi hint sai, cách O 16/2 frame/HO. SimApp 100% chọn L5 cho T và lợi thế của L5 so với L4 tại Fig. 9 nằm chủ yếu ở nhánh đúng. [Số tổng hợp theo miền và chi phí](results/saved_suffix/summary.csv)

Dự đoán cơ chế là stay có xu hướng kém khi riêng base path 3 ms cộng X đã chạm budget. Nhóm này là radio stress trong raw đã lưu, cho W200 nhánh sai 3/867 frame stay và 519/867 Cold trên 10 HO train LOSO, 3/173 và 122/173 trên 2 HO pilot. Khi 3 + X dưới budget, stay chỉ thắng 11/60 HO train và 5/12 HO pilot trong W200. Điều kiện này chưa đủ vì radio, FIFO, serialization và thời gian freeze khác nhau. Một vòng pre-copy có thể chuyển sang đích sớm hơn hai hoặc ba vòng. Trong CarMap chính trên pilot, thêm vòng tăng lượng byte và thời gian HO đến thaw. [Dữ liệu từng HO](results/saved_suffix/mechanism.csv)

## Kiểm chứng và lệnh

```bash
PYTHONPATH=code nice -n 10 python3 -B -m runs.hedge_score ../../ladder/pilot_v5b/replay/raw results/premise --set pilot
PYTHONPATH=code nice -n 10 python3 -B -m runs.hedge_saved ../../ladder/pilot_v5b/replay/raw results/saved_suffix
nice -n 10 python3 -B audit_premise.py results/premise/summary.csv ../../ladder/pilot_v5b/h_split/decomposition.csv results/premise/v5b_crosscheck.csv
PYTHONPATH=code nice -n 10 "$R1A_M10_INPUTS/M10_v23/.venv/bin/python3" -B -m pytest -q -p no:cacheprovider tests/test_hedge.py
bash -n run_gcp.sh
```

- Chấm 20.496 dòng episode–policy cho premise và phục dựng 38.304 dòng suffix. Đối chiếu H_SPLIT khớp 42/42 tổ hợp cell, nhánh, cửa sổ và 420/420 trường. Rà độc lập tính lại 56/56 dòng pilot theo episode và 324/324 trường tổng hợp CarMap chính qua sáu p. [Log premise](logs/premise.log) · [Log suffix](logs/saved_suffix.log) · [Log đối chiếu](logs/premise_audit.log)
- Pytest cục bộ 8/8 trong 4,16 s và trên GCP 8/8 trong 3,26 s. Test kiểm cả L4 và L5, nhánh đúng byte-identical, byte và slot của prefix bị hủy, hai khoảng freeze và trường hợp chưa có hint. [Log pytest](logs/pytest_hedge.log)
- SSH ban đầu chưa phân giải được. Lần thử lại thứ hai kết nối đúng VM `dt4n-gcp2`. Mã dùng trên VM đã kiểm SHA-256 và tham số M10 khớp. [Nhật ký SSH](logs/ssh.log) · [Checksum mã](config/m3_code.sha256) · [Checksum đầu vào](config/m10_params.sha256)

## Chạy explore trên VM thứ hai

Manifest có 24 CarMap chính, 16 sensitivity, tối đa 14 workers, train 18000–18009 và explore 58000–58009. Các strata được lấy từ thông số lưới. Nhóm CarMap chính có bốn cell cho mỗi tổ hợp profile và môi trường. Sensitivity ưu tiên radio stress, CarMap 5,4 MB, link 1 Gb/s và SimApp 100%, thêm một cell SimApp 10 Gb/s để đối chiếu fast link. Bốn cell timing chạy đầy đủ cả train và explore, dùng lại raw trong tổng kết. [Manifest](results/explore_manifest.json) · [Runner VM](run_gcp.sh)
