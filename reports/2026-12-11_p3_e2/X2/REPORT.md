# X2 · Chấm lại quyết định tier theo FPS đúng hạn và SLO

**Người phụ trách** Doan Van Tai. Phân tích E2 ngày 11/12/2026, triển khai có hỗ trợ Codex theo brief X2. Câu hỏi làm việc trong PROBLEM_CARD v0 vẫn ở trạng thái UNCONFIRMED.

Trên tham chiếu v1, luôn chọn tier thấp đạt tối ưu theo point hoặc chưa tách biệt được với tier cao ở CI ghép cặp trong **1.004/1.105, 1.015/1.105, 1.016/1.105 và 120/147** regime của bốn bộ. Metric FPS đếm frame đúng hạn và cho mỗi frame cùng trọng số ở cả hai tier. Những ca tier cao thắng với CI dương đều là AR.

Ở ngưỡng miss **1%**, cả hai tier near đều trượt trong **3.462/3.462** regime. Q0 vẫn có tier qua gate ở **212/3.462** regime, Q1 ở **199/3.462**, Q2 ở **0/3.462**. Với ngưỡng **10%**, oracle point phân biệt được **20–21/1.105** regime khả thi trong mỗi bộ D3/D3b. Q2 từ chối tất cả các regime khả thi này. Kết quả Q2 ở ngưỡng 1% phản ánh quyết định từ chối toàn bộ trên một tập mà tham chiếu cũng từ chối toàn bộ.

## 1. Dữ liệu và quy ước

| Bộ | Regime chấm / danh mục | AR | Gaming | XR | Session ghép bốn arm |
|---|---:|---:|---:|---:|---:|
| D3 4 s | 1.105/1.105 | 341 | 422 | 342 | 638.800 |
| D3b 16 s | 1.105/1.105 | 341 | 422 | 342 | 159.700 |
| D3b 64 s | 1.105/1.105 | 341 | 422 | 342 | 41.240 |
| D3c 64 s | 147/288 | 110 | 35 | 2 | 22.600 |
| Tổng | 3.462/3.603 | 1.133 | 1.301 | 1.028 | 862.340 |

D3/D3b mỗi thời lượng gồm 1.024 Sobol và 81 ô lưới cũ. Các thời lượng được báo riêng vì cùng ID thiết kế. D3c giữ đủ 288 ID. Trong đó, 33 ô AR và 108 ô gaming có trạng thái thiết kế `gpu_below_floor` và thiếu outcome. Mẫu số các bảng dùng số regime có outcome. Có 13.848 dòng arm trên toàn bộ dữ liệu chấm. [Danh mục theo app](/home/vantai/papers/r2/p3e2/X2/results/census.csv) · [141 ô không có outcome](/home/vantai/papers/r2/p3e2/X2/results/unscored.csv)

Quality được chấm ở near. Trong D3/D3b và AR/gaming của D3c, một frame miss nếu trượt deadline E2E của benchmark. Hai ID XR D3c dùng số frame đúng hạn 10 ms trên chặng gNB→UE. Mốc bắt đầu là lúc frame tới gNB và tỷ lệ miss point là cận dưới đã công bố, với unresolved tính vào cận trên. FPS trên hai ID này đếm frame tới UE trong PDB trên một giây cohort. Chúng có bảng riêng ở mức app/scope. Dữ liệu XR E2E cũ của D3/D3b có 342/342 regime hòa vì không arm nào đúng hạn. [D3c CHOICES](../../2026-12-11_p3_discovery/D3c/CHOICES.md)

Q0 là M-common của D3. Q1 thêm thời gian lưu M/M/1 vào UL/DL với suất phục vụ từ M-common. Q2 dùng P95 của tổng ba thời gian lưu mũ độc lập cộng RTT, với gate P95 cố định cho mọi q. Với hai ID XR D3c, phép so ghép scope dùng đúng thành phần DL. Q3 được bỏ qua vì tìm kiếm về utilization headroom và quyết định tier chưa xác nhận ngưỡng có nguồn gốc cho trường hợp này. Các công thức và quy tắc được khóa trước lượt chấm đầu. [CHOICES](CHOICES.md) · [SHA-256](CHOICES.sha256)

SLO dùng q=1%, 5% và 10%. Neo 1% lấy từ 99% packet đúng PDB trong 3GPP TR 38.838 V17.0.0, bảng 5.1.1.4-1 và §7.2.1 cho XR, §5.5.1 dẫn AR DL sang §5.3.1, và §5.4.1 cho gaming. SMEC xác nhận deadline AR 100 ms tại Bảng 1, Hình 22 và đo tỷ lệ đạt tại §7.2. Mức 1% cho frame E2E ở AR, gaming và XR D3/D3b là proxy chuyển từ tỷ lệ packet RAN. Nguồn cho tỷ lệ 1% và nguồn cho deadline E2E có phạm vi khác nhau. [TR 38.838 V17.0.0](https://www.3gpp.org/ftp/Specs/archive/38_series/38.838/38838-h00.zip) · [SMEC NSDI 2026](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf)

Đính chính locator trong bản khóa. Weiss dùng §1.3, Example 1.2 và Theorem 1.3, trang in 9. Bản kỹ thuật Walrand–Varaiya dùng §1 và Theorem 4.1, trang in 16. Công thức khóa được giữ nguyên. [Weiss, PDF đã kiểm](/home/vantai/papers/r2/p3e2/X2/sources/Weiss.pdf) · [Walrand–Varaiya, PDF đã kiểm](/home/vantai/papers/r2/p3e2/X2/sources/Walrand-Varaiya.pdf)

Mọi khoảng dưới đây là CI 95% bootstrap 600 lượt theo session, seed 917023, tái lấy mẫu cùng session trên các arm. Bảng theo app/band giữ tập regime và bin cố định. CI của phân loại conservative dùng bootstrap có điều kiện trên phần đệm upper−point quan sát, chi tiết trong CHOICES. CI tần suất qua ngưỡng và CI regret cùng mẫu mang tính mô tả. Khoảng có bề rộng 0 chỉ phản ánh các draw ở dữ liệu đã lưu.

## 2. Câu 1 · Luôn chọn tier thấp dưới metric FPS

Oracle lấy tier có nhiều frame đúng hạn/s hơn, hòa chọn tier cao. Ba cột đầu phân biệt low thắng point, hòa đúng bằng, và high thắng point với CI chênh lệch ghép cặp chứa 0. Cột tổng cộng ba nhóm đó. Regret là phần FPS đúng hạn mất so với oracle. Cột cuối lấy trung bình trong các regime high thắng có cận dưới CI dương.

| Bộ | App | Low thắng | Hòa đúng bằng | High thắng point, CI chứa 0 | Low tối ưu hoặc hòa CI, n/N và % [CI] | Regret ngoài nhóm, frame/s [CI] |
|---|---|---:|---:|---:|---|---|
| D3 4 s | AR | 160 | 47 | 33 | 240/341, 70,4% [67,2–71,0] | 1,165 [1,145–1,182], n=101 |
| D3 4 s | Gaming | 124 | 298 | 0 | 422/422, 100% [100–100] | — |
| D3 4 s | XR | 0 | 342 | 0 | 342/342, 100% [100–100] | — |
| D3b 16 s | AR | 155 | 67 | 29 | 251/341, 73,6% [71,0–73,9] | 1,671 [1,640–1,700], n=90 |
| D3b 16 s | Gaming | 97 | 325 | 0 | 422/422, 100% [100–100] | — |
| D3b 16 s | XR | 0 | 342 | 0 | 342/342, 100% [100–100] | — |
| D3b 64 s | AR | 149 | 78 | 25 | 252/341, 73,9% [72,7–76,2] | 1,986 [1,946–2,024], n=89 |
| D3b 64 s | Gaming | 81 | 341 | 0 | 422/422, 100% [100–100] | — |
| D3b 64 s | XR | 0 | 342 | 0 | 342/342, 100% [100–100] | — |
| D3c 64 s | AR | 82 | 0 | 1 | 83/110, 75,5% [75,5–80,0] | 1,805 [1,774–1,835], n=27 |
| D3c 64 s | Gaming | 34 | 1 | 0 | 35/35, 100% [100–100] | — |
| D3c 64 s | XR DL | 2 | 0 | 0 | 2/2, 100% [100–100] | — |

Tỷ lệ gộp theo bộ lần lượt là 90,9% [89,9–91,0], 91,9% [91,0–91,9], 91,9% [91,6–92,7] và 81,6% [81,6–85,0]. Mean regret always-low trên cả bộ lần lượt là 0,107 [0,105–0,109], 0,137 [0,134–0,139], 0,161 [0,158–0,164] và 0,331 [0,326–0,337] frame/s. Trong các bộ cũ, regret điểm của always-low lớn nhất ở S0272, tăng từ 4,734 frame/s ở D3 4 s lên 8,712 frame/s ở D3b 64 s. [Số đếm, CI, regret và ID cực đại](/home/vantai/papers/r2/p3e2/X2/results/always_low_summary.csv) · [Chênh lệch có dấu từng regime](/home/vantai/papers/r2/p3e2/X2/results/regimes.csv)

## 3. Câu 2 · M-common sai ở đâu theo SLO

Oracle point chọn tier cao nhất có miss ≤ q. Oracle conservative dùng cận trên CI 95%. Khi Q0/Q1/Q2 không có tier qua gate, nhãn SLO là infeasible. Fallback low của D3 vẫn được dùng trong phép tính FPS.

Các lớp trong bảng dưới theo thứ tự **lạc quan / bi quan / bỏ sót bất khả thi / báo bất khả thi sai**. Lạc quan là chọn tier bị oracle loại khi còn tier đạt. Bi quan là chọn tier đạt nhưng thấp hơn tier cao nhất đạt. Cột lỗi tổng ghi số và tỷ lệ trên toàn bộ regime trong dòng.

| Bộ | q | Oracle infeasible point / conservative | Q0 point, bốn lớp | Q0 conservative, bốn lớp | Tổng lỗi Q0 point / conservative |
|---|---:|---:|---|---|---|
| D3 4 s | 1% | 1.105 / 1.105 | 0 / 0 / 60 / 0 | 0 / 0 / 60 / 0 | 60 (5,43%) / 60 (5,43%) |
| D3 4 s | 5% | 1.100 / 1.101 | 5 / 0 / 55 / 0 | 4 / 0 / 56 / 0 | 60 (5,43%) / 60 (5,43%) |
| D3 4 s | 10% | 1.085 / 1.086 | 6 / 0 / 48 / 8 | 5 / 0 / 49 / 8 | 62 (5,61%) / 62 (5,61%) |
| D3b 16 s | 1% | 1.105 / 1.105 | 0 / 0 / 60 / 0 | 0 / 0 / 60 / 0 | 60 (5,43%) / 60 (5,43%) |
| D3b 16 s | 5% | 1.100 / 1.101 | 5 / 0 / 55 / 0 | 4 / 0 / 56 / 0 | 60 (5,43%) / 60 (5,43%) |
| D3b 16 s | 10% | 1.084 / 1.086 | 6 / 0 / 48 / 9 | 5 / 0 / 49 / 8 | 63 (5,70%) / 62 (5,61%) |
| D3b 64 s | 1% | 1.105 / 1.105 | 0 / 0 / 60 / 0 | 0 / 0 / 60 / 0 | 60 (5,43%) / 60 (5,43%) |
| D3b 64 s | 5% | 1.100 / 1.101 | 5 / 0 / 55 / 0 | 4 / 0 / 56 / 0 | 60 (5,43%) / 60 (5,43%) |
| D3b 64 s | 10% | 1.084 / 1.085 | 6 / 0 / 48 / 9 | 5 / 0 / 48 / 9 | 63 (5,70%) / 62 (5,61%) |
| D3c 64 s | 1%, 5%, 10% | 147 / 147 | 0 / 0 / 32 / 0 | 0 / 0 / 32 / 0 | 32 (21,77%) / 32 (21,77%) |

Mọi lỗi Q0 ở D3/D3b thuộc AR. Tại q=1%, đó là 60/341 (17,60%) ở mỗi thời lượng. Ở D3c, Q0 bỏ sót bất khả thi ở 31/110 AR (28,18%), 0/35 gaming và 1/2 XR DL. Ca XR là X0003. Gate DL của tier thấp là 9,61 ms, dưới PDB 10 ms, và tham chiếu có miss cận dưới 94,86%. Q1 nâng ước lượng thời gian lưu của chặng DL lên 22,69 ms và báo infeasible. [Kết quả từng arm](/home/vantai/papers/r2/p3e2/X2/results/arms_scored.csv)

Bảng tải dưới lấy AR tại 64 s và q=1%. Mỗi ô là số bỏ sót bất khả thi / số regime trong band. Kết quả point trùng conservative. Các CI theo session của các ô này có bề rộng 0. Tải đo tại near high. Mốc 1,0 thuộc band thứ ba.

| Trục | Band | D3b Q0 | D3c Q0 | D3c Q1 |
|---|---|---:|---:|---:|
| UL | <0,7 | 45/261 (17,2%) | 8/43 (18,6%) | 8/43 (18,6%) |
| UL | [0,7; 0,9) | 10/58 (17,2%) | 7/25 (28,0%) | 7/25 (28,0%) |
| UL | [0,9; 1,0] | 0/9 (0%) | 7/13 (53,8%) | 7/13 (53,8%) |
| UL | >1,0 | 5/13 (38,5%) | 9/29 (31,0%) | 6/29 (20,7%) |
| GPU | <0,7 | 60/60 (100%) | 31/33 (93,9%) | 28/33 (84,8%) |
| GPU | [0,7; 0,9) | 0/58 (0%) | 0/11 (0%) | 0/11 (0%) |
| GPU | [0,9; 1,0] | 0/27 (0%) | 0/28 (0%) | 0/28 (0%) |
| GPU | >1,0 | 0/196 (0%) | 0/38 (0%) | 0/38 (0%) |

Bảng đầy đủ có **7.200 dòng**. Lọc `dataset`, `app`, `model`, `rule` và `q`, rồi dùng `by=all/ul/gpu/ul_gpu` để xem từng app, từng band riêng hoặc giao hai band. Mỗi dòng có mẫu số, số lượng, tỷ lệ, CI của bốn lớp lỗi và của nhóm đúng, cùng regret hai metric. Ô n=0 giữ giá trị tỷ lệ trống. [Bảng SLO đầy đủ](/home/vantai/papers/r2/p3e2/X2/results/slo_summary.csv) · [Nhãn từng regime](/home/vantai/papers/r2/p3e2/X2/results/decisions.csv)

## 4. Câu 3 · Thêm queue radio và gate P95

Regret FPS dùng fallback low của D3 trong cột chính. Regret SLO đo số bậc tier khả thi bị bỏ lỡ. Giá trị 0 khi oracle infeasible đi cùng số bỏ sót bất khả thi trong bảng phân loại. Các giá trị dưới là trung bình macro trên regime.

| Bộ | Regret FPS Q0 [CI] | Q1 [CI] | Q2 [CI] | Q2 nếu thực thi infeasible bằng 0 FPS [CI] |
|---|---|---|---|---|
| D3 4 s | 0,346 [0,344–0,348] | 0,233 [0,230–0,235] | 0,107 [0,105–0,109] | 3,598 [3,593–3,603] |
| D3b 16 s | 0,378 [0,375–0,381] | 0,263 [0,260–0,266] | 0,137 [0,134–0,139] | 3,412 [3,406–3,418] |
| D3b 64 s | 0,401 [0,397–0,404] | 0,287 [0,284–0,290] | 0,161 [0,158–0,164] | 3,315 [3,309–3,321] |
| D3c 64 s | 2,398 [2,389–2,409] | 0,682 [0,675–0,689] | 0,331 [0,326–0,337] | 11,358 [11,347–11,369] |

Q1 bỏ được 3/60 lỗi Q0 tại mỗi thời lượng cũ và 4/32 ở D3c tại q=1%. Q2 báo infeasible ở mọi regime, nên regret FPS với fallback trùng always-low. Tại q=1%, cả ba có regret SLO 0 bậc [0–0].

| Bộ | q | Q1 point / conservative, bốn lớp | Q2 point / conservative, bốn lớp | Regret SLO point Q0 / Q1 / Q2, bậc |
|---|---:|---|---|---|
| D3 4 s | 1% | 0/0/57/0 · 0/0/57/0 | 0/0/0/0 · 0/0/0/0 | 0 / 0 / 0 |
| D3 4 s | 5% | 5/0/52/0 · 4/0/53/0 | 0/0/0/5 · 0/0/0/4 | 0,0045 / 0,0045 / 0,0045 |
| D3 4 s | 10% | 6/0/45/8 · 5/0/46/8 | 0/0/0/20 · 0/0/0/19 | 0,0172 / 0,0172 / 0,0281 |
| D3b 16 s | 1% | 0/0/57/0 · 0/0/57/0 | 0/0/0/0 · 0/0/0/0 | 0 / 0 / 0 |
| D3b 16 s | 5% | 5/0/52/0 · 4/0/53/0 | 0/0/0/5 · 0/0/0/4 | 0,0045 / 0,0045 / 0,0045 |
| D3b 16 s | 10% | 6/0/45/9 · 5/0/46/8 | 0/0/0/21 · 0/0/0/19 | 0,0181 / 0,0181 / 0,0290 |
| D3b 64 s | 1% | 0/0/57/0 · 0/0/57/0 | 0/0/0/0 · 0/0/0/0 | 0 / 0 / 0 |
| D3b 64 s | 5% | 5/0/52/0 · 4/0/53/0 | 0/0/0/5 · 0/0/0/4 | 0,0045 / 0,0045 / 0,0045 |
| D3b 64 s | 10% | 6/0/45/9 · 5/0/45/9 | 0/0/0/21 · 0/0/0/20 | 0,0181 / 0,0181 / 0,0290 |
| D3c 64 s | 1%, 5%, 10% | 0/0/28/0 · 0/0/28/0 | 0/0/0/0 · 0/0/0/0 | 0 / 0 / 0 |

Ở D3b 64 s và q=10%, mean regret SLO point của Q0/Q1 là 0,0181 bậc và Q2 là 0,0290 bậc. Với conservative, số tương ứng là 0,0163 / 0,0163 / 0,0271 bậc. Tỷ lệ, CI và số đo tương ứng từng app, band và q lấy trực tiếp từ bảng kết quả. [Regret và CI đầy đủ](/home/vantai/papers/r2/p3e2/X2/results/slo_summary.csv)

## 5. Các ca M1, M2, M3 và M5

Dấu ở hai cột giữa là FPS đúng hạn của **low − high**, dương nghĩa là low cho nhiều frame đúng hạn hơn. Mỗi CI dùng cùng session cho hai tier tại thời lượng tương ứng.

| ID | Cohort | Session | Low − high, frame/s [CI] | Kết quả SLO của tham chiếu |
|---|---:|---:|---|---|
| M1 S0331 | 4 s | 640 | +17,227 [17,111–17,352] | Infeasible ở cả ba q |
| M1 S0331 | 16 s | 160 | +17,187 [17,064–17,323] | Infeasible ở cả ba q |
| M1 S0331 | 64 s | 40 | +17,152 [16,968–17,313] | Infeasible ở cả ba q |
| M1 AR110 | 64 s | 160 | +21,138 [20,857–21,396] | Infeasible ở cả ba q |
| M2 S0599 | 4 s | 640 | +1,977 [1,611–2,389] | Infeasible ở cả ba q |
| M2 S0599 | 16 s | 160 | +0,770 [0,348–1,232] | Infeasible ở cả ba q |
| M2 S0599 | 64 s | 40 | −0,850 [−1,359 đến −0,323] | Infeasible ở cả ba q |
| M2 S0959 | 4 s | 640 | +0,947 [0,622–1,342] | Infeasible ở cả ba q |
| M2 S0959 | 16 s | 160 | +0,075 [−0,358 đến 0,505] | Infeasible ở cả ba q |
| M2 S0959 | 64 s | 40 | −1,638 [−2,184 đến −1,075] | Infeasible ở cả ba q |
| M5 A030060 | 64 s | 20 | +4,266 [4,151–4,377] | Infeasible ở cả ba q |

- **M1.** Tại S0331 và AR110, high near có ρ_UL lần lượt 1,122 và 1,100. Q0 chọn 8 Mbps. Q1 tính queue high không ổn định và vẫn cho low qua gate mean, nên giảm regret FPS về 0 tại hai ID. Miss của low tại 64 s vẫn lần lượt là 42,83% [42,22–43,44] và 23,06% [22,85–23,24]. Q1 vì thế còn lỗi bỏ sót bất khả thi. Q2 từ chối cả hai tier.
- **M2.** Dấu đổi giữa 4 s và 64 s ở cả hai ID dưới metric FPS. Tại 64 s, high có miss 80,21% [78,90–81,44] ở S0599 và 86,85% [85,56–88,12] ở S0959. Không có tier đạt SLO 10% ở các thời lượng đã chấm, nên đổi dấu FPS không đổi lựa chọn khả thi.
- **M3.** S0583 near low là arm offered. Q0 tính 120,70 ms so với hạn 100 ms. Tại 4 s, 18.117/19.200 frame đúng hạn, tức miss 5,64% [4,90–6,50]. Tại 16/64 s, miss lần lượt là 6,84% [5,76–8,11] và 6,00% [5,44–6,58]. Cả Q0/Q1/Q2 báo infeasible ở ba thời lượng. Với q=10%, cả oracle point và conservative cho phép tier thấp, tạo lỗi báo bất khả thi sai. Tại q=1% và 5%, oracle cùng báo infeasible.
- **M5.** A030060 high near có ρ_UL=0,30 và ρ_GPU=0,60. Tại 8 Mbps, miss 37,83% [37,32–38,34] gồm 14.034 frame mất UL trên 38.400 release, tức 36,55% [36,10–36,97]. Tại 4 Mbps, miss 23,61% [23,15–24,08] và mất UL 8.529/38.400, tức 22,21% [21,81–22,67]. Q0/Q1 đều cho high qua gate, Q2 báo infeasible. Khoảng cách giữa miss và UL loss nhỏ trong tham chiếu này, phù hợp với quan sát R5 về luật HARQ. [Kết quả witness theo arm](/home/vantai/papers/r2/p3e2/X2/results/witnesses.csv) · [R5](../../2026-12-11_p3_discovery/R5/REVIEW.md)

## 6. Kiểm tra, tài nguyên và tái lập

- Q0 tái lập `quality_m` **13.840/13.840** và `site_m` **13.840/13.840** dòng có nhãn. Mean E2E khớp 13.848/13.848, gồm tám arm XR D3c khôi phục đầu vào và đối chiếu từ thiết kế D3 gốc. Mean DL của tám arm đó khớp bảng D3c. Tái lập CI miss 13.848/13.848, `met_fps` và `quality_r` 13.840/13.840 dòng có nhãn. [Audit theo regime](/home/vantai/papers/r2/p3e2/X2/results/audit.csv)
- **PASS 10/10 unit test.** Bộ kiểm độc lập đọc CSV và đếm lại **62.316** quyết định, **7.200** dòng nhóm và **141** ô thiếu outcome. Kiểm đơn điệu của oracle theo q, thứ tự conservative/point, regret không âm, tổng offered/met và phần hoạch lớp lỗi. [Log test](/home/vantai/papers/r2/p3e2/X2/logs/tests.log) · [Log kiểm CSV](/home/vantai/papers/r2/p3e2/X2/logs/verify.log)
- Lượt đầu dừng ở XR D3c với `ValueError: could not convert string to float: ''`. D3c bỏ các trường đầu vào E2E trong CSV XR. Đã đối chiếu cấu hình qua `source_id` và dùng lại đầu vào của thiết kế D3 giống hệt. Tally frame, seed và outcome qua checkpoint gốc của D3c. Cả hai lượt chạy sau đều hoàn tất. [Log lỗi](/home/vantai/papers/r2/p3e2/X2/logs/score.attempt1.log) · [Log lần cuối](/home/vantai/papers/r2/p3e2/X2/logs/score.log)

| Máy | Bước | CPU-s | Wall giây | Exit |
|---|---|---:|---:|---:|
| Laptop WSL2 | Score, lượt đầu | 34,64 | 36,27 | 1 |
| Laptop WSL2 | Score, v1 sau sửa bộ đọc XR | 46,70 | 46,71 | 0 |
| Laptop WSL2 | Score, v1 cuối sau bổ sung audit | 40,17 | 40,18 | 0 |
| Laptop WSL2 | Unit test cuối | 0,86 | 0,87 | 0 |
| Laptop WSL2 | Kiểm lại nhóm và quyết định CSV | 1,50 | 1,51 | 0 |

CPU-s trong bảng là user + system từ `/usr/bin/time -v`. Tổng ba lượt score là 121,51 CPU-s và 123,16 giây wall. Python 3.14.5, NumPy 2.5.3, SciPy 1.18.1. Một tiến trình chấm, một thread BLAS. Không có lượt GCP và không chạy simulator. [Thông tin lượt cuối](/home/vantai/papers/r2/p3e2/X2/results/run.json) · [Timing](/home/vantai/papers/r2/p3e2/X2/logs/score.time) · [Manifest checkpoint đầu vào](/home/vantai/papers/r2/p3e2/X2/results/input_checkpoints.csv)

Các lệnh đã chạy từ `~/papers/r2/p3e2/X2/`:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /usr/bin/time -v -o logs/score.time python3 -I -B score.py --choices ~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X2/CHOICES.md --out results > logs/score.log 2>&1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /usr/bin/time -v -o logs/tests.time python3 -I -B test_score.py > logs/tests.log 2>&1
/usr/bin/time -v -o logs/verify.time python3 -I -B verify_results.py results > logs/verify.log 2>&1
```

Tại mốc chốt báo cáo, X1 chưa công bố `results/READY_FOR_X2`. Sau khi marker và dữ liệu X1 xuất hiện, lệnh sau chấm v1/v2 theo cùng code, ghi bảng đối chiếu trên giao regime và CI chênh lệch khi có seed ghép. Bộ đọc checkpoint X1 được kiểm bằng fixture theo schema `simulate_v2.py`. Kiểm với bản phát hành thực phụ thuộc marker X1.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B ~/papers/r2/p3e2/X2/score.py --choices ~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X2/CHOICES.md --x1 ~/papers/r2/p3e2/X1 --out ~/papers/r2/p3e2/X2/results_with_x1
```

Tệp chạy chính, unit test và dữ liệu kiểm đều nằm trong lane X2. Báo cáo dùng bảng số thay cho file biểu đồ. [Mã chấm](/home/vantai/papers/r2/p3e2/X2/score.py) · [Công thức](/home/vantai/papers/r2/p3e2/X2/models.py) · [Unit test](/home/vantai/papers/r2/p3e2/X2/test_score.py) · [Manifest mã, log và raw](/home/vantai/papers/r2/p3e2/X2/SHA256SUMS)

## 7. Kết luận và phép đo tiếp theo

Trên v1, các sai lệch M1/M2 tính theo FPS còn xuất hiện khi cả hai tier đều trượt SLO. Q1 xử lý phần chênh FPS qua tải UL=1 ở hai ca M1, song lỗi duyệt tier dưới SLO còn nhiều ở AR tải GPU thấp. Q2 khớp nhãn infeasible toàn bộ ở q=1% và bỏ lỡ toàn bộ các ca khả thi của oracle tại q=5–10%. Kết quả giới hạn ở thiết kế và cách triển khai tham chiếu v1, với q E2E mượn neo RAN và GPU gaming/XR dùng proxy. Dữ liệu hiện có chưa kiểm được các tỷ lệ này trên mạng thật.

**Phép đo tiếp theo có giá trị nhất** là cặp chênh miss E2E và UL loss giữa 4/8 Mbps trên đúng giao seed ở A030060 giữa v1 và X1-H, sau khi X1 công bố. Ca tải UL 0,30 và GPU 0,60 này có 14.034/14.526 miss của tier cao là mất UL. Phép đo ghép cặp trực tiếp kiểm liệu vùng light-load bỏ sót bất khả thi trong X2 nhạy với thay đổi luật HARQ đến mức nào.

**Câu hỏi đọc lại** Ở S0331, vì sao mất 17,15 frame đúng hạn/s và cả hai tier cùng infeasible có thể xảy ra đồng thời? Tại sao Q2 có 0 lỗi ở q=1% nhưng bỏ lỡ 20–21 regime ở q=10%?

## v2

### Độ phủ và ghép cặp

Đã chấm bản phát hành X1 từ checkpoint đã lưu, gồm **2.688/3.111** panel có outcome, **10.752** dòng arm và **412.660** lượt session ghép bốn arm. Bản phát hành gồm V0 và H mỗi biến thể 1.206 panel, H+S 186, S 42, H3, H3+S, S_pred và H+S_pred mỗi biến thể 12. Giữ 423 dòng thiết kế thiếu outcome, tức 141 ô `gpu_below_floor` cho mỗi V0, H và H+S. Số đếm panel và session có lặp giữa các biến thể và thời lượng.

Tìm được **2.568** cặp panel tải gốc v1/v2 có cùng thiết kế, tất cả ghép được toàn bộ seed. Ba giao chính là H–v1 trên 1.024 Sobol ở 16 s, H–v1 và H+S–v1 trên cùng 147 ô D3c ở 64 s. H+S ở 16 s có 4 ca AR được chọn trước trong X1. Ở 4 s H và H+S có 3 ca mỗi biến thể, còn 64 s D3b có 2 ca flip mỗi biến thể. Giữ 120 panel ở 5 lát GPU thay tải, gồm 30 V0 và 90 đối chiếu H, S, H+S với V0 cùng lát. Kết quả prefix 4 s của phiên 64 s được lưu theo X1 để đọc cùng bảng flip. Các gate và SLO bên dưới dùng cohort tương ứng. [Danh mục](/home/vantai/papers/r2/p3e2/X2/results_with_x1/census.csv) · [Cặp tải gốc](/home/vantai/papers/r2/p3e2/X2/results_with_x1/v2_matched.csv) · [Cặp cùng lát GPU](/home/vantai/papers/r2/p3e2/X2/results_with_x1/v2_flip_gpu_slice_pairs.csv) · [Ô thiếu outcome](/home/vantai/papers/r2/p3e2/X2/results_with_x1/unscored.csv)

Quy tắc Q0–Q2 và các mức q giữ theo khóa v1. Với XR X0026 của H+S, hai arm xa có 254/384 session không có frame tới gNB, mỗi arm vẫn có 182 frame tới gNB trên cả cohort. Bộ đọc giữ các session này và tái lập CI DL của X1 trên các lượt bootstrap có mẫu số dương. [Khóa schema v2](CHOICES.addendum_v2.md) · [Bổ sung schema DL](CHOICES.addendum_v2_dl.md)

### Tier thấp theo metric FPS

Các ô cho số regime và tỷ lệ low tối ưu theo point hoặc high thắng point với CI chênh lệch chứa 0. CI 95% dùng 600 lượt bootstrap ghép session, seed 917023. H ở Sobol 16 s có 1/1.024 panel high thắng theo point với CI phủ 0. Trên D3c, H có 12 hòa đúng bằng, còn H+S có 3 panel high thắng point với CI phủ 0. Ở 64 s D3b, hai ca flip chuyển từ 0/2 dưới v1 sang 2/2 dưới H và H+S. H và H+S đều có 3/3 ở 4 s, H+S có 4/4 ở 16 s trên các ca ghép tương ứng, cùng tỷ lệ với v1.

| Cohort ghép | App | n | v1 | H | H+S |
|---|---|---:|---|---|---|
| Sobol 16 s | Gộp | 1.024 | 934 · 91,2 [90,3–91,3]% | 1.024 · 100,0 [99,9–100,0]% | — |
| Sobol 16 s | AR | 341 | 251 · 73,6 [71,0–73,9]% | 341 · 100,0 [99,7–100,0]% | — |
| Sobol 16 s | Gaming | 341 | 341 · 100,0 [100,0–100,0]% | 341 · 100,0 [100,0–100,0]% | — |
| Sobol 16 s | XR | 342 | 342 · 100,0 [100,0–100,0]% | 342 · 100,0 [100,0–100,0]% | — |
| D3c 64 s | Gộp | 147 | 120 · 81,6 [81,6–85,0]% | 147 · 100,0 [100,0–100,0]% | 147 · 100,0 [98,6–100,0]% |
| D3c 64 s | AR | 110 | 83 · 75,5 [75,5–80,0]% | 110 · 100,0 [100,0–100,0]% | 110 · 100,0 [98,2–100,0]% |
| D3c 64 s | Gaming | 35 | 35 · 100,0 [100,0–100,0]% | 35 · 100,0 [100,0–100,0]% | 35 · 100,0 [100,0–100,0]% |
| D3c 64 s | XR DL | 2 | 2 · 100,0 [100,0–100,0]% | 2 · 100,0 [100,0–100,0]% | 2 · 100,0 [100,0–100,0]% |

Phần high thắng với CI dương chỉ có ở AR trong ba giao trên. Mean regret của always-low trong phần này ở v1 là **1,671 [1,640–1,700] frame/s** trên 90 Sobol 16 s và **1,805 [1,774–1,835] frame/s** trên 27 ô D3c. H và H+S có 0 regime thuộc phần này trên các giao tương ứng. [Đối chiếu tier theo cohort và app](/home/vantai/papers/r2/p3e2/X2/results_with_x1/quality_side_by_side.csv) · [Đầy đủ biến thể và lát GPU](/home/vantai/papers/r2/p3e2/X2/results_with_x1/always_low_summary.csv)

### Khả thi và lớp lỗi theo SLO

Mỗi ô khả thi ghi số regime v1 → v2. Bốn số ở ô lỗi Q0 lần lượt là lạc quan, bi quan, bỏ sót bất khả thi, báo bất khả thi sai. Mẫu số cố định trong từng dòng. Hai cột lỗi dùng quy tắc point và conservative tương ứng.

| Cohort | n | q | Khả thi point | Khả thi conservative | Lỗi Q0 point | Lỗi Q0 conservative |
|---|---:|---:|---|---|---|---|
| H · Sobol 16 s | 1.024 | 1% | 0 → 49 | 0 → 45 | 0/0/60/0 → 17/0/11/0 | 0/0/60/0 → 15/0/15/0 |
| H · Sobol 16 s | 1.024 | 5% | 5 → 80 | 4 → 77 | 5/0/55/0 → 14/0/3/23 | 4/0/56/0 → 13/0/4/21 |
| H · Sobol 16 s | 1.024 | 10% | 21 → 106 | 19 → 104 | 6/0/48/9 → 11/0/3/49 | 5/0/49/8 → 12/0/3/47 |
| H · D3c 64 s | 147 | 1% | 0 → 20 | 0 → 18 | 0/0/32/0 → 20/0/12/0 | 0/0/32/0 → 18/0/14/0 |
| H · D3c 64 s | 147 | 5% | 0 → 33 | 0 → 33 | 0/0/32/0 → 22/0/1/2 | 0/0/32/0 → 22/0/1/2 |
| H · D3c 64 s | 147 | 10% | 0 → 44 | 0 → 43 | 0/0/32/0 → 20/0/1/13 | 0/0/32/0 → 21/0/1/12 |
| H+S · D3c 64 s | 147 | 1% | 0 → 21 | 0 → 18 | 0/0/32/0 → 20/0/11/0 | 0/0/32/0 → 18/0/14/0 |
| H+S · D3c 64 s | 147 | 5% | 0 → 41 | 0 → 40 | 0/0/32/0 → 22/0/1/10 | 0/0/32/0 → 22/0/1/9 |
| H+S · D3c 64 s | 147 | 10% | 0 → 44 | 0 → 44 | 0/0/32/0 → 20/0/1/13 | 0/0/32/0 → 20/0/1/13 |

Toàn bộ regime khả thi trong ba giao chính là AR. Ở q=1%, CI 95% cho số khả thi point dưới H là 49 [47–51] trên Sobol và 20 [19–21] trên D3c. H+S có 21 [20–22] trên D3c. Với conservative, các số tương ứng là 45 [44–47], 18 [17–20] và 18 [17–20]. Tại XR DL, Q0 vẫn bỏ sót bất khả thi ở 1/2 ô D3c dưới cả v1, H và H+S ở ba mức q. Gaming có 0 regime khả thi và 0 lỗi ở cả ba giao chính.

Bảng tải minh họa q=1% point cho AR ở hai giao chính có H. Mỗi ô ghi **khả thi / tổng lỗi Q0**, từ v1 sang H, trên mẫu số của band. Với Sobol, tất cả 28 lỗi H ở q=1% nằm trong 60 regime có ρ_GPU <0,7. Trong đó, 17 lỗi chọn tier mà tham chiếu loại khi tier thấp đạt, và 11 lỗi bỏ sót bất khả thi. Với D3c, số lỗi Q0 toàn lưới giữ 32/147 từ v1 sang H, trong khi số chọn tier bị loại khi còn tier đạt tăng từ 0 lên 20.

| Trục | Band của tier cao | Sobol 16 s n | Sobol v1 → H | D3c 64 s n | D3c v1 → H |
|---|---|---:|---|---:|---|
| UL | <0,7 | 261 | 0/45 → 42/15 | 43 | 0/8 → 4/8 |
| UL | [0,7; 0,9) | 58 | 0/10 → 6/8 | 25 | 0/7 → 4/7 |
| UL | [0,9; 1,0] | 9 | 0/0 → 0/0 | 13 | 0/7 → 6/7 |
| UL | >1,0 | 13 | 0/5 → 1/5 | 29 | 0/9 → 6/9 |
| GPU | <0,7 | 60 | 0/60 → 49/28 | 33 | 0/31 → 20/31 |
| GPU | [0,7; 0,9) | 58 | 0/0 → 0/0 | 11 | 0/0 → 0/0 |
| GPU | [0,9; 1,0] | 27 | 0/0 → 0/0 | 28 | 0/0 → 0/0 |
| GPU | >1,0 | 196 | 0/0 → 0/0 | 38 | 0/0 → 0/0 |

Ở q=1% point, Q1 có 21/1.024 lỗi cho H Sobol, 14/147 cho H D3c và 15/147 cho H+S D3c, tương ứng v1 là 57/1.024, 28/147 và 28/147. Q2 từ chối toàn bộ trong ba giao, gồm cả 49/1.024, 20/147 và 21/147 regime khả thi. Quy tắc conservative làm số báo bất khả thi sai của Q2 lần lượt là 45/1.024, 18/147 và 18/147. [Bảng song song đầy đủ](/home/vantai/papers/r2/p3e2/X2/results_with_x1/slo_side_by_side.csv)

Bảng song song có **57.600 dòng**, đủ số và tỷ lệ có CI của các lớp lỗi và tính khả thi, theo từng app, band UL, band GPU, giao UL × GPU, q và quy tắc oracle. Mục `comparison` xác định biến thể v2 được ghép với v1. Bảng toàn bản phát hành có **172.800 dòng nhóm**, gồm các lát GPU thay tải và biến thể độ nhạy. [Toàn bộ nhóm](/home/vantai/papers/r2/p3e2/X2/results_with_x1/slo_summary.csv) · [Quyết định từng panel](/home/vantai/papers/r2/p3e2/X2/results_with_x1/decisions.csv)

### Regret Q0, Q1 và Q2

Regret FPS là frame đúng hạn/s theo fallback low của D3. Regret SLO là số bậc tier khả thi bị bỏ lỡ trên mỗi regime. Bảng SLO dưới dùng point. CSV song song có CI cho cả point và conservative, và regret FPS nếu thực thi infeasible bằng 0 FPS.

| Cohort (n) | Q0 FPS v1 → v2 [CI] | Q1 FPS v1 → v2 [CI] | Q2 FPS v1 → v2 [CI] |
|---|---|---|---|
| H · Sobol 16 s (1.024) | 0,407 [0,404–0,411] → 0,164 [0,162–0,166] | 0,284 [0,281–0,287] → 0,024 [0,023–0,026] | 0,147 [0,145–0,150] → 0,000 [0,000–0,000] |
| H · D3c 64 s (147) | 2,398 [2,389–2,409] → 2,840 [2,828–2,852] | 0,682 [0,675–0,689] → 0,169 [0,162–0,176] | 0,331 [0,326–0,337] → 0,000 [0,000–0,000] |
| H+S · D3c 64 s (147) | 2,398 [2,389–2,409] → 2,774 [2,763–2,786] | 0,682 [0,675–0,689] → 0,158 [0,152–0,166] | 0,331 [0,326–0,337] → 0,001 [0,000–0,003] |

| Cohort | q | Q0 bậc v1 → v2 [CI] | Q1 bậc v1 → v2 [CI] | Q2 bậc v1 → v2 [CI] |
|---|---:|---|---|---|
| H · Sobol 16 s | 1% | 0,0000 [0,0000–0,0000] → 0,0166 [0,0137–0,0186] | 0,0000 [0,0000–0,0000] → 0,0127 [0,0098–0,0146] | 0,0000 [0,0000–0,0000] → 0,0791 [0,0771–0,0820] |
| H · Sobol 16 s | 5% | 0,0049 [0,0039–0,0059] → 0,0537 [0,0508–0,0576] | 0,0049 [0,0039–0,0059] → 0,0459 [0,0430–0,0498] | 0,0049 [0,0039–0,0059] → 0,1367 [0,1348–0,1416] |
| H · Sobol 16 s | 10% | 0,0195 [0,0186–0,0205] → 0,0977 [0,0947–0,0996] | 0,0195 [0,0186–0,0205] → 0,0918 [0,0879–0,0928] | 0,0312 [0,0303–0,0322] → 0,1865 [0,1826–0,1875] |
| H · D3c 64 s | 1% | 0,0000 [0,0000–0,0000] → 0,1361 [0,1293–0,1361] | 0,0000 [0,0000–0,0000] → 0,0408 [0,0340–0,0476] | 0,0000 [0,0000–0,0000] → 0,1361 [0,1293–0,1429] |
| H · D3c 64 s | 5% | 0,0000 [0,0000–0,0000] → 0,1633 [0,1633–0,1633] | 0,0000 [0,0000–0,0000] → 0,0680 [0,0680–0,0680] | 0,0000 [0,0000–0,0000] → 0,2653 [0,2653–0,2653] |
| H · D3c 64 s | 10% | 0,0000 [0,0000–0,0000] → 0,2245 [0,2177–0,2381] | 0,0000 [0,0000–0,0000] → 0,1293 [0,1224–0,1429] | 0,0000 [0,0000–0,0000] → 0,3537 [0,3469–0,3673] |
| H+S · D3c 64 s | 1% | 0,0000 [0,0000–0,0000] → 0,1361 [0,1293–0,1361] | 0,0000 [0,0000–0,0000] → 0,0476 [0,0408–0,0544] | 0,0000 [0,0000–0,0000] → 0,1429 [0,1361–0,1497] |
| H+S · D3c 64 s | 5% | 0,0000 [0,0000–0,0000] → 0,2177 [0,2109–0,2245] | 0,0000 [0,0000–0,0000] → 0,1224 [0,1156–0,1293] | 0,0000 [0,0000–0,0000] → 0,3197 [0,3129–0,3265] |
| H+S · D3c 64 s | 10% | 0,0000 [0,0000–0,0000] → 0,2449 [0,2449–0,2449] | 0,0000 [0,0000–0,0000] → 0,1497 [0,1497–0,1497] | 0,0000 [0,0000–0,0000] → 0,3741 [0,3741–0,3741] |

Với q=1% conservative trên D3c, regret Q0/Q1/Q2 ở cả H và H+S lần lượt là 0,1224 [0,1156–0,1361], 0,0272 [0,0204–0,0408] và 0,1224 [0,1156–0,1361] bậc, so với 0 [0–0] cho cả ba ở v1. Regret FPS gần 0 của Q2 trong bảng gắn với fallback low. Nếu thực thi từ chối bằng 0 FPS, regret Q2 là 3,647 [3,640–3,653] frame/s ở H Sobol, 11,113 [11,094–11,131] ở H D3c và 18,919 [18,897–18,943] ở H+S D3c. Q1 giảm regret FPS so với Q0 ở cả ba giao lớn. Với SLO, Q1 còn duyệt sai tier và bỏ lỡ regime khả thi. [Regret và CI theo app, tải, q, quy tắc](/home/vantai/papers/r2/p3e2/X2/results_with_x1/slo_side_by_side.csv)

### Các ca M1, M2, M3 và M5

- **M1.** AR110, 160 phiên 64 s. Regret FPS Q0 tăng từ 21,138 [20,857–21,396] lên 28,877 [28,741–29,024] với H và 28,825 [28,682–28,976] với H+S. Mức tăng ghép seed của H là +7,739 [7,497–7,982] frame/s. Miss tier thấp giảm từ 23,06% xuống 0,90% [0,86–0,94] với H. Ở q=1%, cả point và conservative cho phép tier thấp. Q1 chọn đúng, Q0 chọn high và Q2 báo bất khả thi. S0331, 160 phiên 16 s, regret Q0 từ 17,187 lên 25,914 [25,624–26,217] và 25,948 [25,661–26,247] frame/s. Miss low vẫn 13,62% dưới H và 13,51% dưới H+S, nên cả hai tier trượt q=10%.
- **M2.** Tại tải GPU gốc và 64 s, low−high ở S0599 từ −0,850 [−1,359 đến −0,323] lên +0,182 [0,079–0,327] với H và +9,313 [8,720–9,866] với H+S. S0959 từ −1,638 [−2,184 đến −1,075] lên +0,208 [0,103–0,333] và +6,684 [6,200–7,165] frame/s. Cả hai ca dùng 40 phiên ở 64 s và có chênh dương ở 4 s. Đảo dấu 4→64 s không còn ở H và H+S trong hai ca này. Cả hai tier vẫn trượt q=10% ở tải gốc 64 s. [Flip và CI theo tải, phiên và biến thể](/home/vantai/papers/r2/p3e2/X2/results_with_x1/v2_flip.csv)
- **M3.** S0583 near low ở 4 s, 160 phiên, 19.200 frame. Q0 giữ 120,70 ms và báo trượt hạn 100 ms. Miss từ 5,64% [4,90–6,50] xuống 2,40% [1,53–3,56] với H và 2,04% [1,35–3,00] với H+S. Ở q=5%, cả ba gate báo bất khả thi sai cho hai tham chiếu v2 theo cả point và conservative. v1 báo bất khả thi đúng ở q này.
- **M5.** A030060, cùng 20 seed, 38.400 frame release mỗi arm. Ở 8 Mbps, miss từ 37,83% [37,32–38,34] xuống 2,11% [1,95–2,28] với H và 2,09% [1,93–2,26] với H+S. Δ v2−v1 ghép seed là −35,72 [−36,16 đến −35,23] và −35,74 [−36,18 đến −35,25] điểm phần trăm. UL loss giảm từ 14.034 xuống 2 frame ở cả H và H+S, chênh −36,54 [−36,99 đến −36,07] điểm phần trăm. Với H, miss ở 4 Mbps là 0,88% [0,78–1,00] với cận trên chưa làm tròn là 0,9948%. Ở q=1%, chỉ tier thấp đạt với H và H+S theo cả hai quy tắc. Q0/Q1 vẫn chọn 8 Mbps, Q2 từ chối cả hai. Ở q=5% và 10%, cả hai tier đạt dưới hai biến thể v2.

CI chênh lệch v2−v1 của X2 lấy giao theo seed và bootstrap cùng mẫu theo thứ tự seed đã ghép. [Tally và CI witness](/home/vantai/papers/r2/p3e2/X2/results_with_x1/witnesses.csv) · [Chênh lệch ghép seed](/home/vantai/papers/r2/p3e2/X2/results_with_x1/v2_matched.csv)

### Kiểm chứng và tài nguyên

- Tái lập 24.600/24.600 mean E2E và CI miss, 32/32 mean DL, cùng 24.568/24.568 nhãn `quality_m`, `site_m`, `quality_r` và `met_fps` ở các dòng có giá trị. Ghép lại 168 panel flip theo offered/met và CI đã công bố.
- **PASS 11/11 unit test.** Kiểm lại độc lập từ CSV 110.700 quyết định, 172.800 nhóm và 564 ô thiếu outcome của v1+v2. Trên giao V0 lưu trữ, 1.176/1.176 cặp có chênh lệch ghép seed bằng 0. So lại 10 bảng v1 từ lần chạy mới với bản v1, và cả 11 tệp raw v1 nguyên gốc khớp checksum. [Unit test](/home/vantai/papers/r2/p3e2/X2/logs/tests_v2_final.log) · [Kiểm quyết định](/home/vantai/papers/r2/p3e2/X2/logs/verify_v2.log) · [Kiểm đối chiếu](/home/vantai/papers/r2/p3e2/X2/logs/verify_v2_pairs.log) · [SHA-256 raw v1](/home/vantai/papers/r2/p3e2/X2/logs/v1_raw_lock_resume.log)
- Lượt trước tài khoản bị dừng với `ERROR: Your workspace is out of credits. Ask your workspace owner to refill in order to continue.`. Lượt chấm đầu khi tiếp tục dừng với `ValueError: Zero offered in a saved session: D3c_64s/X0026`. Lỗi được xử lý theo schema X1 như ghi ở trên. Lượt đầu xuất bảng song song dừng với `KeyError: 'q'` vì bảng tier không có cột q. Đã sửa bộ kiểm và xuất bảng, dùng lại kết quả đã chấm. [Log lỗi XR](/home/vantai/papers/r2/p3e2/X2/logs/score_v2.attempt1.log) · [Log lỗi xuất bảng](/home/vantai/papers/r2/p3e2/X2/logs/verify_v2_pairs.attempt1.log)

| Máy | Bước lúc tiếp tục | CPU-s | Wall giây | Exit |
|---|---|---:|---:|---:|
| Laptop WSL2 | SHA-256 bản phát hành X1 | 0,16 | 1,92 | 0 |
| Laptop WSL2 | Chấm v2, lượt lỗi XR | 57,96 | 86,71 | 1 |
| Laptop WSL2 | Unit test cuối | 1,08 | 1,08 | 0 |
| Laptop WSL2 | Chấm v1+v2, lượt hoàn tất | 183,86 | 184,20 | 0 |
| Laptop WSL2 | Kiểm quyết định và tổng hợp | 5,94 | 5,96 | 0 |
| Laptop WSL2 | Kiểm cặp và xuất bảng, lượt lỗi | 3,42 | 3,42 | 1 |
| Laptop WSL2 | Kiểm cặp và xuất bảng, lượt cuối | 6,40 | 6,41 | 0 |

Tổng các bước đo trong bảng là **258,82 CPU-s** và **289,70 giây wall cộng theo bước**. Hai bộ kiểm được khởi chạy song song. Lượt chấm dùng Python 3.14.5, NumPy 2.5.3, SciPy 1.18.1, một tiến trình và một thread BLAS. X2 dùng checkpoint đã công bố, với 0 CPU-s trên GCP và 0 lượt mô phỏng mới. [Thông tin lượt chấm](/home/vantai/papers/r2/p3e2/X2/results_with_x1/run.json) · [Log lượt chấm](/home/vantai/papers/r2/p3e2/X2/logs/score_v2.log)

Từ `~/papers/r2/p3e2/X2`, các lệnh tái lập lượt hoàn tất:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /usr/bin/time -v -o logs/tests_v2_final.time python3 -I -B test_score.py > logs/tests_v2_final.log 2>&1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /usr/bin/time -v -o logs/score_v2.time python3 -I -B score.py --choices ~/brainstorm_idea/r2/reports/2026-12-11_p3_e2/X2/CHOICES.md --x1 ../X1 --out results_with_x1 > logs/score_v2.log 2>&1
/usr/bin/time -v -o logs/verify_v2.time python3 -I -B verify_results.py results_with_x1 > logs/verify_v2.log 2>&1
/usr/bin/time -v -o logs/verify_v2_pairs.time python3 -I -B verify_v2.py results results_with_x1 ../X1/results > logs/verify_v2_pairs.log 2>&1
```

[Mã chấm](/home/vantai/papers/r2/p3e2/X2/score.py) · [Kiểm kết quả và xuất bảng song song](/home/vantai/papers/r2/p3e2/X2/verify_v2.py) · [Manifest mã, raw, log](/home/vantai/papers/r2/p3e2/X2/SHA256SUMS) · [Manifest báo cáo](SHA256SUMS)

### Kết luận và phép đo tiếp theo

V2 làm rõ tác động của việc chỉ đếm FPS đúng hạn. Tier thấp tối ưu hoặc chưa phân biệt được với tier cao ở toàn bộ Sobol H và lưới H/H+S đã ghép. Khi oracle tính tỷ lệ miss và ưu tiên tier cao trong tập đạt SLO, H và H+S tạo ra vùng khả thi mà v1 bỏ trống ở q=1%. Q1 giảm một phần regret và lỗi quyết định. Q2 khớp quyết định từ chối trên v1 ở q=1% và bỏ lỡ các ca mới khả thi của v2. Kết quả thuộc benchmark với ngưỡng frame E2E mượn neo từ PDB RAN, và độ phủ H+S toàn lưới chỉ có ở D3c. Đối chiếu v2 hiện là kiểm kỹ thuật trong lane X2. Mức độ lặp lại trên mạng thật chưa được đo.

**Phép đo tiếp theo có giá trị nhất** là đo ghép 4/8 Mbps trên một cell NR nhiều UE ở tải tương đương A030060, ghi frame mất hoặc trễ UL và deadline E2E trên cùng đồng hồ. Cặp đo trực tiếp phân biệt được liệu 4 Mbps đạt 1% và 8 Mbps trượt vì UL ở vùng tải thấp trên hệ thống thật, khi hai tham chiếu mô phỏng cho kết luận khác nhau.

**Câu hỏi đọc lại** Vì sao việc Q0 giữ 32 lỗi trên lưới D3c khi chuyển từ v1 sang H có thể che một thay đổi lớn về nguyên nhân sai? Ở A030060, quyết định thay đổi thế nào giữa q=1% và q=5%?
