# Kiểm mức phục vụ RAN và cập nhật long paper

Người phụ trách **Doan Van Tai**. Codex thiết kế, chạy và tổng hợp ngày 07/12/2026 sau yêu cầu tự cải thiện hướng 3. [Bản thảo long paper có phần LTE](/home/vantai/brainstorm_idea-h3-paper/LONG_PAPER_RAN.pdf) · [Bản thảo chỉnh sửa](/home/vantai/brainstorm_idea-h3-paper/MAIN_RAN.md)

## Kết luận khoa học

**Mức ỔN.** Đã mở rộng bài từ lịch phục vụ tổng hợp sang mô phỏng gói LTE/EPC và đo được đánh đổi giữa thời gian, lượng dành trước và tỷ lệ vượt cận. Ba điểm kiểm chính đều thiếu bằng chứng để nâng lên TỐT cho claim hiệu quả. Dự báo theo pha không tăng độ phủ trên ca an toàn. Chia byte theo từng ca có trần lợi ích gần 0 trên panel FIFO đã có. Hiệu chỉnh theo đặc trưng từng khối mất lợi thế khi áp mức tin cậy theo từng lần calibration. Long paper hiện có đóng góp về điều kiện và giới hạn chứng nhận. Claim ưu thế triển khai cần bằng chứng khác về cơ chế phục vụ và ít nhất một phép đo triển khai độc lập phù hợp với cutover.

## RAN LTE và quyết định cutover

- ns-3.47 LTE/EPC, một eNB, một UE mục tiêu, một UE cạnh tranh, hai replica UDP, 25 PRB. Đo ở tầng ứng dụng từ replica đến UE, giữ grant MAC/TBS, mã gói và thời điểm nhận. Hai thử nghiệm áp cùng lớp bearer, chưa có handover UE. Độ trễ chính 20 ms chọn trên discovery sau khi 0/96 ca đạt mốc 8 ms. Giữ mức trễ gói tối đa 5% và công bố độ nhạy 8/12/20/25 ms trên ca mới.
- EPA test 240 ca ở 20 ms, 103 ca an toàn và 137 vi phạm. Profile theo pha 4 ms và đối chứng probe phẳng cùng duyệt đúng **103/103** ca an toàn. Số duyệt sai tương ứng **10/137** và **11/137**. KNN chỉ dùng thông tin kịch bản cũng đạt 103/103 và 10/137. Với 8/12/25 ms, số ca đạt lần lượt 0/31/109 trên 240. Dùng profile theo pha đạt 0 điểm phần trăm tăng duyệt đúng, dưới ngưỡng đã khóa 5 điểm.
- Khi mang rule EPA sang EVA và khoảng cách khác, áp trực tiếp rule profile 4 ms dẫn tới duyệt sai **7/60** ca vi phạm. Rule vận hành có kiểm metadata abstain ở toàn bộ 96 ca EVA ngoại miền. Kết quả mạng thật vẫn mở. [Thiết kế và khóa](DESIGN.md) · [EPA](test_summary.json) · [EVA](stress_summary.json) · [Kiểm nhãn và quyết định](audit.json)

## Cận payload dưới probe bão hòa

Tăng tải probe từ 30 lên 60 gói mỗi ms trên 12 điều kiện development ghép cặp. Số gói nhận trong cửa sổ bằng nhau theo từng ca, tổng **1.471** ở cả hai mức. Grant MAC/TBS lớn hơn payload hoàn thành trong **96/96** probe EPA và **60/60** probe EVA. Các cận bên dưới theo payload nhận ở UE khi overload. Chiều đúng của cận dịch vụ cho traffic chưa bão hòa cần điều kiện bổ sung. [Kiểm bão hòa](saturation.json)

| Bề rộng khối danh nghĩa | Lượng giữ được trong EPA | EPA có khối vượt cận | Lượng giữ được trong EVA | EVA có khối vượt cận |
|---:|---:|---:|---:|---:|
| 1 ms | 0% | 0/96 | 0% | 0/60 |
| 4 ms | 1,03% | 0/96 | 0,59% | 0/60 |
| 8 ms | 32,95% | 7/96 | 33,51% | 11/60 |
| 12 ms | 76,92% | 13/96 | 76,60% | 12/60 |

Cận 1 ms rỗng trên mỗi ca vì phải bù mất phục vụ ở một số tick của episode. Nới block gom được các lượt truyền lại hoặc các khoảng trống ngắn trong lượng nhận hoàn thành. Vi phạm đo được khác nhau giữa độ rộng vì mỗi độ rộng được hiệu chỉnh bằng một phân phối residual riêng. Cận 12 ms cũng không bảo đảm service trong một deadline ngắn hơn chính khối. Giữ cả hai trục khi diễn giải. [EPA](test_summary.json) · [EVA](stress_summary.json)

### Các cải tiến đã chạy

1. **V2** dùng minimum và scale theo mức dao động của probe discovery, và chuẩn hóa residual của mọi khối trước khi lấy cực đại theo episode. Trên 120 probe calibration và 180 probe test riêng, cận 8 ms giữ **69,22%** so với **65,16%**, cả hai vượt cận **30/180**. Kết quả +4,06 điểm phần trăm và 16,67% vi phạm dưới tiêu chí đã chốt. [Thiết kế](SERVICE_V2.md) · [Số liệu](v2_summary.json)
2. **V3** dùng ngưỡng dung sai nhị thức một phía. Giữ cùng target miscoverage 10%, dùng rank **226/240**, kiểm hai phương pháp với cùng 240 probe calibration và 240 probe test độc lập. Marginal calibration cho phương án scale giữ 49,98% và mean 43,72%, với lần lượt 19/240 và 21/240 vi phạm. Tolerance calibration cho phương án scale giữ **32,80%** và mean **32,87%**, với lần lượt **14/240** và **11/240** vi phạm. Chênh **−0,07 điểm phần trăm**, dưới ngưỡng tăng 10 điểm đã khóa. Rủi ro thấp hơn ở panel này đi kèm phần service cam kết giảm. Độ tin cậy 95% là phát biểu về calibration cho hai rule 8 ms dưới giả thiết IID, không suy từ tần suất quan sát của một panel. [Thiết kế](SERVICE_V3.md) · [Số liệu](v3_summary.json) · [Chấm lại từ raw](audit_service.json)
3. **Trần phân bổ động** vét hết ba split 2/4, 3/3, 4/2 của 64 byte trên 648 ca FIFO đã thấy. Kể cả có đầy đủ kết quả giải mã để chọn split mỗi ca, hybrid duyệt tối đa 322/550, bằng split cố định 2/4. Multi-bucket duyệt tối đa 313/550, hơn cố định 309/550 đúng bốn ca, hay 0,73 điểm phần trăm. Chẩn đoán hậu kiểm này giới hạn cơ hội trong lưới codec hiện tại và không phải thuật toán thực thi. [Phép vét cạn](allocation_ceiling.json)

## Chạy và xác minh

- `g++ -std=c++23` build runner liên kết ns-3.47, revision `e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f`. `python3 -B capture.py` thu development, calibration, EPA test và EVA stress. `python3 -B analyze.py` thực hiện check, chọn rule, calibrate và chấm. Thử 8 ms lúc khám phá làm bộ chọn phân hạng gặp lớp dương rỗng, chuyển 20 ms trước khi khóa và ghi rõ trong thiết kế. [Mã mô phỏng](lte_cutover.cc) · [Runner](capture.py) · [Bộ chấm](analyze.py) · [Log build](build.log)
- `python3 -B service_v2.py` và `python3 -B tolerance.py` chạy các panel probe mới. Tổng **1.728 lần chạy mô phỏng** trong các panel chính, thêm 12 ca kiểm saturation và hai ca smoke. Lượt capture dài nhất **37,69 giây** wall-clock. Đã xem `gcp-runs` và giữ local, không bật VM. [Hiệu chỉnh V2](service_v2.py) · [Hiệu chỉnh V3](tolerance.py)
- `python3 -B audit.py` kiểm độc lập **336 nhãn episode**, **2.688 quyết định** và **50.112** gói đủ điều kiện ở EPA/EVA, khớp hết. `python3 -B audit_service.py` dùng số học phân số để kiểm sáu kết quả biên chính của V2/V3 và rank nhị thức. [Log nhãn](audit.log) · [Log cận](audit_service.log)
- Hash các khóa thiết kế, receipt calibration và các file nén kiểm trước khi đọc. Raw chính gồm [EPA UDP](test.jsonl.gz) · [EPA probe](test_probe.jsonl.gz) · [EVA UDP](stress.jsonl.gz) · [EVA probe](stress_probe.jsonl.gz) · [V2 probe](v2_test.jsonl.gz) · [V3 probe](v3_test.jsonl.gz)

## Đường phát triển còn có căn cứ

Kiểm dữ liệu công bố theo schema, chưa đưa vào thực nghiệm. Colosseum có MGEN từng gói và log giao thức, là đầu mối để tái lập phân tích thời gian cục bộ. Hồ sơ công bố mô tả cấu hình cố định, chưa thấy thao tác MEC cutover cùng ID ở hai biên. RANalyzer có log OAI và đo downlink qua sóng thật, tập iPerf3 công bố thường gom một giây. Hai nguồn này có thể đối chiếu từng thành phần nếu xác minh được raw khớp, còn phép xác nhận chính cần cùng môi trường ghi scheduler, backlog và mốc điều khiển. GCP có thể giảm thời gian mô phỏng, nhưng không cung cấp các trường đo còn thiếu. [Colosseum](https://github.com/wineslab/open-ran-commercial-traffic-twinning-dataset) · [RANalyzer](https://github.com/wineslab/RANalyzer-Dataset/blob/main/README.md)
