# K2 · Video tương tác và edge offloading khi 4G/5G biến động

**Người phụ trách:** Doan Van Tai  
**Ngày:** 11/12/2026  
**Nguồn công việc:** Codex thực hiện khảo sát theo `briefs/COMMON.md` và `briefs/K2_landscape.md`. Các mức đọc trong sổ nguồn là mức đọc của AI.

## Phạm vi và kết quả

K2 sàng lọc hai danh mục sẵn có gồm **43 mục K1** và **46 mục G1**, có trùng lặp, rồi tìm theo bốn nhánh và tra từng đầu mối. [Bảng so sánh](TABLE.md) có **28 công trình**, gồm **23 công trình đã phản biện** và **5 preprint**, cùng **12 bộ hoặc bản phát hành dữ liệu có trường UL**. Số đếm là trên corpus có chủ đích. Các kết quả dưới đây do từng công trình báo, với metric và mẫu đánh giá riêng.

| Quan sát | Bằng chứng trong cùng kịch bản |
|---|---|
| Có lối đáp ứng nhanh cho video UL trên mạng thật. | GBR-CC lấy tỷ số grant/BSR khoảng mỗi **5 ms**. So với WebRTC legacy khi đi bộ ở các mạng LTE/5G được thử, freeze rate giảm **hơn 40%** trên mọi mạng trong thử nghiệm và độ trễ phát hình giảm **35%** trong 5G TDD. Công bằng hai UE được kiểm ở phép thử khác (§5.2–5.3, Hình 13–14). [GBR-CC](https://doi.org/10.1145/3789240.3829199) |
| Bộ lập lịch joint đã xử lý tải biến thiên và tranh chấp nhiều UE. | Trên testbed SMEC với workload động, AR đạt **91,2%** yêu cầu đúng SLO, so với **59,3%** Default, **60,4%** Tutti và **16,4%** ARMA. ARMA báo **97,2%** trong phép thử OTA 4 UE của chính bài ARMA, với SLO/workload riêng. [SMEC §7.3, Hình 13](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao), [ARMA §8.2, Hình 15](https://doi.org/10.1145/3711875.3729139) |
| Tổ hợp handover, UL, MEC queue và nhiều UE đã có trong mô phỏng. | Comp-HO báo delay trung bình **348 ms** so với **1.534/1.703/1.667 ms** ở A2-A4-RSRQ/A3-RSRP/NoHO. MEC-mobility packet loss **4,3%** so với **1,2%** của A2-A4-RSRQ. Lợi ích nhỏ với mô hình di động và tải đồng đều. Phép so chính dùng ns-3 LTE hiệu chỉnh bằng prototype 5G MEC. [Comp-HO §IV–VI, Hình 6–10](https://arxiv.org/abs/2101.00256v2) |
| Handover OTA đã được xét cho VR offloading và nhiều UE ở tầng radio. | TARMM báo giảm E2E P90 khoảng **35%** so với Event A3 ở workload VR. Phép thử **1–12 UE** ở cell đích báo P95 RTT khoảng **180–220 ms**. Bài đo riêng inference time và dùng tải cell, queue RLC/MAC trong quyết định, thiếu kiểm chứng tranh hàng đợi GPU cùng lúc. [TARMM §5.5–5.6, Hình 19–22](https://arxiv.org/abs/2604.24501v2) |

**Mẫu số và khoảng tin cậy.** Luồng kết quả của K2 là sàng lọc và trích xuất, nên số công trình đếm trên 28 hàng và số dataset đếm trên 12 bản phát hành, không có mẫu ngẫu nhiên để bootstrap. Đơn vị kết quả trong bảng lần lượt là thời gian freeze/phiên, request AR, latency phản hồi MAR và độ trễ per-packet hoặc per-frame. Bảng giữ số user và số lượt nơi tác giả công bố. Riêng RuralUL báo P99 UL **191 ms** (CI 99% **171–227 ms**) với PAAF PD, so với **1.105 ms** (CI 99% **911–1.475 ms**) với switching trên cùng anchor MNO1 trong replay 4 Mbps rural. Đó là CI do nguồn công bố tại Bảng XIII. K2 không tính CI mới trên số tổng hợp. [RuralUL](https://doi.org/10.1109/OJCOMS.2026.3695929)

## Kiểm tra và giới hạn

- Kiểm phiên bản, DOI, venue bằng Crossref, arXiv hoặc nhà xuất bản. Sửa venue EdgeWarp từ nhãn NSDI trong danh mục K1 sang ACM/IEEE SEC 2025 và ghi rõ bản đọc là arXiv v1. Comp-HO xuất bản ở MetaCom 2024, bản đọc arXiv v2 năm 2023. [EdgeWarp](https://doi.org/10.1145/3769102.3770610), [Comp-HO](https://doi.org/10.1109/MetaCom62920.2024.00032)
- Đọc và kiểm trường UL ở các artifact có sẵn. Cả **83 CSV** của archive Beyond Throughput 5G có header `UL_bitrate` và `DL_bitrate`, với workload tải xuống/streaming. Vì vậy UL_bitrate của bộ này không dùng thay cho UL capacity. Tách timestamps PDO của CellReplay, grant/DCI của Domino, app goodput WebRTC và per-packet latency của ULR-MC5G. [Beyond Throughput 5G](https://github.com/acmmmsys/2020-5Gdataset), [CellReplay](https://www.usenix.org/conference/nsdi25/presentation/sentosa), [Domino](https://doi.org/10.34770/wrnz-fz39), [ULR-MC5G](https://doi.org/10.21227/xp31-0x80)
- **PAVE, Converge, OffloadMAR, Wrona, VAMS và bài AIEEE 2024 của Real-Time Uplink** nằm trong sổ nguồn để đọc tiếp nếu có quyền truy cập. Không dùng metadata/abstract của chúng để tính số hàng thực nghiệm. Lỗi và nguồn thay thế nằm trong [nhật ký tìm](SEARCH_LOG.md). K2 chưa được kiểm lại độc lập bởi người đọc thứ hai.
- **Kết quả còn thiếu:** chưa có tỷ lệ miss theo handover đo cùng hàng đợi GPU đích, nhiều UE và từng frame trên 4G/5G thương mại trong các nguồn đã kiểm. Các bảng giữ kết quả yếu hoặc âm, chẳng hạn lợi ích nhỏ ở Comp-HO khi tải đồng đều, freeze của Mowgli chưa phân biệt được trong phép thử thực địa, và động tác đổi profile của Yeregui tự gây freeze.

## Kiểm chứng tệp và thời gian

`python3 -I build.py`, `python3 -I build.py --check` và `python3 -I test_build.py` cho cùng kết quả. **4/4 kiểm tra tự động đạt**: đối chiếu Markdown–CSV–sổ nguồn, locator và nội dung tám nguồn trọng yếu, đủ hai chiều trong sáu cặp nhà mạng–kịch bản CellReplay, và xác minh header ở 83 CSV của Raca 5G. Sổ nguồn có **47 mục** và thư viện K2 có **45 PDF**, gồm cả PDF đã sàng ngoài phạm vi. Manifest ở hai thư mục bao phủ đầu ra báo cáo, tệp raw, PDF, văn bản trích và mã. K2 không chạy mô phỏng hay tái lập số liệu bài báo.

Các lệnh được bấm giờ tiêu thụ **15,29 CPU-s** và tổng **141,99 s wall**. Đồng hồ từ lúc khóa tiêu chí đến lượt kiểm cuối là **1.277 s** (21 phút 17 giây), gồm thời gian đọc và tra cứu. Thời gian của web/MCP phía dịch vụ không đo được trong CPU-s của máy. [Bảng thời gian](/home/vantai/papers/r2/p3tr/K2/raw/timing_summary.tsv), [log test](/home/vantai/papers/r2/p3tr/K2/raw/tests.log)

## Phép đo tiếp theo

Đo **chênh lệch tỷ lệ frame UL quá deadline giữa cửa sổ quanh handover và cửa sổ đối chứng cùng tuyến**, đồng bộ cho từng frame từ timestamp phát, grant/backlog UL đến enqueue/start/end tại cùng edge. Giữ nhiều UE chia sẻ radio và GPU, ghi riêng UE thực sự handover và UE cùng cell đích. Dùng phiên hoặc tuyến làm đơn vị bootstrap và giữ cả các phiên có tác động bằng không. Một phép đo như vậy tách được phần miss do gián đoạn radio khỏi miss do burst yêu cầu đến edge ngay sau phục hồi.

### Câu tự kiểm

1. Điều kiện nào của Comp-HO đã có bằng chứng, và ở môi trường nào?
2. Tại sao một giây WebRTC goodput thấp chưa cho biết radio có bao nhiêu capacity?
3. Cần ghép những timestamp nào để phân biệt thời gian chờ radio và thời gian chờ GPU sau handover?
