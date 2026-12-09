# Kế hoạch hướng 3 Ghép bản sao số RAN và edge để kiểm chuyển site

Người phụ trách **Doan Van Tai**. Codex điều phối và soạn theo yêu cầu ngày 07/12/2026. Tác giả đã chọn tập trung hướng 3. Trạng thái **kế hoạch để tác giả xem trước**. Các lựa chọn thiết kế dưới đây đang ở mức đề xuất. [Thuyết minh ngắn hiện tại](../../thuyet_minh/6g_edge_extensions/3_Ghep_twin_RAN_edge_theo_pha.md) · [Báo cáo ba hướng](../2026-12-07_6g_edge_extensions/REPORT.md)

## 1. Quyết định đề xuất

**Một paper về kiểm một phương án chuyển site MEC đã cho.** Chuyển một phần phiên mới sang một replica đã sẵn sàng, giữ các phiên cũ ở site nguồn. Một cell 5G, một lớp dịch vụ cần bảo vệ và hai miền có dữ liệu nội bộ riêng, RAN và edge. Đường vận chuyển giữa chúng đi vào mô hình bằng giới hạn dịch vụ và trễ đã khai báo. Chọn hành động chuyển site vì bảo trì hoặc thay đổi cách phân tải. Phạm vi vận hành và dữ liệu của hai trường hợp cần sàng trước khi chốt use case.

> Trong một đợt chuyển phiên MEC đã cho, nếu RAN và edge chỉ trao đổi bản tóm tắt ở biên, các giới hạn tải và phục vụ đặt theo pha chuyển có giúp duyệt đúng nhiều phương án đạt SLO hơn so với các bản tóm tắt theo thời gian tốt nhất trong cùng ngân sách dữ liệu và cùng mức duyệt sai không?

Bản sao số nhận ảnh chụp cùng thời điểm, dùng lịch chuyển đã biết để tạo các giới hạn theo từng pha, rồi dự báo hậu quả trước khi áp dụng. Edge tạo thay đổi về nhịp cấp dữ liệu và có thể tạo burst khi mở phiên. RAN quyết định khả năng phục vụ nhóm đó và dịch vụ dùng chung. Câu chuyện bài nằm ở **điều kiện đủ để ghép các giới hạn**, và **số ca có thể đưa ra quyết định** trong thực tế ở cùng ngân sách trao đổi. 6G là động lực từ các dịch vụ nhạy trễ và nhu cầu ghép miền. Nền đánh giá ban đầu là 5G NR và MEC. [Định hướng IMT-2030](https://www.itu.int/en/ITU-R/study-groups/rsg5/rwp5d/IMT-2030/Pages/default.aspx)

## 2. Điều đã đọc và các quyết định rút ra

| Hồ sơ đã đối chiếu | Kết quả hoặc kinh nghiệm áp dụng vào hướng 3 |
|:-------------------|:-------------------------------------------|
| **SMR hiện hành.** Hai tệp Overleaf và GitHub local khớp byte. Bài chọn Stay hoặc Switch một lần, đo chi phí tích phân backlog và regret. Đóng góp là quy luật khi fluid bỏ chi phí hàng đợi dừng, và số hạng hiệu chỉnh theo tốc độ chi phí dừng. | Định nghĩa chính xác quyết định và đối chứng. Giữ độ tuổi telemetry, scheduler và tập cutover như nhau. Đo tỷ lệ duyệt đúng, duyệt sai và chưa đủ căn cứ. Biến can thiệp của hướng 3 là thứ tự theo pha được giữ trong bản tóm tắt. [Mô hình SMR](/home/vantai/state-model-regret-papers/overleaf_smr/main_v1.tex:56) |
| **SMR khi tiền đề yếu.** V7-4 có 37.120/37.120 quyết định hybrid trùng stationary trong thiết kế 5–30 phút, dừng trước truth. EV-D4c phát hiện lặp trace che lỗi dấu gần thang tương quan trên traffic liên tục. Bản letter ghi GÉANT ma trận thật với điều biến nội cửa sổ tổng hợp. | Sàng trước xem có đủ ca mà phase thực sự đổi kết luận. Giữ các phiên log liên tục, không lặp đoạn để tăng cỡ mẫu. Gắn nhãn từng mức dữ liệu. Cận đúng và giá trị vận hành là hai kết quả riêng. [DL-153](/home/vantai/state-model-regret/notes/02_decision_log.md:4587) · [DL-148](/home/vantai/state-model-regret/notes/02_decision_log.md:4383) · [Đánh giá trong bản letter](/home/vantai/state-model-regret-papers/overleaf_smr/main_v1.tex:304) |
| **O-RAN Arbiter.** Bài chọn cell sleep, công suất và khối tài nguyên vô tuyến (PRB) với bất định kênh theo tuổi báo cáo. Kết quả chính ở cùng mục tiêu dịch vụ là tiết kiệm công suất trung vị 6,5% tại chu kỳ 1 s trong mô phỏng. Nhánh E7 cho thấy kết quả phụ thuộc vào trục so sánh. | Xem scheduler là cấu hình đầu vào. Báo đường đánh đổi theo cả hai chiều. Ở cùng byte và cùng rủi ro, đo thêm bao nhiêu ca an toàn được duyệt. Ở cùng chất lượng quyết định, đo tiết kiệm bao nhiêu byte. Tách tác dụng của pha và của phản hồi giao vận trong ablation. [Bản O-RAN](/home/vantai/oran-papers/overleaf_oran/main_v1.tex:211) · [Hồ sơ E7](/home/vantai/ORAN_Arbiter/reports/2026-11-23_14_E7_confirmatory.md:14) |
| **safe_te.** Audit ngày 07/12 ghi chưa có manuscript. PA2 từng gọi một quy tắc là oracle dù CIO bằng 0 thắng nó ở 112/168 ô. D2-Pareto cải thiện riêng nhóm đuôi nhưng xấu hơn ở 13/13 ô ghép được khi xét gộp. | Tập toàn thông tin là tham chiếu cho đến khi chứng minh được tính tối ưu. Baseline có cùng số byte, dữ liệu trước quyết định, mức chỉnh và bộ kiểm. Đếm cả ca không đủ căn cứ. Theo quy tắc vòng 2, kiểm tín hiệu trên ít nhất hai bộ dữ liệu hoặc hệ phần mềm thật độc lập trước khi chốt thiết kế. [Audit safe_te](/home/vantai/safe_te/reports/2026-12-07_24_DEEP_AUDIT.md:25) · [D2-Pareto](/home/vantai/safe_te/reports/2026-11-27_23_D2P_final.md:7) · [Luật sàng vòng 2](../../CANDIDATES.md) |
| **DT4N và ndt-decision-risk.** DT4N có Mininet, collector, cầu nối Ditto và command agent. Một kết quả tương quan Phase 23 giảm rõ khi đổi bundle đo, dù giữ nguyên các điều kiện then chốt được đối chiếu. Pilot ở ndt-decision-risk còn cho thấy mô hình token bucket khớp trễ một chiều hơn M/D/1/K trong thiết lập đã dùng. | Dùng lại kinh nghiệm ghép timestamp, kiểm overhead của instrumentation và xác minh queue discipline. Nếu bộ ghi đo và bản tóm tắt theo pha làm đổi tải hoặc nhịp lấy mẫu, so sánh lại trên cùng cách thu. Dữ liệu Mininet chỉ đủ hỗ trợ phía edge trong phạm vi provenance đã có. Cần nguồn riêng cho lịch phục vụ vô tuyến và cutover. [Kiến trúc DT4N](/home/vantai/dt4n/MAP.md:23) · [Đối chiếu bundle đo](/home/vantai/dt4n/docs/phase-D/07-pc-c3-adjudication.md:16) · [Hồ sơ testbed](/home/vantai/ndt-decision-risk/README.md:50) |
| **Các bài của thầy về MEC.** WCL 2022 đã đồng tối ưu chọn site, offloading, công suất và CPU. JSAC 2023 đã phân bổ tài nguyên radio và compute có xét công bằng và độ trễ. | Đặt bài mới sau bước sinh phương án chuyển site. Quyết định đầu ra là duyệt theo SLO với dữ liệu biên có giới hạn. Có thể xem bộ tối ưu của nhóm như nguồn sinh phương án ứng viên về sau. [WCL, PDF tr. 2–4](../../../opt_style/pdfs_advisor/Do-Duy_Huynh_DT-aided_offloading_edge_selection_MEC.pdf) · [JSAC, PDF tr. 2–4](../../../opt_style/pdfs_advisor/Huynh_JSAC_DT_edge_short-packet.pdf) |

Đã đọc thêm bản review Conclusion đang mở để nhận ra những câu có thể làm mất comparator hoặc mở rộng phạm vi quá mức. Khi trích kết quả, dùng bản TeX local đã đối chiếu và truy ngược ledger. Bản đóng gói tái lập SMR cho thấy cách giữ liên kết từ bảng, hình và câu trong paper về cùng một script xuất số liệu. [Review Conclusion](/home/vantai/state-model-regret-papers/review_of_AL_tmp_5.md:298) · [Bản đóng gói SMR](/home/vantai/horizon-aware-ndt/README.md:16)

## 3. Điều cần chứng minh và các đối chứng

### Hạt nhân kỹ thuật

Trong ví dụ hiện có, sáu gói đến đầu khoảng thứ nhất. Phục vụ theo thứ tự hai rồi sáu để lại bốn gói chưa hoàn tất ở cuối khoảng đầu, còn thứ tự sáu rồi hai hoàn tất cả sáu. Nếu hạn là cuối khoảng đầu, số gói trễ là 4/6 và 0/6. Một giao diện bất biến với hoán vị các khoảng thấy cùng tóm tắt trong hai ca. Bộ kiểm an toàn dựa trên tóm tắt đó phải xử lý cả ca mà nó không phân biệt được. Lập luận này chỉ áp dụng cho lớp tóm tắt có tính bất biến nói trên. Hiệu quả so với bộ tóm tắt có thông tin thời gian còn phải đo. [Ví dụ trong thuyết minh ngắn](../../thuyet_minh/6g_edge_extensions/3_Ghep_twin_RAN_edge_theo_pha.md)

Đề xuất kiểm một giao diện có hai vế. Edge gửi cận trên lượng đến, gồm cả các cửa sổ cắt qua ranh giới pha và gói đã gửi nhưng còn trên đường. RAN gửi cận dưới lượng phục vụ cho các khoảng mà hàng đợi luôn có gói, với lớp dịch vụ và phạm vi tải áp dụng. Thông lượng đã đo là dữ liệu hỗ trợ kiểm cận. Bộ kiểm bảo toàn hàng đợi qua ranh giới, xét backlog ban đầu và mọi lệch pha nằm trong độ bất định đồng hồ đã khai báo. Duyệt khi cận còn nằm trong SLO. Với cận đủ để suy ra vi phạm chắc chắn thì chặn. Trường hợp còn mơ hồ hoặc điều kiện chưa kiểm được thì **chưa đủ căn cứ**.

Lõi ban đầu dùng một chiều và có trần gửi cưỡng chế hoặc kiểm được ở biên. Trần đó bao tải gửi thực tế trong cửa sổ dù TCP có thể tự điều chỉnh. Nếu muốn cận chặt hơn nhờ hành vi TCP, cần thêm đường về của ACK, dữ liệu đang bay và quy tắc đóng vòng. Kết quả một chiều chỉ áp dụng cho đại lượng đo ở một chiều. SLO ứng dụng đầu-cuối cần thời điểm tạo và hoàn tất của cùng request, với trễ uplink, xử lý và downlink theo đường thực tế. Không suy p99 đầu-cuối bằng cách cộng p99 từng miền. 

### Đại lượng và so sánh công bằng

Ở phép kiểm rẻ đầu tiên, dùng tỷ lệ gói của lớp được bảo vệ lỡ deadline trên một lần chuyển, tính từ lúc đi vào biên đã định đến lúc nhận ở thiết bị. Gói mất hoặc hết thời gian chờ tính là trễ hạn. Bên cạnh đó, duyệt đúng tính trên các phương án thực tế đạt SLO, duyệt sai tính trên các phương án thực tế vi phạm. Báo thêm phần phương án không đủ căn cứ, số ca vi phạm đã lỡ duyệt trên tổng số đã duyệt, và số byte thực của bản mô tả. Đại lượng chính của bản đầu là gói ở chiều xuống. Phiên bản đo request hai chiều cần đặc tả riêng trước khi viết claim p99 ứng dụng.

| Đối chứng | Điều kiểm |
|:----------|:---------|
| Cận đến và phục vụ bảo thủ cho cả cửa sổ, có xét backlog | Giá trị thêm của việc chia pha so với một giao diện tối giản có cận. |
| Cùng bộ mã hóa và bộ kiểm, chia thời gian đều tại cùng ngân sách | Tách giá trị của việc đặt điểm chia khỏi giá trị của việc có thêm chi tiết theo thời gian. |
| Chia mốc theo sự kiện đã biết hoặc đặc tả theo thời gian mạnh hơn | Kiểm xem lịch pha trong đề xuất còn lợi khi đối chứng cũng nhận lịch cutover trước quyết định. |
| Trace hoặc mô hình mức gói có đầy đủ lịch gửi và phục vụ | Tham chiếu đối chiếu nhãn dưới cùng workload và scheduler, có ghi phạm vi sai số. |

Tính byte đã tuần tự hóa, gồm trường metadata, mốc pha, tiêu đề, cập nhật và lần hỏi lại. Dùng cùng tập cutover, SLO, tuổi telemetry và quyền quan sát. Pha phải biết hoặc ước lượng được trước quyết định, tránh đặt mốc theo thời điểm p99 đã tăng. Đối chứng âm gồm tải xa ngưỡng, đủ tài nguyên dành riêng và pha xáo trộn có kiểm soát. Mức lệch đồng hồ được đưa vào độ nhạy, vì hình minh họa chỉ giả định đồng hồ lý tưởng.

## 4. Đọc prior và kiểm dữ liệu theo thứ tự

**Nguồn sát nhất cần đối chiếu.** TSN–5G dùng Network Calculus cho cận trễ đa miền. Kim 2006 ghép mô phỏng gói và Network Calculus trong mạng TCP. Odin dùng feedback để phân bổ SLA. Ding dùng các twin con để dự báo trễ theo tuyến. MAREA là mốc cho bảo đảm trễ ở phía RAN. Đã đối chiếu PDF Ding ở phần mô hình ghép và bài MEC của thầy từ bản local. Các mục IET, Kim và Odin cần đọc sâu để xác định chúng có bao phủ việc kiểm cutover theo pha hay chưa. Ưu tiên đúng ba nguồn này sau khi tác giả duyệt đọc hoặc cung cấp bản sẵn có. Thang đọc và giới hạn claim sẽ ghi theo literature-protocol. [IET TSN–5G](https://doi.org/10.1049/cmu2.70182) · [Kim 2006](https://doi.org/10.1016/j.comnet.2005.10.004) · [Odin](https://arxiv.org/abs/2509.13511) · [Ding](https://arxiv.org/abs/2609.18704) · [MAREA trong corpus](../../gap_r2/inputs/pdf_text/G16.txt)

**Dữ liệu tối thiểu.** Cần thời điểm điều khiển chuyển phiên, lượng tới ở biên, lịch phục vụ hoặc số đo đủ để kiểm cận khi hàng đợi có gói, backlog gốc, thời điểm nhận hoặc timeout, và sai lệch đồng hồ. Ưu tiên một log 5G/MEC có sự kiện chuyển phiên và một bộ dữ liệu hoặc testbed phần mềm thật thứ hai. Linux namespaces với TCP thật có thể kiểm cơ chế ở biên; nếu gắn lịch vô tuyến tổng hợp thì chỉ hỗ trợ claim về cơ chế trong môi trường dựng lại. ns-3/5G-LENA là đối chứng mô phỏng, không được tính như log RAN thực. Đến lượt này chưa xác nhận hai nguồn đủ trường đo, chưa xác nhận quyền vào lab và không thấy lệnh mô phỏng 5G sẵn trên PATH của phiên.

## 5. Trình tự công việc

| Bước | Deliverable và quyết định |
|:-----|:---------------------------|
| **0. Lập plan, lượt này** | Đọc hồ sơ hiện hành và ba rà soát độc lập. Đưa phạm vi, câu hỏi, cách phản chứng và nhiệm vụ ra cho tác giả xem. |
| **1. Bản thuyết minh hoàn chỉnh** | Sau khi xem plan, soạn một bản tiếng Việt, dự kiến 6–8 trang. Gồm nỗi đau vận hành có nguồn, ví dụ đối chứng theo pha, ranh giới với các bài gần nhất, mô hình hai miền và giao diện biên, chỉ số và thiết kế đối chứng, dữ liệu cần có, hạn chế và lộ trình. Giữ một RQ chính. Xuất Markdown và PDF sau khi kiểm thuật ngữ, hình, nguồn và phạm vi. Các phần chưa có bằng chứng giữ nhãn đề xuất. |
| **2. Sàng dữ liệu và phép thử rẻ** | Kiểm đủ trường và đồng bộ timestamp. Kiểm trên hai nguồn hoặc hệ phần mềm thật theo luật vòng 2. Một lượt sàng ngắn sau khi có đầu vào. Tách ca minh họa khỏi workload đã chọn trước, xem liệu thông tin pha có đổi quyết định khi chưa xây nền tảng. |
| **3. Kiểm toán kỹ thuật và thử prototype giới hạn** | Nếu tín hiệu có thật, xây bộ kiểm nhỏ với một cell, một lớp và một chiều. Chứng minh điều kiện đủ cho cận, kiểm ca gói đến đúng biên pha và backlog chuyển pha, thử lệch đồng hồ, và dùng đối chứng mạnh cùng số byte. Trước hết có thể giữ envelope được cưỡng chế tại biên. Hoàn thành bước này mới quyết định có cần đưa ACK và phản hồi hai chiều vào lõi. |
| **4. Xác nhận rồi mới phát biểu claim** | Sau exploration, chốt effect size, điều kiện dừng, mẫu số, phạm vi và dữ liệu chưa dùng. Ghi file và SHA-256 trước truth theo handoff, lưu raw trước chấm, chạy một lần với code chấm đã khóa và chấm lại độc lập. |

Dừng hoặc thu hẹp nếu nguồn sát nhất đã xử lý cùng quyết định với cùng loại dữ liệu; nếu không xác nhận được cận phục vụ ở miền RAN; nếu tín hiệu chỉ đứng khi chọn SLO sát kết quả hoặc đồng hồ lý tưởng; hoặc nếu bộ tóm tắt mạnh cùng byte cho kết luận tương đương. Nếu tất cả ca đều chưa đủ căn cứ, đó là kết quả về tính hữu ích của giao diện cần báo.

## 6. Phân công và quyền quyết định

| Vai trò | Đã làm ở lượt này | Nhiệm vụ dự kiến sau plan |
|:--------|:------------------|:-------------------------|
| **Codex điều phối** | Đọc nguồn hiện hành, giao brief độc lập, đối chiếu các khác biệt và quyết định phương án đề xuất. | Quản lý phạm vi, duyệt lập luận, quyết định đối chứng và thứ tự công việc, tổng biên tập bản thuyết minh. |
| **Agent kiểm SMR** | Rà bản letter, bộ hồ sơ kiểm định, ca dừng và giới hạn chuyển claim. | Soát lại cách định nghĩa đại lượng, đối chứng và câu chữ claim trong thuyết minh. |
| **Agent kiểm safe_te và O-RAN** | Đọc manuscript O-RAN, audit safe_te và các kết quả xác nhận hoặc khám phá. | Lập bảng nguồn dữ liệu và tính khả thi, rà cùng số byte và cùng rủi ro. |
| **Agent phản biện hướng 3** | Rà prior local và chỉ ra lỗ hổng của ví dụ, p99 và cách ghép phản hồi. | Phản biện mô hình, tìm phản ví dụ và kiểm điều kiện đủ trước khi viết code. |

Mình hiểu yêu cầu thay thế Claude ở vai trò điều phối và quyết định kỹ thuật. Tác giả chọn hướng và duyệt bản thuyết minh trước khi sử dụng. Mỗi agent làm một phần có nguồn, một người ghi mỗi file. Những chỗ bất đồng được xử lý bằng đọc định nghĩa, code, dữ liệu hoặc bài gốc. Báo cáo minh bạch về vai trò AI, phần nghiên cứu tác giả tự làm và phần đã được thẩm định.

Đã đối chiếu bằng rg, sed, cmp và pdftotext. Ba agent hoàn thành rà soát chỉ đọc. Chưa tải PDF mới, viết thuyết minh dài, chốt ngưỡng, sửa code hay chạy thí nghiệm. Theo handoff của vòng 2, đợt này không dùng Git commit hoặc push cho tài liệu mới.
