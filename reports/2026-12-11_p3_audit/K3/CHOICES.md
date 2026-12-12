# K3 · Quy tắc tra cứu và phân loại trước khi tìm

Người phụ trách Doan Van Tai · Theo brief K3 · Ngày brief 11/12/2026. Quy tắc và bằng chứng do Codex ghi.

**Câu hỏi làm việc.** Nguồn công khai nào đo được tần suất, độ dài và hậu quả của nghẽn hoặc lỗi trên đường uplink RAN–MEC, và kết quả có mẫu số nào? Bằng chứng trực tiếp giúp giữ hoặc thu hẹp nhận định của tác giả theo môi trường đo. Chỉ có proxy hoặc thiếu mẫu số thì giữ câu hỏi về tần suất mở.

## Chọn nguồn

- Đọc K2/TABLE.md, R10/REVIEW.md, T0/REPORT.md để loại trùng theo công trình, release và chiến dịch đo. Chỉ dẫn lại kết quả cũ có giá trị đối chứng hoặc để giải thích giới hạn. Gom bản preprint và bản xuất bản vào cùng hàng. Ưu tiên năm 2021–2026 và bản phản biện. Nguồn cũ chỉ giữ khi là nguồn gốc trực tiếp của trace hoặc của thống kê vận hành chưa tìm được bản mới tương đương.
- Tìm bốn nhóm theo brief gồm nghẽn cell thực, lỗi/transient, tải edge/inference, và đo ghép. Ưu tiên cell thương mại có mẫu số và trace công khai, kèm đối chứng âm nếu có. Bài có số công bố nhưng thiếu raw vẫn dùng trong đúng phạm vi. Đánh giá riêng field, lab và synthetic. Chỉ tải bản PDF open-access. Định danh bài kiểm ở publisher/arXiv/Crossref; định danh dữ liệu ở hồ sơ chính chủ.
- Mức đọc dùng metadata, AI-A (abstract), AI-T (ghi mục/trang) hoặc AI-F. Tách license bài, dữ liệu và code. Kích thước ghi theo release hoặc Content-Length xác minh, kèm đơn vị. Trạng thái tải phân biệt tải thử không đăng nhập, link công khai chưa tải, bị chặn, và không công bố. Không tái phân phối khi chưa có giấy phép trace.

## Định nghĩa và mẫu số

- **Nghẽn radio trực tiếp:** UL PRB used/available của cùng cell và cùng khoảng, hoặc nhãn nghẽn trực tiếp của nguồn có định nghĩa. Với chuỗi PRB nếu có thể trích thì báo cáo ngưỡng chặt >70%, >80%, >90% trên cell-bin hợp lệ, kèm độ dài bin. DL PRB, số user, traffic volume, tỷ số nghẽn ở core/backhaul, goodput thấp, RTT cao và địa điểm đông là các đại lượng riêng. Đo busy-hour hoặc event giữ nhãn theo lịch chọn mẫu. Ứng viên nhánh uplink cần link service hoặc latency với nhịp ≤1 s, hoặc có phân phối PRB được định nghĩa. Số byte chia thời gian chỉ là throughput quan sát trừ khi tải đo xác nhận bão hòa.
- **Lỗi/transient:** ghi riêng HO, ping-pong/chuỗi HO, HO failure, RLF, outage và weak coverage. Ghi rõ tần suất theo exposure (UE-phút, cell-giờ, tuyến hoặc cửa sổ hợp lệ) hoặc tỷ lệ có điều kiện trên số HO/packet/request. Tần suất outage của nhà mạng trên incident khác tần suất RLF ở người dùng. Thời lượng RRC, gián đoạn user-plane, thời gian hồi latency và độ dài outage là bốn endpoint khác nhau.
- **Tải compute:** trace arrival theo request hoặc tải/utilization có timestamp, có nguồn production hoặc lab công khai. Phân biệt arrival, offered load, throughput, queue delay, service time, GPU utilization và allocation. Burst dùng định nghĩa có sẵn của nguồn; nếu không có thì báo điểm thời gian minh họa, không tự đặt ngưỡng rồi dùng như tần suất thực.
- **Đo ghép:** ưu tiên cùng phiên, có khóa đối chiếu hay clock chung giữa radio và queue/GPU; ghi rõ hạt ghép. Trường hợp chỉ có latency tách network/compute ở mức app hoặc ghép các trace khác nhau giữ như bằng chứng hạn chế. Một trace production của cloud chỉ cung cấp workload đầu vào cho kịch bản compute trong phạm vi ứng dụng tương ứng.
- Báo tử số/mẫu số, phạm vi địa lý, regime, thời lượng, đơn vị và locator whenever available. Khoảng liên tục dùng các bin hợp lệ liền kề, đứt mẫu tách đoạn, ghi biên bị kiểm duyệt; không suy độ dài episode từ quantile hay tỷ lệ qua ngưỡng. Không gộp tỷ lệ khác định nghĩa, hạt hoặc khung lấy mẫu. Ghi `not recoverable` và lý do nếu thiếu trường; tần suất deployment ngoài phạm vi nguồn ghi `not known`.

## Cách chốt shortlist

Chọn 2–3 nguồn theo thứ tự ưu tiên bằng chứng thực, khả năng tải hợp lệ, độ phân giải và khả năng đo được cả exposure–episode–hậu quả. Nếu nguồn bổ sung tốt cho các trục khác nhau thì ghi rõ thành phần nào có thể dùng, điều kiện nào còn thiếu và vì sao không thể gán joint probability. Giữ nguồn trùng ở phần đối chiếu khi cần. Không chạy lại simulation hoặc đưa ra phương pháp mới.
