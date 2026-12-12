# THUYẾT MINH ĐỀ TÀI NGHIÊN CỨU KHOA HỌC SINH VIÊN

Bản AI soạn (Claude, 11–12/12/2026) từ khảo sát 2026-12-11_p3_survey và hồ sơ D_B_SameCell. CHƯA XÁC NHẬN: tác giả chưa duyệt và chưa trả lời câu hỏi kiểm tra ở Phụ lục C.

Phần còn thiếu và danh mục tài liệu do Codex hoàn thiện ngày 12/12/2026.

Bản v2 sửa theo review Gemini và Codex, do Gemini viết theo danh sách sửa của Claude ngày 12/12/2026.

Trường Đại học Công nghệ Thông tin, Đại học Quốc gia Thành phố Hồ Chí Minh

## A. THÔNG TIN CHUNG

### A1. Tên đề tài

Tiếng Việt: SAMECELL: ĐIỀU PHỐI CHUNG CẤU HÌNH CAMERA VÀ PHẦN GPU KHI TẢI GIẢI MÃ UPLINK VÀ TẢI SUY LUẬN CÙNG ĐẾN TỪ MỘT CELL AI-RAN

English: SAMECELL: JOINT CAMERA CONFIGURATION AND GPU SHARING WHEN UPLINK DECODING AND INFERENCE LOAD COME FROM THE SAME AI-RAN CELL

(tên tạm, chờ tác giả)

### A2. Thời gian thực hiện

9 tháng, từ 01/2027 đến 09/2027 (đề xuất). Tháng 1–2 dành cho Gate 0, tức phép thử tiền đề ở Nội dung I, gồm cả thời gian dựng và kiểm proxy LDPC trước cửa sổ đo GPU theo ngân sách hồ sơ §8 (dài hơn mốc tuần 1–3 của dàn ý chung, chi tiết ở B2.4). Đề tài chỉ đi tiếp sang các nội dung sau khi Gate 0 qua.

### A3. Kinh phí

[điền]

Dự toán tính toán ở B2.5. Phần GPU chính là ước lượng 144 GPU-giờ trên máy ảo GCP `g2-standard-4` có một GPU L4, gồm trần Gate 0 là 24 GPU-giờ và 120 GPU-giờ ước lượng sau Gate 0 theo B2.5. Chi phí ước lượng là 144 GPU-giờ × 0,706832276 USD/giờ, làm tròn thành 101,78 USD theo giá đã tra ngày 12/12/2026. Chi phí đĩa lưu trữ, truyền dữ liệu ra ngoài và máy ảo CPU phụ trợ là chưa tính.

### A4. Chủ nhiệm và cán bộ hướng dẫn

| Nội dung | Thông tin |
|---|---|
| Chủ nhiệm đề tài | Đoàn Văn Tài |
| Đơn vị | Khoa Mạng máy tính và Truyền thông, Trường Đại học Công nghệ Thông tin, ĐHQG-HCM |
| Cán bộ hướng dẫn | TS. Huỳnh Văn Đặng |
| Liên hệ | [điền] |

### A5. Thành viên

[điền]

## B. MÔ TẢ NGHIÊN CỨU

### B1. Giới thiệu

#### B1.1. Bối cảnh

Nhiều ứng dụng giám sát và thực tế tăng cường (augmented reality, AR) gửi video từ camera không dây qua uplink (UL) 5G tới GPU ở biên mạng (edge) để phát hiện vật thể. Các con số yêu cầu đến từ chuẩn và từ các hệ thống đã công bố. Nghiên cứu 3GPP TR 22.867 §5.14.5 mô tả khoảng 12 camera HD tại một trạm biến áp, mỗi camera 3 Mbit/s, tăng lên 5 Mbit/s khi trong cảnh có hoạt động [1]. SMEC §7.1 (tr. in 1767) chạy YOLO trên video 1080p, 30 khung/giây, 8 Mbit/s với SLO phản hồi AR 100 ms [2]. Pendulum §II, Hình 3 dùng video 720p, 30 khung/giây, ban đầu 8 Mbit/s rồi giới hạn đường truyền xuống 2 Mbit/s [3]. Pendulum §VII-D chọn mục tiêu mIoU 0,50 cho hộp bao (bounding box) trong đánh giá nhiều người dùng [3]. TS 22.263 Bảng 6.2.1-3 mô tả một lớp khác cho video chuyên nghiệp, gồm năm UE sự kiện HD, 10 Mbit/s UL và 1 s đầu cuối [4].

Xu hướng AI-RAN đặt GPU ngay tại trạm gốc để chạy cả xử lý lớp vật lý (L1) của vRAN lẫn suy luận AI. Báo cáo AITRAS của SoftBank (tr. in 23–24) mô tả 100 UE cùng stream video tại 20 địa điểm ở Kanagawa [5]. Báo cáo không cho số camera UL trong cùng một cell và không cho tải suy luận đi kèm. Kiến trúc ARC-Compact của NVIDIA đặt một GPU L4 cạnh CPU Grace C1 và card ConnectX-7 tại cell site [6]. Trong năm 2026, ba hệ thống chia GPU giữa L1 uplink và AI đã có bản arXiv, gồm Beaver [7], Eunoia [8] và ScaleRAN [9]. YinYangRAN đã làm việc này trên A100 ở INFOCOM 2024 [10]. Khảo sát của nhóm đếm tên bài trên DBLP ở 16 venue lớn. Chủ đề AI-RAN có GPU tăng từ 0 lên 1 rồi 4 tên bài trong các năm 2024, 2025, 2026. Chủ đề LLM/VLM ở edge tăng từ 7 lên 23 rồi 50 (khảo sát của đề tài). Đây là ước lượng thô theo tiêu đề. Trong 20 survey đã đọc, 11 survey nêu thách thức phối hợp truyền thông và edge compute theo độ trễ và chất lượng (khảo sát của đề tài).

Vấn đề quan trọng lúc này vì các hệ thống AI-RAN trên đều đánh giá với tải AI là đầu vào cho trước. Beaver dùng vLLM với Llama-3.3-70B và Mistral-Small-24B làm co-tenant. Eunoia dùng TimelyLLM với Llama 70B. ScaleRAN đo độ nhạy đồng chạy với ResNet và MLP. YinYangRAN dùng luồng ML cho trước. Trong cả bốn bài, yêu cầu AI là đầu vào cho trước của thí nghiệm và không sinh ra từ uplink của cell (hồ sơ §2). Nhận xét này chỉ áp dụng cho các đánh giá đã đọc, chưa khái quát được cho toàn bộ AI-RAN (hồ sơ §3). Khi camera của chính cell gửi video để phân tích trên GPU của trạm, một luồng uplink tạo hai loại công việc trên cùng một GPU. Thứ nhất là giải mã L1 khi dữ liệu tới trạm. Thứ hai là suy luận khi khung đã đủ dữ liệu. Nếu hai tải cùng tăng khi cảnh có hoạt động, phần GPU dư cho AI sẽ nhỏ nhất đúng lúc AI cần nhiều nhất. Chữ "nếu" ở đây là tiền đề của đề tài. Hồ sơ §1 ghi rõ rằng tăng bitrate ở cùng tốc độ khung và cùng detector một tầng chỉ tăng số byte. Việc này không tự làm tăng số lần suy luận. Tương quan dương xuất hiện rõ khi hoạt động trong cảnh làm tăng cả bitrate lẫn công việc suy luận (chẳng hạn kích hoạt tầng xử lý thứ hai theo sự kiện hoặc lọc khung chuyển động), nhưng cũng có thể bị ảnh hưởng bởi nhịp keyframe hoặc bị suy yếu bởi độ trễ hàng đợi và lưu lượng nền (hồ sơ §1, §9). Đề tài vì vậy đo tương quan trước khi thiết kế bất kỳ bộ điều khiển nào.

Mục tiêu của đề tài có hai vế. Vế thứ nhất là giữ tỷ lệ slot L1 trễ hạn không quá 0,1% với deadline 1,5 ms tính từ lúc phát slot. Beaver §§1, 2, 6.2 dùng ngân sách 1.500 μs, tức ba slot 500 μs ở numerology 1 [7]. Concordia §2.3 cũng dùng 1,5 ms với mục tiêu tin cậy 99,999%, cắt ra từ ngân sách user-plane 4 ms của eMBB trong TR 38.913 §7.5 [11], [12]. Nhật ký tìm kiếm chưa thấy điều khoản chuẩn nào quy định đúng con số 1,5 ms cho phía thu, nên 1,5 ms là mục tiêu hệ thống. Ngưỡng $M \le 0{,}1\%$ là tiêu chí thí nghiệm của đề tài (tương ứng mức phân vị p99.9). Beaver báo p99.9 bằng 1,467 ms và 1,426 ms dưới hạn 1,5 ms (biên dư p99.9 lần lượt là 33 μs và 74 μs) ở hai ca vLLM §6.2 Hình 10, và 0 slot trễ hạn trong các phép thử kernel riêng ở §6.1 [7]. Vế thứ hai là nâng mIoU đúng hạn của camera kém nhất, với deadline ứng dụng 100 ms từ lúc chụp đến lúc có phản hồi.

Bài toán khó vì bốn lý do có bằng chứng. Lý do thứ nhất là ba thang thời gian lệch nhau. Slot dài 0,5 ms, khung camera có deadline 100 ms, còn cấu hình lại phân vùng GPU trên A100 tốn trung vị 0,266 s với MPS và 6,9 s với MIG (YinYangRAN §III-D, Hình 7) [10]. Lý do thứ hai là thông tin bị tách. Ứng dụng camera không thấy chi phí L1 mà bitrate của nó gây ra. RAN không thấy nhu cầu suy luận và chất lượng của ứng dụng. Lý do thứ ba là tranh chấp không chỉ nằm ở SM. Beaver §3.2, Hình 4 tách riêng hiện tượng chặn đầu hàng và tranh chấp băng thông bộ nhớ HBM [7]. Ở §6.1, chỉ dùng Green Contexts để chia SM vẫn trễ hạn 58–99% slot trong các ca co-tenant nặng bộ nhớ trên H200, và các kernel AI ngắn chạy song song vẫn có thể tranh chấp băng thông DRAM của GPU [7]. Lý do thứ tư là nền tảng. GPU L4 không có MIG [13], và Aerial chính thức chưa liệt kê L4 đứng riêng trong danh sách nền tảng đạt chuẩn [14]. Đề tài vì vậy chỉ làm việc với một proxy L1 (định nghĩa ở B1.4 và B2.2).

#### B1.2. Tổng quan tình hình nghiên cứu

Ký hiệu mức đọc theo hồ sơ. AI-F là AI đọc toàn văn. AI-T là AI đọc theo mục. AI-A là AI chỉ đọc tóm tắt. Chín công trình đã được đọc toàn văn trong hồ sơ gồm Beaver, Eunoia, ScaleRAN, YinYangRAN, R15-019, CloudRIC, DecodeX, Concordia và Nuberu. AoRA chỉ có tóm tắt từ trang của trường. Mỗi đoạn dưới đây nêu công trình quyết định gì, giả định gì, đánh giá ra sao và số chính có locator.

##### Nhánh 1. Chia GPU giữa vRAN và AI

Beaver (AI-F) chọn phân vùng SM cho từng slot và chặn lưu lượng bộ nhớ của AI trong các pha PHY nhạy bộ nhớ bên trong slot [7]. Grant radio và yêu cầu AI là đầu vào. §5 dùng Aerial 25-3 trên H200, kèm thử chuyển sang A100, GB10 và GH200. §§2–4 và Phụ lục A dùng 28 test vector, gồm cấu hình 100 MHz, 273 PRB, bốn ăng-ten và slot 0,5 ms. Đối chứng gồm chia sẻ không bảo vệ, MPS, MIG nếu có, chỉ Green Contexts và chia tĩnh. §6.2, Hình 10 báo p99.9 bằng 1,467 ms với Llama-3.3-70B và 1,426 ms với Mistral-Small-24B dưới hạn 1,5 ms (biên dư p99.9 lần lượt là 33 μs và 74 μs), giữ 74% và 73% thông lượng AI so với khi không bị giới hạn. Cấu hình là 13 cell tv-28 và chia 56:76 SM trên H200. Nhánh chỉ dùng Green Contexts trễ hạn 93% và 84% trong hai ca đó, còn ở các phép thử kernel riêng §6.1 Beaver ghi nhận 0 slot trễ hạn. §4.3 viết lại kernel qua PTX truy cập được. §8 ghi "coordinating multiple ML co-tenants" là việc tương lai. Bài hứa công bố mã (§1), hồ sơ chưa xác nhận được bản công khai.

Eunoia (AI-F) dự báo mức dùng SM của slot kế tiếp và dùng mặt nạ sub-context [8]. Đầu vào là tải RAN gần đây, gồm UL có trọng số theo MCS. Thí nghiệm dùng GH200 với ARC-OTA 1.7, O-RU Foxconn và bốn UE qua không trung, chạy TimelyLLM và Llama 70B. Ca giả lập 27 cell có tới 61 UE UL và 138 UE DL, chạy Llama-3.1-8B AWQ-INT4. Lưu lượng và model là đầu vào cho trước. §4.2 so với chia sẻ không quản lý và MPS tĩnh nghiêng về RAN (108:24 SM) hoặc về AI (52:80 SM). Ở 27 cell, tóm tắt và §4.2, Hình 4 báo p99 UL dưới 3 ms và thời gian tới hành động đầu (TTFA) thấp hơn MPS ưu tiên RAN. Bộ giám sát, dự báo và cấp phát theo slot tốn dưới 27 μs (Bảng 2). §5 ghi "Our future work will extend Eunoia to support these use cases", chỉ các ca AI-on-RAN và AI-for-RAN rộng hơn.

ScaleRAN (AI-F) dùng LDPCSim với bộ giải mã UL của cuPHY và grant sinh từ bộ tạo tải [9]. DGX Spark có 48 SM với các profile tạo trước từ 4 đến 44 SM. Thí nghiệm dùng ngân sách giải mã 0,5 ms và 35 vòng lặp, tắt dừng sớm. Runtime chọn phân vùng ở biên slot nhờ dự báo độ trễ. YOLOv4 chỉ xuất hiện trong profile mở rộng chạy riêng ở Hình 2. Độ nhạy đồng chạy ở Hình 10 dùng ResNet và MLP. §VI-D, Hình 9 báo tỷ lệ thành công P99 theo conformal 99,95% (K8S-Proact) và 99,96% (chọn trực tiếp), với SM regret trung bình 8,69 và 4,80. §VI-E báo độ nhạy mạnh với tổ hợp dấu chân SM và thời lượng kernel. Lưu lượng camera và chất lượng tác vụ nằm ngoài không gian hành động. §VII ghi "extend ScaleRAN beyond SM allocation by managing other resources, such as device memory."

YinYangRAN (AI-F) đặc trưng hóa A100 40 GB với luồng TB LDPC lấy từ trace RAN thật và suy luận ML đồng thời [10]. Nguyên mẫu O-Cloud đổi phần SM sau mỗi chu kỳ quyết định bằng một mô hình độ tin cậy và tính giá cấu hình lại. Đối chứng là chia GPU mặc định công bằng. §VIII báo độ tin cậy cao hơn trên 50% so với chia sẻ truyền thống. §III-A, Hình 4 cho thấy phần SM cần giữ để đạt mục tiêu minh họa 1 ms dao động từ 1% đến 80% theo ngữ cảnh TB. §IV viết "At each decision period t, an SM allocation … is selected." Cấu hình camera không có trong quyết định đó.

R15-019 của Yet và cộng sự (AI-F, bản arXiv v1) dùng Jetson, ba nút RAN-edge GH200 chạy OAI và Aerial low O-DU, và H100 của AWS [15]. Quan sát camera robot được phát lại cho Qwen2.5-VL qua vLLM. Phân vùng MIG và nhịp phát lại cố định. Có tới 20 client suy luận khi downlink bão hòa. Chỉ số là Hit@L, TTFT, bộ nhớ và các proxy sức khỏe thời gian RAN. §IV-C, Bảng V báo tỷ lệ U-plane đúng giờ trung vị 99,984% cả khi không có và khi có 20 client. Bảng IV báo 3B-AWQ ở edge có E2E 391 ± 29 ms và Hit@0,5 bằng 98,3% trên 903 yêu cầu. Bài không có chỉ số độ chính xác VQA và không có phân bố trễ hạn giải mã UL theo slot. §VI viết "Future work should test additional traces/WAN routes and add admission control that bounds per-slice queueing."

Hai công trình gần đây mở rộng trực tiếp ranh giới câu hỏi. Adaptive Swin (AI-T) cho UE 5G thay đổi dữ liệu tải lên (ảnh gốc hoặc activation trung gian) tới một nút GH200 chạy chung Aerial RAN và phát hiện vật thể với phân vùng MIG cố định [16]. Phép đo phát lại 20 s ở §V ghi nhận thời gian đầu cuối, năng lượng UE và quyền riêng tư, còn §VI để ngỏ việc tự động chọn điểm cắt. Công trình này xác nhận phát hiện vật thể trực tiếp trên nút AI-RAN với tải thị giác từ cùng cell nhưng dùng MIG cách ly cố định và không có quyết định chung giữa lưu lượng UL và phần GPU PHY dưới ràng buộc đuôi L1. Deadline-Driven Hierarchical (AI-T) mô hình hóa tường minh yêu cầu AI đi qua DU, CU-UP và AI song song với yêu cầu chỉ RAN, lập lịch đặt vị trí và phục vụ GPU/CPU trong mô phỏng sáu nút có deadline RAN và hoàn tất AI (§§II, IV) [17]. Tuy nhiên, tải phát sinh và nhu cầu compute của từng yêu cầu vẫn là đầu vào cho trước, chưa khép kín vòng bitrate camera, MCS/TBS, giải mã và chất lượng. Các công trình lân cận khác giới hạn từng mảnh riêng lẻ. Weaver nhắm co-tenant là huấn luyện foundation model [18] (chưa kiểm được toàn văn). The Interplay of AI-and-RAN cấp dung lượng MIG mô hình hóa của A100 bằng học tăng cường [19]. Shah và cộng sự tối ưu nhu cầu compute dự báo của O-RAN và AI với MIG trong bộ điều phối chạy theo trace [20]. Keshtiarast và cộng sự điều chỉnh chung MCS, phần băng thông và các tham số vô tuyến trong downlink mô phỏng, không đồng lập lịch baseband trên GPU (§§II–IV) [21].

##### Nhánh 2. Chia compute cho vRAN và giải mã LDPC

Concordia (AI-F) chạy Intel FlexRAN trên Xeon với dạng sóng phát lại và các tác vụ best-effort trên CPU [11]. Bộ lập lịch chạy mỗi 20 μs với dự báo WCET theo phân vị. §6, Hình 8 và §9 báo thu hồi trên 70% CPU ở tải cell thấp với độ tin cậy 99,999%. Ở tải rất cao, mức thu hồi giảm về 0% với 20 MHz và 38% với 100 MHz. §7 viết "The focus of this paper has been on vRAN deployments that fully rely on CPUs for signal processing." Nuberu (AI-F) sửa srsRAN trên Xeon sáu nhân, chặn grant UL theo khả năng compute và dự báo phản hồi HARQ [22]. §5.4 đạt khoảng 95% hiệu suất phổ lý thuyết với compute thấp hơn khoảng 80%. §2 viết "we focus on frequency division duplex."

CloudRIC (AI-F) đo LDPC trên V100 và Xeon theo MCS, SNR và số RB, với lưu lượng từ trace nhà mạng [23]. Nguyên mẫu DPDK BBDev định tuyến TB tới CPU hoặc accelerator dùng chung, và chặn grant trong TTI khi compute nghẽn. §6.1 dùng 150 UE giả lập trên 30 DU 100 MHz. Tóm tắt và §§6–8 báo hiệu quả năng lượng và chi phí trung bình gấp 3 và 15 lần với độ tin cậy 99,999% trong các kịch bản dày đặc đã đánh giá. §4 định nghĩa phạm vi bảo vệ là "processing the DUs workload within a predefined deadline." Dữ liệu V100 công bố theo CC BY 4.0 [24] (theo metadata DataCite, chưa truy cập được tệp thô).

DecodeX (AI-F) đo LDPC trên CPU AVX512, ACC100, Aerial H200, RTX 3090/6000 Ada và Jetson [25]. Hình 4(a) báo thời gian kernel GPU thấp hơn tới 20 lần khi giải mã song song so với tuần tự. Hình 3 và §4 cho thấy các bản GPU đã thử ít nhạy với SNR so với CPU. Six Times to Spare đo batching và đường truyền dữ liệu của bộ giải mã [26]. OCUDU CUDA đo PUSCH thật trên GB10 và để ngỏ việc tích hợp AI [27]. Pull request Duranta #664 báo 133–255 μs trên GB10 so với 744–1476 μs trên CPU cho nhánh giải mã GPU của một fork OAI [28]. Nhánh này cho thấy điều khiển grant theo compute đã có (Nuberu, CloudRIC). Mục tiêu của các hệ thống đó là thông lượng, độ tin cậy và năng lượng radio. Chất lượng của ứng dụng co-tenant nằm ngoài phạm vi.

##### Nhánh 3. Hệ thống video ở edge có biết RAN

Khảo sát của đề tài tìm thấy bốn hệ thống mô hình hóa ràng buộc cả radio lẫn GPU giữa nhiều người dùng và chạy trên RAN thật với GPU thật, trong đó ba hệ thống thuộc phạm vi phân tích trực tiếp của đề tài là SMEC [2], ARMA [29] và Pendulum [3]. Chỉ SMEC và ARMA điều độ trực tiếp cả uplink lẫn GPU (khảo sát của đề tài). SMEC (AI-T) dùng RAN thật với GPU edge dùng chung và lập lịch theo deadline của từng yêu cầu [2]. Lớp PHY chạy trên máy chủ RAN riêng. AR tải động đạt 91,2% đúng SLO, so với 60,4% của Tutti (§7.3). Mọi chữ "accuracy" trong SMEC chỉ độ chính xác ước lượng, chỉ số kết quả là tỷ lệ đạt SLO (đối chiếu PDF trong khảo sát của đề tài). ARMA (AI-T) chia ngân sách trễ giữa RAN và GPU và chia sẻ nhu cầu RB và GPU qua giao diện E2 (§§4–7) [29]. Với bốn UE qua không trung, khảo sát của đề tài ghi nhận ARMA đạt 97,2% đúng SLO, độ chính xác đuôi 0,68 so với 0,63 của DC và 0,56 của Tutti (§8.2.1, Hình 15–17). Chỉ số chất lượng của ARMA là IoU so với khung gần nhất tại thời điểm kết quả hoàn tất (hồ sơ §1), khác với $Q_i$ của SameCell chấm theo khung gốc và tính 0 khi quá hạn. ARMA giả định edge dành riêng với độ trễ suy luận cố định theo model. §9.1 viết "We leave ARMA's latency model extension for VLMs as future work."

Pendulum (AI-T) chọn chung bitrate và độ phức tạp CNN [3]. Trên BDD với cảnh thay đổi nhanh, Pendulum đạt mIoU 0,71 so với 0,49 của DDS và 0,48 của EAAR với D6 (§VII-A). Pendulum dùng GPU dành riêng và để ngỏ nhiễu nền trên GPU. Tr. 9 viết "We leave precise inference latency modeling and control in such scenarios to future work", chỉ các ca có tác vụ nền tranh GPU.

Qian và cộng sự chọn tốc độ offload, PRB uplink và suy luận nhiều DNN để đạt yêu cầu độ trễ và độ chính xác [30] (chưa kiểm được toàn văn). Phần đọc được đặt việc chia GPU ở máy chủ suy luận edge. Việc giải mã L1 trên cùng GPU và deadline đuôi của nó chưa kiểm được. AoRA mô tả dịch vụ đóng container chạy trên trạm gốc có GPU hoặc NPU, dùng compute còn dư [31] (chưa kiểm được toàn văn). Tóm tắt báo độ trễ truyền thấp hơn trên 30% so với MEC và 70% so với cloud. Thiết kế phân vùng, thang thời gian, tải và chỉ số chất lượng tác vụ chưa kiểm được. Serra và cộng sự gửi tracklet camera qua Open RAN và hợp nhất ở edge, không có so sánh thời gian PHY co-tenant và không điều khiển bitrate camera [32]. Shin và cộng sự chọn chạy VLM tại robot hay ở xa dựa trên tín hiệu truyền của 5G riêng và hàng đợi máy chủ [33]. MoS thích nghi phương thức cho video LLM trực tuyến khi mạng thay đổi [34] (chưa kiểm được toàn văn).

##### Nhánh 4. Chia GPU cho nhiều luồng video

RAVAS (AI-T) chọn chung model, độ phân giải, tốc độ khung và phần GPU theo không gian, dựa trên profile có tính can nhiễu (§§3–5) [35]. JSAS-MTMGS (AI-T) chọn chung tần suất lấy khung, điểm chia model, kích thước batch và phần GPU theo không gian (§§III–VI) [36]. Hai công trình này không có RAN. Chúng là đối chứng bắt buộc cho phạm vi dự phòng của đề tài (Nội dung I, nhánh dự phòng), vì phạm vi đó bỏ L1 và chỉ còn tranh chấp giữa các tác vụ suy luận.

##### Bảng so sánh các công trình gần nhất

Bảng dưới đây đối chiếu theo các tiêu chí của RQ. "Có" nghĩa là công trình làm và đánh giá tiêu chí đó. "Một phần" nghĩa là có một phần hoặc có ở dạng cố định. "Không" nghĩa là tiêu chí nằm ngoài phần đã đọc. "?" nghĩa là chưa kiểm được. Chi tiết ở Phụ lục A.

| Công trình | Điều khiển uplink hoặc camera | Chia GPU theo thời gian | L1 và AI trên cùng GPU | Ràng buộc đuôi L1 | Chất lượng tác vụ đúng hạn | Tải AI nội sinh từ grant trên GPU chia sẻ | Nền tảng |
|---|---|---|---|---|---|---|---|
| Beaver [7] | Không | Có (theo slot) | Có | Có | Không (tokens/s) | Không | H200, test vector và trace |
| Eunoia [8] | Không | Có (theo slot) | Có | Có (p99) | Không (TTFA) | Không | GH200, 4 UE thật và giả lập |
| ScaleRAN [9] | Không | Có (theo slot) | Có | Có | Không | Không | GB10, grant sinh |
| YinYangRAN [10] | Không | Có (theo chu kỳ quyết định) | Có | Một phần (độ tin cậy) | Không (thông lượng ML) | Không | A100, trace thật |
| R15-019 [15] | Không | Không (MIG cố định) | Một phần (cách ly) | Một phần (proxy) | Không (Hit@L) | Một phần (phát lại, MIG cách ly) | GH200, 5G SA |
| Adaptive Swin [16] | Một phần (điểm cắt) | Không (MIG cố định) | Một phần (cách ly) | Không | Không | Một phần (UL thị giác, MIG cách ly) | GH200, 5G |
| Deadline-Driven Hierarchical [17] | Không (tải cho trước) | Có (mô phỏng đặt và phục vụ) | Một phần (mô phỏng) | Một phần (deadline RAN mô phỏng) | Không (tỷ lệ hoàn tất) | Một phần (mô phỏng đi qua DU–AI) | Mô phỏng 6 nút |
| CloudRIC [23] | Một phần (chặn grant) | Có (định tuyến TB) | Không | Có | Không | Không | V100, DPDK |
| Nuberu [22] | Một phần (chặn grant) | Một phần (CPU) | Không | Có | Không | Không | srsRAN, CPU |
| Concordia [11] | Không | Một phần (CPU) | Không | Có | Không | Không | FlexRAN, CPU |
| SMEC [2] | Có (UL và GPU) | Có (lập lịch theo deadline) | Không | Không | Không (chỉ SLO) | Không (PHY chạy máy riêng) | RAN thật |
| ARMA [29] | Có (UL và GPU) | Có (chia ngân sách trễ) | Không | Không | Một phần (IoU theo khung gần nhất) | Không (PHY chạy máy riêng) | RAN thật |
| Pendulum [3] | Một phần (bitrate, CNN) | Không (GPU riêng) | Không | Không | Có | Không (GPU riêng, PHY tách biệt) | RAN thật |
| Qian [30] (chưa kiểm được toàn văn) | Một phần (tóm tắt, xem trước) | Một phần (tóm tắt, xem trước) | ? | ? | ? (tóm tắt nêu ràng buộc trễ và độ chính xác) | ? | ? |
| AoRA [31] (chưa kiểm được toàn văn) | ? | Một phần (compute dư theo tóm tắt) | ? | ? | ? | ? | Trạm gốc |
| RAVAS [35] | Có (cấu hình video) | Có (phần GPU theo không gian) | Không | Không | Một phần (chất lượng, trễ, không RAN) | Không (không có RAN) | Máy chủ biên, không RAN |
| JSAS-MTMGS [36] | Có (lấy khung, chia model) | Có (batch và phần GPU) | Không | Không | Một phần (độ chính xác và SLO tách riêng) | Không (không có RAN) | Máy chủ biên, không RAN |
| SameCell (của chúng tôi) | Có | Có (theo slot) | Có (proxy) | Có (proxy 1,5 ms) | Có | Có, đo trước khi dùng | L4, proxy L1 |

Bảng cho thấy hai cụm tách nhau. Cụm AI-RAN chia GPU động và giữ đuôi L1 (Beaver, Eunoia và ScaleRAN theo slot, còn YinYangRAN theo chu kỳ quyết định có tính chi phí cấu hình lại), nhưng coi tải AI là đầu vào cho trước và không đo chất lượng tác vụ. Hai công trình Adaptive Swin và Deadline-Driven Hierarchical tiến gần hơn nhưng dùng MIG cố định hoặc giữ tải và nhu cầu compute cho trước trong mô phỏng. Cụm video ở edge giải quyết từng phần khác nhau. SMEC và ARMA điều độ trực tiếp tài nguyên uplink và hàng đợi hoặc ngân sách GPU, còn Pendulum chọn chung bitrate và độ phức tạp CNN trên GPU dành riêng, nhưng không hệ thống nào chia GPU với L1. Ô "?" của Qian và AoRA là điểm yếu của bảng và được ghi trong rủi ro ở B2.7.

#### B1.3. Khoảng trống và phạm vi phát biểu

Bảng khảo sát gộp của đề tài có 211 công trình và nguồn, trong đó 108 bài thuộc bài toán lõi (cột C1 khác `na` và `nr`). Chúng tôi đếm lại các số dưới đây trực tiếp từ bảng khảo sát gộp của đề tài. Ô trống chỉ có nghĩa là chưa thấy trong các nguồn đã kiểm.

| Tiêu chí (cột của bảng khảo sát) | Số đếm | Cách đọc |
|---|---|---|
| Bài lõi có mã AI-RAN-GPU-share (I2) | 7/108 | Beaver, Eunoia, ScaleRAN, YinYangRAN, R15-019 và hai bài điều phối theo mô hình hoặc trace (Proactive [20] và một bài đặt mô hình ngẫu nhiên trong khảo sát của đề tài). |
| Trong 7 bài đó, có chỉ số chất lượng tác vụ (C10) | 0/7 | Cả 7 bài ghi C10 = none. Chỉ số là thời gian, thông lượng hoặc hit rate. |
| Trong 7 bài đó, mô hình ràng buộc radio-và-compute giữa người dùng (C6) | 0/7 | Cả 7 bài ghi compute-only. |
| Giao mã phân vùng GPU (C3 `GPU-partition`) và mô hình hóa uplink (C4 `UL-radio`) | 1/108 (0 động) | Giao mã gồm 1 bài là R15-019 với MIG cấu hình cố định trong thí nghiệm. Số bài lõi đã đối chiếu có quyết định phân vùng GPU động cùng mô hình hóa uplink là 0. |
| Bài lõi có ràng buộc radio-và-compute (C6) | 13/108 | Không bài nào trong số này có mã AI-RAN-GPU-share. |
| Bài lõi so với EDF hoặc bỏ job quá hạn (C15) | 3/108 | Luật mạnh nhất mà nhóm đã đo ở E2 gần như vắng trong các đối chứng. |
| Bài lõi báo oracle hoặc cận trên (C16) | 17/108 | Phần lớn bài không cho biết dư địa còn lại. |
| Ô phát hiện vật thể × AI-RAN-GPU-share | 1 theo mã (0 đồng chạy trong bảng gộp) | Trong bảng gộp có 1 hàng theo mã là ScaleRAN nhưng hồ sơ §2 ghi YOLOv4 chỉ ở profile chạy riêng, nên số bài đồng chạy detector trong bảng gộp là 0. Lượt tìm bổ sung ngày 12/12/2026 ghi nhận Adaptive Swin [16] chạy phát hiện vật thể trên nút AI-RAN với MIG cố định, nên khoảng trống thu hẹp về chia GPU động kèm tải AI nội sinh và ràng buộc đuôi L1. |
| Ô AR-XR × AI-RAN-GPU-share | 0 | Khảo sát của đề tài, bảng chéo C1 × I2. |
| Ô VLM × AI-RAN-GPU-share | 1 | R15-019, MIG cố định, không đo chất lượng VQA. |

Các bài gần nhất tự ghi phạm vi của mình. ScaleRAN §VII hướng việc tương lai về "managing other resources, such as device memory" [9]. Beaver §8 ghi "coordinating multiple ML co-tenants" là việc tương lai [7]. YinYangRAN §IV chọn phần SM ở mỗi chu kỳ quyết định và không có cấu hình camera trong quyết định [10]. CloudRIC §4 giới hạn phạm vi bảo vệ ở "processing the DUs workload within a predefined deadline" [23]. Ở phía video, Pendulum (tr. 9) để ngỏ việc mô hình hóa và điều khiển độ trễ suy luận khi GPU có tác vụ nền [3].

Lượt tìm bài gần đây ngày 12/12/2026 có 27 truy vấn đánh số ở checkpoint 3 của nhật ký tìm kiếm. Các truy vấn thực hiện 110 lượt sàng và 42 lượt giữ (tính theo lượt, gồm trùng lặp giữa các truy vấn). 14 truy vấn trả 0 kết quả. Trong đó 7 truy vấn gặp lỗi công cụ (HTTP 429, CAPTCHA hoặc thời gian chờ của Google Scholar), 6 truy vấn gặp API DBLP trả rỗng, và 1 truy vấn arXiv rỗng thật. Lượt tìm bổ sung được Adaptive Swin [16], Deadline-Driven Hierarchical [17], Qian và cộng sự [30] (chưa kiểm được toàn văn), Shah và cộng sự [20], Shin và cộng sự [33], Interplay [19], Serra và cộng sự [32], Keshtiarast và cộng sự [21], OCUDU CUDA [27], Six Times to Spare [26], Weaver [18] (chưa kiểm được toàn văn) và MoS [34] (chưa kiểm được toàn văn). Hồ sơ §3 kết luận rằng chưa thấy trong các nguồn đã kiểm (tính đến 12/12/2026) một nghiên cứu vừa điều khiển chung uplink của camera và phần GPU dùng chung động giữa PHY và suy luận, vừa đánh giá cả ràng buộc đuôi L1 uplink lẫn chất lượng suy luận đúng hạn. Độ mạnh của nhận định này bị giới hạn bởi phạm vi tìm kiếm nói trên, gồm AoRA chỉ đọc được tóm tắt, Qian và cộng sự chưa có toàn văn, và 13 truy vấn trả rỗng do lỗi công cụ hoặc API.

Đề tài bỏ bốn giả định của các bài gần nhất. Giả định thứ nhất là tải AI cho trước, không phát sinh nội sinh từ các grant của cell trên cùng GPU dùng chung với L1 (Beaver, Eunoia, ScaleRAN, YinYangRAN). SameCell coi tải AI là hệ quả của chính lưu lượng camera trên cùng GPU và đo tương quan trước khi dùng. Giả định thứ hai là cấu hình camera nằm ngoài không gian hành động (ScaleRAN, YinYangRAN) hoặc phân vùng GPU giữ MIG cố định (R15-019, Adaptive Swin). SameCell đưa bitrate, detector và phần GPU động vào biến quyết định. Giả định thứ ba là chỉ số AI chỉ đo thông lượng hoặc thời gian (tokens/s, TTFA, thông lượng ML). SameCell đo mIoU đúng hạn của camera kém nhất. Giả định thứ tư thuộc phía video. Pendulum và ARMA giả định GPU dành riêng với thời gian suy luận cố định (SMEC tách PHY sang máy chủ RAN riêng). SameCell cho GPU dùng chung trực tiếp với proxy L1.

Định vị là GẦN với từng thành phần và CHƯA THẤY trong các nguồn đã kiểm với tổ hợp. Bảo vệ L1 co giãn theo slot đã có ở Beaver, Eunoia và ScaleRAN. Chọn chung bitrate và model đã có ở Pendulum. Chặn grant theo compute đã có ở Nuberu và CloudRIC. Chọn chung cấu hình video và phần GPU theo can nhiễu đã có ở RAVAS và JSAS-MTMGS. Phát hiện vật thể trên nút AI-RAN với MIG cố định đã có ở Adaptive Swin. Tổ hợp gồm chia GPU động (thay cho MIG cố định), tải nội sinh từ cùng cell, ràng buộc đuôi L1 và chất lượng đúng hạn chưa thấy trong các nguồn đã kiểm. Mức định vị có thể đổi sau khi đọc toàn văn AoRA và Qian (B2.7).

Phạm vi phát biểu có hai giới hạn bắt buộc. Giới hạn thứ nhất là độ trung thực của L1. Hướng dẫn cài đặt Aerial ACAR 26-2 chỉ liệt kê các nền tảng gNB "NVIDIA MGX ARC Pro with CX8 NIC", "SMC Grace Hopper MGX Serve with BF3 NIC" và "NVIDIA DGX Spark", cùng cấu hình Capgemini L2+ [14]. Diễn đàn NVIDIA trả lời rằng "L4 is not supported in ACAR 25-2" và nêu hỗ trợ từ bản 26-1 cho cấu hình ARC-Compact [37]. Một máy ảo GCP G2 có L4 đứng riêng nằm ngoài các danh sách đã mở (hồ sơ §6). L4 không có trong danh sách GPU hỗ trợ MIG [13]. Trên một L4, đề tài chỉ dựng được proxy L1. Proxy là bộ giải mã LDPC CUDA độc lập theo hướng dẫn của Sionna Research Kit [38], phát lại grant có hình dạng NR. Do tái cấu hình MPS tốn trung vị 0,266 s trên A100 đến 0,564 s theo phép đo của Beaver Phụ lục C (hồ sơ §4), MPS ở chế độ phân vùng tĩnh chỉ dùng cho đối chứng tĩnh B1 [39], còn cơ chế bảo vệ slot co giãn của SameCell chỉ dùng các CUDA Green Contexts tạo sẵn [40]. Mọi kết luận về L1 trong đề tài là kết luận trên proxy với deadline proxy 1,5 ms. Đề tài không đưa ra kết luận về L1 sản xuất.

Giới hạn thứ hai là rủi ro tiền đề về tương quan, và đề tài không làm nhẹ rủi ro này. Tăng bitrate ở cùng tốc độ khung và cùng detector một tầng chỉ tăng số byte phải giải mã. Số lần suy luận không tăng theo (hồ sơ §1). Vì vậy sự ghép tải mạnh phụ thuộc vào cơ chế biến thiên tải suy luận theo cảnh (chẳng hạn kích hoạt tầng xử lý thứ hai theo sự kiện hoặc lọc khung chuyển động) và có thể bị suy yếu bởi độ trễ hàng đợi, nhịp keyframe hay lưu lượng nền. TR 22.867 §5.14.5 cho một ví dụ phía bitrate, từ 3 Mbit/s lên 5 Mbit/s khi có hoạt động [1]. Phía công việc suy luận chưa có số đo. Cổng P3 (Ghép tải) ở Nội dung I đo trực tiếp điều này theo luật ba trạng thái và dừng phát biểu về tương quan nếu điều kiện không đạt.

#### B1.4. Câu hỏi nghiên cứu

Trước hết, chúng tôi định nghĩa các thuật ngữ và ký hiệu dùng trong toàn bản. Mỗi khái niệm chỉ có một tên.

| Thuật ngữ hoặc ký hiệu | Định nghĩa |
|---|---|
| Camera | Một UE gửi video lên uplink của cell. Chỉ số $i \in \{1,\dots,N\}$. |
| L1 | Phần xử lý lớp vật lý uplink chạy trên GPU của trạm (chữ đứng, phân biệt với biến thời gian $T^{L1}_t$). Trong đề tài, L1 là proxy L1. |
| Proxy L1 | Bộ giải mã LDPC CUDA độc lập phát lại grant có hình dạng NR trên L4. Proxy không gồm ước lượng kênh, fronthaul và lập lịch thời gian thực. |
| Slot | Đơn vị thời gian radio dài $\tau = 0{,}5$ ms ở numerology $\mu=1$. Chỉ số $t$. |
| Grant | Cấp phát PUSCH cho một UE trong một slot, gồm số PRB, chỉ số điều chế và mã hóa $\mathrm{MCS}_{i,t}$ của camera $i$ tại slot $t$, TBS, số lớp và số code block. |
| Thời gian L1, $T^{L1}_t$ | Thời gian hoàn tất L1 của slot $t$ tính từ lúc phát slot (ms). Trong phép tính tĩnh trên giấy ở Phụ lục B.3 viết gọn là $T^{L1}$. |
| Deadline L1, $D_{L1}$ | 1,5 ms tính từ lúc phát slot tới lúc xong phần L1 được chỉ định. |
| Tỷ lệ trễ hạn L1, $M$ | Số slot mang tải có $T^{L1}_t > D_{L1}$ chia cho số slot mang tải đã phát $|S|$. Ngưỡng $\epsilon = 0{,}1\%$. Báo kèm tỷ lệ trễ theo thời gian thực để tránh làm loãng mẫu số nếu chia nhỏ grant. |
| Deadline ứng dụng, $D_{app}$ | 100 ms tính từ lúc chụp khung tới lúc có kết quả phát hiện. |
| mIoU đúng hạn, $Q_i$ | Trung bình trên mọi khung có nhãn của camera $i$ của điểm IoU nếu kết quả hoàn tất với $R_f \le D_{app}$, và 0 nếu trễ hạn, bị bỏ hoặc bị từ chối. |
| mIoU đúng hạn của camera kém nhất, $Q_{\min}$ | $\min_i Q_i$. Đây là chỉ số chính. $\bar{Q}$ là mIoU đúng hạn trung bình gộp mọi camera (dùng thống nhất trong toàn bản và Phụ lục B). |
| Cửa sổ đo 100 ms | Khoảng 100 ms không chồng nhau dùng để tính tải và tương quan, chỉ số $w$, gồm $N_{\mathrm{UL},w}$ slot UL (100 slot UL ở mức giả định 50% slot UL) và $f_w$ khung mỗi camera (3 khung ở 30 khung/giây). |
| $W^{L1}_w$, $W^{L1,\mathrm{bg}}_w$, $W^{AI}_w$ | Tổng công việc L1 chuẩn hóa, công việc L1 của riêng lưu lượng nền và công việc AI được phát trong cửa sổ đo 100 ms $w$ (đơn vị full-GPU-ms). Dự báo đầu kỳ GOP $g$ của tải L1 nền là $\widehat{W}^{L1,\mathrm{bg}}_g$. |
| $\rho$ | Hệ số Pearson giữa $W^{L1}_w$ và $W^{AI}_{w+\ell}$, với độ trễ $\ell$ căn theo thời gian từ grant tới khung, chọn trên dữ liệu hiệu chuẩn. |
| Chuỗi đồng pha, chuỗi lệch pha | Chuỗi đồng pha giữ L1 và AI từ cùng một dòng thời gian camera. Chuỗi lệch pha dịch pha hoặc hoán vị khối để giữ nguyên phân phối biên và hình dạng đợt, nhưng phá ghép thời gian. |
| Hỗn hợp MCS | Hỗn hợp bận MCS cao và hỗn hợp MCS thấp hoặc trộn, lấy từ trace công khai. |
| $\mathbb{1}[\cdot]$ | Hàm chỉ thị bằng 1 khi điều kiện trong ngoặc đúng và bằng 0 khi sai. |
| $\mathcal{I}_g$, $\mathcal{I}_t$ | Tập thông tin nhân quả quan sát được tại đầu kỳ GOP $g$ và tại đầu slot $t$ (grant đã phát, BSR, thời gian giải mã và phục vụ AI đã đo, các khung đã giải mã, không gồm kênh hay nội dung khung tương lai). |
| $s(m)$, $q_i(x)$ | Công việc suy luận tách riêng của detector $m$ cho một khung (full-GPU-ms/khung) và mIoU đúng hạn kỳ vọng của camera $i$ ở cấu hình $x=(r,m)$, chỉ ước lượng trên tập phát triển. |
| $\kappa_i(\mathrm{MCS}_i)$ | Thuế L1 chuẩn hóa theo slot trên mỗi Mbit/s của camera $i$ ở mức $\mathrm{MCS}_i$ (đơn vị full-GPU-ms mỗi Mbit/s mỗi slot UL). |
| $n^{\mathrm{bg}}_t$, $\hat{n}^{\mathrm{bg}}_g$ | Số PRB của lưu lượng nền tại slot $t$ và phân vị PRB lưu lượng nền dự báo tại đầu kỳ GOP $g$. |
| $\hat{b}$, $\delta_{L1}$ | Cận trên ước lượng của trễ chặn và tranh chấp bộ nhớ $b_t$ (ms) và biên an toàn thời gian cho L1 (ms). |
| $\mathrm{PRB}_{\mathrm{dư}}$, $\mathrm{GPU}^{L1}_{\mathrm{dư}}$, $C^{\mathrm{AI}}_{\mathrm{dư}}$ | Ba mẫu số tài nguyên dự báo còn dư trong Thuật toán 1 (có sàn dương $\varepsilon_0 > 0$ chặn chia 0), lần lượt theo PRB/slot UL, tải L1 chuẩn hóa mỗi slot (không thứ nguyên) và full-GPU-ms/cửa sổ đo 100 ms. |
| Quyết định nhận camera (admission) | Biến $a_{i,g}\in\{0,1\}$ cho phép hoặc tạm dừng phát luồng camera $i$ trong kỳ $g$ qua API ứng dụng camera. |
| B1, luật tĩnh tinh chỉnh | Phân vùng SM tĩnh an toàn ở tải đỉnh (MPS tĩnh), ưu tiên L1 nghiêm ngặt, AI theo EDF có bỏ job quá hạn, và cặp bitrate–detector cố định tốt nhất từ menu $\mathcal{X}$ tinh chỉnh trên tập phát triển. Trong phép tính minh họa giả định ở Phụ lục B.3, hàng tĩnh bảo vệ đỉnh giữ cấu hình chuẩn ($q=0{,}76$) để tách tác động của tốc độ thấp tĩnh B2, còn khi đo trên L4 thì B1 tối ưu trên cả $\mathcal{X}$ và B2 vẫn được báo tách riêng. |
| GPU riêng (B4) | Phương án chạy suy luận trên một GPU L4 tách biệt kèm chặng truyền mạng, dùng thêm tài nguyên thiết bị so với một L4 nên được báo riêng làm cận tham chiếu. |
| Oracle | Bộ tối ưu hậu kiểm khả thi biết trước tương lai, chọn trên cùng menu cấu hình và cùng ràng buộc (cận nới lỏng chỉ báo cáo kèm, không dùng để quyết định cổng dừng). |
| Dư địa cổng P4 và hiệu số RQ2 | Dư địa cổng P4 (cùng tài nguyên một L4) là $Q_{\min}$ của oracle khả thi trừ $\max(\text{B1}, \text{B2}, \text{B3 xoay vòng}, \text{B7}, \text{B10})$ ở cùng $M \le \epsilon$ và cùng sàn $\underline{B}_{\mathrm{UL}}$. Hiệu số đối chiếu RQ2 với GPU riêng (B4) được báo riêng kèm ngân sách thiết bị tăng thêm. |

RQ chính. Khi lưu lượng camera trên uplink của một cell vừa tạo tải giải mã L1 vừa tạo tải suy luận trên cùng một GPU, một bộ điều khiển chọn chung cấu hình camera (bitrate, detector) và phần GPU theo slot có nâng được $Q_{\min}$ so với luật tĩnh tinh chỉnh B1, trong khi giữ $M \le 0{,}1\%$ với deadline proxy 1,5 ms trên một L4, hay không?

RQ1 (hiện tượng). Trên một L4 với proxy L1, $\rho$ bằng bao nhiêu ở hai hỗn hợp MCS, với 4 và 8 camera, ở 2 và 5 Mbit/s? Lợi ích $Q_{\min}$ của chia GPU co giãn so với chia tĩnh trên chuỗi đồng pha, ký hiệu $G_{\mathrm{dp}}$, khác bao nhiêu so với lợi ích đó trên chuỗi lệch pha, ký hiệu $G_{\mathrm{lp}}$? Đối chứng là chuỗi lệch pha có cùng phân phối biên.

RQ2 (dư địa). Oracle chung cải thiện $Q_{\min}$ bao nhiêu so với luật đơn giản tốt nhất trong nhóm B1, tốc độ thấp tĩnh, admission và GPU riêng (B4), ở cùng ràng buộc $M \le \epsilon$ và cùng sàn lưu lượng nền? Điều kiện là hai hỗn hợp MCS và các mức tỷ lệ lưu lượng camera trong cell. Trong báo cáo RQ2, hiệu số quyết định cổng P4 chỉ tính trong nhóm cùng tài nguyên một L4 ($\max(\text{B1}, \text{B2}, \text{B3 xoay vòng}, \text{B7}, \text{B10})$), còn hiệu số so với GPU riêng (B4) được tách riêng kèm ngân sách thiết bị tăng thêm (thêm một GPU L4 và một chặng truyền mạng).

RQ3 (hệ thống). SameCell, chỉ dùng thông tin có tại thời điểm quyết định, đạt bao nhiêu phần dư địa của RQ2 trên dữ liệu giữ riêng? Chi phí cho lưu lượng nền (p95 chậm thêm), thời gian GPU tiêu thụ và overhead quyết định bằng bao nhiêu? Đối chứng là thang baseline ở Nội dung V. Chỉ số p95 chậm thêm của lưu lượng nền là lựa chọn thiết kế đề xuất (mở rộng từ chỉ số đối chứng nền của nhánh dự phòng ở hồ sơ §9), định nghĩa là tỷ số phân vị p95 thời gian phục vụ grant hoặc gói nền dưới SameCell chia cho mức tương ứng dưới phân bổ cố định khả thi tốt nhất ở cùng tải.

#### B1.5. Kết quả sơ bộ và quá trình hình thành hướng

Hướng này hình thành qua ba bước. Bước thứ nhất là khảo sát ngày 11/12/2026 trên 211 công trình, trong đó 108 bài lõi. Ba lane Codex mã hóa theo một codebook chung. Một lane Gemini độc lập và một review độc lập kiểm độ phủ và mã hóa. Claude đã đếm lại các số then chốt. Khảo sát nêu tám hạn chế. Ba hạn chế liên quan trực tiếp tới đề tài này. L5 là AI-RAN với workload video hoặc VLM, mức chắc chắn trung bình. L3 là deadline và chất lượng cùng lúc trên RAN thật. L8 là việc baseline EDF hoặc bỏ job quá hạn chỉ có ở 3/108 bài.

Bước thứ hai là bằng chứng cũ của nhóm trong cùng họ bài toán (kết quả phát lại và mô phỏng trước đó của nhóm). Khi chỉ đếm khung trễ, luật đơn giản đã gỡ phần lớn thiệt hại. Trên trace tín hiệu yếu, bitrate tĩnh 2 Mbit/s kèm bỏ khung cũ trễ 2,01% khung, so với 2,68% của bộ điều khiển thích nghi tốt nhất (E1). Khi hai UE dùng chung một GPU, chỉ một luật đơn giản đã gỡ 89–93% thiệt hại chéo (E2). Khi người dùng di chuyển, ở lại edge nguồn đạt SLO ở 21.600/21.600 trường hợp (E4). Bài học E5 là dư địa cần sự khác biệt giữa người dùng, tranh chấp trên trạng thái dùng chung, thông tin bị ẩn hoặc lệch thang thời gian. Đặt tham số khắc nghiệt hơn mà không có nguồn sẽ tạo ra dư địa mà người phản biện bác bỏ. Vì vậy RQ này nhắm một nguồn khó khác với deadline đơn thuần. Nguồn khó đó là ghép tải qua một GPU dùng chung với L1, nơi ứng dụng không thấy chi phí L1 và RAN không thấy chất lượng tác vụ. Chỉ số chính là chất lượng tác vụ tại deadline, chiều mà các luật deadline đơn giản hy sinh và các lượt chạy cũ chưa đo.

Bước thứ ba là chọn RQ từ ba đề xuất độc lập (tổng hợp chọn hướng nghiên cứu của đề tài). Hướng AI-RAN với GPU dùng chung nằm trong top 3 của Claude con và Gemini, và trong góc nhìn Claude khóa trước. Codex xếp hướng này thứ 4 chỉ vì khả thi, chấm 2/5. Cả ba agent cùng ghi rằng RL, LLM làm bộ điều khiển và world model chưa có lý do ở đây.

Hồ sơ D_B_SameCell sau đó đọc toàn văn chín công trình và làm một phép tính trên giấy ở hồ sơ §5. Đây là tính toán, chưa phải phép đo. Mọi số dưới đây ngoài deadline và mục tiêu chất lượng đều là giả định. Ở 3 Mbit/s mỗi camera, với 1.000 slot UL mỗi giây, một camera cần 38, 18 và 7 PRB ở MCS 4, 10 và 20. Độ chênh tài nguyên radio là 38/7 = 5,43 lần, đơn vị là PRB cho mỗi camera được lập lịch. Độ chênh này chưa cho biết công việc GPU. Với ngân sách giả định 106 PRB mỗi slot UL, ba camera ở MCS 4 và năm camera ở MCS 20 cần 149 PRB, chưa tính header, lưu lượng nền và truyền lại. Quá tải radio phải được giải quyết trước mọi so sánh GPU.

Phép tính lối thoát ở tải đỉnh cho kết quả sau (giả định, Phụ lục B). Phân vùng tĩnh bảo vệ đỉnh kèm ưu tiên L1 nghiêm ngặt chỉ xong đúng hạn 11/24 khung, mIoU đúng hạn 0,348. GPU riêng (B4) đạt 17/24 khung, 0,538. Quyết định nhận camera (admission, B3) đạt 16/24 khung, 0,507 tính gộp, nhưng camera bị loại có điểm 0. Tốc độ thấp tĩnh (B2) đạt 18/24 khung, 0,450. Ở vùng L1 chỉ chiếm 8% GPU, phân vùng tĩnh đạt 24/24 khung và không còn dư địa. Trong mô hình giả định, khoảng cách do tương quan với bộ bảo vệ co giãn là 3,96 điểm phần trăm mIoU đúng hạn trung bình (0,5938 khi độc lập so với 0,5542 khi đồng pha). Như vậy các luật đơn giản (tốc độ thấp tĩnh, admission, GPU riêng (B4)) có thể thắng ở một số vùng. Phép thử tiền đề quyết định điều đó.

Hồ sơ §4 còn chiếu tuyến tính phần SM mà L1 cần từ các phân bổ đã công bố của Beaver sang L4 58 SM. Một cell chiếm 6,21–8,87% SM của L4 tùy nguồn chiếu (giả định). Mức này nằm dưới ngưỡng 10% của cổng P2. Phía bộ nhớ, một cell với test vector tv-28 chuyển 34,4 GB/s, bằng 11,47% băng thông 300 GB/s của L4 (giả định, khối lượng chép nguyên từ H200). Phép chiếu giả định này cho thấy Gate 0 có thể dừng ngay ở tín hiệu GPU (cổng P2), trừ khi phép đo trực tiếp tranh chấp bộ nhớ và chặn trên L4 cho thấy độ trễ thêm vào p99.9 từ 0,05 ms trở lên. Các con số định lượng về chi phí L1 trên L4 trong ba đề xuất ý tưởng chưa được kiểm. Hồ sơ §4 đã loại chúng khỏi phép tính, và bản này không dùng chúng.

### B2. Mục tiêu, nội dung và kế hoạch thực hiện

#### B2.1. Mục tiêu

Mục tiêu 1 (gắn RQ1). Đo $\rho$ và cặp $G_{\mathrm{dp}}$, $G_{\mathrm{lp}}$ trên một L4 với proxy L1, kèm khoảng tin cậy theo khối trace, ở hai hỗn hợp MCS. Sản phẩm đi kèm là bộ log đồng bộ grant, L1, khung và chất lượng theo cùng đồng hồ. Khảo sát ghi rằng chưa có bộ dữ liệu công khai đồng bộ theo khung như vậy (hạn chế L7).

Mục tiêu 2 (gắn RQ2). Tính dư địa cổng P4 của bộ tối ưu hậu kiểm khả thi (oracle khả thi) so với luật đơn giản mạnh nhất cùng tài nguyên một L4 ($\max(\text{B1}, \text{B2}, \text{B3 xoay vòng}, \text{B7}, \text{B10})$) trên $Q_{\min}$ ở cùng ràng buộc $M \le 0{,}1\%$ và cùng sàn $\underline{B}_{\mathrm{UL}}$, đồng thời báo tách riêng hiệu số so với GPU riêng (B4) kèm ngân sách thiết bị tăng thêm.

Mục tiêu 3 (gắn RQ3). Chúng tôi xây dựng SameCell và đánh giá trên dữ liệu giữ riêng. SameCell đạt mục tiêu nếu nâng $Q_{\min}$ ít nhất 0,03 so với luật đơn giản mạnh nhất cùng tài nguyên $\max(\text{B1}, \text{B2}, \text{B3 xoay vòng}, \text{B7}, \text{B10})$ (gồm cả B1 của RQ chính), với cận dưới khoảng tin cậy ghép cặp 95% lớn hơn 0, $M \le 0{,}1\%$ và bằng chứng đuôi một phía nhất quán. Kết quả kèm phần dư địa đạt được, overhead quyết định và chi phí cho lưu lượng nền.

Mục tiêu 4 (điều kiện). Nếu cổng P1 ở Nội dung I không qua, đề tài hoàn thành câu hỏi dự phòng với cùng ngưỡng 0,03 và cùng giao thức xác nhận.

#### B2.2. Đối tượng và phạm vi

Đối tượng là một cell NR TDD ở numerology 1, slot 0,5 ms, với 50% slot dành cho uplink (giả định của hồ sơ). $N$ camera (4 và 8, thêm 12 làm độ nhạy) gửi video 30 khung/giây với bitrate thuộc {2, 3, 5, 8} Mbit/s. Các UE khác tạo lưu lượng nền uplink. Một GPU L4 tại trạm chạy proxy L1 và detector YOLOX-tiny hoặc YOLOX-s. Tác vụ phụ trả lời câu hỏi bằng Qwen2.5-VL-3B với deadline 1 s là phần tùy chọn ngoài đường găng, chỉ dùng làm độ nhạy sau phần phát hiện vật thể nếu còn dư ngân sách.

Bảng dưới ghi ai sở hữu gì và phần nào không được sửa.

| Thực thể | Sở hữu | SameCell được đổi | Không được sửa |
|---|---|---|---|
| Nhà vận hành AI-RAN | GPU tại trạm, proxy L1, runtime suy luận | Phân vùng GPU theo slot (CUDA Green Contexts tạo sẵn), thứ tự job AI, chặn khởi chạy kernel AI | Kernel L1. Proxy giữ cố định, không viết lại PTX như Beaver §4.3 |
| Bộ lập lịch MAC của vendor | Grant PUSCH | Không | Thuật toán lập lịch. SameCell chỉ đọc grant |
| Tenant camera | Bộ mã hóa video của ứng dụng | Bitrate và tạm dừng phát luồng ($a_{i,g}=0$) qua API ứng dụng camera | Firmware UE và modem |
| Runtime edge | Detector và hàng đợi | Chọn detector, gửi lệnh quyết định nhận camera (admission) tới API ứng dụng camera | Trọng số model |
| UE khác | Lưu lượng nền | Không | Mọi thứ. Chỉ đo ảnh hưởng |

Tín hiệu đi qua các giao diện sau.

| Tín hiệu | Nơi sinh | Giao diện | SameCell dùng |
|---|---|---|---|
| Grant PUSCH (PRB, MCS, TBS, số lớp) | MAC của gNB | Nội bộ gNB. OAI có các trường này trong cấu trúc `NR_sched_pusch` [41] | Có, đọc cục bộ trên cùng máy |
| BSR | UE gửi gNB | Báo cáo bộ đệm ở lớp MAC, được SMEC sử dụng để theo dõi tải uplink [2] | Gián tiếp, qua grant |
| DSR | UE gửi gNB | MAC CE trong 3GPP TS 38.321 Rel-19 V19.2.0 §5.4.9 và §6.1.3.72 (khảo sát tiêu chuẩn của đề tài, không thuộc danh mục trích dẫn trực tiếp) | Không bắt buộc |
| PDU set, PSDB | Lõi 5G | 3GPP TS 23.501 Rel-19 V19.5.0 §5.7.7 (khảo sát tiêu chuẩn của đề tài, không thuộc danh mục trích dẫn trực tiếp) | Không dùng |
| E2/KPM | gNB gửi RIC | O-RAN. ARMA dùng E2 để chia sẻ nhu cầu RB và GPU [29] | Chỉ cần khi bộ điều khiển tách khỏi DU |
| Thời gian giải mã, CRC | Proxy L1 | Nội bộ | Có |
| Thời gian phục vụ AI, hàng đợi | Runtime edge | Nội bộ | Có |
| IoU so với nhãn | Bộ chấm | Ngoài hệ thống | Không dùng trực tuyến. Chỉ dùng đường cong chất lượng $q_i(x)$ ước lượng trên tập phát triển (không đọc nhãn tập giữ riêng) |

Chúng tôi phát biểu bài toán như sau.

$$\max_{\{x_{i,g}\},\,\{a_{i,g}\},\,\{p_t\}} \ Q_{\min}=\min_{i} Q_i, \qquad Q_i=\frac{1}{|F_i|}\sum_{f\in F_i}\mathrm{IoU}_f\big(x_{i,g(f)}\big)\,\mathbb{1}\big[a_{i,g(f)}=1,\ R_f\le D_{app}\big]$$

Biến quyết định gồm ba nhóm. $x_{i,g}=(r_{i,g},m_{i,g})\in\mathcal{X}$ là bitrate $r$ và detector $m$ của camera $i$ trong kỳ quyết định $g$. Kỳ quyết định là một GOP, độ dài chốt trên dữ liệu hiệu chuẩn. $\mathcal{X}$ là lưới hai chiều hữu hạn {2, 3, 5, 8} Mbit/s × {YOLOX-tiny, YOLOX-s}. $a_{i,g}\in\{0,1\}$ là quyết định nhận camera (admission) của camera $i$ trong kỳ $g$. Khi $a_{i,g}=0$, SameCell gửi lệnh tạm dừng phát tới ứng dụng camera qua API ứng dụng, nên camera ngừng tạo gói uplink trong kỳ $g$ và giải phóng PRB mà không can thiệp MAC hay firmware UE. $p_t\in\mathcal{P}$ là phần GPU giữ cho L1 trong slot $t$, chọn từ thang $\mathcal{P}$ các phân vùng tạo trước. Trong mục tiêu, $\mathbb{1}[\cdot]$ là hàm chỉ thị bằng 1 khi điều kiện bên trong đúng và 0 khi sai. $F_i$ là mọi khung có nhãn của camera $i$, kể cả khung bị bỏ hoặc bị từ chối. $g(f)$ là kỳ chứa khung $f$. $\mathrm{IoU}_f$ là điểm khớp một-một có xét lớp giữa kết quả và nhãn, với hộp nhãn không khớp tính 0. Đúng hạn được định nghĩa thống nhất là $R_f \le D_{app}$ ở mọi nơi. Với khung trống (khung có nhãn không chứa vật thể mục tiêu), quy ước cố định cho mọi nhánh là tính 1 khi dự đoán cũng rỗng và $R_f \le D_{app}$, tính 0 khi có dự đoán sai dương hoặc trễ hạn, đồng thời báo tách riêng điểm trên tập khung có ít nhất một hộp nhãn. Camera không có khung có nhãn nào trong một cửa sổ đo 100 ms được loại khỏi phép lấy $\min_i$ của cửa sổ đó và ghi rõ số camera hợp lệ. $R_f$ là thời gian từ lúc chụp tới lúc có kết quả, gồm truyền uplink, L1, chuyển tiếp, hàng đợi AI và phục vụ trên phần $1-p_t$. Hàng đợi AI dùng EDF có bỏ job quá hạn cho SameCell và các nhánh có ưu tiên theo hạn (từ B1 trở đi), còn B0 giữ FIFO không bảo vệ làm mốc mặc định (hồ sơ §7) và các đối chứng có cơ chế lập lịch riêng giữ đúng cơ chế của bài gốc.

Ràng buộc gồm năm nhóm.

$$\text{(R1)}\quad M=\frac{\big|\{t\in S:\ T^{L1}_t>D_{L1}\}\big|}{|S|}\le\epsilon$$

$$\text{(R2)}\quad \sum_{i} a_{i,g}\,n_i\big(r_{i,g},\widehat{\mathrm{MCS}}_{i,g}\big)+\hat{n}^{\mathrm{bg}}_g\le N_{PRB}\quad \text{tại đầu kỳ } g$$

$$\text{(R3)}\quad B^{\mathrm{bg}}_g\ge \underline{B}_{\mathrm{UL}}$$

$$\text{(R4)}\quad T^{L1}_t=l_0+\tau\,\frac{u_t}{p_t}+b_t\quad (u_t>0,\ t\in S),\qquad p_t\in\mathcal{P}\subset(0,1],\ p_t\ge u_t,\ D_{L1}-l_0-b_t>0$$

$$\text{(R5)}\quad x_{i,g},\,a_{i,g}\ \text{chỉ phụ thuộc}\ \mathcal{I}_g,\qquad p_t\ \text{chỉ phụ thuộc}\ \mathcal{I}_t$$

Trong (R1), $S$ là tập slot mang tải đã phát, $T^{L1}_t$ là thời gian hoàn tất L1 của slot $t$ tính từ lúc phát slot, $D_{L1}=1{,}5$ ms và $\epsilon=0{,}1\%$. Trong (R2), ràng buộc được viết theo dự báo phân vị đầu kỳ GOP $g$ để nhất quán với tính nhân quả (R5). $n_i(r,\mathrm{MCS})$ là số PRB nhỏ nhất để TBS đạt $1.000\,r$ bit mỗi slot UL theo cách tính lượng tử hóa của TS 38.214 §5.1.3.2 [42], $\widehat{\mathrm{MCS}}_{i,g}$ là phân vị MCS bảo thủ của camera $i$ dự báo từ $\mathcal{I}_g$, $\hat{n}^{\mathrm{bg}}_g$ là phân vị số PRB lưu lượng nền dự báo ở đầu kỳ $g$, và $N_{PRB}$ là ngân sách PRB uplink đã khóa trước. Khi thực thi từng slot, bộ lập lịch MAC của vendor vẫn cấp phát theo $\mathrm{MCS}_{i,t}$ và $n^{\mathrm{bg}}_t$ thực tế. Oracle bỏ ràng buộc nhân quả (R5) nên kiểm (R2) trực tiếp theo $\mathrm{MCS}_{i,t}$ và $n^{\mathrm{bg}}_t$ thực tế. Trong (R3), $B^{\mathrm{bg}}_g$ là thông lượng uplink của các UE nền vô tuyến trong kỳ $g$, còn $\underline{B}_{\mathrm{UL}}$ là sàn bảo vệ UE nền vô tuyến bằng mức thông lượng đạt được dưới phân bổ cố định khả thi tốt nhất B1 ở cùng tải. Sàn này tách biệt với sàn $\underline{B}_{\mathrm{fb}}$ của tác vụ suy luận đồng chạy thứ hai trong nhánh dự phòng (hồ sơ §9). Trong (R4), $u_t$ là công việc SM của L1 trong slot $t$ chuẩn hóa theo cả GPU, $l_0$ là overhead cố định và $b_t$ là trễ do chặn và tranh chấp bộ nhớ từ kernel AI. Công thức $T^{L1}_t$ cùng miền khả thi $p_t\in\mathcal{P}\subset(0,1]$ (nên $p_t>0$), $p_t\ge u_t$ và mẫu số $D_{L1}-l_0-b_t>0$ áp dụng cho các slot mang tải L1 ($u_t>0$, $t\in S$) để bảo đảm thông lượng phục vụ đủ xả tải liên tục và phép giải bất đẳng thức $p_t\ge \tau u_t/(D_{L1}-l_0-b_t)$ có nghĩa. Với slot không có tải L1 ($u_t=0$, $t\notin S$), không có công việc giải mã L1 nên công thức $T^{L1}_t$ không áp dụng và Thuật toán 2 đặt $p_t=0$ để nhường toàn bộ GPU cho AI (hoặc giữ $\min\mathcal{P}>0$ nếu runtime cần duy trì ngữ cảnh sẵn). (R4) là mô hình dùng cho phép tính trên giấy và làm khung cho bộ dự báo. Đề tài đo phân phối của $u_t$ và $b_t$ thay vì giả định. Trong (R5), $\mathcal{I}_g$ là tập thông tin nhân quả tại đầu kỳ $g$ và $\mathcal{I}_t$ là tập thông tin nhân quả tại đầu slot $t$ (gồm grant đã phát, BSR, thời gian giải mã và phục vụ AI đã đo, cùng các khung đã giải mã). Nội dung khung tương lai và kênh tương lai không thuộc $\mathcal{I}_g$ hay $\mathcal{I}_t$. Oracle bỏ ràng buộc (R5).

Bài toán có biến rời rạc, mục tiêu max-min và ràng buộc xác suất đuôi. SameCell không giải tối ưu toàn cục trực tuyến. Oracle giải bằng liệt kê trên các ví dụ nhỏ đếm hết được. Thang thời gian của từng biến khác nhau. $p_t$ đổi theo slot 0,5 ms. $x_{i,g}$ đổi theo GOP. Tải và tương quan đo theo cửa sổ đo 100 ms. Tạo lại phân vùng MPS trên A100 tốn trung vị 0,266 s (YinYangRAN §III-D) [10], nên MPS phân vùng tĩnh chỉ dùng cho đối chứng tĩnh B1 [39], còn $p_t$ của Bảo vệ slot chỉ chọn trong các CUDA Green Contexts đã tạo sẵn [40]. Beaver Phụ lục C, Hình 15 báo thao tác chuyển phân vùng tạo trước mất 1,79 μs trong cách cài đặt của bài [7]. Con số tương ứng trên L4 chưa kiểm.

#### B2.3. Nội dung và phương pháp nghiên cứu

##### Nội dung I. Phép đo tiền đề và cổng dừng (Gate 0)

Mục tiêu của Nội dung I là quyết định một câu hỏi trước khi thiết kế bộ điều khiển. Công việc giải mã CUDA thật có theo lưu lượng camera đủ chặt để đổi quyết định khả thi trên một L4 không, và dư địa chất lượng so với luật đơn giản tốt nhất có đủ lớn không? Phép đo dùng mô hình rẻ nhất còn chứa nguồn khó. Mô hình gồm một L4, proxy L1, detector thật, grant phát lại và clip có nhãn. Phép thử được thiết kế trong hồ sơ §8 và chưa chạy.

Đầu vào gồm bốn nhóm (hồ sơ §8). Nhóm thứ nhất là hai bản mã hóa 2 và 5 Mbit/s ở 30 khung/giây từ cùng clip tracking của BDD100K [43], giữ cùng khung, cùng nhãn và cùng vị trí keyframe. Rủi ro chưa đo là máy chủ có thể nghẽn CPU khi giải mã nhiều luồng video trực tiếp, rủi ro này sẽ được đo ở Gate 0 và giảm bằng giải mã khung trước ngoại tuyến theo hồ sơ §8. Detector là YOLOX-tiny và YOLOX-s [44], batch 1 và 4, cùng ngưỡng điểm. Can thiệp "chỉ đổi byte" giữ cố định detector một tầng ở 30 khung/giây, được chạy và báo đúng kết quả kể cả khi P3 không qua. Để kiểm tra xem hoạt động cảnh có tạo tương quan thật hay không, chúng tôi định nghĩa trước trong `config.json` một cơ chế biến thiên tải AI gắn với nội dung cảnh BDD100K (chẳng hạn tầng xử lý thứ hai kích hoạt theo số vật thể phát hiện trong khung hoặc lọc khung theo chuyển động, phù hợp hồ sơ §8–§9), tuyệt đối không tiêm tần suất suy luận nhân tạo để tạo tương quan cứu P3. Nhóm thứ hai trên đường găng của Gate 0 là bộ sinh grant và phát lại MAC giới hạn trên CPU kết hợp hỗn hợp MCS từ trace TRACTOR [45] (gồm hỗn hợp bận MCS cao và hỗn hợp MCS thấp hoặc trộn) cho 4 và 8 nguồn UE logic. Chạy OAI RFsim [46] hoặc srsRAN với broker ZMQ [47] là phần tùy chọn ngoài đường găng để kiểm chéo hình dạng grant cho 1–3 UE. Ngân sách $N_{PRB}$ (theo cấu hình đã dẫn trong hồ sơ, không tự đặt mức PRB ngoài hồ sơ) và tập ca một cell đại diện được khóa cứng trong `config.json` trước khi chạy, không tăng $N_{PRB}$ hay đổi ca sau khi thấy kết quả. Nếu một kịch bản quá tải vô tuyến dưới $N_{PRB}$ đã khóa thì kiểm tra khả thi bằng hạ bitrate trong menu hoặc báo loại kịch bản quá tải trước khi so sánh GPU. Mỗi chính sách lưu lượng tự sinh grant trong bộ phát lại MAC phía CPU, với dòng thời gian chụp và nhu cầu nền cố định theo seed. Nhóm thứ ba là phát lại descriptor từng slot với giải mã CUDA thật và suy luận thật. TB ngẫu nhiên đúng chuẩn và LLR sinh ở SNR đã ghi, nên không cần nội dung camera riêng tư. Nhóm thứ tư là đối chứng lệch pha, dịch pha hoặc hoán vị khối giữa grant và công việc AI, giữ nguyên phân phối biên, hình dạng đợt và nhãn. Seed hiệu chuẩn là 14 và 37. Seed giữ riêng là 107, 223 và 419. Clip hiệu chuẩn và clip giữ riêng tách rời.

Thang độ khó có năm bậc. Mỗi bậc thêm đúng một nguồn khó và đi kèm luật tự nhiên của bậc đó. Bậc nào cho thấy luật tự nhiên đã đủ tốt thì bậc sau phải chứng minh nguồn khó vừa thêm thật sự đổi kết quả.

| Bậc | Nguồn khó thêm vào | Luật tự nhiên của bậc | Câu hỏi của bậc |
|---|---|---|---|
| 0 | L1 chạy một mình trên L4 | Ưu tiên L1 nghiêm ngặt | Proxy có đạt $D_{L1}$ khi chạy riêng không (P1) |
| 1 | Nhiều camera tranh GPU cho suy luận | EDF có bỏ job quá hạn (đối chiếu với B0 dùng FIFO) | Luật deadline gỡ được bao nhiêu thiệt hại so với FIFO |
| 2 | L1 và AI chung GPU, tải lệch pha | Phân vùng tĩnh tinh chỉnh (B1), bảo vệ co giãn theo slot (B7) | L1 có chiếm đủ GPU để đáng kể không (P2) |
| 3 | L1 và AI đồng pha | Bảo vệ co giãn với upload cố định (B7) | Đồng pha có làm đổi lợi ích co giãn không (P3) |
| 4 | Điều khiển cấu hình camera, MCS khác nhau giữa camera | Tốc độ thấp tĩnh (B2), luật tĩnh biết MCS, quyết định nhận camera (admission xoay vòng, B3), kiểu Pendulum ghép bảo vệ slot (B10), GPU riêng (B4 báo riêng) | Oracle khả thi còn dư địa không (P4), và chính sách nhân quả lấy được bao nhiêu (P5) |

Phép đo gồm các nhánh sau. Nhánh cơ chế chạy L1 một mình ở hai bitrate và hai hỗn hợp MCS, chạy AI một mình để lấy đường cong chất lượng đúng hạn, rồi đồng chạy chuỗi đồng pha và chuỗi lệch pha dưới phân vùng tĩnh tinh chỉnh và dưới bảo vệ co giãn với upload cố định. Nhánh quyết định của Gate 0 chạy đủ nhóm luật đơn giản cùng tài nguyên một L4 gồm B1, B2 (tốc độ thấp tĩnh), B3 xoay vòng (admission), B7 (bảo vệ slot lấy cảm hứng từ Beaver), B10 (kiểu Pendulum không thấy L1 ghép bảo vệ slot), cùng chính sách nhân quả đơn giản và bộ tối ưu hậu kiểm khả thi (oracle khả thi). Nhánh GPU riêng (B4) và vết không tranh chấp (U) được chạy và báo riêng như cận tham chiếu dùng thêm tài nguyên hoặc không tranh chấp, không dùng làm cận quyết định P4–P5. Trước khi chấm ngưỡng 0,05 ms ở cổng P2, chúng tôi tách jitter phía host bằng cách so đồng hồ CUDA event trên GPU với đồng hồ host đơn điệu và đo chạy riêng không tranh chấp. Chỉ số L1 gồm tỷ lệ trễ hạn $M$ trên số slot mang tải đã phát, tỷ lệ trễ theo thời gian thực (tránh làm loãng mẫu số $|S|$ nếu chia nhỏ grant), p99.9 theo hạng gần nhất, thời gian SM chuẩn hóa theo full-GPU-ms, byte DRAM, trung vị và p99.9 của trễ điều phối, cùng CRC và BLER. Mỗi nhánh cần ít nhất 100.000 slot mang tải cho mỗi hỗn hợp MCS giữ riêng, chia thành ít nhất 20 khối có seed độc lập hoặc chuỗi trace phân biệt (hồ sơ §8). Tính độc lập giữa các khối là giả định cần kiểm tra bằng tự tương quan giữa các khối, kèm báo số khối hiệu dụng $K_{\mathrm{eff}}$. Cách ước lượng $K_{\mathrm{eff}}$ được đặc tả và khóa trước trong `config.json` (lựa chọn thiết kế đề xuất) theo công thức $K_{\mathrm{eff}} = K / (1 + 2\sum_{h=1}^{H}\max(0,\hat{r}_h))$, trong đó $K$ là tổng số khối, $H$ là độ trễ cắt khóa trước theo độ dài khối và $\hat{r}_h$ là tự tương quan mẫu bậc $h$ giữa các chỉ số theo khối (khi số slot trễ hạn bằng 0 ở mọi khối thì tính $\hat{r}_h$ trên chuỗi p99.9 hoặc biên dư L1 theo khối để đánh giá cỡ mẫu hiệu dụng). Nếu không có slot trễ hạn nào trong 100.000 quan sát độc lập, cận trên một phía 95% là $1-0{,}05^{1/100000}\approx 0{,}0030\%$. Con số này chỉ đúng dưới giả thiết các slot độc lập. Chúng tôi báo thêm một khoảng theo khối, đồng thời lưu ý rằng bootstrap thực nghiệm toàn số 0 không cho cận trên cho biến cố chưa quan sát. Khi xảy ra ca toàn số 0, chúng tôi đánh giá cỡ mẫu hiệu dụng theo giả định khối đã khóa trước và giữ nhãn chưa phân định nếu dữ liệu chưa loại trừ được ngưỡng 0,1%. Nếu khoảng tin cậy cắt ngưỡng 0,1%, chúng tôi đo thêm trong trần ngân sách Gate 0. Nếu vẫn cắt, ca đó được ghi là chưa phân định. Chỉ số AI gồm $\bar{Q}$, $Q_{\min}$ toàn chuỗi, $Q_{\min}$ trên cửa sổ tải đỉnh, timely mAP, tỷ lệ camera đạt 0,50 và tỷ lệ đạt SLO 100 ms, với một quy tắc khớp, một quy ước khung trống (kèm tách điểm khung có vật thể) và một mẫu số cố định cho mọi nhánh.

Ngưỡng dừng được viết trước pilot (hồ sơ §8). Ngưỡng 0,03 của P4 và P5 bằng 6% của mức sàn 0,50. Trong phép tính minh họa giả định ở Phụ lục B.3, tỷ lệ 0,03/0,348 (khoảng 8,6%) chỉ là tỷ lệ minh họa trên điểm gộp giả định của mô hình tĩnh, khác đại lượng với $Q_{\min}$ của từng camera. Khi chạy trên L4, căn cứ thực nghiệm cho ngưỡng 0,03 được đối chiếu trực tiếp với $Q_{\min}$ của luật đơn giản mạnh nhất cùng tài nguyên. Căn cứ thực tế của 0,03 còn yếu và cần tác giả chốt trước khi chạy.

Bảng dưới chốt một quy tắc quyết định thống nhất cho từng cổng P1–P5, gồm ba trạng thái Đạt, Không đạt và Chưa kết luận, áp dụng nhất quán ở cả B2.3, B2.4 và B2.7.

| Cổng | Điều kiện Đạt | Điều kiện Không đạt (dừng hoặc chuyển phạm vi) | Trạng thái Chưa kết luận và hành động |
|---|---|---|---|
| P1 Độ hợp lệ của proxy | Tái lập được CRC chuẩn CPU trên TB không nhiễu, giữ đúng thứ tự BLER khi tăng SNR theo bậc, và tồn tại ca một cell đại diện (khóa trước trong `config.json`) mà L1 chạy riêng đạt p99.9 $\le 1{,}5$ ms cùng $M \le 0{,}1\%$ (vùng tải hẹp hơn phải báo điều kiện bị loại). | Không tái lập CRC, sai thứ tự BLER hoặc không có ca đại diện nào đạt p99.9 $\le 1{,}5$ ms và $M \le 0{,}1\%$ khi chạy riêng. Hành động: chuyển thẳng sang nhánh dự phòng (hồ sơ §9). | Khoảng tin cậy đuôi 0,1% còn cắt ngưỡng (hoặc bootstrap toàn số 0 chưa phân định được) khi chạm trần 24 GPU-giờ. Hành động: dừng, báo chưa kết luận và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán). |
| P2 Tín hiệu GPU | Sau khi tách jitter host, L1 một cell ở đỉnh thực tế dùng $\ge 10\%$ L4 theo thời gian SM chuẩn hóa hoặc tranh chấp bộ nhớ và chặn thêm $\ge 0{,}05$ ms vào p99.9, đồng thời chuyển $2\to 5$ Mbit/s dịch chuyển thời gian SM L1 $\ge 15\%$ hoặc đổi p99.9 $\ge 0{,}05$ ms ở ít nhất một hỗn hợp MCS. | L1 đỉnh dùng $<10\%$ SM L4 và bộ nhớ hoặc chặn thêm $<0{,}05$ ms vào p99.9 (cả hai cận trên dưới ngưỡng), hoặc chuyển $2\to 5$ Mbit/s đổi SM L1 $<15\%$ và đổi p99.9 $<0{,}05$ ms ở cả hai hỗn hợp MCS với độ chính xác đủ phân định. Hành động: dừng phát biểu về NR, báo kết quả và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán). | Khoảng tin cậy cắt ngưỡng sau khi chạm trần 24 GPU-giờ. Hành động: dừng và báo chưa kết luận, không tăng ngân sách hay đổi cấu hình. |
| P3 Ghép tải | Điểm ước lượng $\hat{\rho} \ge 0{,}30$ (theo cửa sổ đo 100 ms, căn grant→khung) kèm cận dưới khoảng tin cậy 95% lớn hơn 0 ở ít nhất một hỗn hợp MCS, và không rơi vào điều kiện loại ghép pha. Báo riêng $\rho$ theo số khung. | Theo luật hồ sơ §8: cận trên 95% của $\rho$ dưới 0,30 ở cả hai hỗn hợp MCS, hoặc $G_{\mathrm{lp}} \ge 0{,}03$ và $G_{\mathrm{dp}}$ nằm trong $\pm 20\%$ của $G_{\mathrm{lp}}$ trong khoảng tin cậy. Hành động: bỏ phát biểu tương quan và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán). | Mọi trường hợp còn lại (chẳng hạn cận trên $\ge 0{,}30$ nhưng $\hat{\rho} < 0{,}30$, hoặc cận dưới $\le 0$). Hành động: dừng, báo chưa kết luận, bỏ phát biểu tương quan và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán). |
| P4 Dư địa đạt được | Bộ tối ưu hậu kiểm khả thi (oracle khả thi, không dùng cận nới lỏng) nâng $Q_{\min}$ ít nhất 0,03 so với luật đơn giản mạnh nhất cùng tài nguyên $\max(\text{B1}, \text{B2}, \text{B3 xoay vòng}, \text{B7}, \text{B10})$ với cận dưới khoảng tin cậy 95% ghép cặp lớn hơn 0, ở $M \le 0{,}1\%$. GPU riêng (B4) và cận U chỉ báo cáo kèm. | Bộ tối ưu hậu kiểm khả thi không nâng $Q_{\min}$ ít nhất 0,03 so với $\max(\text{B1}, \text{B2}, \text{B3 xoay vòng}, \text{B7}, \text{B10})$ dưới $M \le 0{,}1\%$. Hành động: dừng phát biểu về điều khiển chung, báo kết quả âm và quay lại bước chọn bài toán. | Điểm ước lượng $\ge 0{,}03$ nhưng khoảng tin cậy 95% ghép cặp vẫn chứa 0 khi chạm trần 24 GPU-giờ. Hành động: dừng và báo chưa kết luận, không kéo dài ngân sách. |
| P5 Lợi ích tại thời điểm quyết định | Chính sách nhân quả trên dữ liệu giữ riêng nâng $Q_{\min}$ ít nhất 0,03 so với $\max(\text{B1}, \text{B2}, \text{B3 xoay vòng}, \text{B7}, \text{B10})$ với cận dưới khoảng tin cậy 95% ghép cặp lớn hơn 0, đồng thời đạt $M \le 0{,}1\%$ và bằng chứng đuôi một phía nhất quán. Ghi riêng ngưỡng mạnh hơn +0,06 trên $\bar{Q}$ và báo độc lập sàn 0,50 mỗi camera. | Không đạt mức +0,03 so với nhóm cùng tài nguyên hoặc vi phạm $M \le 0{,}1\%$. Hành động: dừng hướng kỹ thuật, báo kết quả và quay lại bước chọn bài toán (nếu không nhánh nào đạt sàn 0,50, ghi rõ mục tiêu tuyệt đối chưa đạt dù lợi ích tương đối dương). | Khoảng tin cậy 95% của lợi ích chứa 0 hoặc khoảng tin cậy của $M$ cắt 0,1% sau trần 24 GPU-giờ. Hành động: dừng và báo chưa kết luận. |

Nếu bất kỳ cổng nào không qua hoặc rơi vào trạng thái chưa kết luận trong trần ngân sách Gate 0, chúng tôi thực hiện đúng hành động trong bảng trên và không vượt trần 24 GPU-giờ. Chúng tôi không đổi tham số cho khắc nghiệt hơn để cứu dư địa, chẳng hạn tăng hay hạ $N_{PRB}$ sau khi thấy kết quả, lọc riêng các ca MCS căng, hay tiêm tần suất suy luận nhân tạo vào detector để tạo tương quan. Bài học E5 cho thấy người phản biện bác loại dư địa này.

Nhánh dự phòng được kích hoạt khi P1 không qua. Nhánh này cũng áp dụng khi không kiểm được cơ chế dừng sớm của bộ giải mã, nhiều dạng grant hoặc thời gian trên L4 (hồ sơ §6). Nhánh dự phòng giữ dịch vụ camera ở edge không dây và thay L1 bằng một tác vụ suy luận thứ hai trên cùng L4, có tải tương quan với sự kiện camera, ví dụ một pipeline phân loại theo sự kiện (hồ sơ §9). Đối chứng lệch pha giữ nguyên phân phối biên. Bộ điều khiển chọn bitrate, detector, quyết định nhận camera (admission), hạn mức GPU và chính sách khởi chạy theo trạng thái can nhiễu hiện tại. Đối chứng gồm hạn mức tĩnh nghiêm ngặt kèm EDF mạnh nhất, cùng bộ chọn bitrate kiểu Pendulum với trạng thái co-tenant bị che, oracle chung, một đối chứng chỉ ở tầng ứng dụng dùng profile can nhiễu kiểu RAVAS, và tinh chỉnh batch và SM kiểu JSAS-MTMGS nếu các model camera dùng chung thân mạng. Sàn thông lượng $\underline{B}_{\mathrm{fb}}$ của co-tenant suy luận thứ hai (tách riêng với sàn $\underline{B}_{\mathrm{UL}}$ của UE nền vô tuyến ở nhánh chính) bằng mức của phân bổ cố định khả thi tốt nhất ở cùng tải. Chúng tôi báo p95 chậm thêm của co-tenant. Chỉ số chính vẫn là $Q_{\min}$ ghép cặp với ngưỡng 0,03. Nhánh dự phòng chỉ giữ lại nếu tương quan hoặc việc thấy được chỉ báo của nó làm đổi kết quả so với các đối chứng trên. Phát biểu của nhánh dự phòng là phát biểu phòng lab về tranh chấp accelerator có tương quan và chất lượng ứng dụng. Nhánh này không có bộ giải mã NR, không có deadline slot và không có phát biểu về độ tin cậy AI-RAN.

Ngân sách của Gate 0 là một máy `g2-standard-4` ở Iowa, chạy theo giờ (on-demand) để giữ các phép đo thời gian trong một lượt [48]. Phân bổ gồm 2 GPU-giờ cho dựng và kiểm proxy chạy riêng, 2 giờ cho profile codec và model cùng đồng chạy ngắn, 3 giờ cho các nhánh ghép cặp giữ riêng và 1 giờ cho chạy lại một lỗi thiết lập đã chẩn đoán. Dự toán chuẩn là 8 GPU-giờ × 0,706832276 USD/giờ, làm tròn thành 5,65 USD. Trần cứng là 24 GPU-giờ × 0,706832276 USD/giờ, làm tròn thành 16,96 USD. Nếu công việc dựng, kiểm proxy và đo chạm trần cứng 24 GPU-giờ mà chưa hoàn tất phán quyết thì dừng ngay và báo tác giả, không tự mở rộng vượt trần. Giải mã khung và tiền xử lý trên CPU làm trước cửa sổ GPU. Đầu ra dự kiến là `out/premise/config.json`, `slots.csv`, `frames.csv` và `summary.json`, hiện chưa có. Tiêu chí hoàn thành là có phán quyết Đạt, Không đạt hoặc Chưa kết luận cho P1–P5 với tử số, mẫu số, số khối hiệu dụng và khoảng tin cậy.

##### Nội dung II. Insight then chốt và mô hình

Insight mà SameCell khai thác tách bạch hai tín hiệu ở hai thang thời gian khác nhau, và cả hai đều là tín hiệu dùng để dự báo (không biết trước chính xác chi phí L1 vì còn độ trễ, nhiễu và biến thiên theo số vòng lặp giải mã hay điều kiện kênh). Thứ nhất, ở thang slot 0,5 ms, grant PUSCH được phát trước khi UE truyền theo thời gian chuẩn bị PUSCH ở TS 38.214 §6.4, Bảng 6.4-2 [42], cỡ 0,5–2 ms. Grant cung cấp các đặc trưng đầu vào (PRB, MCS, TBS, số lớp, số code block) để dự báo phân vị công việc giải mã L1 của slot sắp tới, chỉ phục vụ thành phần Bảo vệ slot (tương tự Beaver, Eunoia và ScaleRAN [7], [8], [9]) và không báo trước grant của cả kỳ GOP dài 0,5–2 s. Thứ hai, ở thang GOP, job AI của một khung chỉ phát sau khi các TB của khung đã giải mã xong. Vì vậy SameCell sử dụng thuế L1 ước lượng theo MCS là $\kappa_i(\mathrm{MCS}_i)$ kết hợp với thống kê tải L1 nền và phân bố MCS gần đây trên cửa sổ đo 100 ms để định giá chi phí L1 của từng camera khi chọn cấu hình đầu GOP.

Chúng tôi đo ba đại lượng trước khi dùng. Đại lượng thứ nhất là thuế L1 $\kappa_i(\mathrm{MCS}_i)$, tức full-GPU-ms của L1 cho mỗi Mbit/s mỗi slot UL của camera $i$ ở mức MCS của nó. Đại lượng thứ hai là phân phối độ trễ từ grant tới lúc job AI của cùng khung được phát. Đại lượng thứ ba là sai số dự báo $W^{L1}_{w+1}$ của bộ dự báo theo grant so với bộ dự báo trung bình trượt hàm mũ (EWMA). Sự khác nhau của $\kappa_i(\mathrm{MCS}_i)$ giữa các camera hiện là giả thuyết. CloudRIC §3.2.1, Hình 9 cho thấy độ trễ trung vị mỗi TB đổi theo MCS, SNR và số RB trên V100 [23]. DecodeX §4 lại cho thấy các bản GPU đã thử ít nhạy với SNR [25]. Beaver Phụ lục A, Bảng 4 cho thời gian trung vị mỗi cell 62,4 μs (tv-1, MCS 0, 11 code block), 113,5 μs (tv-21, MCS 20, 107 code block) và 79,3 μs (tv-28, MCS 27, 152 code block) trên H200 với 20 cell [7]. Các số này không đơn điệu theo MCS. Hồ sơ §4 cũng ghi rằng MCS thấp làm tăng số PRB cho mỗi bit nhưng chưa xác lập được hệ số chu kỳ LDPC.

Insight hỏng trong năm trường hợp. Thứ nhất là L1 chiếm phần GPU nhỏ (P2). Thứ hai là $\rho$ yếu (P3). Thứ ba là khi nhiều cell độc lập pha cùng chia sẻ một GPU (giả thuyết định tính ngoài phạm vi phép đo một cell của đề tài), biến động tải giữa các cell có thể trung bình hóa một phần, còn nếu nhiều cell chịu sự kiện đồng pha thì hiệu ứng trung bình hóa này giảm đi. Thứ tư là lưu lượng nền chi phối công việc L1. Thứ năm là $\kappa_i(\mathrm{MCS}_i)$ gần như không đổi theo MCS, khi đó sự khác nhau giữa camera biến mất và luật đồng đều là đủ. Proxy còn bỏ qua ước lượng kênh, phần có chi phí theo số PRB. Hồ sơ §4 khuyên đo riêng ước lượng kênh và LDPC vì số lớp đổi cả hai. Chúng tôi báo riêng phần bị bỏ này như một giới hạn của $\kappa_i(\mathrm{MCS}_i)$.

##### Nội dung III. Thiết kế hệ thống đề xuất

Chúng tôi đề xuất SameCell gồm ba thành phần. Mỗi thành phần trả lời một thách thức đã nêu ở B1.1. Bảo vệ slot dùng lại cơ chế đã có ở Beaver, Eunoia và ScaleRAN bằng các CUDA Green Contexts tạo sẵn. Phần đóng góp nằm ở Dự báo theo grant và Chọn cấu hình chung, hai thành phần đưa thuế L1 $\kappa_i(\mathrm{MCS}_i)$ của từng camera vào quyết định cấu hình ở thang GOP.

| Thành phần | Thách thức trả lời | Thang thời gian | Đầu vào | Nơi chạy | Dự phòng khi ước lượng sai | Bảo vệ luồng khác |
|---|---|---|---|---|---|---|
| Dự báo theo grant | Thông tin bị tách và lệch thang thời gian. Ứng dụng không thấy thuế L1, RAN không thấy nhu cầu AI | Mỗi slot 0,5 ms cho $\hat{u}_t$, mỗi cửa sổ đo 100 ms cho $\widehat{W}^{L1,\mathrm{bg}}_g$, $\hat{n}^{\mathrm{bg}}_g$ và $W^{AI}$ | Grant đã phát, thời gian giải mã gần đây, khung đã nhận | CPU của máy chạy DU và runtime | Dùng phân vị bảo thủ đã hiệu chuẩn. Khi sai số vượt phân vị, bật cờ để Bảo vệ slot về phân vùng đỉnh | Chỉ đọc. Không đổi grant của UE nào |
| Bảo vệ slot | Đuôi L1 khi GPU dùng chung, kernel AI không ngắt được, tranh chấp bộ nhớ | Mỗi slot 0,5 ms | Phân vị $\hat{u}_t$, $\hat{b}$, $\delta_{L1}$, thang $\mathcal{P}$ (CUDA Green Contexts tạo sẵn), thời lượng kernel AI đã đo | Luồng điều phối trên máy có GPU | Về phân vùng đỉnh $\max \mathcal{P}$ của B1 | L1 luôn ưu tiên. Cơ chế chặn kernel ngắn cũng cấp cho B1 |
| Chọn cấu hình chung | Khác biệt giữa camera và ghép tải. Tăng bitrate một camera làm tăng L1 và giảm năng lực AI của mọi camera | Mỗi GOP | Dự báo nền $\widehat{W}^{L1,\mathrm{bg}}_g$ và $\hat{n}^{\mathrm{bg}}_g$, đường cong chất lượng $q_i(x)$ ước lượng trên tập phát triển, $\kappa_i(\widehat{\mathrm{MCS}}_{i,g})$, $s(m)$, $n_i(r,\widehat{\mathrm{MCS}}_{i,g})$ | Runtime edge, gửi bitrate và lệnh dừng phát ($a_{i,g}=0$) tới API ứng dụng camera | Về cặp cố định tốt nhất của B1. Xoay vòng quyết định nhận camera (admission) công bằng khi không khả thi | Giữ (R2) đầu GOP và (R3) với $\underline{B}_{\mathrm{UL}}$. Không loại vĩnh viễn camera nào |

Thuật toán 1 là thành phần chính, chạy đầu mỗi kỳ GOP $g$. Thuật toán tách riêng tải L1 nền $\widehat{W}^{L1,\mathrm{bg}}_g$ khỏi đóng góp của các camera (tránh đếm trùng), quy đổi công việc cửa sổ đo 100 ms sang tải chuẩn hóa mỗi slot UL bằng hệ số phân vị đỉnh-trên-trung-bình $\gamma_q \ge 1$ hiệu chuẩn từ tập phát triển, rồi ưu tiên nâng cấu hình trên lưới hai chiều $\mathcal{X}$ chỉ cho các camera đang được nhận ($a_i=1$) theo tỷ số tăng chất lượng trên chi phí biên ba tài nguyên (PRB, GPU cho L1 và GPU cho AI). Biến quy hoạch $p_{\mathrm{plan}}$ chỉ dùng nội bộ để ước lượng năng lực AI đầu GOP $C_{\mathrm{AI}}$ và không truyền xuống làm sàn khóa cứng cho Thuật toán 2. Điểm xuất phát $x_{\min}=(2\text{ Mbit/s}, \text{YOLOX-tiny})$ trùng với cấu hình thấp nhất trong menu. Thuật toán kiểm điều kiện mẫu số dương ($\Delta_{L1} > 0$, $\Delta_{\mathrm{AI}} > 0$), điều kiện (R2), (R3), tồn tại phân vùng trong $\mathcal{P}$ và đủ sức chứa AI ngay ở bước khởi tạo lẫn hậu kiểm cuối vòng lặp, nên không trả về cấu hình thiếu năng lực AI hay hết phân vùng.

```text
Thuật toán 1. Chọn cấu hình chung (đầu mỗi kỳ GOP g)
Vào:  lưới hai chiều X = {2,3,5,8} Mbit/s × {YOLOX-tiny, YOLOX-s},
      dự báo nền Ŵ^{L1,bg}_g (full-GPU-ms/cửa sổ 100 ms) và n̂^{bg}_g (PRB/slot),
      ước lượng q_i(x) từ tập phát triển, thuế L1 κ_i(MCŜ_{i,g}),
      công việc AI s(m), hàm PRB n_i(r, MCŜ_{i,g}), thang P ⊂ (0,1] (p_max = max P),
      f_w, N_{UL,w}, γ_q, d̂_g, b̂, δ_{L1}, ε_0 > 0
Ra:   x_{i,g}, a_{i,g} cho mọi camera i (không truyền sàn cứng p_min xuống Thuật toán 2)
1   với mọi i: x_i ← (2 Mbit/s, YOLOX-tiny), a_i ← 1
2   û^{bg}_g ← γ_q · Ŵ^{L1,bg}_g / (τ · N_{UL,w})
3   Δ_L1 ← D_{L1} − l_0 − b̂ − δ_{L1},  Δ_AI ← D_{app} − d̂_g
4   hàm TảiSlotL1(x, a): trả về û^{bg}_g + (γ_q / τ) · Σ_{i: a_i = 1} κ_i(MCŜ_{i,g}) · r_i
5   hàm QuyHoạchP(û):
      nếu û = 0: trả về 0 (hoặc min P nếu runtime giữ ngữ cảnh sẵn)
      nếu Δ_L1 ≤ 0: trả về RỖNG
      S_p ← {p ∈ P : p ≥ û và l_0 + τ·û/p + b̂ ≤ D_{L1} − δ_{L1}}
      nếu S_p rỗng (menu P hết phân vùng khả thi): trả về RỖNG
      ngược lại: trả về min S_p
6   hàm KhảThi(x, a):
      nếu vi phạm (R2) đầu GOP hoặc vi phạm (R3) với B̲_{UL}: trả về SAI
      p_tmp ← QuyHoạchP(TảiSlotL1(x, a))
      nếu p_tmp = RỖNG hoặc Δ_AI ≤ 0: trả về SAI
      nếu Σ_{i: a_i = 1} f_w · s(m_i) > Δ_AI · (1 − p_tmp): trả về SAI
      trả về ĐÚNG
7   nếu Δ_L1 ≤ 0 hoặc Δ_AI ≤ 0:
      ghi cờ VÔ_NGHIỆM, đặt mọi a_i ← 0 (Bảo vệ slot về đỉnh B1), trả về x, a
8   nếu không KhảThi(x, a):
      lặp xoay vòng công bằng đặt a_i ← 0 (dừng phát qua API ứng dụng camera)
        tới khi KhảThi(x, a) = ĐÚNG hoặc mọi a_i = 0
      ghi cờ QUÁ_TẢI_RADIO nếu vi phạm R2 hoặc R3, và QUÁ_TẢI_GPU nếu hết phân vùng L1 hoặc thiếu sức chứa AI
      nếu mọi a_i = 0 và không KhảThi(x, a):
        ghi cờ VÔ_NGHIỆM, trả về x, a với mọi a_i = 0 (Bảo vệ slot về đỉnh B1)
9   û_g ← TảiSlotL1(x, a), p_plan ← QuyHoạchP(û_g), u_max ← min(p_max, p_max · Δ_L1 / τ)
10  C_AI ← Δ_AI · (1 − p_plan)
11  U ← {i : a_i = 1}
12  lặp khi U khác rỗng:
13      i* ← argmin_{i ∈ U} q_i(x_i)
14      PRB_dư ← max(ε_0, N_{PRB} − n̂^{bg}_g − Σ_{i: a_i = 1} n_i(r_i, MCŜ_{i,g}))
15      GPU^{L1}_dư ← max(ε_0, u_max − û_g)
16      C^{AI}_dư ← max(ε_0, C_AI − Σ_{i: a_i = 1} f_w · s(m_i))
17      tìm mọi x' = (r', m') ∈ X có Δq = q_{i*}(x') − q_{i*}(x_{i*}) > 0
        sao cho KhảThi(x[i* ← x'], a) = ĐÚNG
18      nếu tập ứng viên x' rỗng: bỏ i* khỏi U, tiếp tục vòng lặp
19      với mỗi ứng viên x' khả thi:
20          Δc(x') ← max(0, ΔPRB)/PRB_dư + max(0, Δû_g)/GPU^{L1}_dư + max(0, ΔW^{AI}_w)/C^{AI}_dư
21      nếu tồn tại ứng viên có Δc(x') = 0: chọn x* có Δq lớn nhất trong nhóm Δc = 0
22      ngược lại: chọn x* tối đa hóa Δq / Δc(x')
23      cập nhật x_{i*} ← x*, û_g ← TảiSlotL1(x, a), p_plan ← QuyHoạchP(û_g), C_AI ← Δ_AI · (1 − p_plan)
24  kiểm lại KhảThi(x, a) (đủ R2 đầu GOP, R3, p_plan ≠ RỖNG và sức chứa AI)
      nếu không KhảThi(x, a): lùi về trạng thái khả thi gần nhất (hoặc cặp cố định B1 kèm xoay vòng a_i, và đặt mọi a_i ← 0 cùng cờ VÔ_NGHIỆM nếu vẫn vô nghiệm)
25  trả về x, a
```

Thuật toán 2 chạy mỗi slot UL $t$ trên thang $\mathcal{P} \subset (0,1]$ các CUDA Green Contexts tạo sẵn [40], không bị khóa cứng bởi sàn $p_{\min}$ của kỳ GOP để vẫn giải phóng SM cho AI ở các slot L1 rảnh ($\hat{u}_t = 0$, nằm ngoài miền $u_t > 0$ của R4).

```text
Thuật toán 2. Bảo vệ slot (mỗi slot UL t)
1   đọc grant của slot t, đã phát trước slot truyền
2   û_t ← phân vị đã hiệu chuẩn của công việc L1 chuẩn hóa cho grant này
3   nếu û_t = 0 (slot không có tải L1, nằm ngoài miền u_t > 0 của R4):
      đặt p_t ← 0 để nhường toàn bộ GPU cho AI (hoặc min P nếu runtime cần giữ ngữ cảnh sẵn)
      áp phân vùng p_t bằng các CUDA Green Contexts tạo sẵn và kết thúc slot (không chặn AI ở bước 8)
4   Δ_L1 ← D_{L1} − l_0 − b̂ − δ_{L1}
5   S_p ← {p ∈ P : p ≥ û_t và l_0 + τ · û_t / p + b̂ ≤ D_{L1} − δ_{L1}} nếu Δ_L1 > 0, ngược lại S_p ← ∅
6   nếu S_p khác rỗng và không có cờ sai dự báo và hàng L1 không tồn quá ngưỡng:
      p_t ← min S_p
7   ngược lại (mẫu số Δ_L1 ≤ 0, menu P hết phân vùng khả thi, sai dự báo hoặc hàng L1 tồn quá ngưỡng):
      p_t ← max P (mức đỉnh an toàn của B1), ghi cờ CẢNH_BÁO_L1
8   áp phân vùng p_t bằng các CUDA Green Contexts tạo sẵn và chặn khởi chạy kernel AI có thời lượng dự kiến vượt khe trống tới khi L1 của slot xong
```

Trong hai thuật toán trên, $\hat{d}_g$ là trễ đường đi ngoài GPU dự báo (ms), $p_{\max} = \max \mathcal{P}$ là phần SM tối đa dành cho L1 trong thang phân vùng, $u_{\max}$ là trần tải L1 chuẩn hóa mỗi slot khả thi dưới $p_{\max}$, $\delta_{L1}$ là biên an toàn thời gian (ms), $\varepsilon_0 > 0$ là hằng số sàn dương chặn chia cho 0, $\Delta_{L1} = D_{L1} - l_0 - \hat{b} - \delta_{L1}$ là biên thời gian L1 khả dụng (ms), $\Delta_{\mathrm{AI}} = D_{app} - \hat{d}_g$ là ngân sách thời gian trên GPU cho suy luận (ms), và $S_p$ là tập các phân vùng trong $\mathcal{P}$ thỏa đồng thời hai điều kiện L1. Cơ chế chặn khởi chạy ở Bước 8 của Thuật toán 2 giúp gỡ chặn đầu hàng do kernel AI dài không ngắt được, nhưng không ngăn được các kernel AI ngắn chạy song song trên phần SM bổ sung tranh chấp băng thông DRAM 300 GB/s của L4 trong pha giải mã L1 (Beaver §6.1 [7]). Vì giới hạn này, Nội dung V bổ sung đối chứng ghép kênh thời gian (luân phiên 100% SM giữa L1 và AI) để đo riêng ảnh hưởng của tranh chấp DRAM trên L4.

Mức phân vị, biên an toàn $\delta_{L1}$, hệ số $\gamma_q$ và độ dài GOP được chốt trên dữ liệu hiệu chuẩn. Năm phép loại bỏ từng phần AB1–AB5 kiểm tra từng thành phần (bảng ở Nội dung V), trong đó AB1 thay Dự báo theo grant bằng EWMA, AB2 thay Bảo vệ slot bằng phân vùng tĩnh B1, AB3 giữ cặp cố định B1 với Bảo vệ slot, AB4 tắt chặn khởi chạy kernel AI, và AB5 đặt $\kappa_i = 0$ trong Thuật toán 1 để tách riêng lợi ích của thuế L1 nội sinh khỏi thuật toán tham lam theo PRB và AI. Ngoài ra, một phép đối chiếu phụ so $q_i(x)$ ước lượng trên tập phát triển với $q_i$ oracle để đo ảnh hưởng của sai số ước lượng chất lượng.

Về các hướng tích hợp, đề tài chỉ dùng chỗ có lý do. AI-RAN là lõi của bài toán. Twin chỉ có vai hẹp, theo định hướng đã chọn của đề tài. Dự báo theo grant là bộ dự báo what-if một cửa sổ trước của tải L1. Chúng tôi không trình bày nó như một đóng góp về digital twin, và chúng tôi chỉ giữ bộ dự báo nếu nó thắng EWMA trên dữ liệu phát triển. VLM chỉ là workload tùy chọn ngoài đường găng. LLM làm bộ điều khiển không hợp với vòng quyết định theo slot hay theo GOP, vì khảo sát của đề tài (phần hướng tích hợp LLM điều khiển) ghi nhận một hệ thống điều phối trên nền Llama-3.1-8B tốn khoảng 384 ms cho mỗi lượt điều phối warm. RL và world model chưa có lý do. Khảo sát ghi DRL ở 13/108 bài lõi, đa số mô phỏng, và chưa có hệ thống world model vòng kín nào được đo trong lĩnh vực này. Thuật toán tham lam theo giá trị biên là heuristic tự nhiên phải thắng trước. Chúng tôi chỉ xét RL ở giai đoạn sau nếu hai điều kiện cùng đúng. Điều kiện thứ nhất là Thuật toán 1 còn cách oracle ít nhất 0,03 về $Q_{\min}$ trên dữ liệu phát triển (lựa chọn thiết kế đề xuất, mượn ngưỡng ý nghĩa thực tế 0,03 của cổng chính). Điều kiện thứ hai là không gian trạng thái mở rộng, ví dụ nhiều cell hoặc nhiều loại tác vụ trên một GPU. Khi đó Thuật toán 1 là baseline bắt buộc.

##### Nội dung IV. Hệ thực nghiệm

Hệ thực nghiệm có năm tầng. Mỗi tầng hỗ trợ một loại phát biểu.

| Tầng | Thành phần | Hỗ trợ phát biểu | Không hỗ trợ |
|---|---|---|---|
| T0. Mô hình sự kiện đã hiệu chỉnh | Mở rộng `calc/samecell.py` thành mô phỏng sự kiện, tham số đo từ T1 | Điểm gãy, oracle liệt kê trên ví dụ nhỏ, kiểm trội | Thời gian thật trên GPU |
| T1. GPU thật | Một L4 trên GCP, proxy LDPC CUDA của Sionna RK, YOLOX với TensorRT FP16, MPS phân vùng tĩnh cho B1 và CUDA Green Contexts tạo sẵn cho bảo vệ slot động | Tranh chấp SM và bộ nhớ thật trên L4, thời gian proxy L1, chất lượng phát hiện | L1 sản xuất, fronthaul, ước lượng kênh |
| T2. RAN phần mềm trên CPU (tùy chọn ngoài đường găng Gate 0) | Bộ sinh grant CPU từ trace TRACTOR trên đường găng Gate 0, kèm tùy chọn OAI RFsim hoặc srsRAN Project `release_25_10` với srsUE qua broker ZMQ [49] để kiểm chéo | Hình dạng grant và các trường log (frame, slot, PRB, TBS, vòng lặp giải mã, SINR) [50] | Thời gian thực cứng. Tài liệu srsRAN cảnh báo không ngoại suy quy mô nhiều UE |
| T3. Trace công khai | TRACTOR cho MCS, BDD100K cho clip và nhãn (giải mã khung trước ngoại tuyến), dữ liệu V100 của CloudRIC khi lấy được, Video-MME tùy chọn ngoài đường găng [51] | Hỗn hợp MCS hợp lý, chất lượng tác vụ | Tần suất sự kiện trong triển khai thật |
| T4. Nền tảng Aerial (ngoài phạm vi nếu chưa có quyền truy cập) | ARC-Compact, GH200 hoặc DGX Spark | Phát biểu về L1 sản xuất | |

Cấu hình phần cứng và phần mềm lấy từ tài liệu chính thức.

| Hạng mục | Cấu hình | Nguồn |
|---|---|---|
| GPU chính | NVIDIA L4, 58 SM, 24 GB, 300 GB/s, compute capability 8.9 | [52], [53], [54] |
| Chia GPU | MPS phân vùng tĩnh ("only supported on NVIDIA Ampere architecture and newer GPUs") chỉ dùng cho B1, CUDA Green Contexts tạo sẵn dùng cho bảo vệ slot động. L4 không có MIG | [39], [40], [55], [13] |
| Máy ảo | GCP `g2-standard-4`: 1 L4, 4 vCPU, 16 GiB RAM, vùng Iowa `us-central1-a` | [56], [48] |
| GPU kiểm tính đúng | Kaggle T4 16 GB, chỉ kiểm tính đúng, không dùng cho phát biểu thời gian | [54], [57] |
| Proxy L1 | Hướng dẫn CUDA LDPC của Sionna RK 2.2.0, Apache 2.0. Kiểm CRC so với bản CPU | [38], [58] |
| Detector | YOLOX-tiny và YOLOX-s bản 0.3.0, Apache 2.0, TensorRT 10.13.3 FP16 | [44], [57] |
| VLM tùy chọn ngoài đường găng | Qwen2.5-VL-3B-Instruct (Qwen Research License) với vLLM 0.10.2 | [59], [60] |
| Dữ liệu | BDD100K (điều khoản nghiên cứu), TRACTOR (MIT), dữ liệu CloudRIC (CC BY 4.0, theo metadata DataCite, chưa truy cập được tệp thô) | [43], [45], [24] |

Hai mốc tham khảo giúp kiểm profile cục bộ. Pictograph báo YOLOX-s FP16 TensorRT trên L4 đạt 3,75 ms p50 và 5,35 ms p99 từ lúc chụp tới khi có hộp, cho một camera 1080p qua RTSP [61]. Đây là nguồn thứ cấp cho một pipeline cụ thể. Phép tính trên giấy dùng 3 ms GPU mỗi khung (giả định) và quét 1,5–6 ms công việc GPU mỗi khung (giả định trước khi profile). Với VLM tùy chọn ngoài đường găng, một model 3B ở FP16 cần khoảng 6 GB cho tham số (ước lượng, 3 tỷ tham số × 2 byte), chưa tính bộ mã hóa ảnh và KV cache. Thời gian 3B trên một L4 chưa kiểm.

##### Nội dung V. Đánh giá

Mọi chính sách dùng cùng dòng thời gian chụp, cùng kênh radio, cùng profile camera và cùng engine suy luận. Luật EDF có bỏ job quá hạn dùng chung cho SameCell và các nhánh có ưu tiên theo hạn (từ B1 trở đi), còn B0 giữ FIFO không bảo vệ làm mốc mặc định (hồ sơ §7) và các hệ thống có cơ chế lập lịch riêng giữ đúng cơ chế bài gốc. Mọi phương pháp có tinh chỉnh đều dùng cùng tập dữ liệu phát triển (seed 14 và 37) với cùng số lượt tìm kiếm lưới cố định $K_{\mathrm{tune}}$ đã khóa trước trong `config.json`, không tăng số lượt cho riêng SameCell. Hồ sơ chất lượng $q_i(x)$ chỉ ước lượng từ tập phát triển, tuyệt đối không đọc nhãn của tập giữ riêng. Để bảo đảm tính khả thi cho một sinh viên năm 3 trong 9 tháng, bảng dưới tập trung vào bảy nhóm đối chứng lõi bắt buộc trên đường găng (cùng oracle khả thi O, cận U và SameCell). Các bản chuyển thể công bố khác (chưa có mã chạy công khai) được tách sang nhóm mở rộng tùy chọn ngoài đường găng ở phần bổ sung bên dưới (hồ sơ §7).

| Mã | Baseline (nhóm lõi trên đường găng) | Mã nguồn | Chuyển thể | Tinh chỉnh |
|---|---|---|---|---|
| B0 | Chia sẻ không bảo vệ, AI theo FIFO | Đối chứng của Beaver và YinYangRAN | Không phân vùng, giữ FIFO không bỏ job | Không |
| B1 (kèm B2 và B1-MCS) | Phân vùng tĩnh tinh chỉnh (MPS tĩnh), ưu tiên L1, AI theo EDF có bỏ quá hạn, cặp cố định tốt nhất từ $\mathcal{X}$. Báo tách riêng B2 (tốc độ thấp tĩnh 2 Mbit/s kèm detector tốt nhất) và B1-MCS (luật tĩnh biết MCS, gán bitrate cố định theo MCS trung bình của từng camera) | MPS phân vùng tĩnh chính thức [39], hồ sơ §5 và §7 | Phần L1 nhỏ nhất an toàn ở đỉnh. Cùng cơ chế chặn kernel ngắn như SameCell | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| B3 | Quyết định nhận camera (admission) xoay vòng công bằng | Hồ sơ §5 | Luật đo được, viết trước. Dừng phát qua API ứng dụng camera. Camera bị loại tính 0 | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| B4 | GPU riêng (B4) cho suy luận (báo riêng như cận thêm tài nguyên) | Hồ sơ §5 | Dịch vụ suy luận đo riêng trên một L4 khác, chèn trễ truyền đo hoặc quét. Không đưa vào chuẩn cùng tài nguyên của P4–P5 | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| B7 (kèm B7-TM) | Bảo vệ slot co giãn lấy cảm hứng từ Beaver và biến thể ghép kênh thời gian B7-TM | Bài hứa công bố, chưa xác nhận [7] | B7 chọn phần SM theo grant bằng CUDA Green Contexts tạo sẵn, bảo vệ bộ nhớ bằng chặn khởi chạy thay PTX (nhãn "Beaver-inspired", kèm ablation chỉ SM). B7-TM luân phiên 100% SM L4 giữa L1 và AI để triệt tranh chấp băng thông DRAM | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| B9 | Bộ lập lịch phía AI của SMEC | Artifact Apache 2.0 [62] | Ưu tiên theo slack, bỏ sớm. RAN giữ cố định | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| B10 | Kiểu Pendulum không thấy L1 ghép với bộ bảo vệ slot mạnh nhất | PDF tác giả, mã chưa xác nhận [3] | Đường cong bitrate–detector theo luồng kết hợp bảo vệ slot của B7, che nhu cầu SM của L1 (kiểm soát trực tiếp tách rời giữa điều chỉnh camera và bảo vệ slot) | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| O | Bộ tối ưu hậu kiểm khả thi (oracle chung) | Cài đặt của nhóm | Liệt kê cùng menu, biết trước pha, phục vụ và chất lượng, giữ nguyên ràng buộc GPU và không ngắt được. Tập khả thi chứa B1 | Hậu kiểm, biết trước |
| U | Cận không tranh chấp hoặc hai thiết bị (chỉ báo cáo kèm) | Cài đặt của nhóm | Vết phục vụ riêng, không dùng làm cận quyết định P4 | Không |
| SC | SameCell (của chúng tôi) | Cài đặt của nhóm | Dự báo theo grant, Bảo vệ slot (Green Contexts) và Chọn cấu hình chung | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |

Chỉ số chính là $Q_{\min}$ tại $M\le 0{,}1\%$. Chỉ số phụ gồm $\bar{Q}$, $Q_{\min}$ trên cửa sổ tải đỉnh (chống lách bằng cách bỏ khung lúc cảnh sôi động), timely mAP (chỉ tính kết quả hoàn tất với $R_f \le D_{app}$), tỷ lệ camera đạt 0,50, tỷ lệ đạt SLO 100 ms, p99.9 và tỷ lệ trễ hạn $M$ của L1 kèm cận một phía, tỷ lệ trễ hạn L1 theo thời gian thực (tránh làm loãng mẫu số $|S|$ nếu chia nhỏ grant), thời gian GPU, overhead quyết định và p95 chậm thêm của lưu lượng nền. Chúng tôi báo cả mIoU trên khung đã xong, tỷ lệ hoàn thành và điểm tách riêng trên tập khung có vật thể theo quy ước khung trống cố định. Có hai chế độ chính là hỗn hợp bận MCS cao và hỗn hợp MCS thấp hoặc trộn. Mỗi chế độ quét 4 và 8 camera (12 là độ nhạy) và tỷ lệ lưu lượng camera trong cell 0, 20, 50 và 80% (giả định). Độ nhạy gồm thời gian suy luận 1,5–6 ms mỗi khung (giả định trước khi profile), bitrate 2, 3, 5 và 8 Mbit/s, deadline proxy 0,5 ms của ScaleRAN so với 1,5 ms, và phần VLM tùy chọn ngoài đường găng với deadline 1 s. Với phần VLM tùy chọn ngoài đường găng, chúng tôi giả định 100, 250 và 500 ms GPU mỗi câu hỏi và 150 ms đường đi ngoài GPU, để lại 750, 600 và 350 ms trước hàng đợi (hồ sơ §4).

Giao thức có năm bước. Bước 1 tách dữ liệu phát triển (seed 14, 37) và dữ liệu xác nhận (seed 107, 223, 419), với clip rời nhau, và ước lượng $q_i(x)$ cùng tinh chỉnh trong ngân sách $K_{\mathrm{tune}}$ lượt chỉ trên tập phát triển. Bước 2 khóa thẻ dự đoán bằng hash trước lượt xác nhận. Thẻ ghi ngưỡng, cấu hình $N_{PRB}$, $K_{\mathrm{tune}}$, luật đọc và quy tắc chấm (gồm quy ước khung trống). Bước 3 chạy xác nhận một lần. Bước 4 commit dữ liệu thô trước khi chấm. Bước 5 giao một agent khác chấm lại độc lập từ dữ liệu thô. Khoảng tin cậy dùng bootstrap khối ghép cặp. Mọi phân tích sau khi thấy kết quả được ghi nhãn hậu kiểm.

##### Nội dung V (bổ sung)

Mục tiêu của Nội dung V là đánh giá toàn diện SameCell trên dữ liệu giữ riêng theo đúng thang đối chứng, tách rõ đóng góp của từng thành phần, đo độ nhạy theo các vùng tải và xác định chi phí tác động lên lưu lượng nền. Đầu vào gồm hệ thực nghiệm bốn tầng T0 đến T3 (với T2 là tùy chọn ngoài đường găng Gate 0), bộ cấu hình đã tinh chỉnh trên dữ liệu phát triển (seed 14 và 37) trong cùng ngân sách $K_{\mathrm{tune}}$, thẻ dự đoán đã khóa hash và tập chuỗi giữ riêng (seed 107, 223 và 419). Đầu ra gồm tập dữ liệu thô đã commit, bảng tổng hợp chỉ số chính và phụ kèm khoảng tin cậy, kết quả ablation, kết quả độ nhạy và biên bản chấm lại độc lập. Tiêu chí hoàn thành là chạy xong lượt xác nhận đúng một lần theo thẻ đã khóa, bản chấm lại độc lập khớp hoàn toàn với kết quả từ dữ liệu thô, và mọi chế độ còn bất định về đuôi 0,1% được ghi rõ nhãn chưa phân định.

Ngoài bảy nhóm đối chứng lõi ở bảng trên, bảng bổ sung dưới đây liệt kê hai nhóm ngoài đường găng để khép kín đầy đủ đối chiếu theo hồ sơ §7 và §9. Nhóm thứ nhất là các bản chuyển thể công bố mở rộng tùy chọn (chỉ triển khai sau khi hoàn tất trọn vẹn nhóm đối chứng lõi và còn dư ngân sách GPU), gồm kiểu Eunoia (B5), trần slot kiểu ScaleRAN (B6), kiểu YinYangRAN tách riêng (B8a), kiểu CloudRIC tách riêng (B8b) và tương đương trên GPU của Concordia [11] (B11, tầng CPU trực tiếp với FlexRAN nằm ngoài phạm vi nếu không có phần cứng tương thích). Việc tách B8 thành B8a (chia SM định kỳ có chi phí cấu hình lại) và B8b (chặn grant theo nghẽn compute) tránh trộn lẫn hai cơ chế khác tầng. Nhóm thứ hai chỉ kích hoạt khi cổng P1 không qua và đề tài chuyển sang nhánh dự phòng thay L1 bằng tác vụ suy luận thứ hai có tải tương quan (hồ sơ §9), gồm đối chứng tầng ứng dụng dùng hồ sơ can nhiễu kiểu RAVAS [35] (FB1) và đối chứng điều chỉnh đồng thời kích thước batch cùng phần SM kiểu JSAS-MTMGS [36] khi các model camera dùng chung thân mạng (FB2). Cả FB1 và FB2 đều tinh chỉnh trên dữ liệu phát triển với cùng ngân sách $K_{\mathrm{tune}}$, cùng danh mục cấu hình và cùng sàn phục vụ $\underline{B}_{\mathrm{fb}}$ cho tác vụ đồng chạy.

| Mã bổ sung | Baseline | Mã nguồn | Chuyển thể | Tinh chỉnh |
|---|---|---|---|---|
| B5 (mở rộng tùy chọn) | Kiểu Eunoia [8] | Bài báo, mã chưa xác nhận | Dự báo slot kế từ tải gần đây, không đổi upload, xấp xỉ mặt nạ bằng Green Contexts | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| B6 (mở rộng tùy chọn) | Trần slot kiểu ScaleRAN [9] | SDK Aerial công khai, runtime chưa xác nhận | Cặp context tạo trước, chọn phần nhỏ nhất có đuôi dưới deadline. Báo riêng 0,5 ms gốc và 1,5 ms proxy | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| B8a (mở rộng tùy chọn) | Kiểu YinYangRAN [10] | PDF tác giả, mã chưa xác nhận | Điều phối SM theo chu kỳ quyết định có tính chi phí cấu hình lại, không sửa MAC | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| B8b (mở rộng tùy chọn) | Kiểu CloudRIC [23] | PDF tác giả, mã lập lịch chưa xác nhận | Chặn grant theo nghẽn compute ưu tiên độ tin cậy radio, suy luận AI không thấy chất lượng | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| B11 (mở rộng tùy chọn) | Tương đương trên GPU của Concordia [11] | Trang dự án tác giả, mã lập lịch chưa xác nhận | Dự báo WCET theo phân vị cho các bước PHY, cho mượn phần GPU rảnh và thu hồi tại biên khởi chạy kernel, đo phần không ngắt được còn lại | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| FB1 (dự phòng) | Kiểm soát tầng ứng dụng kiểu RAVAS [35] | Bản kỷ yếu SEC 2023, tái lập theo cơ chế | Chọn đồng thời model, độ phân giải, tốc độ khung và phần GPU dựa trên hồ sơ can nhiễu giữa các luồng | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |
| FB2 (dự phòng) | Chia GPU và batch kiểu JSAS-MTMGS [36] | Bản tác giả TMC 2025, tái lập theo cơ chế | Chọn đồng thời tần suất lấy khung, kích thước batch và phần SM khi các detector dùng chung thân mạng | Dữ liệu phát triển ($K_{\mathrm{tune}}$ lượt) |

Để tách riêng tác dụng của từng thành phần trong SameCell và kiểm tra sai số ước lượng chất lượng, chúng tôi thực hiện năm phép loại bỏ từng phần (AB1–AB5) cùng một phép đối chiếu hồ sơ chất lượng (AB-q) theo bảng dưới đây. Mọi biến thể ablation dùng chung luật EDF có bỏ job AI quá hạn. Mỗi biến thể giữ các thành phần bảo vệ L1 ngoài thành phần được nêu trong bảng.

| Mã ablation | Biến thể đánh giá | Thay đổi so với SameCell | Câu hỏi kiểm chứng |
|---|---|---|---|
| AB1 | Tắt Dự báo theo grant | Thay Dự báo theo grant bằng trung bình trượt hàm mũ (EWMA) dựa trên tải đã qua | Tín hiệu grant dự báo đóng góp bao nhiêu vào giảm sai số dự báo tải L1 và nâng $Q_{\min}$ |
| AB2 | Tắt Bảo vệ slot | Giữ Chọn cấu hình chung ở thang GOP nhưng thay phân vùng co giãn bằng phân vùng tĩnh bảo vệ đỉnh của B1 | Chia GPU động theo slot đóng góp bao nhiêu khi cấu hình camera đã điều phối theo thuế L1 |
| AB3 | Tắt Chọn cấu hình chung | Giữ Bảo vệ slot co giãn theo slot nhưng cố định cặp bitrate và detector tốt nhất của B1 | Điều phối cấu hình camera đóng góp bao nhiêu khi chỉ bảo vệ L1 theo slot |
| AB4 | Tắt chặn khởi chạy kernel AI | Giữ phân vùng SM theo slot nhưng tắt cơ chế chặn khởi chạy kernel AI dài gần biên slot (tương ứng ablation chỉ SM ở B7) | Tranh chấp băng thông bộ nhớ và phần kernel không ngắt được ảnh hưởng ra sao tới tỷ lệ trễ hạn $M$ và p99.9 của L1 |
| AB5 | Tắt thuế L1 ($\kappa_i = 0$) | Đặt $\kappa_i = 0$ trong Thuật toán 1 nhưng giữ nguyên tham lam trên lưới hai chiều theo PRB và năng lực AI | Nhận biết tải L1 nội sinh của từng camera đóng góp bao nhiêu ngoài thuật toán tham lam theo PRB và AI |
| AB-q | Thay $q_i(x)$ ước lượng bằng $q_i$ oracle | Giữ nguyên mọi ràng buộc nhân quả khác nhưng cấp đường cong chất lượng thực trên tập xác nhận | Sai số ước lượng $q_i(x)$ từ tập phát triển làm mất bao nhiêu phần lợi ích so với biết trước chất lượng |

Thứ tự phân tích kết quả tuân theo chuỗi chẩn đoán từng tầng nhằm tránh che khuất nguyên nhân thất bại. Trước hết, chúng tôi báo kết quả đầu cuối cho $Q_{\min}$ toàn chuỗi, $Q_{\min}$ trên cửa sổ tải đỉnh, timely mAP, $M$ và tỷ lệ trễ hạn L1 theo thời gian thực cùng khoảng tin cậy bootstrap khối ghép cặp, số khối hiệu dụng $K_{\mathrm{eff}}$ và cận trên một phía 95% (ghi rõ giới hạn bootstrap toàn số 0 và nhãn chưa phân định nếu chưa loại trừ được 0,1%). Tiếp theo là phân rã độ trễ theo từng chặng từ lúc chụp khung đến lúc có phản hồi, tách riêng thời gian truyền dữ liệu host tới device với thời gian từ lúc phát slot tới khi hoàn tất giải mã, đồng thời báo trung vị và p99.9 của trễ điều phối, tổng byte DRAM, CRC và BLER của proxy L1. Kế tiếp là sai số dự báo của thành phần Dự báo theo grant so với EWMA trên cửa sổ đo 100 ms. Về chất lượng phát hiện vật thể, chúng tôi dùng một quy tắc khớp một-một có xét lớp, quy tắc đúng hạn $R_f \le D_{app}$ và một mẫu số cố định cho mọi nhánh, có quy ước khung trống rõ ràng (tách riêng điểm trên tập khung có vật thể), báo riêng tỷ lệ báo động giả (false positive) và timely mAP, và lưu thêm chỉ số độ tươi kết quả trên khung gần nhất nếu đối chiếu với ARMA [29]. Ở thí nghiệm độ nhạy tùy chọn ngoài đường găng với Qwen2.5-VL-3B-Instruct [59], chúng tôi báo độ chính xác câu trả lời trên toàn bộ yêu cầu (tính 0 cho câu trả lời trễ hạn 1 s), đồng thời tách riêng tỷ lệ đạt hạn Hit@L, thời gian tới token đầu (TTFT), pha tiền xử lý thị giác và pha sinh token theo độ dài chuỗi và kích thước batch [15].

#### B2.4. Kế hoạch tiến độ và cổng dừng

Kế hoạch thực hiện kéo dài 9 tháng, từ 01/2027 đến 09/2027, chia theo từng tháng với sản phẩm đầu ra và điều kiện đi tiếp cụ thể. Hai tháng đầu (01/2027 và 02/2027) dành trọn cho Nội dung I, tức phép đo tiền đề và cổng dừng Gate 0 theo thiết kế ở hồ sơ §8. Mốc hai tháng này dài hơn mốc tuần 1–3 của dàn ý chung vì chủ nhiệm đề tài cần dựng, chuyển mã và kiểm chứng proxy giải mã LDPC CUDA trên L4 trước khi mở cửa sổ đo. Cửa sổ đo thực tế trên GPU vẫn giữ theo ngân sách 8 GPU-giờ chuẩn và trần cứng 24 GPU-giờ của hồ sơ §8. Đề tài chỉ triển khai các nội dung thiết kế và đánh giá đầy đủ từ tháng 3 sau khi Gate 0 đạt điều kiện. Toàn bộ các mốc tiến độ và ngưỡng dừng dưới đây là đề xuất và cần tác giả duyệt trước khi thực thi.

| Thời gian | Công việc chính | Sản phẩm đầu ra | Điều kiện đi tiếp (cổng dừng) |
|---|---|---|---|
| Tháng 1 (01/2027) | Tuần 1 tháng 1 (trước khi mở máy GCP chạy Gate 0), chủ nhiệm đề tài tải và đọc toàn văn AoRA [31] (chưa kiểm được toàn văn) và Qian và cộng sự [30] (chưa kiểm được toàn văn) qua quyền truy cập thư viện trường để kiểm tra lại mức định vị. Tiếp theo, dựng môi trường trên một máy GCP `g2-standard-4` (L4), triển khai proxy giải mã LDPC CUDA theo hướng dẫn Sionna RK 2.2.0 [38], kiểm chứng CRC so với bản CPU chuẩn và thứ tự BLER theo SNR. Chạy L1 một mình để kiểm tra deadline proxy 1,5 ms (tách jitter host). Chuẩn bị bộ sinh grant trên CPU kết hợp hỗn hợp MCS từ TRACTOR [45] trên đường găng (OAI RFsim [46] hoặc srsRAN/ZMQ [47] là tùy chọn kiểm chéo), mã hóa và giải mã khung trước ngoại tuyến ở 2 và 5 Mbit/s trên clip BDD100K [43], khóa $N_{PRB}$ cùng ca đại diện trong `config.json`, và profile YOLOX-tiny cùng YOLOX-s [44] trên dữ liệu hiệu chuẩn (seed 14 và 37). | Cập nhật định vị sau khi đọc AoRA và Qian, mã dựng proxy đã ghim phiên bản, báo cáo kiểm CRC và thứ tự BLER, hồ sơ thời gian L1 chạy riêng, tệp `config.json` khóa $N_{PRB}$ và ca đại diện, tập trace grant cùng hồ sơ profile codec và detector trên dữ liệu hiệu chuẩn. | Cổng P1 theo bảng quyết định thống nhất ở Nội dung I: tái lập được CRC chuẩn trên TB không nhiễu, giữ đúng thứ tự BLER theo SNR và tồn tại ca một cell đại diện đạt p99.9 $\le 1{,}5$ ms cùng $M \le 0{,}1\%$ khi chạy riêng. Nếu P1 không qua, kích hoạt nhánh dự phòng theo hồ sơ §9. Nếu P1 chưa kết luận khi chạm trần 24 GPU-giờ, dừng, báo chưa kết luận và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán), thống nhất với bảng quyết định ở Nội dung I. |
| Tháng 2 (02/2027) | Hoàn tất Nội dung I trên L4. Đồng chạy chuỗi đồng pha và chuỗi lệch pha đủ ít nhất 100.000 slot mang tải cho từng nhánh và từng hỗn hợp MCS trên tập giữ riêng (seed 107, 223 và 419), chia tối thiểu 20 khối có seed độc lập hoặc chuỗi trace phân biệt (báo số khối hiệu dụng $K_{\mathrm{eff}}$ theo công thức khóa trước trong `config.json` và tiêu chí chưa phân định nếu bootstrap toàn số 0). Chạy đủ nhóm cùng tài nguyên B1, B2, B3 xoay vòng, B7 (kèm B7-TM), B10, chính sách nhân quả đơn giản và oracle khả thi (GPU riêng B4 báo riêng). Chạy lại khắc phục nếu phát hiện lỗi thiết lập trong trần cứng 24 GPU-giờ của Gate 0 (chạm trần chưa kết luận thì dừng và báo). Rà soát độc lập từ dữ liệu thô và đối chiếu lại mức định vị đã cập nhật từ tuần 1 tháng 1. | Các tệp `out/premise/config.json`, `slots.csv`, `frames.csv`, `summary.json`, biên bản phán quyết Đạt, Không đạt hoặc Chưa kết luận cho P1–P5 kèm số khối hiệu dụng và khoảng tin cậy theo khối. | Cổng dừng Gate 0 (P2–P5) theo đúng bảng quyết định thống nhất ở Nội dung I (hồ sơ §8). Nếu P3 không qua thì bỏ phát biểu tương quan và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán). Nếu P2, P4 hoặc P5 không qua hay chưa kết luận trong trần 24 giờ, thực hiện đúng hành động dừng và báo tương ứng. |
| Tháng 3 (03/2027) | Triển khai Nội dung II. Đo thuế L1 $\kappa_i(\mathrm{MCS}_i)$ trên L4 theo MCS, SNR và số lớp, báo riêng phần ước lượng kênh bị bỏ qua trong proxy. Đo phân phối độ trễ từ lúc phát grant tới lúc job AI của khung tương ứng được phát. Xây dựng thành phần Dự báo theo grant và so sai số dự báo trên cửa sổ đo 100 ms với EWMA trên dữ liệu phát triển. Chuẩn hóa tập log đồng bộ grant, L1, khung và chất lượng. | Bảng đặc trưng thuế L1 $\kappa_i(\mathrm{MCS}_i)$ trên L4, phân phối trễ grant tới khung, báo cáo sai số dự báo theo grant so với EWMA, đặc tả định dạng bộ log đồng bộ. | Cổng G1: sai số dự báo theo grant nhỏ hơn EWMA trên dữ liệu phát triển và $\kappa_i(\mathrm{MCS}_i)$ thể hiện sự khác biệt đo được giữa các mức MCS hoặc chế độ tải. Nếu không đạt, loại bỏ hoặc đơn giản hóa thành phần dự báo theo bằng chứng đo được. |
| Tháng 4 (04/2027) | Triển khai Nội dung III. Cài đặt hoàn chỉnh ba thành phần của SameCell (Dự báo theo grant, Bảo vệ slot theo Thuật toán 2 và Chọn cấu hình chung theo Thuật toán 1) dùng các CUDA Green Contexts tạo sẵn [40] trên L4 (MPS phân vùng tĩnh [39] chỉ dùng cho đối chứng tĩnh B1). Đo thời gian chuyển phân vùng tạo sẵn trên L4. Cài đặt cơ chế dự phòng khi ước lượng sai và kiểm tra ràng buộc sàn lưu lượng nền $\underline{B}_{\mathrm{UL}}$. Mở rộng `calc/samecell.py` thành mô hình sự kiện T0 đã hiệu chỉnh. | Mã nguồn SameCell có kiểm thử đơn vị và tích hợp, số đo thời gian chuyển phân vùng và overhead quyết định trên L4, mô hình sự kiện T0. | Cổng G2: tổng overhead vòng slot nhỏ hơn biên an toàn $\delta_{L1}$ cho deadline proxy 1,5 ms, cơ chế dự phòng chuyển về phân vùng đỉnh B1 hoạt động đúng khi bơm nhiễu dự báo, và T0 xác nhận oracle khả thi luôn trội hơn hoặc bằng B1 trên các ca nhỏ đếm hết được. |
| Tháng 5 (05/2027) | Hoàn thiện Nội dung IV và dựng đầy đủ bảy nhóm đối chứng lõi (B0, B1 kèm B2 và B1-MCS, B3 xoay vòng, B4 báo riêng, B7 kèm B7-TM, B9, B10) cùng O và U (ưu tiên hoàn tất nhóm lõi trước khi bổ sung tùy chọn B5, B6, B8a, B8b, B11 nếu dư giờ, và thêm FB1 cùng FB2 nếu đang chạy nhánh dự phòng). Tinh chỉnh mọi đối chứng có tham số trên cùng tập dữ liệu phát triển (seed 14 và 37) trong cùng ngân sách $K_{\mathrm{tune}}$ lượt, chỉ ước lượng $q_i(x)$ từ tập phát triển. Kiểm tra tính công bằng của luật bỏ job quá hạn và cơ chế chặn khởi chạy kernel ngắn trên các nhánh ghép cặp. | Hệ thực nghiệm tái lập được với nhóm đối chứng lõi đã tinh chỉnh, nhật ký tinh chỉnh trên dữ liệu phát triển, báo cáo kiểm chứng cơ chế từng baseline. | Cổng G3: mọi baseline chạy ổn định không rò rỉ tập giữ riêng, bản chuyển thể SMEC [62] và các hệ thống AI-RAN giữ đúng cơ chế cốt lõi trên ca chuẩn, mọi nhánh tuân thủ sàn lưu lượng nền $\underline{B}_{\mathrm{UL}}$. |
| Tháng 6 (06/2027) | Triển khai Nội dung V pha 1. Chốt bảng tham số và khóa thẻ dự đoán bằng mã hash trước lượt xác nhận. Chạy xác nhận đúng một lần trên dữ liệu giữ riêng (seed 107, 223 và 419) cho hai hỗn hợp MCS, 4 và 8 camera. Commit toàn bộ dữ liệu thô trước khi chấm. Giao một agent độc lập chấm lại toàn bộ chỉ số từ dữ liệu thô theo đúng thẻ đã khóa. | Thẻ dự đoán đã khóa hash, dữ liệu thô đã commit, bảng kết quả chính cho $Q_{\min}$ và $M$ kèm khoảng tin cậy bootstrap khối ghép cặp, biên bản chấm lại độc lập. | Cổng G4: biên bản chấm lại độc lập khớp hoàn toàn với kết quả báo cáo. Nếu khoảng tin cậy của $M$ cắt ngưỡng 0,1%, mở rộng đo trong ngân sách dự phòng trước khi kết luận. Các ca vẫn còn bất định được giữ nhãn chưa phân định. |
| Tháng 7 (07/2027) | Triển khai Nội dung V pha 2. Chạy năm phép ablation AB1–AB5 và đối chiếu AB-q, phân rã độ trễ theo chặng, đo p95 chậm thêm của lưu lượng nền và mức tiêu thụ thời gian GPU. Thực hiện quét độ nhạy cho 12 camera, tỷ lệ lưu lượng camera 0, 20, 50 và 80% (giả định), thời gian suy luận 1,5–6 ms mỗi khung (giả định trước khi profile) và deadline proxy 0,5 ms so với 1,5 ms. Chỉ nếu hoàn tất toàn bộ phần detector và còn dư ngân sách, chạy phần tùy chọn ngoài đường găng với Qwen2.5-VL-3B-Instruct [59] qua vLLM 0.10.2 [60] ở deadline 1 s. | Bảng ablation AB1–AB5 và AB-q, biểu đồ độ nhạy, dữ liệu độ nhạy VLM ngoài đường găng (nếu chạy), sổ số liệu và sổ trích dẫn truy xuất về tệp gốc. | Cổng G5: mọi con số dự kiến đưa vào bài báo được kiểm tra tự động từ dữ liệu thô đã commit và giữ đúng phạm vi phát biểu cho proxy L1 trên L4. |
| Tháng 8 (08/2027) | Tổng hợp biểu đồ tái lập từ mã nguồn. Viết bản thảo long paper tiếng Anh theo cấu trúc của venue mục tiêu và bản báo cáo tổng kết NCKH sinh viên tiếng Việt. Thực hiện kiểm tra ký hiệu, đối chiếu từng câu trích dẫn trực tiếp với PDF gốc bởi hai bên độc lập và rà soát văn phong 3C. | Bản thảo long paper v1, báo cáo tổng kết NCKH sinh viên v1, gói hiện vật sơ bộ. | Cổng G6: hoàn tất rà soát chéo số liệu, ký hiệu và phạm vi phát biểu. Chủ nhiệm đề tài sẵn sàng trình bày toàn bộ mô hình, giả định và kết quả trước cán bộ hướng dẫn. |
| Tháng 9 (09/2027) | Tiếp thu nhận xét của TS. Huỳnh Văn Đặng, chỉnh sửa bản thảo và báo cáo tổng kết. Đóng gói mã nguồn, tập log đồng bộ tuân thủ điều khoản giấy phép của từng dữ liệu và phần mềm nguồn. Nộp báo cáo nghiệm thu đề tài NCKH sinh viên tại UIT và hoàn thiện hồ sơ nộp bài hội nghị. | Báo cáo nghiệm thu cuối cùng, gói mã nguồn và dữ liệu công bố, bản thảo hoàn chỉnh sẵn sàng nộp venue mục tiêu. | Hoàn thành nghiệm thu đúng hạn và lưu trữ đầy đủ hiện vật, sổ số liệu cùng nhật ký chạy. |

Nguyên tắc xử lý khi một cổng dừng không qua là bất biến trong suốt 9 tháng và khớp hoàn toàn với bảng quyết định ở Nội dung I. Nếu P1 không qua ở tháng 1, đề tài chuyển thẳng sang nhánh dự phòng ở hồ sơ §9 thay vì gượng ép bảo vệ proxy lỗi. Nếu P2 không qua, đề tài dừng phát biểu về NR, báo kết quả và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán). Nếu P3 không qua (dừng phát biểu hoặc chưa kết luận), đề tài bỏ phát biểu tương quan và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán). Nếu P4 hoặc P5 không qua (hoặc nhánh dự phòng không đạt ngưỡng 0,03 so với FB1 và FB2), đề tài dừng phát triển bộ điều khiển, báo kết quả và quay lại bước chọn bài toán. Nếu bất kỳ cổng nào vẫn chưa kết luận khi chạm trần cứng 24 GPU-giờ của Gate 0, đề tài dừng ngay và báo tác giả, không tự kéo dài ngân sách. Chúng tôi tuyệt đối không thay đổi tham số cho khắc nghiệt hơn để cứu kết quả, chẳng hạn tăng hay hạ $N_{PRB}$ sau khi thấy kết quả, lọc riêng các đoạn MCS xấu hoặc tiêm tần suất suy luận nhân tạo. Mọi chi tiêu tài nguyên đám mây ở từng tháng đều cần chủ nhiệm đề tài duyệt trước khi khởi chạy.

#### B2.5. Tài nguyên tính toán và dự toán

Các đơn giá máy ảo dưới đây lấy từ bảng giá Google Cloud cho Iowa ngày 12/12/2026 (hồ sơ §6). Đơn giá truyền VPC lấy từ hồ sơ §5. Bảng giá tham chiếu liệt kê máy ảo dùng cho đề tài và các tùy chọn so sánh đã được xác minh trong hồ sơ. Hạn mức cấp phát máy ảo (quota) và khả năng còn máy Spot tại thời điểm chạy thực tế chưa được kiểm, và giá Spot có thể thay đổi theo thị trường [63].

| Tài nguyên đám mây (vùng Iowa `us-central1-a`) | Cấu hình chính | Đơn giá đã tra (12/12/2026) | Vai trò và ghi chú | Nguồn |
|---|---|---|---|---|
| GCP `g2-standard-4` chạy theo giờ (on-demand) | 1 GPU NVIDIA L4 (24 GB VRAM, 58 SM), 4 vCPU, 16 GiB RAM | 0,706832276 USD/giờ | Máy chủ đo chính cho Gate 0 và lượt xác nhận, giữ phép đo thời gian liền mạch trong một lượt | [48], [56], [64], [52], [53] |
| GCP `g2-standard-4` dạng Spot | 1 GPU NVIDIA L4, 4 vCPU, 16 GiB RAM | 0,423016 USD/giờ | Tùy chọn tiết kiệm cho các lượt biên dịch hoặc thử nghiệm không nhạy thời gian nếu có sẵn máy | [63] |
| GCP `a2-highgpu-1g` dạng Spot | 1 GPU NVIDIA A100 | 2,20401 USD/giờ | Ngoài dự toán cơ sở. Chỉ tham khảo nếu cần kiểm MIG về sau (vẫn cần xác minh riêng hỗ trợ ACAR và thời gian) | [63], [13] |
| GCP `a3-highgpu-1g` dạng Spot | 1 GPU NVIDIA H100 | 6,587557589 USD/giờ | Ngoài dự toán cơ sở. Chỉ tham khảo cho cấu hình cao hơn | [63] |
| Mạng VPC giữa các zone (inter-zone) | Truyền dữ liệu giữa hai zone | 0,01 USD/GiB | Ước lượng cho một chặng tính phí (hồ sơ §5). Tám camera ở 8 Mbit/s tạo 28,8 GB/giờ, khoảng 26,82 GiB/giờ. Phí truyền là 26,82 × 0,01 ≈ 0,268 USD/giờ. Cộng 0,706832276 USD/giờ cho một máy L4, chi phí tăng thêm khoảng 0,975 USD/giờ | [65] |

Ngân sách tính toán cho Gate 0 (Nội dung I, tháng 1 và tháng 2) lấy nguyên từ hồ sơ §8 trên một máy `g2-standard-4` chạy theo giờ (on-demand). Tổng ngân sách tiêu chuẩn của Gate 0 là 8 GPU-giờ, với chi phí $8 \times 0{,}706832276 \approx 5{,}65$ USD. Phân bổ gồm 2 GPU-giờ để biên dịch, kiểm chứng proxy và đo L1 chạy riêng, 2 GPU-giờ để đo hồ sơ codec, detector và đồng chạy ngắn, 3 GPU-giờ cho các nhánh ghép cặp trên tập giữ riêng, và 1 GPU-giờ để chạy lại một lỗi thiết lập đã chẩn đoán hoặc một lượt mở rộng đo. Trần cứng của Gate 0 là 24 GPU-giờ, tương ứng $24 \times 0{,}706832276 \approx 16{,}96$ USD. Nếu công việc dựng, kiểm proxy và đo chạm trần cứng 24 GPU-giờ mà chưa hoàn tất phán quyết thì dừng ngay và báo tác giả, không vượt trần. Nếu Gate 0 không qua, chi phí thuê GPU cho Gate 0 bị giới hạn ở mức dự toán trần 16,96 USD theo đơn giá trên.

Các hạng mục sau Gate 0 chỉ được giải ngân sau khi Gate 0 đạt điều kiện. Mọi số giờ dưới đây ngoài phần Gate 0 của hồ sơ §8 đều là ước lượng và được tính thống nhất theo đơn giá on-demand 0,706832276 USD/giờ để đưa ra cận trên an toàn khớp với mục A3.

| Hạng mục theo giai đoạn | Loại số liệu | Số giờ L4 | Phép tính chi phí (USD) | Kết quả (USD) |
|---|---|---|---|---|
| Nội dung I, Gate 0 tiêu chuẩn (tháng 1–2) | Hồ sơ §8 | 8 | $8 \times 0{,}706832276$ | 5,65 |
| Phần mở rộng trong trần cứng Gate 0 (khi cần chạy lại hoặc mở rộng mẫu đuôi) | Hồ sơ §8 (trần 24 giờ trừ 8 giờ chuẩn) | 16 | $16 \times 0{,}706832276$ | 11,31 |
| Nội dung II, đo thuế L1 $\kappa_i(\mathrm{MCS}_i)$ và kiểm chứng dự báo theo grant (tháng 3) | Ước lượng | 20 | $20 \times 0{,}706832276$ | 14,14 |
| Nội dung III–IV, phát triển SameCell, đo chuyển phân vùng, tinh chỉnh nhóm đối chứng lõi (tháng 4–5) | Ước lượng | 40 | $40 \times 0{,}706832276$ | 28,27 |
| Nội dung V, xác nhận giữ riêng, ablation AB1–AB5 và AB-q, quét độ nhạy (VLM ngoài đường găng nếu dư giờ, tháng 6–7) | Ước lượng | 48 | $48 \times 0{,}706832276$ | 33,93 |
| Dự phòng chạy lại sau chấm độc lập hoặc mở rộng đo khi khoảng tin cậy cắt 0,1% | Ước lượng | 12 | $12 \times 0{,}706832276$ | 8,48 |
| Đĩa lưu trữ (disk), truyền dữ liệu ra ngoài (egress) và máy ảo CPU phụ trợ (nếu thuê ngoài máy cá nhân) | Chưa có đơn giá trong hồ sơ | Chưa tính | Chưa tính | Chưa tính |
| Tổng dự toán phần GPU 9 tháng (gồm trần cứng 24 giờ của Gate 0) | Ước lượng (khớp A3) | 144 | $144 \times 0{,}706832276$ | 101,78 |

Chi phí thực tế cho phần phát triển không nhạy thời gian ở tháng 4 và tháng 5 có thể thấp hơn nếu chuyển một phần sang máy Spot `g2-standard-4` với đơn giá 0,423016 USD/giờ [63], nhưng mọi lượt đo thời gian xác nhận vẫn dùng on-demand để tránh ngắt quãng. Tổng ước lượng 101,78 USD ở bảng trên chỉ tính giờ thuê GPU L4. Chi phí đĩa lưu trữ, máy ảo CPU phụ trợ, phí truyền dữ liệu ra ngoài (egress) và bất kỳ lượt thử tùy chọn nào trên A100 hay H100 đều ghi là chưa tính vì hồ sơ không có đơn giá cho các hạng mục này.

Bên cạnh máy ảo GCP, đề tài tận dụng hai lớp tài nguyên không tốn phí đám mây để giảm giờ thuê GPU. Lớp thứ nhất là Kaggle với GPU T4 16 GB và Google Colab miễn phí. Theo hồ sơ §6, T4 có compute capability 7.5 [54], TensorRT 10.x hỗ trợ từ SM 7.5 trở lên [57], nhưng T4 không có MIG [13], không hỗ trợ phân vùng tĩnh MPS (chỉ hỗ trợ từ kiến trúc Ampere trở lên [39]) và không phù hợp với BF16 cho mô hình VLM. Do đó môi trường Kaggle T4 và Colab chỉ dùng để kiểm tra tính đúng của mã nguồn, kiểm thử đường ống YOLOX FP16 và thử nạp mô hình trước khi mở máy L4, tuyệt đối không dùng cho bất kỳ số liệu thời gian nào của đề tài. Lớp thứ hai là máy tính cá nhân của tác giả, đảm nhận toàn bộ công việc CPU ngoại tuyến trước cửa sổ GPU, gồm chạy mô hình sự kiện T0 mở rộng từ `calc/samecell.py`, mã hóa và giải mã khung trước ngoại tuyến các clip BDD100K ở nhiều bitrate (tránh nghẽn 4 vCPU trên `g2-standard-4`), phân tích hỗn hợp MCS từ TRACTOR, chạy bộ sinh grant CPU (và tùy chọn kiểm chéo OAI RFsim hoặc srsRAN/ZMQ ở quy mô nhỏ), tính IoU từ đầu ra đã lưu và chạy bootstrap khối ghép cặp. Sau mỗi phiên đo trên GCP, máy ảo phải được dừng hoàn toàn để tránh phát sinh chi phí ngoài kế hoạch.

#### B2.6. Kiến thức cần chuẩn bị và phân công

Chủ nhiệm đề tài là sinh viên năm 3 thuộc Khoa Mạng máy tính và Truyền thông, Trường Đại học Công nghệ Thông tin, ĐHQG-HCM. Vì đề tài nằm ở giao điểm giữa lớp vật lý 5G NR, chia sẻ tài nguyên GPU và suy luận video theo thời hạn, bảng dưới đây chia các mảng kiến thức cần chuẩn bị theo mức độ ưu tiên để sinh viên năm 3 tự học có lộ trình trong hai tháng đầu và suốt quá trình thực hiện.

| Mảng kiến thức | Nội dung cụ thể cần nắm | Giai đoạn chuẩn bị và mức ưu tiên |
|---|---|---|
| Lớp vật lý 5G NR và lập lịch uplink | Cấu trúc slot theo numerology $\mu=1$ (TS 38.211 [66]), ánh xạ PRB, MCS và cách tính lượng tử hóa TBS (TS 38.214 [42]), các trường grant PUSCH trong OAI (`NR_sched_pusch` [41]) và nhật ký srsRAN [50], nguyên lý giải mã LDPC, kiểm tra CRC và đường cong BLER theo SNR. | Tháng 1, cần học sâu trước khi dựng proxy và diễn giải kết quả P1–P2. |
| Lập trình CUDA và cơ chế chia GPU | Kiến trúc SM và băng thông bộ nhớ của L4 [52], [53], đo thời gian bằng CUDA event so với đồng hồ host đơn điệu (tách jitter host), phân vùng tĩnh MPS cho B1 [39], CUDA Green Contexts tạo sẵn cho bảo vệ slot [40], [55], giới hạn không ngắt được của kernel đang chạy và tranh chấp băng thông DRAM của cả kernel ngắn [7], cùng thao tác đọc profile trên Nsight. | Tháng 1 và tháng 2, cần học thực hành trực tiếp để tránh sai số đo thời gian. |
| Suy luận video và đánh giá chất lượng | Mã hóa và giải mã khung ngoại tuyến theo bitrate và chu kỳ GOP trên tập BDD100K [43], suy luận YOLOX-tiny và YOLOX-s qua TensorRT FP16 [44], [57], ghép hộp bao một-một có xét lớp để tính mIoU đúng hạn và timely mAP (gồm quy ước khung trống), cùng cách vận hành phần VLM tùy chọn ngoài đường găng Qwen2.5-VL-3B qua vLLM [59], [60]. | Tháng 1 đến tháng 3, mức vừa, bám sát tài liệu chính thức của thư viện. |
| Thống kê đuôi hiếm và thiết kế thực nghiệm | Tính phân vị p99.9 theo hạng gần nhất, cận trên một phía 95% cho biến cố hiếm, kiểm tra độc lập khối và số khối hiệu dụng $K_{\mathrm{eff}}$, giới hạn bootstrap toàn số 0, bootstrap khối ghép cặp cho dữ liệu chuỗi có tương quan, quy trình tách tập phát triển và xác nhận, khóa thẻ dự đoán bằng hash và chấm lại độc lập. | Tháng 2 trước khi chốt Gate 0 và tháng 6 trước lượt xác nhận. |
| Vận hành bộ sinh grant, RAN tùy chọn và quản trị cloud | Vận hành bộ sinh grant CPU từ TRACTOR trên đường găng (cùng tùy chọn OAI RFsim [46] hoặc srsRAN Project `release_25_10` [49] với broker ZMQ [47]), quản lý máy ảo GCP `g2-standard-4` và kiểm soát chi phí, rà soát điều khoản giấy phép nguồn mở (Apache 2.0, AGPL-3.0, CSSL v1.0, MIT và điều khoản dữ liệu nghiên cứu BDD100K [67]). | Tháng 1, rà soát xuyên suốt khi đóng gói hiện vật. |

Phân công vai trò tách bạch rõ giữa chủ thể con người (chịu trách nhiệm khoa học và quyết định) và các công cụ hỗ trợ AI (chỉ thực hiện nhiệm vụ kỹ thuật theo chỉ đạo và luôn được gắn nhãn là hỗ trợ AI).

| Vai trò | Đơn vị hoặc loại hình | Phạm vi công việc cụ thể | Ranh giới quyền hạn |
|---|---|---|---|
| Chủ nhiệm đề tài (Đoàn Văn Tài) | Sinh viên năm 3, Khoa MMT&TT, UIT | Chọn hướng nghiên cứu, quyết định phạm vi đề tài và các ngưỡng dừng (như mức 0,03 và sàn 0,50), quyết định chuyển nhánh dự phòng hay dừng khi cổng không qua, tải toàn văn các bài qua nguồn trường (AoRA, Qian và cộng sự) ngay tuần 1 tháng 1 trước Gate 0, duyệt mọi lượt chạy có phí trên GCP, rà soát và duyệt toàn bộ văn bản, trình bày lý thuyết và kết quả trước cán bộ hướng dẫn và hội đồng. | Sở hữu toàn bộ quyết định khoa học, ngân sách và nội dung cuối cùng. Hiện tại bản thuyết minh này vẫn ở trạng thái chưa xác nhận vì tác giả chưa duyệt và chưa trả lời Phụ lục C. |
| Cán bộ hướng dẫn (TS. Huỳnh Văn Đặng) | Giảng viên hướng dẫn, UIT | Định hướng bài toán, góp ý cấu trúc phương pháp, rà soát thiết kế thực nghiệm, kiểm tra tính nhất quán theo quy tắc 3C, đánh giá tiến độ tại các cổng dừng và góp ý cho bản thảo công bố. | Quyết định chuẩn mực học thuật và yêu cầu hình thức của nhóm nghiên cứu. |
| Hỗ trợ AI: Claude | Công cụ trợ lý AI | Hỗ trợ lập kế hoạch, soạn brief kỹ thuật, soạn dự thảo mô hình và bản thảo văn bản, kiểm tra công thức, ký hiệu, đối chiếu số liệu với tệp gốc, rà soát văn phong 3C và tổng hợp báo cáo sau từng chặng. | Chỉ là hỗ trợ AI. Không tự quyết đổi câu hỏi nghiên cứu, không tự thay thế việc đọc và duyệt của tác giả, không tự thực hiện hành động trả phí. |
| Hỗ trợ AI: Codex | Công cụ trợ lý AI | Hỗ trợ lập trình và kiểm thử (mô hình T0, harness proxy L1, hệ thống SameCell, các baseline, kịch bản đo và vẽ hình), thực thi các lượt chạy máy tính và GCP theo ủy quyền, tra cứu tài liệu kỹ thuật công khai và thực hiện kiểm tra độc lập ở chế độ chỉ đọc (chấm lại dữ liệu thô, dựng danh mục trích dẫn B4, kiểm tra số liệu tự động). | Chỉ là hỗ trợ AI. Không tự quyết hướng khoa học và không sửa các tệp đã khóa. |
| Hỗ trợ AI: Gemini (Gemini 4 Neon) | Công cụ trợ lý AI | Hỗ trợ phản biện độc lập, phát hiện lỗ hổng thiết kế, đóng vai phản biện hội nghị và rà soát trực quan bản thảo. Trong bản thuyết minh này, Gemini hỗ trợ soạn tiếp các phần còn thiếu theo brief cụ thể và cập nhật bản v2 theo danh sách sửa của Claude để kiểm lại. | Chỉ là hỗ trợ AI. Mọi nội dung dự thảo đều cần kiểm tra chéo bởi Claude và duyệt của chủ nhiệm đề tài. |

Mọi văn bản, mã nguồn và kiểm tra do Claude, Codex hoặc Gemini hỗ trợ đều phải được ghi rõ nguồn gốc trong nhật ký dự án (như Phụ lục D). Các công cụ AI không được ghi nhận là tác giả và không thay thế năng lực hiểu biết hay nghĩa vụ trình bày của chủ nhiệm đề tài. Việc khai báo sử dụng công cụ AI khi nộp bài hội nghị sẽ tuân thủ quy định của từng venue và do tác giả quyết định.

#### B2.7. Rủi ro và phương án

Bảng dưới đây tổng hợp chín rủi ro kỹ thuật, phương pháp và tài liệu của đề tài, tích hợp đầy đủ năm lưu ý cốt lõi của giai đoạn rà soát thiết kế, cảnh báo chiếu phần SM trên L4 của Phụ lục B.2, phạm vi dự phòng ở hồ sơ §9 và khoảng trống toàn văn ở danh mục cần tải.

| Rủi ro | Dấu hiệu sớm | Phương án ứng phó và giới hạn phát biểu |
|---|---|---|
| Độ trung thực của proxy L1 trên L4 khác L1 sản xuất. Aerial ACAR 26-2 chỉ liệt kê gNB đạt chuẩn là MGX ARC Pro, Grace Hopper MGX và DGX Spark, cùng cấu hình Capgemini L2+ [14]. L4 chỉ được nêu trong cấu hình ARC-Compact kèm Grace C1 và ConnectX-7 [6], [37], không gồm máy `g2-standard-4` đứng riêng. L4 không có MIG [13]. | Bộ giải mã LDPC CUDA của Sionna RK không tái lập được hành vi theo MCS hoặc độ nhạy băng thông so với báo cáo trên GH200 và H200, hoặc thiếu phần chi phí ước lượng kênh và fronthaul. | Kiểm CRC chuẩn với CPU và thứ tự BLER theo SNR trước mọi phép đo đồng chạy. Chia GPU bằng MPS phân vùng tĩnh [39] chỉ cho B1 và bằng các CUDA Green Contexts tạo sẵn [40] cho bảo vệ slot động. Báo riêng thời gian truyền host tới device với thời gian từ lúc phát slot tới khi xong. Giữ chặt mọi kết luận trong phạm vi proxy L1 trên L4 với deadline proxy 1,5 ms, tuyệt đối không viết như kết luận về L1 sản xuất. |
| Proxy L1 không qua cổng P1 (không khớp CRC, sai thứ tự BLER, không kiểm được dừng sớm hoặc không đạt p99.9 $\le 1{,}5$ ms khi chạy riêng ở ca đại diện). | Thất bại ở bước kiểm chứng tháng 1 của Nội dung I. | Kích hoạt ngay nhánh dự phòng theo hồ sơ §9 (mô tả ở đoạn sau bảng). Thay L1 bằng tác vụ suy luận thứ hai có tải tương quan với sự kiện camera trên cùng L4, bổ sung đối chứng FB1 (RAVAS [35]) và FB2 (JSAS-MTMGS [36]), và bỏ toàn bộ phát biểu về NR hay độ tin cậy AI-RAN. Nếu P1 chưa kết luận khi chạm trần 24 GPU-giờ (khoảng tin cậy đuôi 0,1% còn cắt ngưỡng hoặc bootstrap toàn số 0 chưa phân định được), dừng, báo chưa kết luận và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán), thống nhất với bảng quyết định ở Nội dung I. |
| Tín hiệu GPU của một cell trên L4 có thể dưới ngưỡng 10% SM của cổng P2. Phép chiếu giả định ở Phụ lục B.2 cho thấy L1 một cell chỉ chiếm khoảng 6,21–8,87% SM của L4, thấp hơn ngưỡng 10% của cổng P2. | Phép đo Gate 0 trên L4 (sau khi tách jitter host) cho thời gian SM chuẩn hóa dưới 10% và tranh chấp bộ nhớ cùng chặn thêm dưới 0,05 ms vào p99.9. | Không làm nhẹ kết quả chiếu giả định này. Phép chiếu cho thấy Gate 0 có thể dừng ngay ở tín hiệu GPU (cổng P2), trừ khi phép đo trực tiếp tranh chấp bộ nhớ và chặn trên L4 cho thấy độ trễ thêm vào p99.9 từ 0,05 ms trở lên. Nếu P2 không qua, dừng phát biểu về NR, báo kết quả và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán). |
| Tiền đề về tương quan giữa tải L1 và tải AI yếu, bị trễ hoặc bị lưu lượng nền chi phối. Hồ sơ §1 chỉ rõ rằng tăng bitrate ở cùng tốc độ khung và cùng detector một tầng chỉ tăng số byte, không tự làm tăng số lần suy luận. Tương quan mạnh phụ thuộc cơ chế biến thiên tải suy luận theo hoạt động cảnh (như tầng hai theo sự kiện hoặc lọc khung chuyển động, bên cạnh tăng bitrate 3 lên 5 Mbit/s ở TR 22.867 §5.14.5 [1]) và có thể suy yếu do độ trễ hàng đợi hay lưu lượng nền. | Ở cổng P3, cận trên 95% của $\rho$ theo cửa sổ đo 100 ms (căn grant tới khung) nhỏ hơn 0,30 ở cả hai hỗn hợp MCS, hoặc $G_{\mathrm{lp}}\ge 0{,}03$ và khoảng tin cậy của $G_{\mathrm{dp}}$ nằm trong biên ±20% quanh $G_{\mathrm{lp}}$, hoặc rơi vào trạng thái chưa kết luận (điểm ước lượng $<0{,}30$ hoặc cận dưới $\le 0$). | Chạy và báo đúng kết quả cấu hình detector một tầng 30 khung/giây kể cả khi P3 không qua, đồng thời định nghĩa trước cơ chế biến thiên tải AI gắn cảnh BDD100K trong `config.json` (tuyệt đối không tiêm tần suất suy luận nhân tạo). Dùng cặp chuỗi đồng pha và lệch pha có cùng phân phối biên. Nếu P3 không qua, bỏ phát biểu tương quan và đưa về điểm quyết định của tác giả (nhánh dự phòng hoặc quay lại chọn bài toán), thống nhất với B2.3 và B2.4. |
| Luật đơn giản có thể thắng khi đo trên L4. Phép tính minh họa ở hồ sơ §5 dùng các giả định. Trong phép tính giả định ở tải đỉnh, phân vùng tĩnh kèm ưu tiên L1 đạt 11/24 khung và mIoU 0,348, GPU riêng (B4) đạt 17/24 và 0,538, quyết định nhận camera (admission, B3) đạt 16/24 và 0,507 nhưng camera bị loại có điểm 0, tốc độ thấp tĩnh (B2) đạt 18/24 và 0,450, còn ở vùng L1 chiếm 8% GPU thì tĩnh đạt 24/24 và không còn dư địa. Khoảng cách tương quan giả định là 3,96 điểm phần trăm. | Ở cổng P4 hoặc P5, một luật trong nhóm cùng tài nguyên $\max(\text{B1}, \text{B2}, \text{B3 xoay vòng}, \text{B7}, \text{B10})$ đã tiệm cận oracle khả thi khiến dư địa trên $Q_{\min}$ dưới 0,03 (hoặc GPU riêng B4 vượt xa dù dùng thêm thiết bị). | Đặt SameCell cạnh đầy đủ nhóm luật đơn giản cùng tài nguyên đã tinh chỉnh trong cùng ngân sách $K_{\mathrm{tune}}$ và cạnh oracle khả thi (báo riêng GPU riêng B4 kèm chi phí thiết bị). Giữ nhãn giả định cho toàn bộ phép tính ở hồ sơ §5 và để Gate 0 quyết định. Nếu P4 hoặc P5 không qua, báo kết quả âm trung thực và quay lại bước chọn bài toán, tuyệt đối không làm tham số khắc nghiệt hơn để cứu dư địa. |
| Nhiễu số liệu chưa được kiểm chứng từ giai đoạn đề xuất ý tưởng. | Xuất hiện tham số trong thiết kế hoặc mã nguồn không truy xuất được về hồ sơ bằng chứng hoặc khảo sát của đề tài. | Loại hoàn toàn các con số chưa kiểm khỏi mô hình và văn bản (khớp hồ sơ §4). Mọi tham số thực thi trên L4 chỉ được đưa vào thiết kế sau khi đo trực tiếp ở Nội dung I và II, có sổ số liệu đối chiếu bằng kịch bản độc lập. |
| Khoảng trống toàn văn của hai công trình gần là AoRA [31] (chưa kiểm được toàn văn) và Qian và cộng sự [30] (chưa kiểm được toàn văn). Theo danh mục thiếu toàn văn, AoRA (ACM SIGCOMM 2025, DOI `10.1145/3718958.3750517`) gặp HTTP 403 ở ACM và chỉ đọc được bản tóm tắt của trường KAIST, còn Qian và cộng sự (Computer Communications 2026, DOI `10.1016/j.comcom.2026.108607`) chỉ hiển thị tóm tắt và xem trước các mục. | Khi mở toàn văn, một trong hai bài đã đánh giá đồng thời điều khiển uplink camera và chia GPU động với L1 dưới ràng buộc đuôi, làm thay đổi mức định vị GẦN và CHƯA THẤY hiện tại. | Chủ nhiệm đề tài tải và đọc toàn văn hợp pháp qua quyền truy cập thư viện trường ngay trong tuần 1 tháng 1, trước khi mở máy GCP chạy Gate 0 (không dùng kho vi phạm bản quyền). Trước khi đọc xong toàn văn, chỉ trích thông tin đã có trong phần mở công khai kèm nhãn "(chưa kiểm được toàn văn)". Sau khi đọc, cập nhật mức định vị và bổ sung làm đối chứng nếu trùng phạm vi. |
| Tranh chấp bộ nhớ L2 và DRAM làm phá vỡ cách ly phân vùng SM, kể cả với các kernel AI ngắn chạy song song không bị chặn đầu hàng. Beaver §6.1 báo tỷ lệ trễ hạn 58–99% trên H200 khi chỉ dùng Green Contexts với co-tenant nặng bộ nhớ [7]. | p99.9 của proxy L1 vượt 1,5 ms dù đã tăng phần SM dành cho L1 và đã chặn kernel dài. | Đánh giá đồng thời tác vụ AI nặng bộ nhớ và tác vụ nặng tính toán. Đo độ chiếm dụng không ngắt được của từng kernel, thời gian chuyển phân vùng trên L4 và lưu lượng DRAM. Cấp cùng cơ chế chặn khởi chạy kernel ngắn cho cả B1 và SameCell, đồng thời đưa đối chứng ghép kênh thời gian B7-TM (luân phiên 100% SM L4 giữa L1 và AI) để đo riêng ảnh hưởng tranh chấp DRAM. |
| Rủi ro thống kê cho sự kiện đuôi 0,1%, thiếu dữ liệu lưu lượng triển khai thật và thiếu mã nguồn của các baseline AI-RAN. Báo cáo Ericsson Mobility tháng 11/2025 (tr. 2) không tách riêng tỷ lệ lưu lượng camera theo từng cell [68]. Mã nguồn chạy được của Beaver, Eunoia, ScaleRAN, YinYangRAN, Concordia và Pendulum chưa xác nhận công khai, và tệp thô Zenodo 10691661 của CloudRIC [24] (theo metadata DataCite, chưa truy cập được tệp thô) trả HTTP 403 khi truy cập tự động. | Khoảng tin cậy theo khối của $M$ cắt ngưỡng 0,1% sau lượt chạy chuẩn, bootstrap toàn số 0 không phân định được biến cố hiếm, hoặc bản chuyển thể baseline có hành vi lệch khỏi báo cáo gốc. | Ghi đủ tử số, mẫu số, số khối hiệu dụng $K_{\mathrm{eff}}$ và báo cả cận trên một phía lẫn khoảng theo khối (giữ nhãn chưa phân định nếu bootstrap toàn số 0 chưa loại trừ được 0,1%). Rút đường găng về bảy nhóm đối chứng lõi để bảo đảm chất lượng cài đặt, gắn nhãn chuyển thể rõ ràng (như "Beaver-inspired"), kiểm từng bản chuyển thể trên thiết lập đơn giản gần bài gốc trước khi so sánh đối đầu, và khai thác tối đa các hiện vật công khai đã xác nhận (SMEC [62], DecodeX [69], Nuberu [70], TRACTOR [71], R15-019 [72]). |

Phạm vi dự phòng theo hồ sơ §9 là van an toàn rõ ràng cho rủi ro lớn nhất về độ trung thực của proxy. Nếu cổng P1 không qua ở tháng 1 (hoặc không xác minh được cơ chế dừng sớm, nhiều dạng grant hay thời gian giải mã trên L4), đề tài không cố bảo vệ một mô hình L1 thiếu căn cứ. Thay vào đó, đề tài giữ nguyên bài toán phân tích video nhiều camera ở biên không dây với deadline 100 ms và sàn mIoU 0,50 mỗi camera, nhưng thay proxy L1 bằng một tác vụ suy luận thứ hai chạy thật trên cùng GPU L4 có tải phát sinh tương quan với sự kiện camera (chẳng hạn một đường ống phát hiện hoặc phân loại theo sự kiện). Phép kiểm chứng vẫn dùng cặp chuỗi đồng pha và lệch pha giữ nguyên phân phối biên, giữ nguyên sàn thông lượng $\underline{B}_{\mathrm{fb}}$ cho tác vụ suy luận đồng chạy bằng mức phân bổ cố định khả thi tốt nhất ở cùng tải và báo p95 chậm thêm của tác vụ đồng chạy. Điểm khác biệt then chốt của nhánh dự phòng là phải so sánh trực tiếp với các kiểm soát tầng ứng dụng đã công bố gồm FB1 (kiểu RAVAS [35]) và FB2 (kiểu JSAS-MTMGS [36]) trên cùng danh mục cấu hình và cùng sàn dịch vụ $\underline{B}_{\mathrm{fb}}$. Đề tài chỉ giữ nhánh dự phòng nếu tương quan tải hoặc thông tin chỉ báo tương quan giúp cải thiện $Q_{\min}$ ít nhất 0,03 so với các đối chứng đó. Mọi phát biểu của nhánh dự phòng giới hạn ở mức phòng thí nghiệm về tranh chấp bộ tăng tốc có tương quan và chất lượng ứng dụng, không kèm phát biểu về bộ giải mã NR, deadline slot hay độ tin cậy AI-RAN.

Danh sách tài liệu cần kiểm thêm (chưa có trong B4): truy vấn S27 của nhật ký tìm kiếm ngày 12/12/2026 ghi nhận công trình RA-MOSAIC cho phạm vi sàng lọc nhánh dự phòng. Tài liệu này chưa có mục trong danh mục trích dẫn của hồ sơ nên không trích ở B4 và được ghi vào danh sách cần kiểm thêm nếu kích hoạt nhánh dự phòng.

### B3. Kết quả dự kiến

#### B3.1. Đóng góp khoa học dự kiến

Mọi đóng góp dưới đây đều có điều kiện phụ thuộc vào kết quả thực đo của Gate 0 ở Nội dung I. Đề tài không hứa hẹn trước mức lợi ích nào trước khi chạy phép đo tiền đề trên L4.

Đóng góp 1 (gắn RQ1, có điều kiện khi qua cổng P1 đến P3). Đề tài cung cấp bộ phép đo có kiểm soát trên một GPU L4 chạy proxy L1 và suy luận YOLOX đồng thời, định lượng hệ số tương quan $\rho$ theo cửa sổ đo 100 ms, mức thuế L1 $\kappa_i(\mathrm{MCS}_i)$ theo hỗn hợp MCS và chênh lệch lợi ích giữa chuỗi đồng pha ($G_{\mathrm{dp}}$) với chuỗi lệch pha ($G_{\mathrm{lp}}$) có cùng phân phối biên. Ngay cả khi P2 hoặc P3 cho kết quả âm, phép đo vẫn đóng góp bằng chứng định lượng về ngưỡng tải mà tại đó ghép tải giữa L1 và suy luận trên một L4 là không đáng kể.

Đóng góp 2 (gắn RQ2, có điều kiện khi qua cổng P4). Đề tài lượng hóa dư địa cổng P4 giữa bộ tối ưu hậu kiểm khả thi (oracle khả thi) và toàn bộ nhóm luật đơn giản mạnh nhất cùng tài nguyên một L4 (B1, B2, B3 xoay vòng, B7 và B10) trên chỉ số $Q_{\min}$ dưới cùng ràng buộc $M \le 0{,}1\%$ và cùng sàn lưu lượng nền $\underline{B}_{\mathrm{UL}}$, đồng thời báo tách riêng hiệu số đối chiếu với GPU riêng (B4) kèm ngân sách thiết bị tăng thêm. Kết quả khoanh vùng rõ điều kiện nào một luật đơn giản đã đủ và điều kiện nào điều khiển chung tạo ra dư địa thực sự.

Đóng góp 3 (gắn RQ3, có điều kiện khi qua Gate 0 và lượt xác nhận giữ riêng). Nếu phép đo tiền đề xác nhận dư địa, chúng tôi cung cấp thiết kế và đánh giá hệ thống SameCell kết hợp Dự báo theo grant, Bảo vệ slot (CUDA Green Contexts tạo sẵn) và Chọn cấu hình chung theo tỷ số tăng chất lượng trên chi phí ba tài nguyên (PRB, GPU cho L1 và GPU cho AI), giữ nguyên firmware UE và bộ lập lịch MAC của vendor. Đánh giá trên tập giữ riêng cho biết phần dư địa mà bộ điều khiển nhân quả đạt được, chi phí overhead quyết định và mức chậm thêm p95 của lưu lượng nền, trong phạm vi proxy L1 trên L4 với deadline proxy 1,5 ms.

Đóng góp 4 (nhánh dự phòng có điều kiện, kích hoạt khi P1 không qua và vượt ngưỡng 0,03). Nếu proxy L1 không đạt điều kiện hợp lệ ở tháng 1, đề tài chuyển hướng đóng góp sang bộ bằng chứng thực nghiệm ghép cặp đồng pha và lệch pha về tranh chấp GPU có tương quan giữa dịch vụ phân tích video nhiều camera và một tác vụ suy luận đồng chạy trên L4, đối chiếu trực tiếp với RAVAS [35] và JSAS-MTMGS [36].

#### B3.2. Sản phẩm dự kiến

Sản phẩm mã nguồn gồm gói tái lập hoàn chỉnh cho mô hình sự kiện T0 (mở rộng từ `calc/samecell.py`), proxy giải mã LDPC CUDA dựa trên Sionna RK 2.2.0 [38], hệ thống SameCell, nhóm đối chứng lõi (cùng các đối chứng mở rộng tùy chọn nếu chạy, và FB1 cùng FB2 nếu đi theo nhánh dự phòng), bộ sinh grant CPU từ TRACTOR kèm tùy chọn kiểm chéo OAI RFsim [46] hoặc srsRAN/ZMQ [47], cùng kịch bản chấm điểm độc lập và sinh bảng hình. Việc công bố tuân theo giấy phép của từng thành phần nguồn (Apache 2.0 cho Sionna, YOLOX, vLLM và SMEC, AGPL-3.0 với srsRAN [49], CSSL v1.0 với OAI [73]).

Sản phẩm dữ liệu gồm tập log đồng bộ theo cùng đồng hồ giữa grant PUSCH, thời gian và bộ đếm SM cùng DRAM của proxy L1, độ trễ từng chặng của khung video và mIoU đúng hạn, xây dựng từ chuỗi video BDD100K [43] và hỗn hợp MCS của TRACTOR [45]. Đề tài không phân phối lại tệp gốc trái với điều khoản nghiên cứu của BDD100K [67], mà công bố kịch bản tái tạo và tập log phái sinh theo giấy phép tương thích.

Sản phẩm học thuật gồm báo cáo tổng kết đề tài NCKH sinh viên tại Trường Đại học Công nghệ Thông tin, ĐHQG-HCM, và một bản thảo bài báo dài (long paper) bằng tiếng Anh nếu đề tài vượt qua Gate 0 và lượt xác nhận.

Venue mục tiêu là hội nghị IEEE INFOCOM hoặc ACM MobiCom (kèm lựa chọn ACM MobiSys nếu trọng tâm nghiêng mạnh về hệ thống phân tích video biên di động). Lý do lựa chọn đến từ cách các công trình gần nhất trong hồ sơ được đánh giá tại cụm hội nghị này. Cụ thể, YinYangRAN [10] (chia GPU A100 giữa LDPC theo trace RAN thật và ML) và Pendulum [3] (chọn chung bitrate và CNN cho video biên) đều được đánh giá theo hướng kết hợp hệ thống thật và đối chứng đa chế độ tại IEEE INFOCOM. CloudRIC [23] (chặn grant theo tải compute với LDPC trên V100) và Nuberu [22] (điều khiển grant theo compute trên srsRAN) đăng tại ACM MobiCom. ARMA [29] (phối hợp RAN và GPU cho nhiều camera) đăng tại ACM MobiSys. Các đánh giá trên là căn cứ để chọn venue cho thiết kế thực nghiệm và bảng ablation của SameCell.

Venue dự phòng là tạp chí IEEE Transactions on Mobile Computing (TMC) hoặc hội thảo IEEE INFOCOM 6G AI-RAN Workshop. IEEE TMC là nơi công bố JSAS-MTMGS [36], phù hợp nếu đề tài cần không gian trình bày mở rộng cho nhiều chế độ tải hoặc đi theo nhánh dự phòng về tranh chấp GPU có tương quan. IEEE INFOCOM 6G AI-RAN Workshop là nơi công bố R15-019 [15], phù hợp cho bản báo cáo kết quả đo đạc và nguyên mẫu proxy L1 trên GPU biên quy mô nhỏ. Nếu Gate 0 cho kết quả âm có giá trị chẩn đoán về ranh giới ghép tải trên L4, tác giả và cán bộ hướng dẫn có thể cân nhắc gửi dạng bài đo đạc phân tích giới hạn tại hội thảo chuyên đề.

#### B3.3. Khả năng ứng dụng

Trong kịch bản thực tế, thiết kế của SameCell hướng tới các trạm 5G riêng hoặc điểm biên gắn GPU quy mô nhỏ theo mô hình kiến trúc như NVIDIA ARC-Compact [6], phục vụ cụm camera giám sát tại trạm biến áp công nghiệp (tương tự ca nghiên cứu 12 camera HD trong 3GPP TR 22.867 §5.14.5 [1]) hoặc ứng dụng AR tại chỗ yêu cầu thời gian phản hồi 100 ms [2]. Do SameCell không sửa firmware UE, không sửa bộ lập lịch MAC của nhà cung cấp và chỉ kết hợp đọc cấu trúc grant cục bộ với điều khiển bitrate ở tầng ứng dụng, giải pháp tôn trọng ranh giới sở hữu giữa nhà vận hành hạ tầng vô tuyến và bên triển khai dịch vụ camera.

Về hiệu quả khai thác hạ tầng, nếu Gate 0 và lượt xác nhận cho thấy lợi ích trong vùng tải mục tiêu, cơ chế điều phối chung giúp nâng chất lượng đúng hạn trên một GPU dùng chung thay vì phải đầu tư thêm GPU riêng (B4) kèm chi phí truyền dẫn và độ trễ mạng bổ sung (trong phép tính minh họa giả định ở hồ sơ §5, ước lượng cho một máy L4 bổ sung và một chặng VPC giữa hai zone là khoảng 0,975 USD/giờ theo phép tính ở B2.5, chi phí đĩa lưu trữ là chưa tính [48], [65]). Ngược lại, ở những vùng tải mà phép đo cho thấy luật tĩnh hoặc GPU riêng (B4) hiệu quả hơn, bản đồ điểm gãy của đề tài vẫn giúp kỹ sư hạ tầng chọn cấu hình cấp phát phù hợp dựa trên bằng chứng đo đạc.

Phạm vi ứng dụng của đề tài đi kèm hai giới hạn bắt buộc. Thứ nhất, mọi kết luận về L1 chỉ có hiệu lực cho proxy giải mã LDPC CUDA chạy trên một GPU L4 với deadline proxy 1,5 ms. Đề tài không cung cấp kết luận cho L1 sản xuất trên các nền tảng Aerial đạt chuẩn (như MGX ARC Pro, Grace Hopper MGX, DGX Spark và cấu hình Capgemini L2+ [14]), nơi tồn tại thêm ước lượng kênh, fronthaul và lập lịch thời gian thực cứng. Muốn chuyển giao sang triển khai sản xuất, hệ thống cần được đánh giá lại ở tầng T4 trên nền tảng đạt chuẩn. Thứ hai, nếu cổng P1 không qua và đề tài chuyển sang nhánh dự phòng theo hồ sơ §9, khả năng ứng dụng giới hạn trong bài toán quản lý tranh chấp GPU có tương quan giữa dịch vụ video và tác vụ suy luận nền trên máy chủ biên, không bao gồm phát biểu về độ tin cậy vô tuyến AI-RAN. Ngoài ra, hiệu quả thực địa còn phụ thuộc vào phân phối tần suất hoạt động camera và tỷ lệ lưu lượng nền tại từng trạm, vốn chưa có sẵn trong các báo cáo tổng hợp của nhà mạng [68] và cần được đo tại địa điểm triển khai.

### B4. Tài liệu tham khảo

[1] 3GPP, “Study on 5G Smart Energy and Infrastructure,” 3GPP TR 22.867, 2021. [Online]. Available: <https://www.3gpp.org/ftp/Specs/archive/22_series/22.867/22867-i20.zip>.

[2] Xiao Zhang et al., “Enabling SLO-Aware 5G Multi-Access Edge Computing with SMEC,” USENIX NSDI, 2026. arXiv:2601.19162.

[3] Juheon Yi et al., “Pendulum: Network-Compute Joint Scheduling for Efficient and Accurate MEC Live Video Analytics,” IEEE INFOCOM, 2026. doi: 10.1109/INFOCOM59046.2026.11571217.

[4] 3GPP, “Service requirements for Video, Imaging and Audio for Professional Applications,” ETSI TS 122 263, 2022. [Online]. Available: <https://www.etsi.org/deliver/etsi_ts/122200_122299/122263/17.04.00_60/ts_122263v170400p.pdf>.

[5] SoftBank Corp., “AI-RAN: Telecom Infrastructure for the Age of AI,” SoftBank white paper, 2024. [Online]. Available: <https://www.softbank.jp/en/corp/set/data/technology/research/topics/126/img/pdf/SoftBank_AI_RAN_Whitepaper_December2024.pdf>.

[6] NVIDIA, “Deploy AI-RAN at Cell Sites with NVIDIA ARC-Compact,” NVIDIA Developer Blog, 2025. [Online]. Available: <https://developer.nvidia.com/blog/deploy-ai-ran-at-cell-sites-with-nvidia-arc-compact/>.

[7] Yuncheng Yao et al., “Beaver: Elastic GPU Sharing between ML and Latency-Critical vRAN Workloads,” arXiv, 2026. arXiv:2610.02522.

[8] Zongshen Wu et al., “Eunoia: Toward Application-Transparent, Scalable GPU Sharing in AI-RAN,” arXiv, 2026. arXiv:2610.15404.

[9] Arthur Hamard et al., “ScaleRAN: A Runtime for Elastic GPU Resource Management in AI-RAN,” arXiv, 2026. arXiv:2610.23072.

[10] Leonardo Lo Schiavo et al., “YinYangRAN: Resource Multiplexing in GPU-Accelerated Virtualized RANs,” IEEE INFOCOM, 2024. doi: 10.1109/INFOCOM52122.2024.10621380.

[11] Xenofon Foukas et al., “Concordia: Teaching the 5G vRAN to Share Compute,” ACM SIGCOMM, 2021. doi: 10.1145/3452296.3472894.

[12] 3GPP, “Study on scenarios and requirements for next generation access technologies,” ETSI TR 138 913, 2022. [Online]. Available: <https://www.etsi.org/deliver/etsi_tr/138900_138999/138913/17.00.00_60/tr_138913v170000p.pdf#page=25>.

[13] NVIDIA, “MIG Supported GPUs,” NVIDIA documentation, 2026. [Online]. Available: <https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-gpus.html>.

[14] NVIDIA, “Aerial CUDA-Accelerated RAN Installation Guide,” NVIDIA documentation, 2026. [Online]. Available: <https://docs.nvidia.com/aerial/cuda-accelerated-ran/latest/install_guide/index.html>.

[15] Hariz Yet et al., “SLA-Aware Distributed LLM Inference Across Device-RAN-Cloud,” IEEE INFOCOM 6G AI-RAN Workshop, 2026. doi: 10.1109/INFOCOM59046.2026.11571434.

[16] Tam Thanh Nguyen et al., “Adaptive Swin Transformer Partitioning over AI-RAN Networks,” arXiv, 2026. arXiv:2604.23554.

[17] Haiyuan Li et al., “Deadline-Driven Hierarchical Agentic Resource Sharing for AI Services and RAN Functions in AI-RAN,” arXiv, 2026. arXiv:2605.07547.

[18] Zongshen Wu et al., “Weaver: A System for AI-RAN Compute Sharing with Foundation Model Training,” arXiv, 2026. arXiv:2609.35276. (chưa kiểm được toàn văn)

[19] Syed Danial Ali Shah et al., “The Interplay of AI-and-RAN: Dynamic Resource Allocation for Converged 6G Platform,” IEEE INFOCOM Workshops, 2025. doi: 10.1109/INFOCOMWKSHPS65812.2025.11152939.

[20] Syed Danial Ali Shah et al., “Proactive AI-and-RAN Workload Orchestration in O-RAN Architectures for 6G Networks,” IEEE Open Journal of the Communications Society, 2025. doi: 10.1109/OJCOMS.2025.3608700.

[21] Navid Keshtiarast et al., “Hierarchical Multi-Timescale Deep Reinforcement Learning for QoS-Aware AI-RAN Configuration,” arXiv, 2026. arXiv:2611.30695.

[22] Gines Garcia-Aviles et al., “Nuberu: Reliable RAN Virtualization in Shared Platforms,” ACM MobiCom, 2021. doi: 10.1145/3447993.3483266.

[23] Leonardo Lo Schiavo et al., “CloudRIC: Open Radio Access Network (O-RAN) Virtualization with Shared Heterogeneous Computing,” ACM MobiCom, 2024. doi: 10.1145/3636534.3649381.

[24] Leonardo Lo Schiavo et al., “Latency and energy characterization of 5G LDPC FEC Decoding on CPU and GPU,” Zenodo, 2024. doi: 10.5281/zenodo.10691661. (chưa kiểm được toàn văn)

[25] Zhenzhou Qi et al., “DecodeX: Exploring and Benchmarking of LDPC Decoding across CPU, GPU, and ASIC Platforms,” arXiv, 2025. arXiv:2511.02952.

[26] Ryan Barker et al., “Six Times to Spare: Characterizing GPU-Accelerated 5G LDPC Decoding for Edge-RSU Communications,” arXiv, 2026. arXiv:2602.04652.

[27] Matthew Pennybacker et al., “GPU-Resident CUDA Acceleration for OCUDU 5G PHY and O-RAN Fronthaul: Architecture and Preliminary Performance,” arXiv, 2026. arXiv:2608.04338.

[28] Oliver Schulz, “nrLDPC coding cuda: concurrent decoding and early termination,” Duranta pull request 664, 2026. [Online]. Available: <https://github.com/duranta-project/openairinterface5g/pull/664>.

[29] Juheon Yi et al., “Towards End-to-End Latency Guarantee in MEC Live Video Analytics with App-RAN Mutual Awareness,” ACM MobiSys, 2025. doi: 10.1145/3711875.3729139.

[30] Weiyang Qian et al., “Communication resource allocation and multi-DNN inference optimization in edge computing-aided video analytics,” Computer Communications, 2026. doi: 10.1016/j.comcom.2026.108607. (chưa kiểm được toàn văn)

[31] Siyavushkhon Kholmatov et al., “AoRA: AI-on-RAN for Backhaul-free Edge Inference,” ACM SIGCOMM, 2025. doi: 10.1145/3718958.3750517. (chưa kiểm được toàn văn)

[32] Jordi Serra et al., “Multi-Object Tracking for Collision Avoidance Using Multiple Cameras in Open RAN Networks,” arXiv, 2025. arXiv:2504.07163.

[33] Hyeju Shin et al., “Beyond Link Quality: Congestion-Aware Sequential Offloading of Robot VLM Inference over Private 5G,” arXiv, 2026. arXiv:2611.37337.

[34] Zekai Li et al., “MoS: Mixture-of-Modality Streaming for Low-Latency Online Video LLM Analytics over Dynamic Networks,” arXiv, 2026. arXiv:2611.33898. (chưa kiểm được toàn văn)

[35] Ali Rahmanian et al., “RAVAS: Interference-Aware Model Selection and Resource Allocation for Live Edge Video Analytics,” IEEE/ACM Symposium on Edge Computing, 2023. doi: 10.1145/3583740.3628443.

[36] Hanling Wang et al., “Joint Configuration Optimization and GPU Allocation for Multi-Tenant Real-Time Video Analytics on Resource-Constrained Edge,” IEEE Transactions on Mobile Computing, 2025. doi: 10.1109/TMC.2024.3465434.

[37] NVIDIA, “Can Aerial CUDA-Accelerated RAN be deployed on a NVIDIA L4 GPU,” Aerial Forum, 2026. [Online]. Available: <https://forums.developer.nvidia.com/t/can-the-aerial-cuda-accelerated-ran-be-deployed-on-a-nvidia-l4-tensor-core-gpu-as-in-arc-compact/351357>.

[38] NVIDIA, “GPU-Accelerated LDPC Decoding,” Sionna RK tutorial, 2026. [Online]. Available: <https://nvlabs.github.io/sionna/rk/tutorials/ldpc_cuda/index.html>.

[39] NVIDIA, “MPS: When to Use MPS,” NVIDIA documentation, 2026. [Online]. Available: <https://docs.nvidia.com/deploy/mps/595/when-to-use-mps.html>.

[40] NVIDIA, “CUDA Green Contexts,” CUDA Programming Guide, n.d. [Online]. Available: <https://docs.nvidia.com/cuda/cuda-programming-guide/04-special-topics/green-contexts.html>.

[41] OpenAirInterface, “NR MAC gNB structures,” GitHub, n.d. [Online]. Available: <https://github.com/openairinterface/openairinterface5g/blob/develop/openair2/LAYER2/NR_MAC_gNB/nr_mac_gNB.h>.

[42] 3GPP, “NR Physical layer procedures for data,” ETSI TS 138 214, 2024. [Online]. Available: <https://www.etsi.org/deliver/etsi_ts/138200_138299/138214/18.02.00_60/ts_138214v180200p.pdf>.

[43] Fisher Yu et al., “BDD100K: A Diverse Driving Dataset for Heterogeneous Multitask Learning,” CVPR, 2020. arXiv:1805.04687.

[44] Megvii, “YOLOX 0.3.0,” GitHub, 2022. [Online]. Available: <https://github.com/Megvii-BaseDetection/YOLOX/releases/tag/0.3.0>.

[45] Joshua Groen et al., “TRACTOR: Traffic Analysis and Classification Tool for Open RAN,” IEEE ICC, 2024. doi: 10.1109/ICC51166.2024.10622798.

[46] OpenAirInterface, “NR SA OAI multi-UE tutorial,” GitHub, n.d. [Online]. Available: <https://github.com/OPENAIRINTERFACE/openairinterface5g/blob/develop/doc/NR_SA_Tutorial_OAI_multi_UE.md>.

[47] Software Radio Systems, “srsRAN gNB with srsUE tutorial,” srsRAN documentation, n.d. [Online]. Available: <https://docs.srsran.com/projects/project/en/latest/tutorials/source/srsUE/source/index.html#multi-ue-emulation>.

[48] Google Cloud, “Accelerator-optimized VM pricing,” Compute Engine documentation, 2026. [Online]. Available: <https://cloud.google.com/products/compute/pricing/accelerator-optimized>.

[49] Software Radio Systems, “srsRAN Project,” GitHub, 2025. [Online]. Available: <https://github.com/srsran/srsRAN_Project/tree/release_25_10>.

[50] Software Radio Systems, “srsRAN trace discussion 403,” GitHub, 2023. [Online]. Available: <https://github.com/srsran/srsRAN_Project/discussions/403>.

[51] Chaoyou Fu et al., “Video-MME,” CVPR, 2025. [Online]. Available: <https://github.com/MME-Benchmarks/Video-MME>.

[52] NVIDIA, “NVIDIA Ada Lovelace Architecture,” NVIDIA architecture white paper, 2023. [Online]. Available: <https://images.nvidia.com/aem-dam/Solutions/Data-Center/l4/nvidia-ada-gpu-architecture-whitepaper-V2.02.pdf#page=39>.

[53] NVIDIA, “L4 Tensor Core GPU for AI and Graphics,” NVIDIA product documentation, n.d. [Online]. Available: <https://www.nvidia.com/en-us/data-center/l4/>.

[54] NVIDIA, “CUDA GPU Compute Capability,” NVIDIA developer documentation, n.d. [Online]. Available: <https://developer.nvidia.com/cuda/gpus>.

[55] NVIDIA, “CUDA Green Contexts Driver API,” CUDA Driver API Manual, 2026. [Online]. Available: <https://docs.nvidia.com/cuda/cuda-driver-api/cuda_driver_api/group__CUDA__GREEN__CONTEXTS.html>.

[56] Google Cloud, “GPU machine types,” Compute Engine documentation, 2026. [Online]. Available: <https://docs.cloud.google.com/compute/docs/gpus/>.

[57] NVIDIA, “TensorRT 10.x Support Matrix,” NVIDIA documentation, n.d. [Online]. Available: <https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/getting-started/support-matrix.html>.

[58] NVIDIA, “Sionna PHY,” GitHub, 2026. [Online]. Available: <https://github.com/NVlabs/sionna>.

[59] Qwen Team, “Qwen2.5-VL-3B-Instruct,” Hugging Face, 2025. [Online]. Available: <https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct>.

[60] vLLM project, “vLLM GPU installation,” vLLM documentation, 2025. [Online]. Available: <https://docs.vllm.ai/en/v0.10.2/getting_started/installation/gpu.html>.

[61] Pictograph, “RF-DETR and YOLOX on TensorRT: T4 vs L4 Latency Measured,” Pictograph engineering blog, 2026. [Online]. Available: <https://pictograph.io/blog/realtime-detection-latency-t4-l4>.

[62] Xiao Zhang et al., “SMEC auto evaluation,” GitHub, 2026. [Online]. Available: <https://github.com/smec-project/auto-evaluation>.

[63] Google Cloud, “Spot VM pricing,” Compute Engine documentation, 2026. [Online]. Available: <https://cloud.google.com/spot-vms/pricing?hl=en>.

[64] Google Cloud, “GPU locations,” Compute Engine documentation, 2026. [Online]. Available: <https://docs.cloud.google.com/compute/docs/regions-zones/gpu-regions-zones>.

[65] Google Cloud, “VPC network pricing,” Compute Engine documentation, 2026. [Online]. Available: <https://cloud.google.com/vpc/network-pricing>.

[66] 3GPP, “NR Physical channels and modulation,” ETSI TS 138 211, 2024. [Online]. Available: <https://www.etsi.org/deliver/etsi_ts/138200_138299/138211/18.02.00_60/ts_138211v180200p.pdf>.

[67] UC Regents, “BDD100K License,” GitHub, n.d. [Online]. Available: <https://github.com/bdd100k/bdd100k/blob/master/doc/source/license.rst>.

[68] Ericsson, “Ericsson Mobility Report November 2025: Mobile traffic trends,” Ericsson Mobility Report, 2025. [Online]. Available: <https://www.ericsson.com/4ac95f/assets/local/reports-papers/mobility-report/documents/2025/emr-november-2025-mobile-traffic-trends-article.pdf#page=2>.

[69] Zhenzhou Qi et al., “DecodeX benchmark source,” GitHub, 2025. [Online]. Available: <https://github.com/functions-lab/DecodeX>.

[70] Andres Garcia-Saavedra et al., “Nuberu data,” GitHub, 2021. [Online]. Available: <https://github.com/agsaaved/nuberu>.

[71] Joshua Groen et al., “TRACTOR dataset and code,” GitHub, 2024. [Online]. Available: <https://github.com/genesys-neu/TRACTOR>.

[72] Hariz Yet et al., “SLA-Aware Distributed LLM Inference Reproducibility Scripts and Derived Logs,” GitHub, 2026. [Online]. Available: <https://github.com/FCCLab/sla-aware-llm-inference-device-ran-cloud>.

[73] OpenAirInterface, “Collaborative Standards Software License v1.0,” GitHub, n.d. [Online]. Available: <https://github.com/OPENAIRINTERFACE/openairinterface5g/blob/develop/LICENSE>.

[74] NVIDIA, “Aerial CUDA-Accelerated RAN SDK,” GitHub, 2026. [Online]. Available: <https://github.com/NVIDIA/aerial-cuda-accelerated-ran>.

[75] NVIDIA, “NVIDIA Hopper Architecture In-Depth,” NVIDIA Developer Blog, 2022. [Online]. Available: <https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth>.

[76] NVIDIA, “NVIDIA H100 GPU Datasheet,” NVIDIA datasheet, n.d. [Online]. Available: <https://resources.nvidia.com/en-us-gpu/h100-datasheet-24306>.

## Phụ lục

### Phụ lục A. Bảng so sánh chi tiết các công trình gần nhất

Bảng dưới đây đối chiếu chi tiết mười công trình trọng tâm ở hồ sơ §2 cùng các công trình lân cận trực tiếp ở hồ sơ §3. Ký hiệu mức đọc giữ thống nhất với mục B1.2: AI-F là đọc toàn văn, AI-T là đọc theo mục, AI-A là đọc tóm tắt. Các thông số đều gắn với thiết lập đánh giá của từng bài, tách biệt với phép đo của SameCell.

| Công trình (mức đọc) | Nền tảng và tải đánh giá | Biến quyết định (UL và GPU) | Chỉ số và con số chính (locator) | Giả định hoặc giới hạn chính | Khả dụng mã nguồn |
|---|---|---|---|---|---|
| Beaver [7] (AI-F) | Aerial 25-3 trên H200 (kèm thử A100, GB10, GH200), 28 test vector (100 MHz, 273 PRB, 4 ăng-ten, slot 0,5 ms), co-tenant vLLM Llama-3.3-70B và Mistral-Small-24B | Chọn phần SM theo slot và chặn lưu lượng bộ nhớ AI trong pha PHY qua viết lại PTX (§4.3). Không điều khiển UL | §6.2 Hình 10: p99.9 1,467 ms (Llama, biên dư 33 μs) và 1,426 ms (Mistral, biên dư 74 μs) dưới deadline 1,5 ms, giữ 74% và 73% thông lượng AI ở 13 cell tv-28 chia 56:76 SM trên H200. Chỉ Green Contexts trễ 93% và 84% (§6.1 báo 58–99% khi chỉ dùng Green Contexts và 0 slot trễ hạn cho Beaver ở các phép thử kernel riêng) | Grant và yêu cầu AI là đầu vào cho trước. Không đo chất lượng tác vụ thị giác. §8 để ngỏ điều phối nhiều ML co-tenant | Bài hứa công bố (§1), chưa xác nhận |
| Eunoia [8] (AI-F) | GH200 với ARC-OTA 1.7, O-RU Foxconn, 4 UE OTA chạy TimelyLLM và Llama 70B. Giả lập 27 cell tới 61 UE UL và 138 UE DL với Llama-3.1-8B AWQ-INT4 | Dự báo SM slot kế từ tải RAN gần đây có trọng số MCS, áp mặt nạ sub-context. Không đổi upload | Tóm tắt và §4.2 Hình 4: ở 27 cell p99 UL dưới 3 ms, TTFA thấp hơn MPS ưu tiên RAN (108:24 SM). Bảng 2 đo overhead giám sát, dự báo và cấp phát dưới 27 μs mỗi slot | Lưu lượng và model cho trước. Không đo chất lượng tác vụ. §5 để ngỏ mở rộng AI-on-RAN và AI-for-RAN | Chưa xác nhận |
| ScaleRAN [9] (AI-F) | DGX Spark (GB10, 48 SM, profile tạo trước 4 đến 44 SM) chạy LDPCSim với cuPHY UL và grant sinh, ngân sách 0,5 ms, 35 vòng lặp tắt dừng sớm. Đồng chạy ResNet và MLP (Hình 10), YOLOv4 chỉ ở profile riêng (Hình 2) | Chọn trần phân vùng SM tại biên slot theo dự báo độ trễ. Không điều khiển camera | §VI-D Hình 9: thành công conformal P99 đạt 99,95% (K8S-Proact) và 99,96% (chọn trực tiếp), SM regret trung bình 8,69 và 4,80. §VI-E báo nhạy mạnh với dấu chân SM và thời lượng kernel | Lưu lượng camera và chất lượng tác vụ nằm ngoài không gian hành động. §VII để ngỏ quản lý bộ nhớ thiết bị | SDK Aerial công khai [74], mã runtime và LDPCSim chưa xác nhận |
| YinYangRAN [10] (AI-F) | A100 40 GB với luồng TB LDPC từ trace RAN thật và suy luận ML đồng thời | Đổi phần SM mỗi chu kỳ quyết định bằng mô hình độ tin cậy có tính giá cấu hình lại (YYR-Full dùng quy hoạch động xấp xỉ) | §VIII báo độ tin cậy DU cao hơn trên 50% so với chia sẻ truyền thống. §III-A Hình 4 cần 1% đến 80% SM cho mục tiêu 1 ms. §III-D Hình 7 đo trung vị cấu hình lại 6,9 s MIG và 0,266 s MPS | Phạm vi chỉ chia bộ tăng tốc (§IV). Cấu hình camera và chất lượng tác vụ không có trong quyết định | Chưa xác nhận |
| R15-019 [15] (AI-F, arXiv v1) | Jetson, 3 nút GH200 (OAI và Aerial low O-DU), AWS H100. Phát lại camera robot cho Qwen2.5-VL qua vLLM, tới 20 client khi downlink bão hòa | Chọn tầng và model theo nhánh so sánh. Giữ cố định nhịp phát lại và MIG (3g.48GB, Bảng II) | §IV-C Bảng V: U-plane đúng giờ trung vị 99,984% cả khi không có và có 20 client. Bảng IV: 3B-AWQ ở edge E2E 391 ± 29 ms, Hit@0,5 bằng 98,3% (903 yêu cầu). §VI: cloud Hit@0,5 ≤ 32,9% và Hit@1,0 = 100% | Không đo độ chính xác VQA và không báo phân bố trễ hạn giải mã UL theo slot. §VI để ngỏ quyết định nhận yêu cầu theo slice (admission control) | Có log phái sinh và kịch bản tái lập [72] |
| CloudRIC [23] (AI-F) | V100 và Xeon với nguyên mẫu DPDK BBDev, 150 UE giả lập trên 30 DU 100 MHz (§6.1) và 50–350 UE (§6.3), lưu lượng từ trace nhà mạng | Định tuyến TB tới CPU hoặc bộ tăng tốc dùng chung, chặn grant trong TTI khi compute nghẽn | Tóm tắt và §§6–8: hiệu quả năng lượng gấp 3 lần và chi phí gấp 15 lần với độ tin cậy 99,999% trong các kịch bản dày đặc đã đánh giá. §3.2.1 Hình 9 đo độ trễ trung vị mỗi TB theo MCS 0–27, SNR 1–30 dB và 1–250 RB | Phạm vi bảo vệ là xử lý tải DU đúng hạn (§4). Chất lượng ứng dụng co-tenant nằm ngoài nghiên cứu | Dữ liệu V100 CC BY 4.0 [24] (theo metadata DataCite, chưa truy cập được tệp thô Zenodo do lỗi 403), mã lập lịch đầy đủ chưa xác nhận |
| DecodeX [25] (AI-F) | Benchmark LDPC trên Xeon AVX512, ACC100, Aerial H200, RTX 3090/6000 Ada và Jetson | Công cụ đo cấu hình PRB, MCS, SNR và giải mã tuần tự so với song song. Không có bộ lập lịch | Hình 4(a) báo thời gian kernel GPU giảm tới 20 lần khi giải mã song song. Hình 3 và §4 cho thấy các bản GPU đã thử ít nhạy SNR hơn CPU | Bộ lập lịch và ứng dụng đầu vào cố định. §5 ghi bản Jetson chưa hỗ trợ đủ tập MCS biến thiên tỷ lệ mã | Mã benchmark công khai [69], giấy phép toàn repo chưa xác nhận |
| Concordia [11] (AI-F) | Intel FlexRAN v20.02 trên Xeon Platinum 8168, 2 cell 100 MHz TDD hoặc 7 cell 20 MHz FDD, đồng chạy Redis, Nginx, TPCC và ResNet50 CPU | Lập lịch DAG PHY song song mỗi 20 μs theo WCET phân vị, cho mượn nhân CPU rảnh và thu hồi ở pha tới hạn | §6 Hình 8 và §9: thu hồi trên 70% CPU ở tải thấp với độ tin cậy 99,999% ở ngân sách 1,5 ms (cắt từ 4 ms eMBB trong TR 38.913 §7.5 [12]). Giảm còn 0% (20 MHz) và 38% (100 MHz) ở tải rất cao | Tập trung vào vRAN thuần CPU (§7). Ứng dụng đồng chạy không chia GPU với PHY | Trang dự án mở, mã lập lịch chưa xác nhận |
| Nuberu [22] (AI-F) | srsRAN sửa đổi trên Xeon D-1528 sáu nhân với UE tuân chuẩn | Chặn grant UL theo năng lực CPU, xử lý hai pha và dự báo phản hồi HARQ | §5.4 đạt khoảng 95% hiệu suất phổ lý thuyết với mức compute thấp hơn khoảng 80% so với cấu hình đối chiếu | Chỉ xét FDD (§2) và giới hạn CPU. Không đo chất lượng ứng dụng | Bộ dữ liệu công khai [70], khác với bản phát hành đầy đủ mã DU vá |
| AoRA [31] (AI-A, chưa kiểm được toàn văn) | Dịch vụ đóng container chạy trên trạm gốc có GPU hoặc NPU (theo tóm tắt từ trang trường KAIST) | Tận dụng năng lực tính toán dư kiểu nội tuyến và cơ hội (theo tóm tắt). Hướng điều khiển UL chưa kiểm được | Tóm tắt báo giảm trên 30% độ trễ truyền so với MEC và 70% so với cloud | Độ trễ tuyệt đối, hướng truyền, tải, thiết kế phân vùng, thang thời gian, đuôi L1 và chất lượng tác vụ đều chưa kiểm được (`PAYWALLED.md`) | Chưa xác nhận |
| Adaptive Swin [16] (AI-T) | UE 5G gửi ảnh hoặc activation trung gian tới GH200 chạy chung RAN và suy luận với MIG, phát lại 20 s (§V) | Chọn điểm cắt dữ liệu gửi từ UE lên trạm. MIG cố định | Đo thời gian E2E, năng lượng UE và tính riêng tư | Không có quyết định chung giữa lưu lượng UL và phần GPU PHY dưới ràng buộc đuôi L1. §VI để ngỏ tự chọn điểm cắt | Không ghi trong hồ sơ |
| Deadline-Driven Hierarchical [17] (AI-T) | Mô phỏng sáu nút với yêu cầu AI đi qua DU, CU-UP và AI song song yêu cầu chỉ RAN (§§II, IV) | Lập lịch đặt vị trí và phục vụ GPU/CPU theo deadline RAN và hoàn tất AI | Đánh giá tỷ lệ hoàn tất trong mô phỏng đa nút | Tải phát sinh và nhu cầu compute từng yêu cầu cho trước, không khép kín vòng bitrate camera, MCS/TBS, giải mã và chất lượng | Không ghi trong hồ sơ |
| Qian và cộng sự [30] (AI-A, chưa kiểm được toàn văn) | Phần tóm tắt và xem trước trên Computer Communications 257 (2026) | Chọn tốc độ offload, PRB uplink và suy luận nhiều DNN | Nhắm đáp ứng yêu cầu độ trễ và độ chính xác theo phần mở công khai | Phần mở đặt chia GPU ở máy chủ suy luận biên. Việc chạy chung giải mã L1 trên cùng GPU và deadline slot chưa kiểm được (`PAYWALLED.md`) | Chưa kiểm được |
| Pendulum [3] (AI-T) | RAN thật và GPU biên dành riêng (§§II, V, VII–VIII), video 720p 30 fps từ 8 xuống 2 Mbit/s | Chọn chung bitrate và độ phức tạp CNN (để ngỏ nhiễu nền trên GPU, không điều khiển tác vụ nền) | §VII-A đạt mIoU 0,71 so với 0,49 (DDS) và 0,48 (EAAR) trên BDD với D6. §VII-D chọn mục tiêu 0,50 mIoU [3] | Giả định GPU dành riêng, tr. 9 để ngỏ mô hình hóa biến thiên độ trễ khi GPU có tác vụ nền. §VIII chỉ trình bày đường cong nhu cầu VLM | Chưa xác nhận mã lập lịch công khai |
| SMEC [2] (AI-T) | RAN thật và GPU biên dùng chung (§§5, 7), lớp PHY chạy trên máy chủ RAN riêng | Lập lịch theo deadline cho từng yêu cầu ở cả RAN và GPU | §7.1 (tr. 1767) chạy YOLO 1080p 30 fps 8 Mbit/s ở SLO 100 ms. §7.3 đạt 91,2% đúng SLO so với 60,4% của Tutti ở tải AR động | Chỉ đo tỷ lệ đạt SLO, không đo chất lượng tác vụ (C10 bằng none). Không chia GPU với L1 | Có gói đánh giá tự động Apache 2.0 [62] |
| ARMA [29] (AI-T) | RAN thật với 4 UE OTA và kịch bản 4 đến 10 UE (§§8.1–8.2), trao đổi qua E2 | Chia ngân sách trễ giữa RAN và GPU theo nhu cầu RB và GPU | §8.2.1 Hình 15–17 (đối chiếu khảo sát của đề tài): đạt 97,2% đúng SLO, độ chính xác đuôi (IoU so với khung gần nhất lúc kết quả hoàn tất, khác $Q_i$ chấm theo khung gốc của SameCell) 0,68 so với 0,63 (DC) và 0,56 (Tutti) | Giả định edge dành riêng có độ trễ suy luận cố định theo model. §9.1 để ngỏ mở rộng mô hình độ trễ cho VLM | Không ghi trong hồ sơ |
| Proactive [20] và Interplay [19] (AI-T) | Bộ điều phối theo trace (Proactive §§III–VII) và mô phỏng cấp dung lượng MIG của A100 (Interplay §§III–IV) | Tối ưu dự báo compute O-RAN và AI bằng MIG hoặc học tăng cường | Đánh giá mức đáp ứng dung lượng mô hình hóa trên các kịch bản RAN và AI | Quyết định trên mô hình compute, không điều khiển phần GPU theo slot của bộ giải mã chung với luồng camera | Không ghi trong hồ sơ |
| RAVAS [35] và JSAS-MTMGS [36] (AI-T) | Máy chủ biên nhiều luồng video, không có RAN | RAVAS (§§3–5) chọn model, độ phân giải, fps và phần GPU theo hồ sơ can nhiễu. JSAS-MTMGS (§§III–VI) chọn lấy khung, điểm chia, batch và phần GPU | Đánh giá chất lượng và độ trễ nhiều luồng video trên GPU dùng chung | Không có RAN hay giải mã L1. Là hai đối chứng bắt buộc FB1 và FB2 nếu đề tài chuyển sang nhánh dự phòng | Tái lập theo cơ chế bài gốc |
| SameCell (của chúng tôi, dự kiến) | Một GPU L4 trên GCP, proxy LDPC CUDA (Sionna RK), YOLOX TensorRT FP16, bộ sinh grant CPU với MCS TRACTOR (tùy chọn OAI RFsim hoặc srsRAN/ZMQ), clip BDD100K giải mã trước ngoại tuyến | Chọn chung bitrate, detector, quyết định nhận camera (admission) theo GOP và phần GPU theo slot (Green Contexts tạo sẵn) dưới ngưỡng $M \le 0{,}1\%$ | Đo $Q_{\min}$ ở $D_{app}=100$ ms và $M$ ở deadline proxy $D_{L1}=1{,}5$ ms, so với nhóm đối chứng lõi (và mở rộng tùy chọn) cùng oracle khả thi | Giới hạn ở proxy L1 trên L4, không phát biểu cho L1 sản xuất. Có cổng dừng Gate 0 và nhánh dự phòng ở hồ sơ §9 | Dự kiến công bố gói tái lập theo giấy phép nguồn |

### Phụ lục B. Tính toán trên giấy

Phụ lục này tổng hợp các phép tính nhạy cảm định lượng từ hồ sơ §4, hồ sơ §5 và các tệp kết quả `dossier/calc/radio.csv`, `escape.csv`, `correlation.csv` và `run.log` sinh ra bởi `dossier/calc/samecell.py`. Đây là tính toán trên giấy nhằm xác định điểm gãy và cơ chế, chưa phải phép đo thực tế trên GPU L4. Ngoại trừ các mốc thời gian và chất lượng lấy từ nguồn chuẩn hoặc bài báo đã mở ($D_{L1}=1{,}5$ ms [7], [11], $D_{app}=100$ ms [2], mục tiêu mIoU 0,50 [3], $\tau=0{,}5$ ms ở numerology $\mu=1$ [66] và quy tắc lượng tử hóa TBS [42]), mọi giá trị tải, trễ đường đi, thời gian phục vụ, chất lượng khung và tỷ lệ phần GPU dưới đây đều là giả định.

#### Phụ lục B.1. Giao diện vô tuyến: số PRB và TBS theo tốc độ và MCS

Theo TS 38.211 §4.3.2 (Bảng 4.3.2-1) [66], numerology $\mu=1$ có 2 slot mỗi ms. Với giả định 50% slot dành cho uplink, mỗi giây có 1.000 slot UL, nên tốc độ mục tiêu $r$ Mbit/s cần $1.000\,r$ bit tải trọng mỗi slot UL trước header và HARQ. Theo TS 38.214 §§5.1.3.2 và 6.1.4.1–2 [42], số phần tử tài nguyên và số bit thông tin được tính như sau.

$$N_{RE} = \min(156,\ 12L - N_{DMRS} - N_{oh}) \times n_{PRB}, \qquad N_{info} = N_{RE} \times Q_m \times R \times v$$

Trong công thức trên, $N_{RE}$ là tổng số phần tử tài nguyên cho dữ liệu, $L$ là số ký hiệu được lập lịch trong slot, $N_{DMRS}$ là số phần tử tài nguyên của tín hiệu tham chiếu giải điều chế mỗi PRB, $N_{oh}$ là số phần tử overhead khác, $n_{PRB}$ là số PRB cấp phát, $N_{info}$ là số bit thông tin trung gian trước lượng tử hóa, $Q_m$ là bậc điều chế, $R$ là tỷ lệ mã và $v$ là số lớp MIMO. Các tham số đầu vào giả định gồm $v=1$ lớp, $L=12$ ký hiệu, $N_{DMRS}=12$ và $N_{oh}=0$, tương ứng 132 phần tử tài nguyên mỗi PRB. Theo Bảng 5.1.3.1-1 của TS 38.214 [42], cặp $(Q_m,\ 1024R)$ bằng $(2,\ 308)$ tại MCS 4, $(4,\ 340)$ tại MCS 10 và $(6,\ 567)$ tại MCS 20. Ví dụ tại 3 Mbit/s và MCS 4, 38 PRB cho $N_{info}=38 \times 132 \times 2 \times 308 / 1024 = 3.017{,}44$ bit, quy tắc khối nhỏ làm tròn xuống 3.008 bit và Bảng 5.1.3.2-1 chọn TBS 3.104 bit. Bảng dưới tái lập đầy đủ 12 hàng trong `radio.csv`.

| Tốc độ mỗi camera (Mbit/s) | Mục tiêu mỗi slot UL (bit) | MCS | Số PRB tối thiểu (1 UE) | TBS lượng tử hóa (bit) | Tổng PRB (4 UE) | Tổng PRB (8 UE) |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2.000 | 4 | 25 | 2.024 | 100 | 200 |
| 2 | 2.000 | 10 | 12 | 2.088 | 48 | 96 |
| 2 | 2.000 | 20 | 5 | 2.216 | 20 | 40 |
| 3 | 3.000 | 4 | 38 | 3.104 | 152 | 304 |
| 3 | 3.000 | 10 | 18 | 3.240 | 72 | 144 |
| 3 | 3.000 | 20 | 7 | 3.104 | 28 | 56 |
| 5 | 5.000 | 4 | 64 | 5.120 | 256 | 512 |
| 5 | 5.000 | 10 | 29 | 5.120 | 116 | 232 |
| 5 | 5.000 | 20 | 12 | 5.248 | 48 | 96 |
| 8 | 8.000 | 4 | 102 | 8.064 | 408 | 816 |
| 8 | 8.000 | 10 | 46 | 8.064 | 184 | 368 |
| 8 | 8.000 | 20 | 19 | 8.192 | 76 | 152 |

Ở mức 3 Mbit/s, độ chênh tài nguyên vô tuyến giữa MCS 4 và MCS 20 là $38/7 = 5{,}43$ lần, đơn vị là số PRB cho mỗi camera được lập lịch. Độ chênh này không tự quy ra hệ số chu kỳ LDPC trên GPU. Với ngân sách giả định 106 PRB mỗi slot UL, 8 camera ở 3 Mbit/s cần 304, 144 hoặc 56 PRB nếu đồng nhất MCS, còn tổ hợp 3 camera ở MCS 4 và 5 camera ở MCS 20 cần $3 \times 38 + 5 \times 7 = 149$ PRB trước cả header, lưu lượng nền và truyền lại. Quá tải giao diện vô tuyến phải được giải quyết trước mọi so sánh về chia sẻ GPU.

#### Phụ lục B.2. Chiếu tuyến tính phần SM và băng thông bộ nhớ sang L4 (giả định)

Bảng sau chép phép chiếu tuyến tính ở hồ sơ §4 từ các phân bổ đã công bố của Beaver [7] sang L4 có 58 SM [52], dùng thông số số SM của A100 (108 SM) và H100/GH200/H200 (132 SM) [75]. Cả phép chiếu tuyến tính lẫn giả định tốc độ xử lý mỗi SM ngang nhau đều là giả định, có thể mất hiệu lực bởi độ mịn phân vùng, băng thông bộ nhớ và các pha cố định.

| Nguồn phân bổ để chiếu | 1 đến 4 cell theo % GPU gốc (giả định) | 1 đến 4 cell theo % L4 58 SM (giả định) |
|---|---:|---:|
| A100 trong Beaver §6.4 Hình 13 (36/108 SM cho 7 cell, 5,14 SM/cell) | 4,76–19,05% | 8,87–35,47% |
| GH200 trong Beaver §6.4 Hình 13 (64/132 SM cho 16 cell, 4 SM/cell) | 3,03–12,12% | 6,90–27,59% |
| H100 SXM (mượn mức 4 SM/cell của GH200 trên 132 SM) | 3,03–12,12% | 6,90–27,59% |
| H200 chạy riêng trong Beaver §3.1 Hình 3 (72/132 SM cho 20 cell, 3,6 SM/cell) | 2,73–10,91% | 6,21–24,83% |

Về băng thông bộ nhớ, test vector tv-28 ở Beaver Bảng 4 chuyển 17,2 MB/cell mỗi slot. Nếu chép nguyên khối lượng chuyển này (giả định) ở chế độ slot UL liên tục, 1 đến 4 cell tạo lưu lượng 34,4 đến 137,6 GB/s. Con số này tương ứng 11,47–45,87% băng thông 300 GB/s của L4 [53], so với 0,86–3,44% trên GH200 (4,0 TB/s), 1,03–4,11% trên H100 SXM (3,35 TB/s [76]) và 2,15–8,60% trên A100 (1,6 TB/s). Với giả định 50% slot là UL, lưu lượng trung bình giảm một nửa nhưng đỉnh tức thời bên trong từng slot vẫn có thể giữ nguyên.

#### Phụ lục B.3. Phép tính lối thoát, tỷ số dung lượng và slack (giả định)

Mô hình tuyến tính trên giấy ở hồ sơ §5 kết hợp ràng buộc L1 và ràng buộc AI trong cùng cửa sổ đo 100 ms như sau.

$$T^{L1} = l_0 + \tau \frac{u}{p} + b, \qquad C = (D_{app} - d)(1 - p), \qquad k = \min\!\left(a,\ \left\lfloor \frac{C}{s} \right\rfloor\right), \qquad \bar{Q} = q\frac{k}{n}$$

Trong các công thức trên, $T^{L1}$ là thời gian hoàn tất L1 (ms), $l_0=0{,}75$ ms là overhead cố định (giả định), $\tau=0{,}5$ ms là độ dài slot, $u$ là công việc SM L1 chuẩn hóa mỗi slot (giả định 0,12 lúc thấp và 0,40 lúc đỉnh), $p>0$ là phần GPU dành cho L1 (điều kiện giữ hạn tuyến tính yêu cầu mẫu số dương $D_{L1} - l_0 - b > 0$, $p \ge \tau u / (D_{L1} - l_0 - b)$ và $p \ge u$), và $b$ là trễ chặn hoặc can nhiễu từ AI (giả định 0,15 ms ở ca chuẩn, 0,40 ms ở ca chặn thêm và 0 ms khi dùng GPU riêng). Ở phía AI, $C$ là năng lực GPU còn lại cho suy luận trong cửa sổ đo 100 ms (GPU-ms, với $1-p$ thay bằng 1 khi dùng GPU riêng B4), $D_{app}=100$ ms (đúng hạn khi $R_f \le D_{app}$), $d$ là tổng trễ đường đi ngoài GPU (giả định từ 20 đến 48 ms tùy phương án), $s=3$ full-GPU-ms mỗi khung là công việc suy luận tách riêng (giả định), $n$ là số khung phát trong cửa sổ (giả định 12 lúc thấp và 24 lúc đỉnh), $a \le n$ là số khung được nhận, $k$ là số khung xong đúng hạn, $q$ là điểm gộp giả định cho mỗi khung hoàn tất (giả định 0,76 ở cấu hình chuẩn và 0,60 ở tốc độ thấp, khác với điểm khớp hộp bao một-một có xét lớp trên BDD100K ở thí nghiệm thật) và $\bar{Q}$ là mIoU đúng hạn trung bình gộp (lượng chất lượng mất là $q(1 - k/n)$). Bảng dưới tái lập đầy đủ 8 hàng trong `escape.csv` và `run.log`.

| Phương án và trạng thái (tham số giả định) | Thời gian L1 (ms) | Slack L1 (ms) | Năng lực AI $C$ (GPU-ms) | Tỷ số nhu cầu phát $ns/C$ | Slack AI cho toàn bộ khung nhận (ms) | Khung đúng hạn $k/n$ | mIoU đúng hạn $\bar{Q}$ | Chất lượng mất |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tĩnh bảo vệ đỉnh + ưu tiên L1, thấp ($n=12$, $d=20$, $u=0{,}12$, $p=0{,}45$, $q=0{,}76$) | 1,033 | +0,467 | 44,00 | 0,82 | +14,55 | 12/12 | 0,760 | 0,000 |
| Tĩnh bảo vệ đỉnh + ưu tiên L1, đỉnh ($n=24$, $d=40$, $u=0{,}40$, $p=0{,}45$, $q=0{,}76$) | 1,344 | +0,156 | 33,00 | 2,18 | -70,91 | 11/24 | 0,348 | 0,412 |
| Tĩnh + EDF phía AI, đỉnh (cùng tham số hàng trên) | 1,344 | +0,156 | 33,00 | 2,18 | -70,91 | 11/24 | 0,348 | 0,412 |
| Tốc độ thấp tĩnh, đỉnh ($n=24$, $d=25$, $u=0{,}22$, $p=0{,}25$, $q=0{,}60$) | 1,340 | +0,160 | 56,25 | 1,28 | -21,00 | 18/24 | 0,450 | 0,150 |
| Quyết định nhận camera (admission), đỉnh ($n=24$, $a=16$, $d=30$, $u=0{,}26$, $p=0{,}30$, $q=0{,}76$) | 1,333 | +0,167 | 49,00 | 1,47 | +1,43 | 16/24 | 0,507 | 0,253 |
| GPU riêng (B4), đỉnh ($n=24$, $d=40+8=48$, $u=0{,}40$, $p=1{,}00$, $b=0$, $q=0{,}76$) | 0,950 | +0,550 | 52,00 | 1,38 | -20,00 | 17/24 | 0,538 | 0,222 |
| Tĩnh có chặn thêm, đỉnh ($b=0{,}40$, các tham số khác như hàng 2) | 1,594 | -0,094 | 33,00 | 2,18 | -70,91 | 11/24 | 0,348 | 0,412 |
| Tĩnh ở vùng L1 chiếm ít GPU, đỉnh ($n=24$, $d=20$, $u=0{,}06$, $p=0{,}08$, $q=0{,}76$) | 1,275 | +0,225 | 73,60 | 0,98 | +1,74 | 24/24 | 0,760 | 0,000 |

Các điểm gãy rút ra từ bảng trên (trong phạm vi giả định) như sau. Với $p=0{,}45$ ở tải đỉnh, biên chặn tối đa trước khi trễ hạn L1 là $1{,}5 - 0{,}75 - 0{,}5 \times 0{,}40 / 0{,}45 = 0{,}306$ ms, nên mức chặn $b=0{,}40$ ms làm $T^{L1}=1{,}594$ ms và vi phạm $D_{L1}$. Ở tốc độ thấp tĩnh, một detector có $s \le 56{,}25 / 20 = 2{,}8125$ GPU-ms với $q=0{,}60$ đã hoàn thành 20/24 khung để đạt ngưỡng gộp 0,50. Ở admission, tỷ số công việc nhận trên năng lực là $48/49 = 0{,}980$ và điểm gộp đạt 0,507, nhưng các camera bị loại vĩnh viễn có điểm 0 nên sàn 0,50 theo từng camera vẫn trượt trừ khi xoay vòng công bằng đủ dài. Ở phương án GPU riêng (B4), với $q=0{,}76$ cần ít nhất $\lceil 0{,}50 \times 24 / 0{,}76 \rceil = 16$ khung đúng hạn, nên trễ mạng bổ sung tối đa là $100 - 40 - 16 \times 3 = 12$ ms (trễ 8 ms trong bảng là giả định). Ở vùng L1 chiếm ít GPU (8%), phân vùng tĩnh hoàn thành 24/24 khung và không còn dư địa chất lượng.

#### Phụ lục B.4. Phép tính chế độ tương quan pha (giả định)

Xét bộ bảo vệ co giãn chọn $p=0{,}20$ khi L1 thấp ($u=0{,}12$) và $p=0{,}45$ khi L1 đỉnh ($u=0{,}40$), với các tham số còn lại giữ nguyên ($l_0=0{,}75$ ms, $b=0{,}15$ ms, $s=3$ GPU-ms, $q=0{,}76$, toàn bộ là giả định). Bảng dưới tái lập đầy đủ 4 tổ hợp trong `correlation.csv`.

| Trạng thái AI (giả định) | Trạng thái L1 (giả định) | Phần GPU L1 $p$ | Thời gian L1 (ms) | Slack L1 (ms) | Năng lực AI $C$ (GPU-ms) | Khung đúng hạn $k/n$ | mIoU đúng hạn $\bar{Q}$ |
|---|---|---:|---:|---:|---:|---:|---:|
| Thấp ($n=12$, $d=20$ ms) | Thấp ($u=0{,}12$) | 0,20 | 1,200 | +0,300 | 64,00 | 12/12 | 0,7600 |
| Thấp ($n=12$, $d=20$ ms) | Đỉnh ($u=0{,}40$) | 0,45 | 1,344 | +0,156 | 44,00 | 12/12 | 0,7600 |
| Đỉnh ($n=24$, $d=40$ ms) | Thấp ($u=0{,}12$) | 0,20 | 1,200 | +0,300 | 48,00 | 16/24 | 0,5067 |
| Đỉnh ($n=24$, $d=40$ ms) | Đỉnh ($u=0{,}40$) | 0,45 | 1,344 | +0,156 | 33,00 | 11/24 | 0,3483 |

Giả sử hai trạng thái biên thấp và đỉnh có xác suất bằng nhau (giả định). Khi AI và L1 đồng pha (chỉ rơi vào hai tổ hợp thấp/thấp và đỉnh/đỉnh), trung bình mIoU đúng hạn theo cửa sổ là $(0{,}7600 + 0{,}348333) / 2 = 0{,}5542$. Khi AI và L1 độc lập (cả bốn tổ hợp đồng xác suất), trung bình là $(0{,}7600 + 0{,}7600 + 0{,}506667 + 0{,}348333) / 4 = 0{,}5938$. Khoảng cách do ghép pha trong mô hình giả định là $0{,}5938 - 0{,}5542 = 0{,}0396$, tức 3,96 điểm phần trăm. Về mặt định tính, vùng tải có thể hành động nằm trong khoảng sau.

$$C_{\mathrm{joint,peak}} < ns \le C_{\mathrm{separate,or,alternate}}$$

Trong bất đẳng thức này, $C_{\mathrm{joint,peak}}$ là năng lực AI khi cả L1 và AI cùng ở tải đỉnh, $ns$ là tổng công việc suy luận trong cửa sổ đo 100 ms, và $C_{\mathrm{separate,or,alternate}}$ là năng lực AI khi chạy GPU riêng (B4) hoặc khi L1 ở trạng thái thấp. Ngoài bất đẳng thức này, vùng hành động còn đòi hỏi grant vô tuyến khả thi và tồn tại cấu hình camera khôi phục đủ chất lượng đúng hạn. Tần suất xuất hiện của vùng tải này trong thực tế phải được đo từ các tệp log đồng bộ ở Nội dung I.

### Phụ lục C. Ba câu hỏi kiểm tra cho tác giả

Bản thuyết minh này vẫn ở trạng thái CHƯA XÁC NHẬN cho đến khi chủ nhiệm đề tài (Đoàn Văn Tài) đọc bản thảo và tự trả lời ba câu hỏi dưới đây bằng lời của mình. Ba câu hỏi không nhằm kiểm tra trí nhớ mà nhằm xác nhận phần cốt lõi của vấn đề, phạm vi phát biểu và các ngưỡng quyết định trước khi mở máy chạy Gate 0.

Câu 1 (tiền đề tương quan và cổng dừng). Vì sao việc tăng bitrate của camera ở cùng tốc độ khung và cùng detector không tự làm tăng tải suy luận trên GPU, điều kiện nào trong cảnh tạo ra sự ghép tải giữa L1 và AI, và cổng nào trong P1 đến P5 ở Nội dung I sẽ buộc đề tài dừng nếu ghép tải yếu hoặc dư địa dưới 0,03?

Câu 2 (giới hạn nền tảng L4 và nhánh dự phòng). Vì sao mọi kết luận về L1 trong đề tài chỉ có hiệu lực cho proxy giải mã LDPC CUDA với deadline proxy 1,5 ms, tách biệt hoàn toàn với L1 sản xuất trên các nền tảng Aerial đạt chuẩn, và điều kiện cụ thể nào kích hoạt việc chuyển sang nhánh dự phòng ở hồ sơ §9 cùng hai đối chứng FB1 và FB2?

Câu 3 (mục tiêu chất lượng và lựa chọn phạm vi). Tác giả có chốt mức sàn mIoU đúng hạn 0,50 cho từng camera và ngưỡng lợi ích tối thiểu 0,03 trên $Q_{\min}$ làm điều kiện trước khi chạy Gate 0 hay không, và nếu phép đo trên dữ liệu giữ riêng cho thấy chỉ phương án GPU riêng (B4) hoặc quyết định nhận camera (admission, B3) đạt sàn 0,50 thì tác giả chọn giữ mục tiêu sàn từng camera hay điều chỉnh bài toán theo hướng nào?

### Phụ lục D. Nguồn gốc soạn thảo và đối chiếu

Toàn bộ bản thuyết minh hiện ở trạng thái dự thảo do AI hỗ trợ soạn thảo, chưa qua duyệt của chủ nhiệm đề tài Đoàn Văn Tài và cán bộ hướng dẫn TS. Huỳnh Văn Đặng. Bảng dưới đây ghi nhận chi tiết ai tạo phần nào, dựa trên tệp nguồn nào, theo brief nào và vào ngày nào.

| Phần công việc hoặc tài liệu | Đơn vị thực hiện | Tệp nguồn và brief căn cứ | Ngày thực hiện | Trạng thái kiểm tra |
|---|---|---|---|---|
| Khảo sát nền 211 công trình (108 bài lõi) và tổng hợp `inputs/SURVEY_REPORT.md`, `inputs/CLAUDE_CHECK_S1.md` | Hỗ trợ AI: ba lane Codex (S1, S2, S3), một lane Gemini độc lập (G6), review độc lập R15, Claude tổng hợp và đối chiếu PDF | Bộ khảo sát `2026-12-11_p3_survey`, bảng gộp `merged.csv` | 11/12/2026 | Đã đối chiếu PDF cho các tuyên bố trọng tâm của S1 và S2 |
| Bằng chứng thực nghiệm trước (`inputs/PRIOR_EVIDENCE.md`) và danh sách kiểm hệ thống (`inputs/SYSTEM_CHECKS.md`) | Tổng hợp từ các lượt chạy phát lại và mô phỏng trước đó cùng nghiên cứu năm bài hệ thống | Các báo cáo thực nghiệm trước của nhóm | 11/12/2026 | Đã qua rà soát độc lập trong vòng trước |
| Chọn 3 RQ từ ba đề xuất độc lập (`SELECTION.md`) và ghi chú kỹ thuật riêng (`CLAUDE_NOTE.md`) | Hỗ trợ AI: Codex, Claude con và Gemini 4 Neon đề xuất độc lập, Claude khóa góc nhìn trước và tổng hợp | Các tệp trong `ideation/`, `SURVEY_REPORT.md`, `PRIOR_EVIDENCE.md` | 11–12/12/2026 | Claude hoàn tất tổng hợp ngày 12/12/2026 |
| Hồ sơ bằng chứng `dossier/DOSSIER.md`, thư mục trích dẫn `dossier/refs.csv`, nhật ký `dossier/SEARCH_LOG.md`, danh mục thiếu toàn văn `dossier/PAYWALLED.md` và phép tính `dossier/calc/` | Hỗ trợ AI: Codex tra cứu, đọc toàn văn chín công trình, đối chiếu chuẩn 3GPP cùng tài liệu NVIDIA và Google Cloud, chạy `samecell.py` sinh `radio.csv`, `escape.csv`, `correlation.csv`, `run.log` | 33 tệp PDF tải về (theo nhật ký tìm kiếm) và tài liệu trực tuyến đã ghi trong `SEARCH_LOG.md` | 12/12/2026 | Đã chạy kiểm tra nhất quán tự động trên hồ sơ và phép tính (chưa chạy trên GPU) |
| Phần đầu thuyết minh trong `out/THUYET_MINH.md` (Thông tin chung A1–A5, B1.1–B1.5, B2.1–B2.3 đến hết đoạn giao thức năm bước của Nội dung V) | Hỗ trợ AI: subagent Claude | `BRIEF.md`, `W_OUTLINE.md`, `RULE_3C.md`, `SELECTION.md`, `CLAUDE_NOTE.md`, `dossier/` và `inputs/` | 12/12/2026 | Bản nháp AI đã có trong bản ghép |
| Phần tiếp nối trong `out/GEMINI_REST.md` (Nội dung V bổ sung, B2.4–B2.7, B3.1–B3.3, khung B4 và Phụ lục A–D) cùng `out/NOTES_gemini.md` | Hỗ trợ AI: Gemini (Gemini 4 Neon) | `G_BRIEF.md`, `BRIEF.md`, `W_OUTLINE.md`, `RULE_3C.md`, `SELECTION.md`, `CLAUDE_NOTE.md`, `dossier/`, `inputs/` và `out/THUYET_MINH.md` | 12/12/2026 | Bản nháp AI đã có trong bản ghép |
| Quy chiếu nguồn, dựng B4 và kiểm tra bản ghép | Hỗ trợ AI theo brief hoàn thiện (Codex) | `FINISH_NOTE.md`, `F_BRIEF.md`, `dossier/refs.csv` và `out/FIXLOG.md` | 12/12/2026 | Đã dựng B4 và chạy kiểm tra văn phong |
| Bản v2 sửa theo review Gemini và Codex (`out/THUYET_MINH.v2.keyed.md`, `out/FIXLOG_v2.md`) | Hỗ trợ AI: Gemini theo danh sách sửa của Claude | `G_FIX_BRIEF.md`, `FIX_LIST.md`, `FIX_COMMON.md`, `review/CHECK.md`, `review/CRITIQUE_gemini.md`, `dossier/` và `inputs/` | 12/12/2026 | Bản v2 đã được Codex dựng lại B4 và kiểm tự động (12/12/2026, `review/FINAL.md`) |
| Đọc bản thảo, tải toàn văn AoRA cùng Qian và cộng sự, trả lời Phụ lục C và duyệt phạm vi | Chủ nhiệm đề tài Đoàn Văn Tài và cán bộ hướng dẫn TS. Huỳnh Văn Đặng | Toàn bộ bản thuyết minh và `dossier/PAYWALLED.md` | Chưa thực hiện | CHƯA XÁC NHẬN |
