# SYS5 · Cơ hội phối hợp RAN–MEC trước bảo trì

**Doan Van Tai · 08/12/2026.** Báo cáo nghiên cứu do Codex thực hiện từ đề xuất SYS5 tác giả duyệt. v07 và SYS4 là mốc để đối chiếu.

## Câu hỏi

Khi A phải ngừng nhận request mới và có B đã sẵn sàng trên cùng RAN, chọn mốc chuyển dựa trên trạng thái hai miền có làm nhiều ca đạt deadline hơn một quy tắc đơn giản? Chạy ba mốc **336, 340 và 344 ms** với incumbent và ba mốc tương ứng với lending queue/fit chỉ sau **356 ms**. Cả hai radio family giữ cùng 50 PRB. Cửa sổ bảo trì buộc A ngừng nhận request mới tại 344 ms chậm nhất và gửi xong response đã nhận trước 356 ms. Stay là đối chứng chẩn đoán và nằm ngoài tập kế hoạch khả thi.

Mỗi APP ID bắt đầu đồng hồ tại lần phát request trước compute, đi qua FIFO xử lý, FIFO egress, link ns-3 và RLC/HARQ rồi được đo ở reassembly. Ngưỡng giữ nguyên như bài toán gốc trong phép thử mô hình hóa: 12 ms theo từng APP ID, cho phép tối đa 5% miss trong cohort 320–368 ms. Hai thành phần Edge được chạy lại riêng với từng phương án. Cùng offered releases và background, cùng prefix trước quyết định, cùng bốn profile đã đăng ký. Ba profile dị thể tạo miền chấm chính, profile đồng cấu hình là đối chứng. Tải nền tạo queue tại Edge độc lập với RNG PHY. Đơn vị qua mạng là một response 500 B/APP ID. [Thiết kế và ngưỡng](SYS5_DESIGN.md) · [SHA-256 trước run](lock.sha256)

## Kết quả panel đánh giá

**STOP trong miền thử.** Trong 72 ca dị thể, không có ca nào đổi nhãn SLA khi đổi giữa ba mốc, tính riêng trong mỗi cấu hình radio. Oracle hậu kiểm và baseline cố định theo profile/kênh đều đạt **30/72**. So theo cặp là **0 thắng, 0 thua, +0 điểm phần trăm, p = 1** với quy ước sign test khi không có cặp bất đồng. Ngưỡng đặt trước là ít nhất +10 điểm phần trăm và p dưới 0,05. Trên 24 ca đồng cấu hình, cả ba mốc đều đạt 15/24 trong từng cấu hình radio. Cùng một ca có thể đổi tập ID trễ khi đổi mốc dù giữ nhãn SLA.

| Phương án chọn mốc | SLA incumbent | Miss incumbent | SLA có lending | Miss có lending |
|:---------------------------|-----:|-----:|-----:|-----:|
| Mốc tĩnh toàn panel | 30/72 | 5.880 | 30/72 | 5.238 |
| Mốc tĩnh theo profile/kênh | 30/72 | 5.897 | 30/72 | 5.264 |
| Edge-only | 30/72 | 5.921 | 30/72 | 5.279 |
| RAN-only | 30/72 | 5.921 | 30/72 | 5.279 |
| Cộng ngân sách radio | 30/72 | 5.909 | 30/72 | 5.267 |
| Ghép trạng thái Edge và RAN | 30/72 | 5.921 | 30/72 | 5.279 |
| Oracle hậu kiểm | 30/72 | 5.864 | 30/72 | 5.222 |

Mỗi hàng ứng với 15.552 APP ID offered trong nhóm dị thể. Mốc tĩnh theo profile/kênh được chọn từ dev, nên giữ nó làm chuẩn đã khóa. Mốc tĩnh toàn panel 344 ms được báo đầy đủ vì trên eval nó có ít misses hơn baseline đã chọn. Trong incumbent, oracle giảm **33/5.897 misses (0,56%)** so baseline đã khóa. Nếu lấy mốc tĩnh 344 ms làm đối chiếu mô tả, chênh còn **16/5.880 (0,27%)**. Joint ảnh hưởng bất lợi tới nhãn của **3 ID gói cũ** so baseline đã khóa. Oracle có **2 ID** từ đúng thành trễ vì tiêu chí của oracle ưu tiên SLA chung và tổng misses. Cả hai có 0 ID competing từ đúng thành trễ. Đây là đối chiếu deadline per packet của các arm đã chạy. [Các lựa chọn theo từng ca và mọi nhóm](eval/decisions.json) · [Đối chiếu native](eval/candidate_outcomes.json)

| Profile eval | Đạt SLA ở mỗi mốc | Có ID miss đổi giữa các mốc |
|:--------------------------|-----:|-----:|
| A và B đồng cấu hình | 15/24 | 0/24 |
| A nhanh compute, B nhanh egress | 7/24 | 7/24 |
| B nhanh compute, A nhanh egress | 10/24 | 8/24 |
| Khác biệt lớn hơn | 13/24 | 12/24 |

Trong nhóm dị thể, thay mốc đổi tập ID miss ở **27/72 ca** trong từng cấu hình radio. Ở phương án incumbent 340 ms, p95 app-to-compute-done theo profile và site nằm trong **0,66–2,96 ms** ở miền dị thể. p95 compute-done-to-RLC ingress là **0,46–2,40 ms**, còn p95 RLC-ingress-to-reassembly là **11,52–24,18 ms** trong tập gói có reassembly. Các phân đoạn này cho thấy biến động ở phía LTE đáng kể ở thang thời gian đã thử. Chúng chưa xác lập nguyên nhân duy nhất của chênh lệch packet. [Phân rã thời gian và các ứng viên](eval/diagnostics.json)

### Hoàn thành cutover và chi phí

Cả **576/576** ứng viên eval khả thi đều chuyển trước hoặc tại 344 ms và có **0 response bị drop do chạm 356 ms**. Lần gửi cuối ở A muộn nhất là 347,647 ms. Trong incumbent, mean deferral của baseline theo profile/kênh, joint và oracle lần lượt là **6,67, 1,28 và 1,72 ms**. Cùng thứ tự đó, tổng compute service cho APP IDs là **2,207, 2,310 và 2,241 CPU-giây**, còn tài nguyên downlink của protected/rival là **281.190/381.210**, **281.138/381.262** và **281.138/381.262 PRB-slot**. Compute service cộng thời gian xử lý đã mô hình hóa, còn chi phí vận hành và năng lượng tuyệt đối nằm ngoài phạm vi. Trong nhóm lending, baseline giảm từ 5.897 xuống 5.264 misses so với cấu hình incumbent của cùng baseline theo profile/kênh. Hai cấu hình giữ 30 ca đạt SLA. Baseline chọn mốc riêng trong mỗi cấu hình radio. [Bảng chi phí](eval/decisions.json)

## Cơ sở thực tế và phạm vi

3GPP TR 28.903 §6.9.1 nêu bảo trì dự kiến là một trigger để đề xuất EAS relocation. Phép thử ở đây mô hình hóa việc đổi replica cho request mới khi B đã sẵn sàng. Các mốc và dung lượng source trong mô phỏng là giả định của phép thử. Literature cần so trực tiếp về quyết định cutover và deadline quá độ, với SMEC về deadline budgets tại từng miền và Tutti về phối hợp radio/edge đã có thực nghiệm. [3GPP TR 28.903 §6.9.1](https://www.etsi.org/deliver/etsi_tr/128900_128999/128903/18.00.01_60/tr_128903v180001p.pdf#page=23) · [SMEC tại NSDI](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao) · [Hồ sơ literature](LITERATURE.md)

Đã lấy 48 raw logs AR Dallas công khai của SMEC và xác minh hash ở commit `ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4`. Mỗi trong bốn mức contention có 7.196 mẫu GPU inference sau khi bỏ frame đầu của bốn lượt. p95 inference tăng từ 15,731 ms ở nhóm no-stress lên 43,610 ms ở nhãn stress 60. Cả **28.784/28.784** mẫu inference đã vượt 12 ms. Bài gốc đặt SLO 100 ms và cadence AR danh định 30 fps. Phần đo cung cấp mức độ dị thể compute và kết quả E2E trong mỗi lượt. Chưa có clock release phân giải từng frame, transport một chiều, log lịch RAN và kết quả cặp cutover trong cùng ca bảo trì. Vì vậy dữ liệu công khai giúp kiểm tính đại diện của input, còn panel 12 ms là kiểm sensitivity trong mô hình. [Repo dữ liệu](https://github.com/smec-project/auto-evaluation/tree/ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4/measurements/e2e-results-compute-contention/ar/Dallas) · [Profile và hash](smec_profile.json) · [So SLO theo trường](smec_scope_check.json)

## Kiểm thiết lập

Pilot 8 case × 7 arm kiểm đủ 56 trajectory. Đối chứng zero-work dùng cùng cấu hình SYS4 và khớp timestamp theo APP ID với tx và reassembly ở 348 request. Các sự kiện ingress, fragments, grant, switch và competing khớp. Dev 48 ca và eval 96 ca phân seed độc lập. Quy tắc chọn ngưỡng ở dev và scoring được khóa trước eval. Mốc tĩnh tốt nhất theo profile/kênh được chọn trên dev. Mô hình dự báo đơn giản dùng chung cho edge-only, RAN-only và joint. Chúng chỉ được cấp đúng nhóm quan sát. Đối chứng cộng budget dùng forecast Edge với radio lịch sử. Oracle nhìn outcome của ba mốc khả thi, cùng radio family. Cửa sổ trước quyết định giữ nguyên giữa mọi arm. [Pilot](pilot.log) · [Đối chứng zero-work](control.log) · [Dev](dev.log) · [Hiệu chuẩn](calibration.sha256)

## Quyết định cho Long Paper

**Dừng mở rộng Long System Paper theo tập hành động và workload đang kiểm, lưu v07 để đối chiếu.** Giá trị SLA bằng 0 ngay khi biết toàn bộ outcome của ba ứng viên. Mức chênh 33 misses của oracle còn đi kèm hai ID gói cũ mới trễ. Điều này ưu tiên giữ kết quả kiểm tiền đề và biên an toàn của SYS4. Kết quả hiện chưa đủ để quy kết khả năng của mọi hệ thống RAN–MEC hoặc kết luận về lớp workload khác.

Điều kiện có ý nghĩa để mở lại là dữ liệu cùng clock của yêu cầu, hàng đợi hai replica và RAN quanh một ca chuyển có thời hạn vận hành rõ ràng. Các case cần có lựa chọn khả thi thật sự đổi SLA trước khi thiết kế controller. Với dữ liệu công khai đang có, trạng thái thực tế vẫn là **chưa xác nhận**. Tập AR SMEC cung cấp một ứng dụng, cadence và thang thời gian đo khác. Chỉ thay SLO từ 12 lên 100 ms trong native fixture sẽ vẫn để nguyên payload, mẫu phát và động lực workload khác nhau. [Điều kiện và nguồn đã kiểm](LITERATURE.md)

## Kiểm chứng và tái lập

- Chạy trên máy local. Pilot **56**, dev **336** và eval **672**, tổng **1.064 lượt**. Dev và eval chạy lần lượt 41,5 và 74,1 giây lúc capture.
- Kiểm độc lập **1.064/1.064** hash và candidate records. Checker riêng tái dựng release, FIFO compute/egress, ingress và reassembly, đối chiếu SLA, ID trễ, tài nguyên và lựa chọn baseline từ dev. Các bảng paired của dev/eval khớp.
- Claude Opus 5.5 XHigh phản biện kết quả, đồng ý STOP trong benchmark và lưu ý phân biệt headroom theo tập hành động với kết luận nhân quả. Phản biện Gemini qua Antigravity ở lượt thiết kế đã được dùng để yêu cầu tính lại hàng đợi cho từng mốc.
- [Lệnh tái lập](REPRO.md) · [Log eval](eval.log) · [Mã audit riêng](independent.py) · [JSON audit](independent.json) · [Claude](review/FINAL.md) · [Gemini Antigravity](../2026-12-08_huong3_sys5_review/ANTIGRAVITY.txt)
