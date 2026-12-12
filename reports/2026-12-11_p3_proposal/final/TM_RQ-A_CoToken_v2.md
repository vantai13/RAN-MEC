# THUYẾT MINH ĐỀ TÀI NGHIÊN CỨU KHOA HỌC SINH VIÊN

Bản AI soạn (Claude, 11–12/12/2026) từ khảo sát 2026-12-11_p3_survey và hồ sơ D_A_CoToken. CHƯA XÁC NHẬN: tác giả chưa duyệt và chưa trả lời câu hỏi kiểm tra ở Phụ lục C.

Phần còn thiếu và danh mục tài liệu do Codex hoàn thiện ngày 12/12/2026.

Bản v2 sửa theo review Gemini và Codex, do Gemini viết theo danh sách sửa của Claude ngày 12/12/2026.

Trường Đại học Công nghệ Thông tin, Đại học Quốc gia Thành phố Hồ Chí Minh

## A. THÔNG TIN CHUNG

### A1. Tên đề tài

Tiếng Việt. COTOKEN: NGÂN SÁCH TOKEN THỊ GIÁC CHUNG CHO UPLINK VÀ GPU KHI NHIỀU THIẾT BỊ HỎI VLM VỀ VIDEO Ở EDGE.

Tiếng Anh. COTOKEN: A JOINT VISUAL-TOKEN BUDGET ACROSS A SHARED UPLINK AND A SHARED EDGE GPU FOR MULTI-USER VIDEO QUESTION ANSWERING.

(tên tạm, chờ tác giả)

### A2. Thời gian thực hiện

9 tháng, từ 01/2027 đến 09/2027 (đề xuất). Gate 0 chiếm 4–5 tuần đầu (tháng 01 đến đầu tháng 02/2027) và có thể dừng đề tài sớm (mục B2.4).

### A3. Kinh phí

[điền]. Dự toán tính toán theo GPU-giờ nhân đơn giá đã tra nằm ở mục B2.5.

### A4. Chủ nhiệm và cán bộ hướng dẫn

| Nội dung | Thông tin |
|---|---|
| Chủ nhiệm đề tài | Đoàn Văn Tài, Khoa Mạng máy tính và Truyền thông, Trường Đại học Công nghệ Thông tin, ĐHQG-HCM |
| Cán bộ hướng dẫn | TS. Huỳnh Văn Đặng |
| Liên hệ | [điền] |

### A5. Thành viên

[điền]

## B. MÔ TẢ NGHIÊN CỨU

### B1. Giới thiệu

#### B1.1. Bối cảnh

Trợ lý video tương tác cho phép người dùng hỏi một mô hình ngôn ngữ thị giác (VLM) về cảnh đang quay. Thiết bị ghi video, người dùng đặt câu hỏi, và VLM trả lời dựa trên các frame trước thời điểm hỏi. LiveVLM [1] phục vụ điện thoại, kính thông minh và máy tính từ cùng một hệ thống. Bảng 4 (tr. 8) của LiveVLM đo thời gian từ lúc người dùng nói xong tới văn bản trả lời đầu là 0,92–0,98 s qua WebRTC và 1,18–1,19 s qua RTSP/WS. Phép đo này dùng MiniCPM-o và cùng 15 lượt hỏi phát lại trên ba loại thiết bị. Artic [2] xây trợ lý video dùng MLLM và đo độ chính xác câu trả lời trên trace uplink 5G phát lại (§7).

R15-019 [3] cho thêm hai mốc thời gian. Bài này định nghĩa hai mức 0,5 s và 1,0 s cho độ trễ trả lời hoàn chỉnh (§§II–IV, Bảng I–II). Trên edge GH200 với MIG cố định, Qwen2.5-VL-3B-AWQ có độ trễ đầu cuối trung bình 391 ± 29 ms và 154 ± 27 ms tới byte phản hồi đầu (Bảng IV). Cùng bài ghi tầng chạy trên thiết bị đạt 0% trả lời hoàn chỉnh ở cả hai mốc (§IV-A). Dựa trên các điểm vận hành này, đề tài chọn deadline chính cho thời gian tới token đầu (time-to-first-token, TTFT) là 1,0 s và dùng 0,5 s làm độ nhạy. TTFT được tính từ lúc client phát câu hỏi tới lúc client nhận token trả lời đầu, gồm upload và hai hàng đợi. Hai mức này là thiết lập thí nghiệm của đề tài. Trong các nguồn đã kiểm chưa có chuẩn nào bắt buộc một mức TTFT hay một mức độ chính xác cho ứng dụng này (hồ sơ D_A_CoToken, §1).

Số người dùng trong một ô mạng có hai mốc đã công bố. ARMA [4] đo bốn UE qua sóng thật (OTA) dùng chung một cell cho phân tích video bằng CNN (§8.2.1, Hình 15). R15-019 thử tới 20 client suy luận song song trên một nền tảng khác (Bảng II). Đề tài bắt đầu với bốn UE, rồi tám và mười UE trong mô hình phát lại. Tốc độ phát câu hỏi thực tế và mức chồng lấn giữa các thiết bị chưa được kiểm trong nguồn nào (hồ sơ §1). Các mức 0,25, 0,5 và 1 yêu cầu/s/UE vì vậy là giả định của đề tài.

Hướng này đáng làm lúc này vì ba lý do có số đếm. Thứ nhất, số tên bài về LLM/VLM ở edge trong 16 hội nghị và tạp chí lớn tăng từ 7 (2024) lên 23 (2025) và 50 (2026). Tính trên 12 venue có dữ liệu cả ba năm, tỷ lệ tăng từ 1,28 lên 14,79 tên bài trên 1.000 bản ghi. Cùng phép đếm, tên bài thuộc chủ đề phân tích video (video analytics, biểu thức tìm khớp cả Vision Transformer, không chỉ CNN) giảm từ 34 (2025) xuống 18 (2026) trên nhóm 16 venue, và từ 31 (2025) xuống 18 (2026) trên nhóm 12 venue đủ dữ liệu cả ba năm. Đây là ước lượng thô bằng regex trên tiêu đề DBLP theo thống kê xu hướng của nhóm. Thứ hai, 11 trong 20 survey được mã hóa nêu phối hợp tài nguyên radio và tính toán theo cả độ trễ lẫn chất lượng là thách thức mở (theo báo cáo khảo sát của nhóm). Thứ ba, hai hệ thống radio và GPU gần nhất tự ghi việc mở rộng sang VLM là việc tương lai. ARMA viết “leave ARMA’s latency model extension for VLMs as future work” (§9.1, tr. 12). Pendulum [5] viết “Extending Pendulum to such pipelines is left for future work” (§VIII).

Mục tiêu của đề tài là tăng tỷ lệ yêu cầu được trả lời đúng và kịp deadline TTFT khi nhiều thiết bị dùng chung một uplink và một GPU edge, với cùng tài nguyên. Chúng tôi gọi tỷ lệ này là tỷ lệ đúng và đúng hạn, ký hiệu $G$. Yêu cầu hết hạn hoặc bị bỏ được tính là sai.

Bài toán khó vì bốn thách thức kỹ thuật T1–T4 sau.

1. Thách thức T1. Nhu cầu bằng chứng khác nhau giữa các câu hỏi và bị ẩn lúc quyết định. Với Qwen2.5-VL-7B, đi từ hai lên bốn frame làm điểm OCR tăng từ 88,6 lên 94,0 nhưng điểm nhận dạng thuộc tính giảm từ 81,0 xuống 80,2 (SimpleStream [6], Bảng 1). Artic ghi 8,28% câu hỏi DeViBench cần thông tin giữa các frame và 81,86% liên quan tới hiểu văn bản trong ảnh (§6.2).
2. Thách thức T2. Một lựa chọn biến thể tạo ra hai chi phí không tỷ lệ cố định, làm nút cổ chai có thể đổi giữa uplink và GPU. Số frame và độ phân giải của một yêu cầu quyết định đồng thời số byte trên uplink và số token thị giác mà GPU phải prefill. Với Qwen2.5-VL, bốn frame 448² và mười sáu frame 224² cùng cho 512 token thị giác, nhưng ước lượng giả định kích thước JPEG mỗi yêu cầu lần lượt là 118.076 byte và 158.920 byte (tính bằng số frame nhân trung vị byte mỗi frame đo trên 12 mẫu clip Xiph 720p ở mỗi độ phân giải, hồ sơ §4.1, §4.3, §5). Với InternVL2.5-4B theo đường một ô có `max_num=1` (`input_size=448`), mọi độ phân giải upload đều thành một ô 448² cố định 256 token mỗi frame, nên độ phân giải upload làm đổi số byte và độ trung thực hình ảnh trong khi giữ số token thị giác không đổi (hồ sơ §4.1).
3. Thách thức T3. Dung lượng uplink dao động dưới một giây trong khi deadline ở mức 0,5–1 s. Trong trace T-Mobile tín hiệu yếu của CellReplay [7], 14,58% cửa sổ 100 ms có dịch vụ dưới 8 Mbps (hồ sơ §4.4, phép đếm của nhóm trên trace công khai).
4. Thách thức T4. Bỏ một yêu cầu quá hạn ở GPU làm lãng phí toàn bộ airtime uplink đã dùng để truyền yêu cầu đó (hồ sơ §5, dòng gửi giàu cộng EDF).

Bên cạnh bốn thách thức kỹ thuật T1–T4, rủi ro cốt lõi của đề tài là các luật đơn giản có thể đã đủ tốt. Trong các lần phát lại trước của nhóm (bằng chứng E2), một luật đơn giản đã gỡ 89–93% thiệt hại chéo giữa người dùng khi chỉ đếm frame trễ. Phép tính trên giấy của hồ sơ cho dư địa (headroom) nhỏ ở một điểm tải (mục B1.5). Đề tài xử lý rủi ro này trước. Nội dung I là phép thử tiền đề có cổng dừng. Thiết kế hệ thống chỉ bắt đầu khi phép thử này cho thấy dư địa đủ lớn so với luật đơn giản mạnh nhất đã tinh chỉnh.

#### B1.2. Tổng quan tình hình nghiên cứu

Mục này chia công trình liên quan thành năm nhánh. Mỗi nhánh nêu họ quyết định gì, giả định gì và đánh giá ra sao. Mức đọc lấy theo sổ nguồn của hồ sơ D_A_CoToken. Mười bài gần nhất được đọc toàn văn phần chính, các bài còn lại được đọc theo mục.

##### Nhánh A. Chọn token hoặc bằng chứng thị giác trước khi gửi qua không dây

DemandToken [8] là bài gần nhất ở phía radio. Bài mô hình hóa việc chia băng thông trực giao cho từng lần thực hiện kênh, với tổng băng thông dùng chung và hiệu suất phổ bảo thủ (§§III–VI, tr. 3–8). Bộ Q-VDE ước lượng nhu cầu từ đặc trưng thị giác đã chiếu và embedding câu hỏi. DPRG-TS chọn các patch liên quan và đa dạng. TQRA giữ một mức sàn thỏa mãn max-min trước khi phục vụ thêm mục tiêu. Đối tượng gửi đi là token đã chiếu. Phương trình (4) trừ một phần chi phí cố định khỏi ngân sách độ trễ, nên thời gian phục vụ ở server được coi như hằng. Đánh giá dùng LLaVA-v1.5-7B trên 5.000 cặp ảnh và câu hỏi TextVQA, mô phỏng không dây với 24 yêu cầu đồng thời và ngân sách truyền 80–120 ms (§VII-A/D). Ở 60 MHz và mục tiêu hiệu chuẩn 48%, khoảng 78% yêu cầu nhận đủ token so với 65% của baseline tốt nhất. Để 85% yêu cầu đạt mục tiêu, DemandToken cần khoảng 95 MHz so với 175 MHz (Hình 7). Phần cứng phục vụ và hiệu năng hàng đợi không được nêu. Bài tự giới hạn phạm vi ở §VII-D (tr. 11): “rather than whether each individual sample is answered correctly.”

Zhang và cộng sự [9] tối ưu băng thông, công suất phát và độ dài token nén cho nhiều thiết bị cùng cấp các phương thức khác nhau cho một câu trả lời chung (§§II, IV–V). Phương trình (16) cân bằng độ trễ truyền xấu nhất với hàm mất mát kiểm định. Bài đánh giá Qwen2.5-1.5B có adapter trên MUSIC-AVQA. Bài không có biến lập lịch prefill dùng chung, và mỗi người dùng không có luồng câu hỏi video riêng. Hai công trình khác giảm byte và tính toán bằng cách chọn hoặc nén biểu diễn thị giác. Progressive Semantic Communication [10] truyền dần biểu diễn thị giác đã lượng tử hóa từ edge tới VLM trên đám mây và đo độ nhất quán ngữ nghĩa cùng chi phí hệ thống (§§III–IV). LAST [11] chấm điểm token thị giác bằng một mô hình ngôn ngữ nhỏ trước khi gửi một tập con cho mô hình lớn (phần Method, Bảng 1–3). Hai bài không phân xử một cell dùng chung và một hàng đợi prefill đồng thời (hồ sơ §3).

Artic [2] điều khiển phía mã hóa video cho trợ lý MLLM. Hệ thống đặt trần bitrate theo độ tự tin của MLLM và phân bổ QP theo vùng dựa trên ngữ cảnh suy ra từ phản hồi (§§4–7). Đánh giá dùng nguyên mẫu WebRTC H.265 với trace uplink 5G phát lại qua Mahimahi, GCC hoặc BBR, và bộ DeViBench. So với WebRTC dùng BBR, độ chính xác tăng từ 79,62% lên 84,80% và độ trễ frame trung bình giảm 135,31 ms (§7.4, Hình 13(a)). Bài loại thời gian suy luận khỏi phép đo: “We do not use the full end-to-end latency since it is dominated by MLLM inference time, which is orthogonal to the RTC design” (§7.1, tr. 10). EQAVC [12] tối ưu QP theo khối H.264 từ bằng chứng trễ của server, tốc độ và khả năng kịp deadline cho một cặp camera và đường truyền (§§III–V). Trên các phiên hỏi đáp đã thử, EQAVC đạt 67,3% câu đúng với độ trễ phản hồi trung bình 1,01 s, so với 59,7% và 1,17 s của RA-QP (§V-B, Hình 3(a)). VLM suy luận theo vòng cố định 0,5 s. Đồng hồ phản hồi bắt đầu tại thời điểm muộn hơn giữa lúc hỏi xong và lúc bằng chứng được chú thích kết thúc. Bài không có hàng đợi prefill dùng chung và không có ngân sách nhiều UE.

Nhánh A cho thấy chọn bằng chứng theo câu hỏi và theo kênh đã có. Giả định phía server khác nhau theo từng bài. DemandToken trừ thời gian server như phần chi phí cố định (Phương trình (4)), Artic loại thời gian suy luận MLLM khỏi phép đo độ trễ, còn EQAVC dùng vòng suy luận cố định 0,5 s. Zhang và cộng sự, Progressive Semantic Communication và LAST cũng không đánh giá hàng đợi prefill dùng chung cho nhiều luồng hỏi đáp video độc lập. Điểm chung của nhánh là không có bộ lập lịch hàng đợi prefill dùng chung.

##### Nhánh B. Lập lịch chung RAN và edge cho phân tích video bằng CNN

ARMA [4] chọn bitrate và DNN theo từng GoP, chia ngân sách độ trễ cho từng frame, và sắp thứ tự cả cấp RB lẫn suy luận GPU bằng gợi ý xuyên tầng (§§5–7, tr. 6–9). Testbed dùng băng n78 TDD, USRP X310, điện thoại Pixel 6a và edge có tám GPU RTX 2080 Ti (§8.1). Mô hình thời gian của detector và classifier CNN dựa trên profile từng model và số vật thể theo nội dung. Edge được dành riêng và mỗi UE chạy một ứng dụng phân tích video (§9.2). Với bốn UE OTA, ARMA đạt 97,2% yêu cầu trong SLO độ trễ, p95 là 138,81 ms so với 193,80 ms của VideoEdge, và IoU đuôi 0,68 so với 0,63 của Decoupled và 0,56 của Tutti (§8.2.1, Hình 15–17, tr. 10). Phương trình (12) đã tách thời gian encoder, TTFT và thời gian mỗi token đầu ra cho VLM, nhưng bài để phần này cho tương lai (§9.1).

Pendulum [5] lập profile đường cong nhu cầu bitrate và backbone của từng luồng quanh các lần đổi cảnh, rồi chọn cấu hình cho các luồng để đạt thông lượng và độ chính xác với chi phí tài nguyên nhỏ nhất (§§III–VI). Bài dùng H.264 và suy luận GPU dành riêng với thời gian cố định cho mỗi DNN. Đánh giá dùng server tám RTX 2080 Ti, định hình lưu lượng LTE và thử OTA n78 TDD (§VII). Trên tập Game, mIoU đạt 0,81 so với 0,17 của EAAR (Hình 13). Trong trường hợp mô hình hóa 10 người dùng với tổng 20 Mbps và mục tiêu mIoU 0,5, chi phí tài nguyên tuyến tính giảm 25% so với Pendulum-Decoupled (Hình 23). Khi cả hai tài nguyên cùng nghẽn, Pendulum giảm nhu cầu cả hai và chấp nhận độ chính xác best-effort (§VI). Hình 24 (§VIII) thay đổi kích thước Qwen3-VL và bitrate cho một câu hỏi cố định trên một video DAVIS. Về tranh chấp GPU với tác vụ nền, bài viết “We leave precise inference latency modeling and control in such scenarios to future work” (§VIII, tr. 9).

SMEC [13] cấp RB theo deadline và lập lịch tại edge theo từng tầng, có bỏ sớm yêu cầu. Bài giữ cơ chế bỏ sớm cho mọi baseline (§7.1). Với ứng dụng AR tải động, SMEC đạt 91,2% yêu cầu trong SLO, so với 60,4% của Tutti và 59,3% của Default (§7.3). Mọi chữ “accuracy” trong SMEC chỉ độ chính xác ước lượng thời gian, và kết quả chính là tỷ lệ đạt SLO (theo đối chiếu toàn văn của nhóm). ViTrail [14] chọn downsample theo vùng, chất lượng JPEG và thời điểm offload cho từng frame theo tuổi dự đoán của kết quả hiện tại (§§III–V). Cùng một biểu diễn độ phân giải hỗn hợp giảm cả byte upload lẫn khối lượng ViT ở server. Đánh giá dùng một Jetson Orin Nano, một RTX 5090 và 60 trace 4G/5G thật phát lại qua Mahimahi (§VI). Độ chính xác hiển thị trung bình đạt 0,640 so với 0,621 của AdaptRQ, độ trễ offload trung vị 281 ms so với 453 ms (Bảng II, Hình 7). ViTrail là tiền lệ trực tiếp cho ý tưởng một nút chỉnh tác động lên hai chi phí, nhưng chỉ trên một đường ống, một người dùng và workload ViTDet-L.

Nhánh B cho thấy lập lịch chung RAN và GPU có lợi trên testbed thật cho phân tích video bằng CNN ở nhóm ARMA, Pendulum và SMEC. Tuy nhiên, mô hình thời gian suy luận khác nhau giữa các bài. ARMA dùng mô hình CNN phụ thuộc profile từng model và số vật thể theo nội dung trên edge dành riêng (§2.3, §5.1, §7.1.2, §9.2), còn Pendulum giả định thời gian suy luận cố định cho mỗi DNN trên GPU dành riêng (§VI, §VIII). ViTrail thuộc nhóm workload phát hiện vật thể ViTDet-L trên một đường ống đơn lẻ với phát lại trace qua Mahimahi, tách biệt với các testbed RAN và GPU nhiều UE dùng CNN. Không bài nào trong nhánh đánh giá tranh chấp hàng đợi prefill VLM giữa nhiều UE.

##### Nhánh C. Phục vụ mô hình đa phương thức trên GPU

ModServe [15] tách mã hóa thị giác khỏi tính toán ngôn ngữ, định tuyến và batch yêu cầu theo tầng và SLO, và tự co giãn các pool (§§3–4). Server nhận đầu vào đa phương thức cố định. Đánh giá dùng 16 máy DGX-A100 (128 GPU A100 80 GB), trace thật với 0–16 ảnh mỗi yêu cầu, Llama3.2-11B và InternVL-26B, mục tiêu TTFT và TBT p99 (§5). ModServe đạt thông lượng bền vững cao hơn vLLM 3,3 và 5,5 lần ở 16 server cho hai model (Hình 15). RPS-Serve [16] chia một server giữa yêu cầu video, ảnh và văn bản, và lập lịch tài nguyên theo phương thức, gồm cả bộ mã hóa thị giác và prefill (§§3–4). EAServe [17] tối ưu vị trí và batch của encode, prefill và decode theo mục tiêu goodput có tính phần cứng, trên workload ảnh, video và âm thanh (§§3–4). Ở cả ba hệ thống, yêu cầu và media đã nằm ở server. Bằng chứng đầu vào và đường không dây nằm ngoài bộ tối ưu (hồ sơ §3).

vLLM [18] là engine mặc định của đề tài. Tài liệu V1 ghi chunked prefill được bật mặc định khi có thể, và decode đang chờ được batch trước prefill. Chính sách mặc định là `fcfs`. Chính sách `priority` sắp theo hạng số nhỏ hơn và thứ tự đến khi hòa, nhưng không tự bỏ job quá hạn (hồ sơ §6). FastV [19] cắt token thị giác trong các lớp ngôn ngữ đầu, và VisionZip [20] chọn và gộp token trong biểu diễn thị giác trước prefill. Hai kỹ thuật này có thể gỡ nghẽn GPU mà giữ nguyên kích thước upload. Chúng là lối thoát phía GPU mà đề tài phải so (mục B2.3, Nội dung V).

##### Nhánh D. Hiểu video theo luồng và hệ thống tương tác

SimpleStream [6] dùng 2, 4 hoặc 8 frame gần nhất lấy mẫu 1 fps tại thời điểm hỏi trong phép so sánh chính vào một backbone cố định không có bộ nhớ riêng (§§3–5), và có thêm phép cắt bỏ riêng với 16 frame (Bảng 2). Với bốn frame, Qwen3-VL-8B đạt 67,70% trên OVO-Bench và 80,59% trên StreamingBench, Qwen2.5-VL-7B đạt 65,13% và 78,47%, còn HERMES-7B đạt 59,20% và 79,44% (Bảng 1, tr. 5). Bài đánh giá ngân sách frame cho một luồng, không có radio và không có bộ lập lịch phục vụ dùng chung. Bài ghi “our conclusions are coupled to the capabilities of this backbone family” (§8, tr. 11). OVO-Bench [21] cung cấp nhãn câu hỏi có mốc thời gian, chia theo lớp Real-Time Visual Perception (RTVP) và Backward Tracing (BT). Đề tài dùng hai lớp này.

LiveVLM [1] tích hợp sáu backend với ASR và TTS dùng chung, chạy VLM trên một RTX 5880 Ada và ASR/TTS trên một card khác. Bài không có thí nghiệm quét lập lịch uplink và GPU nhiều phiên. Điểm benchmark được trích từ báo cáo gốc: “OVO-Bench and StreamingBench scores are cited from original papers or official reports and are not reproduced in this framework” (tr. 10). AVA [22] dựng đồ thị tri thức sự kiện khi video đến và chọn hành động truy xuất cho từng câu hỏi trên lịch sử đã lưu (§§4–5). AVA đạt 62,3%, 64,1% và 75,8% trên LVBench, VideoMME-Long và AVA-100 (Hình 7, §7.3.1). Trên một A100 dùng AWQ, truy xuất JinaCLIP mất 0,44 s, tìm kiếm agent bằng Qwen2.5-14B mất 101,5 s và sinh câu trả lời bằng Qwen2.5-VL-7B mất 45,8 s (§7.3.5, Bảng 2). Bài không có thí nghiệm radio. Bài tự nhận xét “While effective, this method is computationally expensive” (§8, tr. 14).

##### Nhánh E. VLM qua RAN và đồng bộ thời điểm giữa hai tài nguyên

R15-019 [3] so các lựa chọn tầng và lượng tử hóa cố định cho suy luận Qwen2.5-VL-3B/7B một ảnh trên vLLM, giữa Jetson Orin NX, edge 5G SA dùng OAI/Aerial trên GH200 với MIG cố định, và AWS H100 (§§II–IV). Bảng II phát lại mỗi 0,5 s với tới 20 client song song khi downlink bão hòa. Chỉ số gồm Hit@0.5/1.0 cho trả lời hoàn chỉnh, proxy byte đầu và sức khỏe RAN. Edge 7B-AWQ có 402 ± 25 ms đầu cuối và 154 ± 23 ms tới byte đầu, Hit@0.5/1.0 là 99,0%/100,0% (Bảng IV). Bài không đo chất lượng câu trả lời. Bài viết “Future work should test additional traces/WAN routes and add admission control that bounds per-slice queueing” (§VI, tr. 6).

Bài “Feed the Hungriest Robot First, but Not All at Once” [23] là đối chứng gần nhất về thời điểm giữa hai tài nguyên. Bài điều phối thời điểm upload quan sát và kích thước batch cho 2–16 robot VLA dùng chung Wi-Fi mô phỏng và một GPU mô hình hóa từ profile L40S (§§2–5, 8, Bảng 1). Bài có so với EDF. Kích thước 25/300/600 KB là các cấu hình quét, không do bộ điều khiển chọn theo từng yêu cầu. Đánh giá đo tình trạng robot chờ hành động và tuổi quan sát, còn kiểm chứng ở mức tác vụ để ngỏ (hồ sơ §3). WiLLM [24] mở giao diện điều khiển giữa mạng không dây và dịch vụ LLM và đánh giá phục vụ tương tác có phân biệt trên mạng di động (§§3–6). Bài không so độ đúng của câu trả lời theo bằng chứng thị giác (hồ sơ §3).

##### Bảng so sánh các công trình gần nhất

Bảng 1 đối chiếu các công trình với bảy tiêu chí của câu hỏi nghiên cứu. "Có" nghĩa là bài quyết định hoặc đo tiêu chí đó trong phần đánh giá chính. "Một phần" nghĩa là có ở dạng hẹp hơn, ghi trong ngoặc. "Không" nghĩa là hồ sơ ghi rõ không có. "Chưa rõ" nghĩa là phần đã đọc chưa cho biết.

Bảng 1. So sánh công trình gần nhất theo tiêu chí của RQ (nguồn: hồ sơ §2–3 và bảng khảo sát của nhóm).

| Công trình | (1) Chọn bằng chứng gửi lên theo yêu cầu | (2) Quyết định thứ tự hoặc nhận job trên GPU | (3) Nhiều UE chung uplink | (4) GPU chung có tranh chấp | (5) Đo đúng/sai từng câu trả lời | (6) VLM với video | (7) So với EDF hoặc bỏ job quá hạn |
|---|---|---|---|---|---|---|---|
| DemandToken [8] | Có (token và băng thông) | Không | Có (mô hình trừu tượng) | Không | Không trong thí nghiệm không dây (dùng độ thỏa mục tiêu hiệu chuẩn) | Không (ảnh tĩnh) | Không |
| Zhang và cộng sự [9] | Có (độ dài token) | Không | Có | Không | Một phần (một câu trả lời gộp) | Một phần (âm thanh và hình) | Chưa rõ |
| Progressive Semantic Communication [10] | Có (biểu diễn lượng tử hóa lũy tiến) | Không | Không | Không | Một phần (độ nhất quán ngữ nghĩa) | Một phần (ảnh và VLM) | Không |
| LAST [11] | Có (lọc token thị giác theo câu hỏi) | Không | Không | Không | Chưa rõ | Một phần (VLM) | Không |
| Artic [2] | Có (bitrate, QP) | Không | Không | Không | Có | Có | Không |
| EQAVC [12] | Có (QP theo khối) | Không | Không | Không | Có | Có | Chưa rõ |
| ARMA [4] | Có (bitrate theo GoP) | Có | Có (4 UE OTA) | Một phần (edge dành riêng, profile theo model và số vật thể) | Một phần (IoU) | Không | Không |
| Pendulum [5] | Một phần (bitrate theo luồng CNN) | Một phần (chọn backbone) | Có | Một phần (năng lực suy luận dành riêng gộp) | Một phần (mIoU) | Không trong thí nghiệm chính (một đường cong thăm dò cho câu hỏi cố định, §VIII) | Chưa rõ |
| SMEC [13] | Không | Có | Có | Có | Không | Không | Một phần (bỏ sớm cho mọi baseline) |
| ViTrail [14] | Có (vùng, JPEG) | Một phần (qua đầu vào) | Không | Không | Một phần (độ chính xác hiển thị và suy luận) | Không | Không |
| ModServe [15] | Không | Có | Không | Có | Không | Một phần (nhiều ảnh) | Không |
| RPS-Serve [16] | Không | Có | Không | Có | Chưa rõ | Có | Chưa rõ |
| EAServe [17] | Không | Có | Không | Có | Chưa rõ | Có | Chưa rõ |
| SimpleStream [6] | Không | Không | Không | Không | Có | Có | Không |
| LiveVLM [1] | Không | Không | Không | Không | Không | Có | Không |
| AVA [22] | Không | Không | Không | Không | Có | Có | Không |
| R15-019 [3] | Không | Không | Một phần (stress downlink) | Một phần (MIG cố định) | Không | Một phần (một ảnh) | Không |
| Robot fleet [23] | Một phần (thời điểm upload) | Có (kích thước batch) | Có (Wi-Fi mô phỏng) | Có | Không | Một phần (VLA) | Có |
| WiLLM [24] | Không | Một phần (điều khiển phục vụ phân biệt) | Có (mạng di động) | Chưa rõ | Không | Không (LLM) | Chưa rõ |
| CoToken (của chúng tôi, dự kiến) | Có | Có | Có | Có | Có | Có | Có |

Không công trình nào trong bảng có đủ bảy tiêu chí. Các cặp tiêu chí đã có riêng lẻ. Robot fleet có (2), (3), (4) và (7) nhưng đo tuổi và tình trạng chờ thay cho độ đúng. DemandToken có (1) và (3) nhưng coi thời gian server là hằng. Artic và EQAVC có (1), (5) và (6) cho một luồng. Mục B1.3 nêu khoảng trống theo số đếm khảo sát.

#### B1.3. Khoảng trống và phạm vi phát biểu

Khảo sát của nhóm gồm 211 công trình và nguồn. Trong đó 108 bài thuộc bài toán lõi, tức có mã ứng dụng `C1` khác `na` và `nr` trong bảng khảo sát của nhóm. Bảng 2 đếm lại các ô liên quan tới đề tài trên 108 bài này. Ô trống chỉ có nghĩa là chưa thấy trong mẫu đã mã hóa. Ô trống không cho biết gì về các bài chưa được sàng.

Bảng 2. Số đếm khảo sát liên quan tới RQ (mẫu số 108 bài lõi, nhóm tự đếm lại từ bảng khảo sát và bảng ô thưa).

| Tiêu chí | Số đếm | Cách đọc |
|---|---|---|
| VLM/LLM với video và ràng buộc cả radio lẫn compute giữa người dùng | 0/12 | Theo mã `C1 = VLM-LLM-video` (12 hàng, đã gồm DemandToken dùng ảnh tĩnh): 6 hàng không có ràng buộc, 2 hàng chỉ compute (ModServe, R15-019), 1 hàng chỉ radio (DemandToken), 3 hàng chưa rõ. |
| Bài có ràng buộc cả radio lẫn compute | 13/108 | Không hàng nào là VLM. 6/13 hàng có thước đo chất lượng. Chỉ Pendulum và ARMA làm trên RAN thật và có thước đo chất lượng. |
| Hệ thống radio và GPU nhiều người dùng trên RAN thật và GPU thật | 4 | Gồm SMEC [13], ARMA [4], Pendulum [5] và một bài hội thảo khác trong bảng khảo sát (ngoài danh mục trích chính). Chỉ SMEC và ARMA điều độ cả uplink lẫn GPU. |
| So với baseline độc lập dùng EDF hoặc bỏ job quá hạn (mã C15) | 3/108 | Đếm theo mã C15 trên 108 bài lõi. Cả 3 hàng đều chỉ có ràng buộc compute. Trong 13 hàng radio và compute, số hàng có đối chứng độc lập loại này là 0 (khác với SMEC giữ bỏ sớm như tính năng chung cho mọi baseline). |
| Báo oracle hoặc cận trên | 17/108 | Baseline đơn giản phổ biến nhất là cấu hình tĩnh (69/108). |
| Chọn cấu hình video và mô hình bộ nhớ KV cùng lúc | 0 | Ô `config` × `memory-KV` trong bảng ô thưa. 7 bài có mô hình KV, đều không chọn cấu hình đầu vào. |
| Không đo chất lượng tác vụ | 26/108 | Cột `C10 = none`. |

Bài gần nhất của từng nhánh tự ghi phần nằm ngoài phạm vi. Các câu sau được trích nguyên văn theo hồ sơ §2.

- DemandToken §VII-D, tr. 11: “rather than whether each individual sample is answered correctly.”
- ARMA §9.1, tr. 12: “leave ARMA’s latency model extension for VLMs as future work.”
- Pendulum §VIII: “Extending Pendulum to such pipelines is left for future work.” Về tranh chấp GPU: “We leave precise inference latency modeling and control in such scenarios to future work.”
- Artic §7.1, tr. 10: “We do not use the full end-to-end latency since it is dominated by MLLM inference time, which is orthogonal to the RTC design.”
- R15-019 §VI, tr. 6: “Future work should test additional traces/WAN routes and add admission control that bounds per-slice queueing.”
- ModServe §4.3, tr. 9: tối ưu TBT trong decode là hướng “which we leave to future work as we do not observe TBT degradation in LMM characterization.”
- SimpleStream §8, tr. 11: “our conclusions are coupled to the capabilities of this backbone family.”

Hồ sơ D_A_CoToken tìm thêm bài 2025–2026 theo nhật ký tìm kiếm học thuật (§3). Trong tổng số 21 truy vấn học thuật, 9 truy vấn trả kết quả với 108 bản ghi được sàng và 18 lượt giữ để theo dõi (có thể trùng giữa các truy vấn). Mười hai truy vấn còn lại không trả bản ghi do lỗi nhà cung cấp hoặc kết quả rỗng, gồm 2 lỗi HTTP 429 trên Semantic Scholar, 3 lỗi giới hạn truy cập hoặc CAPTCHA trên Google Scholar, 6 truy vấn rỗng trên DBLP và 1 truy vấn rỗng trên OpenAlex. Hạn chế truy vấn này là giới hạn phạm vi tìm kiếm (bảy bài ứng viên giữ lại nhưng chưa kiểm chứng toàn văn được liệt kê ở danh sách cần kiểm thêm tại mục B2.7, không trích trong B4). Hồ sơ mở thêm tám định danh chính xác và giữ cả tám. Bài gần nhất vừa tìm được là robot fleet [23]. Cùng với DemandToken, RPS-Serve, EAServe và EQAVC, bài này đặt mức định vị của đề tài ở mức GẦN. Bảng 3 nêu giả định mà đề tài bỏ đi so với từng bài.

Bảng 3. Giả định của các bài gần nhất mà CoToken bỏ đi (nguồn: hồ sơ §2–3).

| Bài gần nhất | Giả định của bài | Điều CoToken thay đổi |
|---|---|---|
| Robot fleet [23] | Kích thước quan sát là cấu hình quét cố định (25/300/600 KB). Chỉ số là tuổi quan sát và tình trạng chờ hành động. Wi-Fi mô phỏng, workload VLA. | Chọn biến thể bằng chứng theo từng câu hỏi. Chỉ số là tỷ lệ đúng và đúng hạn. Uplink di động phát lại từ trace. |
| DemandToken [8] | Thời gian server là phần trừ cố định (Phương trình (4)). Không có hàng đợi GPU. Ảnh tĩnh và độ thỏa hiệu chuẩn. | Đưa hàng đợi prefill dùng chung vào quyết định. Video với đúng/sai từng câu. |
| RPS-Serve [16], EAServe [17] | Yêu cầu và media đã nằm ở server. | Quyết định cả bằng chứng gửi lên qua uplink dùng chung. |
| EQAVC [12] | Một cặp camera và đường truyền. VLM suy luận theo vòng cố định 0,5 s. | Nhiều UE chung uplink và chung hàng đợi prefill. |
| ARMA [4] | Workload CNN. Thời gian suy luận lập profile theo model và số vật thể trên edge dành riêng. | Workload VLM có thời gian prefill phụ thuộc số token và tải đồng thời trên GPU dùng chung. |
| Pendulum [5] | Workload CNN. Thời gian suy luận cố định theo mỗi DNN trên GPU dành riêng. | Workload VLM với hàng đợi prefill và bộ nhớ KV dùng chung. |
| Artic [2] | Thời gian suy luận MLLM nằm ngoài phép đo độ trễ. | TTFT gồm upload và hai hàng đợi. |
| R15-019 [3] | MIG cố định, một ảnh mỗi yêu cầu, không đo chất lượng. | Tập biến thể video và chỉ số chất lượng. |

Phân biệt trực tiếp với hai bài gần nhất về phối hợp hai tài nguyên. Pendulum [5] tối ưu chung bitrate H.264 và chọn backbone CNN cho nhiều luồng phân tích video trên GPU dành riêng với thời gian suy luận cố định theo từng DNN (§§III–VI). Khi cả mạng lẫn GPU cùng nghẽn, Pendulum giảm nhu cầu cả hai tài nguyên và chấp nhận độ chính xác best-effort (§VI). Ở §VIII Hình 24, bài chỉ khảo sát sơ bộ đường cong nhu cầu của Qwen3-VL cho một câu hỏi cố định trên một video DAVIS, và để ngỏ việc mở rộng sang VLM cũng như mô hình hóa độ trễ khi GPU có tranh chấp (§VIII, tr. 9). Khác với Pendulum, CoToken làm việc trực tiếp trên VLM hỏi đáp video (nơi một lựa chọn số frame và độ phân giải sinh hai chi phí byte uplink và token prefill không tỷ lệ cố định), đưa hàng đợi prefill và chiếm dụng KV dùng chung vào quyết định, và đánh giá đúng/sai từng câu hỏi có nhãn. Với bài robot fleet [23], bài này là đối chứng trực tiếp về đồng bộ thời điểm upload và kích thước batch cho 2–16 robot VLA trên Wi-Fi mô phỏng và một GPU mô hình hóa từ profile L40S, có so với EDF (§§2–5, 8, Bảng 1). Tuy nhiên, kích thước 25/300/600 KB chỉ là cấu hình quét cố định bên ngoài, không do bộ điều khiển chọn theo nhu cầu từng câu hỏi, và bài đo tình trạng chờ hành động cùng tuổi quan sát (kiểm chứng ở mức tác vụ để ngỏ). CoToken chọn trực tiếp biến thể bằng chứng theo từng yêu cầu trên uplink di động phát lại từ trace và dùng tỷ lệ trả lời đúng và đúng hạn làm mục tiêu.

Định vị. Từng thành phần của đề tài đã có ở một bài trước. Câu hỏi đầy đủ sau đây chưa thấy trong các nguồn đã kiểm (tính đến 12/12/2026).

> So với phân bổ uplink theo nhu cầu đã tinh chỉnh cộng EDF và bỏ job quá hạn ở GPU, với cùng tài nguyên, một ngân sách chung cho airtime uplink và prefill GPU có tăng tỷ lệ yêu cầu hỏi video được trả lời đúng và kịp deadline TTFT không?

Kết luận này bị giới hạn bởi độ phủ của công cụ tìm và các nguồn không truy cập được trong nhật ký (hồ sơ §3). Khoảng trống trong tài liệu cũng chưa cho biết dư địa có tồn tại. Phép tính minh họa ở hồ sơ §5 dùng giả định và chưa đo. Ở 8 Mbps và deadline 1 s, oracle hindsight chỉ hơn luật tĩnh L (mọi yêu cầu dùng bốn frame 224²) khoảng 3,36 điểm phần trăm, dưới ngưỡng 5 điểm của cổng dừng. Trong cùng ví dụ, tổ hợp tách rời (phân bổ chỉ phía radio cộng EDF) còn thua luật tĩnh L. Đây là dấu hiệu rủi ro. Nội dung I sẽ đo thật trên GPU L4 và quyết định đề tài có đi tiếp hay không.

#### B1.4. Câu hỏi nghiên cứu

Các ký hiệu sau được dùng trong toàn bản. Một yêu cầu $r$ là một câu hỏi do một UE gửi tại thời điểm $t_r$, kèm bằng chứng thị giác lấy từ video trước thời điểm đó. Một biến thể bằng chứng $k$ là một cặp (số frame $F$, cạnh ảnh vuông $s$), với $F \in \{2, 4, 8, 16\}$ và $s \in \{224, 448, 672\}$. Tập biến thể $\mathcal{K}$ có 12 phần tử, và $\mathcal{K}_r \subseteq \mathcal{K}$ là tập biến thể khả thi về mặt nhân quả của yêu cầu $r$ (chỉ gồm biến thể có đủ frame thu trước $t_r$). $D$ là deadline TTFT, và $W = D - \delta$ là ngân sách thời gian còn lại sau độ trễ cố định $\delta$. $G$ là tỷ lệ đúng và đúng hạn, tức trung bình trên mọi yêu cầu đến của tích hai chỉ báo “câu trả lời đúng” và “TTFT không quá $D$”. Một ô tải là một tổ hợp họ trace, số UE và tốc độ phát câu hỏi. Mỗi ô tải chứa nhiều cửa sổ phát lại không chồng nhau, mỗi cửa sổ có tập yêu cầu $\mathcal{W}$ và được chuẩn hóa theo ngân sách $W$. Tỷ số tải tham chiếu $\rho_{UL}^{\mathrm{ref}}$ và $\rho_{GPU}^{\mathrm{ref}}$ là tổng thời gian uplink và tổng thời gian GPU mà chính sách tham chiếu đóng băng cần trong một cửa sổ, chia cho $W$ (định nghĩa chính xác ở B2.2). Vùng gần dung lượng gồm các ô tải lưu lượng thường khóa trước có đồng thời $0{,}7 \le \rho_{UL}^{\mathrm{ref}} \le 1{,}3$ và $0{,}7 \le \rho_{GPU}^{\mathrm{ref}} \le 1{,}3$ (hồ sơ §5, §8). Các ô đợt 4–8 câu hỏi đồng thời được tách riêng làm phân tích độ nhạy.

Năm chính sách đối chứng và các tham chiếu được ký hiệu như sau. A0 là mặc định sản xuất (uplink kiểu PF, bằng chứng gần nhất đồng loạt và vLLM FCFS). B0 là luật tĩnh tinh chỉnh mạnh nhất trên tập phát triển (chọn tốt nhất giữa biến thể đồng loạt, bảng biến thể theo lớp và bảng biến thể theo bậc tải) cộng EDF có phá hòa theo thời gian phục vụ ngắn hơn (SPT) và bỏ job quá hạn ở GPU. Bdec là tổ hợp tách rời, gồm phân bổ uplink kiểu DemandToken tinh chỉnh biên an toàn radio theo bậc tải (kế thừa cấu hình của B0 khi thắng trên tập phát triển) cộng EDF và bỏ job quá hạn ở GPU. Giá trị so sánh mạnh nhất của hai nhánh độc lập là $B_{\max} = \max(B0, Bdec)$. J là luật chung nhân quả, dùng cùng ước lượng chất lượng, byte và thời gian như Bdec cộng trạng thái uplink và GPU hiện tại để tìm trên tập biến thể nhỏ tại thời điểm quyết định. H là oracle hindsight, biết trước đúng/sai từng câu, thời điểm đến và dịch vụ uplink tương lai. Để tránh nhầm nghiệm khả thi với cận trên, chúng tôi ký hiệu riêng $H^*$ là giá trị tối ưu ngoại tuyến, $H_{\mathrm{feas}}$ là nghiệm hậu kiểm khả thi cao nhất đã xác minh bằng phát lại, và $H_{\mathrm{ub}}$ là cận trên từ bài toán nới lỏng ($H_{\mathrm{feas}} \le H^* \le H_{\mathrm{ub}}$). Khi đối chiếu ở chế độ triển khai M1, oracle H dùng cùng phân bổ airtime kiểu PF như các chính sách M1, và chỉ báo tách riêng cận có quyền chia airtime cho phần mở rộng M2.

RQ chính. Khi $K$ thiết bị gửi yêu cầu hỏi video tới một VLM ở edge qua một uplink dùng chung và một GPU dùng chung, một ngân sách token thị giác chung, chọn biến thể bằng chứng và thứ tự prefill cho từng yêu cầu theo cả trạng thái uplink lẫn hàng đợi GPU, có tăng $G$ so với $B_{\max}$ ở cùng tài nguyên trong vùng gần dung lượng không?

RQ1 (tiền đề và dư địa). Trong vùng gần dung lượng với $D = 1{,}0$ s, dư địa $\Delta H = H - B0$ lớn bao nhiêu điểm phần trăm (đối chiếu cặp nghiệm hậu kiểm khả thi $H_{\mathrm{feas}}$ và cận trên $H_{\mathrm{ub}}$ theo luật ba trạng thái ở Bảng 7), và Bdec thu được bao nhiêu phần của dư địa đó, đo bằng tỷ số $\max(0, Bdec - B0)/(H - B0)$? Điều kiện là Qwen2.5-VL-3B trên một GPU L4, $K = 8$, trace uplink CellReplay và câu hỏi OVO-Bench trên tập xác nhận.

RQ2 (độ đàn hồi của bằng chứng và khả năng dự đoán). Bao nhiêu phần trăm câu hỏi đổi đúng/sai giữa biến thể rẻ nhất (2 frame 224²) và giàu nhất (16 frame 672²), theo từng lớp RTVP và BT? Một bộ ước lượng dùng văn bản câu hỏi và lớp câu hỏi có xếp hạng giá trị biên của biến thể tốt hơn bảng ước lượng chất lượng theo lớp trên tập xác nhận không?

RQ3 (hệ thống). CoToken tăng $G$ bao nhiêu điểm so với $B_{\max}$ trên tập xác nhận đã khóa, với overhead quyết định và chi phí cho các luồng khác (TPOT của phiên nền, $G$ của lớp kém nhất và $G$ của UE có $G$ thấp nhất) là bao nhiêu? Hành vi đo trong mô hình phát lại có giữ trên nguyên mẫu M1 thật (4–10 client, định hình uplink bằng CellReplay/tc và vLLM trên một GPU L4) không, và trên mở rộng tùy chọn với stack RAN phần mềm 2–3 UE không?

RQ1 là Gate 0. RQ2 và RQ3 chỉ được thực hiện khi Gate 0 cho phép đi tiếp.

#### B1.5. Kết quả sơ bộ và quá trình hình thành hướng

Hướng này hình thành qua ba bước, cả ba đều là khảo sát và tính toán. Chưa có phép đo nào trên GPU cho câu hỏi của đề tài.

Bước một là khảo sát bài toán “nhiều thiết bị gửi video qua uplink dùng chung tới GPU edge dùng chung” ngày 11/12/2026 (báo cáo khảo sát của nhóm). Ba lane Codex, một lane Gemini và một review độc lập mã hóa 211 công trình theo một codebook chung. Mức đồng thuận mã hóa giữa lane và review là 171/204 ô (83,8%). Kết quả là bảy hạn chế L1–L7 và rủi ro L8 về baseline. Hạn chế L1 là ô VLM với ràng buộc radio và compute trống (0/12 theo mã C1). Rủi ro L8 là chỉ 3/108 bài lõi có baseline độc lập dùng EDF hoặc bỏ job quá hạn theo mã C15.

Bước hai là đọc lại bằng chứng cũ của nhóm (các lượt phát lại trước vòng này). Các phép phát lại trước đó chỉ đếm frame trễ deadline, không đo độ chính xác tác vụ. Trên trace tín hiệu yếu, bitrate tĩnh 2 Mbps cộng bỏ frame cũ trễ 2,01% số frame, so với 2,68% của bộ điều khiển thích nghi tốt nhất (E1). Khi hai UE dùng chung một GPU, mỗi luật đơn giản (bỏ frame cũ, bỏ job quá hạn, EDF, ưu tiên tĩnh, round robin theo UE) gỡ 89–93% thiệt hại chéo (E2). Với di động có trạng thái, ở lại edge nguồn và chuyển tiếp token đạt SLO trong 21.600/21.600 trường hợp (E4). Bài học E5 là dư địa cần sự khác biệt giữa yêu cầu, tranh chấp trạng thái dùng chung, thông tin ẩn hoặc lệch thang thời gian. Làm tham số khắc nghiệt hơn mà không có nguồn tạo ra dư địa mà người phản biện không chấp nhận. Chất lượng tác vụ là chiều mà các luật deadline đánh đổi, và chiều này chưa từng được đo. Vì vậy đề tài nhắm vào nguồn khó khác: nhu cầu bằng chứng khác nhau giữa câu hỏi và hai chi phí cùng sinh ra từ một lựa chọn.

Bước ba là sinh ý tưởng độc lập và lập hồ sơ (bước chọn RQ của nhóm). Ba agent nhận cùng brief và cùng đầu vào, không thấy kết quả của nhau. Cả ba cùng đưa hướng “VLM nhiều người dùng, ngân sách token chung cho uplink và GPU” vào nhóm hướng ưu tiên và cùng nêu một rủi ro: tổ hợp tách rời có thể đã lấy gần hết lợi ích. Hồ sơ D_A_CoToken sau đó đọc toàn văn mười bài gần nhất và đo hai loại mốc tham số. Nhóm đo 36 kích thước JPEG chất lượng 75 trên ba clip Xiph 720p [25], 12 mẫu cho mỗi độ phân giải. Nhóm cũng đếm dịch vụ uplink bão hòa trong sáu trace CellReplay, cho 18 dòng tóm tắt theo ba độ dài cửa sổ (tính toán của hồ sơ).

Hồ sơ dùng các mốc này cho một phép tính trên giấy với tám yêu cầu đến cùng lúc (hồ sơ §5, toàn bản dùng quy ước làm tròn nửa lên hai chữ số thập phân cho các số tính ra). Xác suất đúng mượn từ Bảng 2 của SimpleStream cho Qwen2.5-VL-3B. Mức tăng +0,12 cho câu hỏi chi tiết ở 448² là giả định. Thời gian GPU theo mô hình $g = 0{,}040 + (96 + n)/5000$ giây với $n$ token thị giác, cũng là giả định. Với uplink chung 8 Mbps và deadline 1 s, kết quả như sau.

- Luật tĩnh L (bốn frame 224² cho mọi yêu cầu) đạt kỳ vọng 62,00% đúng và đúng hạn, cả tám yêu cầu kịp.
- Phân bổ chỉ phía radio cộng EDF và bỏ job quá hạn đạt 60,36%, bảy yêu cầu kịp.
- Oracle hindsight trên cùng tập biến thể đạt kỳ vọng 65,36%. Dư địa so với luật tĩnh L là 3,36 điểm phần trăm, dưới ngưỡng 5 điểm của Gate 0. Oracle hơn tổ hợp tách rời 5,00 điểm phần trăm.

Ở 4 Mbps, oracle hindsight trùng luật tĩnh L (62,00%). Với deadline 0,5 s ở 8 Mbps, luật tĩnh L đạt 29,09% và oracle hindsight đạt 36,74% (làm tròn nửa lên từ 36,735%), mỗi chính sách chỉ có bốn yêu cầu kịp. Đây là tính toán trên giấy, chưa phải phép đo. Ví dụ không có tốc độ kênh khác nhau giữa UE, hiệu ứng batch, yêu cầu đến lệch thời điểm và biên an toàn radio đã tinh chỉnh (hồ sơ §5). Ví dụ cũng chưa dùng xác suất đúng của từng câu hỏi. Kết quả này chỉ kiểm tính hợp lý và số học, và cho thấy dư địa có thể nhỏ. Nội dung I dùng profile đo trực tiếp trên GPU L4 để kiểm tra dư địa.

### B2. Mục tiêu, nội dung và kế hoạch thực hiện

#### B2.1. Mục tiêu

Đề tài có bốn mục tiêu đo được. Mục tiêu 1 và 2 được thực hiện trong mọi trường hợp. Mục tiêu 3 và 4 chỉ được thực hiện khi Gate 0 cho phép đi tiếp.

1. Đo dư địa $\Delta H = H - B0$ (đối chiếu cặp nghiệm hậu kiểm khả thi $H_{\mathrm{feas}}$ và cận trên $H_{\mathrm{ub}}$ theo luật ba trạng thái ở Bảng 7) cùng tỷ số thu hồi của Bdec trong vùng gần dung lượng, kèm khoảng tin cậy 95% ghép cặp và cận của bộ giải, trong 4–5 tuần đầu (tháng 01 đến đầu tháng 02/2027). Kết quả là quyết định dừng, đi tiếp hoặc chưa kết luận (chưa kết luận trong trần ngân sách thì dừng và báo cáo) theo ba điều kiện đã khóa ở Nội dung I.
2. Đo tỷ lệ câu hỏi đổi đúng/sai (kèm lật có lợi ròng) giữa các biến thể bằng chứng theo từng lớp RTVP và BT trên 300 câu hỏi OVO-Bench, cùng byte, token và thời gian từng tầng trên GPU L4. Nếu đi tiếp, đo độ chính xác xếp hạng của bộ ước lượng giá trị bằng chứng so với bảng ước lượng chất lượng theo lớp trên tập xác nhận.
3. Thiết kế và hiện thực CoToken. Tiêu chí là CoToken tăng $G$ ít nhất 4 điểm phần trăm so với $B_{\max}$ trên tập xác nhận khóa trước với cận dưới khoảng tin cậy 95% ghép cặp lớn hơn 0, kèm báo cáo overhead quyết định và chi phí cho các luồng khác.
4. Công bố bộ profile đồng bộ (byte, token, thời gian từng tầng, đúng/sai theo câu hỏi), mã nguồn mô hình phát lại và một bài long paper. Phần dữ liệu video chỉ công bố khi giấy phép cho phép.

#### B2.2. Đối tượng và phạm vi

Đối tượng nghiên cứu là một dịch vụ hỏi đáp video ở edge phục vụ nhiều thiết bị trong một cell. Mỗi thiết bị có camera và một ứng dụng client. Một server edge chạy một VLM trên một GPU. Thiết bị gửi bằng chứng thị giác qua uplink di động dùng chung, và server trả câu trả lời ngắn qua downlink.

Phạm vi gồm một cell, 4–10 UE, một uplink dùng chung, một GPU L4 24 GB chạy Qwen2.5-VL-3B-Instruct [26], câu hỏi trắc nghiệm có nhãn đúng/sai và câu trả lời một token nhãn. Chỉ số chính đo TTFT. Thời gian trả lời hoàn chỉnh và thời gian mỗi token đầu ra (TPOT) được báo riêng làm chỉ số phụ. Ngoài phạm vi gồm di động và handover (E4 cho thấy ở lại edge nguồn đã đủ), nhiều cell, nghẽn downlink, câu hỏi hướng tới sự kiện tương lai (lớp Forward Active Responding của OVO-Bench), ASR và TTS, cụm nhiều GPU và huấn luyện lại VLM.

##### Ai sở hữu gì và cái gì không được sửa

Bảng 4. Thực thể, quyền sửa và tín hiệu dùng được.

| Thực thể | Chủ sở hữu | Được sửa | Tín hiệu CoToken đọc hoặc ghi |
|---|---|---|---|
| Ứng dụng trên UE | Nhà cung cấp dịch vụ | Có. Chọn frame, đổi kích thước, mã hóa, thứ tự gửi | Kích thước byte của từng biến thể biết trước khi gửi. Tốc độ giao nhận đo ở tầng ứng dụng. |
| Firmware và modem của UE | Hãng thiết bị | Không | Không dùng |
| Bộ lập lịch uplink của gNB | Nhà mạng hoặc hãng RAN | Không trong chế độ triển khai chính M1. Gợi ý ưu tiên trên RAN phần mềm trong chế độ triển khai mở rộng tùy chọn M2 | BSR, DSR nếu RAN phơi ra. Gợi ý xuyên tầng trên RAN phần mềm ở chế độ triển khai M2 (tương tự cơ chế cross-stage hints trong ARMA [4], §§5–7). |
| Server edge và engine vLLM | Nhà cung cấp dịch vụ MEC | Có. Bộ lập lịch đặt trước engine, cấu hình engine | Hàng đợi prefill, số khối KV còn trống, thời điểm từng tầng |
| Trọng số VLM | Nhà phát hành mô hình | Không | Không dùng |

Thiết kế chính của CoToken chỉ dùng tín hiệu ở tầng ứng dụng và ở server edge. Một số báo cáo và cơ chế QoS chuẩn có thể mang thêm tín hiệu nhưng chỉ nằm ở phần mở rộng tùy chọn M2. Buffer Status Report (BSR) và Delay Status Report (DSR) là các báo cáo trạng thái bộ đệm và độ trễ ở tầng MAC (SMEC [13] dùng BSR/SR để ước lượng thời điểm yêu cầu đến), còn PDU set là khái niệm nhóm gói theo QoS. Khảo sát của nhóm chưa thấy nguyên mẫu nào đưa DSR vào ngân sách còn lại của một job GPU (hạn chế L6).

Hai chế độ triển khai được tách rõ. Chế độ triển khai chính M1 nằm trên đường găng của đề tài: gNB giữ bộ lập lịch của hãng (proportional fair, PF), và CoToken chỉ chọn biến thể bằng chứng, nhận hay từ chối yêu cầu, và sắp thứ tự prefill mà không cần sửa RAN. Chế độ triển khai mở rộng M2 nằm ngoài đường găng dưới dạng tùy chọn: CoToken còn gửi gợi ý chia airtime cho RAN phần mềm, tương tự cách ARMA và SMEC can thiệp vào cấp RB. Phát biểu chính của đề tài đặt tại chế độ triển khai M1 trên nguyên mẫu M1 thật và mô hình phát lại đã hiệu chỉnh.

##### Thang thời gian

Trong mô hình phát lại, airtime uplink được cập nhật theo bước thời gian 5 ms (và 1 ms cho các ca sát biên), còn trên mạng 5G NR thời lượng slot phụ thuộc cấu hình khoảng cách sóng mang con (numerology). Dịch vụ uplink trong trace dao động rõ ở cửa sổ 100 ms (hồ sơ §4.4). Quyết định của CoToken xảy ra khi một yêu cầu đến và sau mỗi chu kỳ $\Delta$ (giả định thiết kế khởi đầu 100 ms để khớp độ dài cửa sổ trace, sẽ kiểm độ nhạy và tinh chỉnh trên tập phát triển). GPU quyết định theo từng bước của engine, còn bộ điều phối đặt trước vLLM can thiệp theo thang yêu cầu. Deadline nằm ở mức 0,5–1 s.

##### Mô hình bài toán

Tập UE là $\mathcal{U} = \{1, \dots, K\}$. Tập yêu cầu là $\mathcal{R}$. Yêu cầu $r$ đến từ UE $u_r$ tại thời điểm $t_r$, thuộc lớp câu hỏi $c_r \in \{\text{RTVP}, \text{BT}\}$. Tập biến thể nhân quả khả thi cho yêu cầu $r$ là $\mathcal{K}_r \subseteq \mathcal{K}$, chỉ gồm các biến thể có đủ frame thu trước $t_r$. Với mỗi cặp yêu cầu và biến thể $(r, k)$, hệ thống có năm đại lượng.

$$n_k = \frac{F_k}{2}\left(\frac{s_k}{28}\right)^2$$

Ở đây $n_k$ là số token thị giác của biến thể $k$ khi gửi như một video gốc tới Qwen2.5-VL, $F_k$ là số frame (số chẵn) và $s_k$ là cạnh ảnh vuông tính bằng pixel, bội của 28. Công thức lấy từ cấu hình bộ xử lý của Qwen2.5-VL-3B và 7B với `patch_size` 14, `temporal_patch_size` 2 và `merge_size` 2 (hồ sơ §4.1). Văn bản, token điều khiển và phần đệm của bộ xử lý có thể làm độ dài prompt thật khác giá trị này, nên Gate 0 ghi lại `video_grid_thw` và số token prompt thật.

Bốn đại lượng còn lại là $B_{r,k}$ (số byte sau mã hóa), $g_{r,k}$ (thời gian GPU đơn lẻ từ lúc bắt đầu phục vụ tới token đầu, gồm mã hóa thị giác, prefill ngôn ngữ và phát token đầu), $m_{r,k}$ (bộ nhớ KV mà yêu cầu chiếm) và $q_{r,k} \in \{0, 1\}$ (câu trả lời đúng hay sai). Ngoài các yêu cầu tiền cảnh trong $\mathcal{R}$, tại thời điểm $t$ GPU có thể còn tập phiên decode nền đang chạy $\mathcal{D}_{\mathrm{bg}}(t)$, chiếm lượng bộ nhớ KV là $M_{\mathrm{bg}}(t)$.

Biến quyết định gồm ba nhóm.

- $z_{r,k} \in \{0, 1\}$ cho $k \in \mathcal{K}_r$, bằng 1 khi yêu cầu $r$ được phục vụ bằng biến thể $k$.
- $x_r(t) \in [0, 1]$ là phần airtime uplink dành cho yêu cầu $r$ tại thời điểm $t$. Tổng phần airtime của UE $i$ tại thời điểm $t$ được ký hiệu là $x_i(t) = \sum_{r:\, u_r = i} x_r(t)$.
- $\sigma_r$ là thời điểm GPU bắt đầu phục vụ yêu cầu $r$, kéo theo thời điểm phát xong token trả lời đầu $f_r$ và thời điểm giải phóng bộ nhớ KV là $f_r^{\mathrm{end}}$ (với đầu ra một token nhãn thì $f_r^{\mathrm{end}} = f_r$).

Độ trễ cố định $\delta$ được tách thành $\delta = \delta_{\mathrm{pre}} + \delta_{\mathrm{post}}$. Phần $\delta_{\mathrm{pre}}$ gồm thời gian mã hóa JPEG ở client và báo hiệu 1 RTT giữa client và edge để nhận $k^*$ (hoặc chỉ gồm thời gian mã hóa nếu edge quảng bá cặp giá $(\lambda_{UL}, \lambda_{GPU})$ theo chu kỳ $\Delta$ về client để bỏ 1 RTT). Phần $\delta_{\mathrm{post}}$ gồm đường truyền trả lời về client và phần trễ cố định còn lại. Thời điểm sớm nhất yêu cầu $r$ bắt đầu truyền uplink là $t_r^{\mathrm{tx}} = t_r + \delta_{\mathrm{pre}}$.

Bài toán ngoại tuyến là

$$\max_{z,\,x,\,\sigma}\; G = \frac{1}{|\mathcal{R}|}\sum_{r\in\mathcal{R}}\sum_{k\in\mathcal{K}_r} z_{r,k}\, q_{r,k}\, \mathbb{1}\!\left[T_r \le D\right] \qquad (1)$$

với các ràng buộc

$$\sum_{k\in\mathcal{K}_r} z_{r,k} \le 1 \quad \forall r \qquad (2)$$

$$\sum_{r\in\mathcal{R}} x_r(t) \le 1,\quad x_r(t) \ge 0,\quad x_r(t) = 0 \text{ khi } t < t_r^{\mathrm{tx}} \qquad (3)$$

$$e_r = \min\left\{ e \ge t_r^{\mathrm{tx}} \,\middle|\, \int_{t_r^{\mathrm{tx}}}^{e} x_r(\tau)\, C_{u_r}(\tau)\, d\tau \ \ge\ 8\sum_{k\in\mathcal{K}_r} z_{r,k} B_{r,k} \right\} \qquad (4)$$

$$\sigma_r \ge e_r \qquad (5)$$

$$T_r = f_r + \delta_{\mathrm{post}} - t_r \qquad (6)$$

$$\int_{\sigma_r}^{f_r} \sum_{k\in\mathcal{K}_r} z_{r,k}\, s_{r,k}\!\left(\mathcal{B}(\tau),\, \mathcal{D}_{\mathrm{bg}}(\tau)\right) d\tau \ge \sum_{k\in\mathcal{K}_r} z_{r,k} \quad \forall r, \qquad |\mathcal{B}(\tau)| \le N_{\mathrm{batch}} \quad \forall \tau \qquad (7)$$

$$\sum_{r \in \mathcal{A}_{\mathrm{fg}}(t)} \sum_{k\in\mathcal{K}_r} z_{r,k}\, m_{r,k} + M_{\mathrm{bg}}(t) \le M \quad \forall t \qquad (8)$$

Giải thích ký hiệu. $G$ trong (1) là tỷ lệ đúng và đúng hạn, $\mathbb{1}[\cdot]$ là hàm chỉ báo, và $T_r$ là TTFT của yêu cầu $r$. Ràng buộc (2) cho phép mỗi yêu cầu dùng tối đa một biến thể trong $\mathcal{K}_r$. Tổng bằng 0 nghĩa là yêu cầu bị từ chối sớm và được tính là sai. Ràng buộc (3) giữ tổng airtime của cell không quá 1 và không cho truyền trước $t_r^{\mathrm{tx}}$. $C_i(\tau)$ trong (4) là dịch vụ uplink tức thời (tính bằng bit/s) mà UE $i$ nhận nếu được toàn bộ airtime, và $e_r$ là thời điểm upload xong. Ràng buộc (5) bắt GPU chỉ bắt đầu sau khi upload xong. Trong (6), $T_r$ cộng độ trễ cố định $\delta = \delta_{\mathrm{pre}} + \delta_{\mathrm{post}}$ (hồ sơ giả định tổng $\delta = 50$ ms và quét 25–150 ms, §4.6). Ràng buộc (7) thay mô hình tuần tự bằng mô hình batching hiệu chỉnh từ vLLM (tổng theo $k \in \mathcal{K}_r$ nhân $z_{r,k}$ ở vế trái chọn đúng tốc độ tiến triển của biến thể được gán cho yêu cầu $r$ và tự thỏa $0 \ge 0$ khi yêu cầu bị từ chối): $\mathcal{B}(\tau) = \{r \in \mathcal{R} \mid \sum_{k\in\mathcal{K}_r} z_{r,k} = 1,\ \sigma_r \le \tau < f_r\}$ là tập yêu cầu tiền cảnh được nhận và đang chạy trong batch GPU tại thời điểm $\tau$, $s_{r,k}(\mathcal{B}(\tau), \mathcal{D}_{\mathrm{bg}}(\tau))$ là tốc độ tiến triển phục vụ (đơn vị 1/s) của yêu cầu $r$ với biến thể $k$ hiệu chỉnh từ các phép đo đồng thời bậc 1, 2, 4, 8 và phép thử decode nền (hồ sơ §8), còn $N_{\mathrm{batch}}$ là giới hạn độ đồng thời khả thi đo ở Gate 0. Trong trường hợp đặc biệt phục vụ tuần tự không có decode nền (phép tính trên giấy ở §5), $N_{\mathrm{batch}} = 1$ và $s_{r,k} = 1/g_{r,k}$, suy về $f_r = \sigma_r + \sum_{k\in\mathcal{K}_r} z_{r,k} g_{r,k}$. Trong (8), $\mathcal{A}_{\mathrm{fg}}(t) = \{r \in \mathcal{R} \mid \sum_{k\in\mathcal{K}_r} z_{r,k} = 1,\ \sigma_r \le t < f_r^{\mathrm{end}}\}$ là tập yêu cầu tiền cảnh được nhận và đang giữ bộ nhớ KV tại thời điểm $t$, $M_{\mathrm{bg}}(t)$ là KV của các phiên decode nền, và $M$ là tổng bộ nhớ KV khả dụng. Với Qwen2.5-VL-3B ở BF16, mỗi token chiếm $2 \times 36 \times 2 \times 128 \times 2$ byte, tức 36 KiB (hồ sơ §6).

Ràng buộc nhân quả và tính tương đương tập hành động nằm ngoài (1)–(8). Mọi quyết định $z_{r,k}$, $x_r(t)$ và $\sigma_r$ của một chính sách trực tuyến chỉ được dùng thông tin $\mathcal{I}(t)$ có tại thời điểm quyết định. CoToken, J và oracle H dùng cùng một tập biến thể khả thi $\mathcal{K}_r$ (nếu giả thuyết giảm cấp theo tiền tố được kích hoạt sau Gate 0 cho các tiền tố đã đo, cả CoToken và H dùng chung đúng tập hành động tiền tố đã đo đó). Ở chế độ triển khai chính M1, lịch truyền $x_r(t)$ được sinh theo cùng một luật lập lịch PF (chia đều airtime cho các UE đang có yêu cầu truyền tại thời điểm $t$, nên quỹ đạo $x_r(t)$ cụ thể phụ thuộc vào tập yêu cầu được nhận và biến thể đã chọn của từng chính sách) cho mọi chính sách M1, gồm các baseline, J, CoToken và oracle H của M1. Ở phần mở rộng tùy chọn M2, $x_r(t)$ là biến quyết định cho cả CoToken và oracle H của M2. Oracle hindsight H giải (1)–(8) với $q_{r,k}$ và $C_i(\tau)$ thật để cho giá trị tối ưu $H^*$, được xấp xỉ bởi nghiệm hậu kiểm khả thi $H_{\mathrm{feas}}$ và cận trên nới lỏng $H_{\mathrm{ub}}$. J và CoToken thay $q_{r,k}$ bằng ước lượng $\hat{p}_{r,k}$ và thay $C_i(\tau)$ bằng dịch vụ đo được gần nhất.

##### Tỷ số tải và mô hình thời gian GPU

Đặt $W = D - \delta$ là ngân sách thời gian còn lại sau độ trễ cố định. Dịch vụ tức thời $C_i(\tau)$ tính bằng bit/s, còn dịch vụ toàn cell trung bình $\bar{C}$ tính bằng Mbps ($1\ \text{Mbps} = 10^6\ \text{bit/s}$), nên thời gian uplink ước lượng của biến thể $k$ là $a_{r,k} = 8 B_{r,k} / (\bar{C} \times 10^6)$ giây. Trong mỗi cửa sổ phát lại thuộc một ô tải (chứa tập yêu cầu $\mathcal{W}$, kể cả phần việc mang sang từ cửa sổ trước), hai tỷ số tải tham chiếu là

$$\rho_{UL}^{\mathrm{ref}} = \frac{1}{W}\sum_{r\in\mathcal{W}} a_{r,k^{\mathrm{ref}}_r}, \qquad \rho_{GPU}^{\mathrm{ref}} = \frac{1}{W}\sum_{r\in\mathcal{W}} g_{r,k^{\mathrm{ref}}_r}$$

Ở đây $k^{\mathrm{ref}}_r$ là biến thể do chính sách tham chiếu cố định (bảng biến thể theo lớp đóng băng trên tập phát triển trước khi xem nhãn đúng/sai của tập xác nhận) chọn cho yêu cầu $r$ trước mọi hành động của chính sách đang xét. Hai tỷ số $\rho_{UL}^{\mathrm{ref}}, \rho_{GPU}^{\mathrm{ref}}$ chỉ dùng để phân loại ô tải và tách biệt với tỷ số tải hàng đợi $\hat{\rho}_{UL}^{\mathrm{q}}, \hat{\rho}_{GPU}^{\mathrm{q}}$ dùng bên trong Thuật toán 1. Hai tỷ số này là điều kiện cần. Hai tầng có thể cùng qua kiểm tra riêng mà một yêu cầu upload xong sát $W$ vẫn trễ TTFT, vì thứ tự đến và quan hệ upload trước prefill (hồ sơ §5).

Trước khi đo, hồ sơ dùng mô hình thời gian GPU giả định sau cho phép tính trên giấy.

$$g_k = 0{,}040 + \frac{96 + n_k}{\mu} \quad \text{(giây)}$$

Ở đây 0,040 s đại diện cho phần cố định của mã hóa thị giác và phát token đầu, 96 là số token văn bản giả định, và $\mu$ là tốc độ prefill (token/s). Với Qwen2.5-VL-3B, hồ sơ ước lượng $\mu \approx 5.000$ token/s. Cách tính là $121 \times 10^{12}$ FLOP/s (L4 FP16 không thưa, bằng một nửa mức 242 TFLOPS có thưa cấu trúc [27]) nhân hiệu suất giả định 25%, chia cho $2 \times 3 \times 10^9$ FLOP mỗi token, được khoảng 5.040 token/s, làm tròn 5.000 (hồ sơ §4.2). Đây là ước lượng từ roofline, chưa phải phép đo. Hồ sơ chưa tìm được benchmark vLLM trên L4 khớp cấu hình này. Gate 0 đo trực tiếp các thành phần mã hóa thị giác, prefill, phát token đầu, hàng đợi và KV.

#### B2.3. Nội dung và phương pháp nghiên cứu

##### Nội dung I. Phép đo tiền đề và cổng dừng (Gate 0)

Mục tiêu. Nội dung I trả lời RQ1. Câu hỏi là bằng chứng video thô có đủ biến thiên đúng/sai theo từng câu hỏi không, và có luật chung nhân quả nào khai thác được biến thiên đó ở cùng tài nguyên uplink và GPU, vượt các đối chứng độc lập mạnh không. Đây là một phép thử sàng lọc duy nhất, thiết kế theo hồ sơ §8. Phép thử gộp lưới 300 câu hỏi × 12 biến thể và các ngưỡng 5 điểm và 80% của đề xuất Claude con với các lớp giữ lại, đối chứng nhân quả và kiểm tra lớp yếu hơn của đề xuất Codex.

Lối thoát và luật đơn giản mạnh nhất. Trước khi đo, chúng tôi liệt kê các lối thoát rẻ làm bài toán biến mất. Bảng 5 lấy kết quả từ phép tính trên giấy của hồ sơ §5 với tám yêu cầu đến cùng lúc, deadline 1 s. Mọi chính sách dùng cùng tám yêu cầu và cùng chi phí. Số trong bảng là kỳ vọng tỷ lệ đúng và đúng hạn, $n$ là số yêu cầu kịp trên tám.

Bảng 5. Lối thoát trong phép tính trên giấy (tính toán, chưa phải phép đo, theo hồ sơ §5, làm tròn nửa lên hai chữ số thập phân).

| Lối thoát hoặc luật | 4 Mbps | 8 Mbps | 16 Mbps | Điều kiện quyết định |
|---|---:|---:|---:|---|
| Luật tĩnh L (4 frame 224² cho mọi yêu cầu), cũng là luật đồng loạt tốt nhất trong ví dụ | 62,00%, n=8 | 62,00%, n=8 | 62,00%, n=8 | Kịp mọi deadline. Mất 4,07 điểm chất lượng kỳ vọng so với cấu hình tốt nhất từng lớp. |
| Bảng biến thể tĩnh theo lớp (L, S, T) | 25,59%, n=3 | 51,17%, n=6 | 51,17%, n=6 | Chất lượng đơn lẻ tốt hơn nhưng làm quá tải. Một bảng biến thể theo lớp tinh chỉnh theo tải sẽ mạnh hơn bảng này. |
| Gửi giàu R (16 frame 448²) cộng EDF và bỏ job quá hạn | 0%, n=0 | 10,33%, n=1 | 10,33%, n=1 | Ở 8 Mbps, tỷ số tải là 3,98 và 3,95. Bỏ job quá hạn không lấy lại được airtime đã dùng. |
| Phân bổ chỉ phía radio cộng EDF và bỏ job quá hạn | 54,32%, n=7 | 60,36%, n=7 | 60,36%, n=7 | Phía radio chọn tổ hợp vừa với đường truyền. Một yêu cầu trễ sau khi upload xong ở 8 Mbps. |
| Gửi giàu rồi giả định giữ 25% token thị giác ở GPU sau upload | 0%, n=0 | 10,08%, n=1 | 24,12%, n=3 | Tỷ lệ giữ 25% là giả định. Chỉ là lối thoát khi uplink dư và việc cắt giữ được độ chính xác. |
| Bảng biến thể theo lớp cộng thêm một GPU | 25,59%, n=3 | 60,36%, n=7 | 66,08%, n=8 | Thêm tài nguyên. |
| Bảng biến thể theo lớp cộng gấp đôi băng thông | 51,17%, n=6 | 51,17%, n=6 | 60,36%, n=7 | Một GPU vẫn nhận 1,0624 s việc trong cửa sổ 0,95 s. |
| Bảng biến thể theo lớp cộng cả hai | 60,36%, n=7 | 66,08%, n=8 | 66,08%, n=8 | Thêm cả hai tài nguyên. |
| Oracle hindsight, cùng tài nguyên | 62,00%, n=8 | 65,36%, n=8 | 65,36%, n=8 | Ở 8 Mbps chọn hai biến thể S và một biến thể T. |

Bảng 5 cho thấy ở 4 Mbps luật tĩnh L bằng oracle hindsight và cao hơn mọi chính sách khác không thêm tài nguyên. Ở 8 và 16 Mbps, luật tĩnh L thấp hơn oracle hindsight 3,36 điểm. Tổ hợp tách rời thua luật tĩnh L ở cả ba mức. Trong ví dụ này, luật đơn giản mạnh nhất là luật tĩnh L. Chúng tôi giữ nguyên kết luận đó và để Gate 0 quyết định trên dữ liệu đo.

Hai lối thoát khác nằm ngoài Bảng 5. Lối thoát thứ nhất là chạy VLM nhỏ ngay trên thiết bị. Với Jetson Orin NX và Qwen2.5-VL-3B-AWQ, R15-019 đo 352 ± 15 ms tới byte đầu, 5.195 ± 178 ms cho trả lời hoàn chỉnh, và 0% trả lời hoàn chỉnh trong 1 s (Bảng IV). Nếu thiết bị đích trả được một token nhãn đúng và kịp, lối thoát này gỡ cả hai chi phí. Bài R15-019 chỉ dùng một ảnh và không đo độ chính xác, nên Gate 0 phải đo độ chính xác trên cùng các biến thể trước khi kết luận (hồ sơ §5). Lối thoát thứ hai là chờ. Chờ tiêu chính ngân sách deadline nên chỉ có nghĩa khi tải vượt dung lượng trong thời gian ngắn.

Các lối thoát có thể thất bại trong vùng gần dung lượng vì bốn cơ chế giả thuyết, và phần đóng góp của từng cơ chế cần được tách bằng các phép đối chứng. Luật tĩnh L cho mọi yêu cầu cùng bằng chứng, nên không trao bằng chứng giàu cho câu hỏi cần nó khi tài nguyên còn dư. Bảng biến thể theo lớp không phản ứng với các lần dịch vụ uplink giảm dưới giây hoặc với hàng đợi GPU tức thời. Phía radio của tổ hợp tách rời không thấy hàng đợi GPU, nên có thể nhận một tổ hợp vừa với đường truyền nhưng làm GPU quá tải. Bỏ job quá hạn ở GPU không lấy lại airtime đã tiêu cho job đó. Trong ví dụ trên giấy, chênh lệch giữa oracle hindsight và luật tĩnh L là 3,36 điểm phần trăm (chính xác 3,3575 điểm phần trăm), và phép tính một điểm này chưa định lượng phần đóng góp riêng của bốn cơ chế. Gate 0 đo dư địa thực tế khi có câu hỏi thật, trace thật và engine thật.

Thang độ khó. Mô hình phát lại được dựng theo bậc. Mỗi bậc thêm một nguồn khó và một heuristic tự nhiên của bậc đó (theo bộ tiêu chí kiểm hệ thống của nhóm). Các bậc 0–3 là chẩn đoán, chạy trên CPU từ cùng profile đo, không tốn thêm GPU. Phán quyết của Gate 0 dùng cấu hình chính của hồ sơ §8, tương ứng bậc 4.

Bảng 6. Thang độ khó của mô hình phát lại.

| Bậc | Nguồn khó thêm vào | Heuristic tự nhiên của bậc | Câu hỏi bậc trả lời |
|---|---|---|---|
| 0 | Một tài nguyên nghẽn (GPU), yêu cầu giống nhau | Biến thể đồng loạt tinh chỉnh cộng EDF và bỏ job quá hạn | Luật tĩnh có gần oracle như bài học E5 không. Đây là kiểm tra hợp lý. |
| 1 | Yêu cầu khác nhau (lớp RTVP/BT, đúng/sai theo từng câu) trên một tài nguyên | Bảng biến thể theo lớp. Tham lam theo giá trị biên trên một tài nguyên | Độ đàn hồi bằng chứng có tạo dư địa khi chỉ một tài nguyên nghẽn không |
| 2 | Hai tài nguyên nối tiếp (uplink rồi GPU), yêu cầu đến cùng lúc, dịch vụ uplink hằng | Tổ hợp tách rời. Luật Johnson cho hai máy nối tiếp | Dư địa từ việc hai chi phí cùng sinh ra từ một lựa chọn |
| 3 | Dịch vụ uplink theo trace, yêu cầu đến lệch thời điểm và theo đợt | Bảng biến thể theo bậc tải. Từ chối khi cận dưới thời điểm xong đã trễ | Dư địa còn lại khi có biến động thời gian |
| 4 | Batch, KV và decode nền trên vLLM thật | Chunked prefill mặc định cộng ưu tiên theo deadline | Dư địa trên engine thật, dùng cho phán quyết |

Phương pháp, bước 1. Profile trên một GPU L4. Chúng tôi chọn trước 300 câu hỏi trắc nghiệm OVO-Bench [21], gồm 150 câu RTVP và 150 câu BT. Tập chia theo nhóm video thành 50 + 50 câu thuộc tập phát triển và 100 + 100 câu thuộc tập xác nhận, phân tầng theo tác vụ con chính thức khi có. Hạt giống ngẫu nhiên là `20261212`. Bộ `clip_id/question_id/cutoff/subtask/split` được đóng băng cùng nguồn, phiên bản dữ liệu và mã băm video. Mỗi clip nguồn có tối đa hai câu hỏi trong mỗi phần chia. Lớp Forward Active Responding bị loại vì đích của câu hỏi có thể nằm ở tương lai. Câu hỏi BT được dùng lịch sử camera tới thời điểm cắt, nhưng phần lịch sử đó không được gửi trước yêu cầu được đo.

Mô hình là Qwen2.5-VL-3B-Instruct BF16 (revision `66285546…`), TP1, một L4, vLLM V1 ghim bản v0.23.0, giải mã tham lam và prompt cố định. Tập biến thể là $\{2, 4, 8, 16\}$ frame × $\{224^2, 448^2, 672^2\}$, gửi như một video gốc. Với RTVP, client lấy $F$ frame gần nhất ở 1 fps trong phần lịch sử có trước thời điểm cắt. Với BT, client lấy mốc đều trong phần lịch sử có sẵn, frame cuối không muộn hơn thời điểm cắt. Biến thể bốn frame 224² gần nhất kiểu SimpleStream cũng được chạy trên 150 câu BT (thêm 150 lượt tuần tự ngoài 3.600 cặp của lưới, đưa tổng kế hoạch tuần tự lên 3.750 lượt nếu chạy riêng). Client đổi kích thước, mã hóa JPEG chất lượng 75, rồi GPU giải mã đúng các byte đó. Bốn nhãn trả lời được chọn sao cho mỗi nhãn là một token trong ngữ cảnh đầu ra, và đầu ra token kế tiếp bị ràng buộc vào tập nhãn này.

Mỗi lượt ghi đúng/sai, thời gian mã hóa thị giác và tiền xử lý, thời điểm được nhận vào bộ lập lịch, thời điểm prefill và token đầu, `video_grid_thw`, số token prompt, số byte, số khối KV và bộ nhớ đỉnh. Một phép thử nhỏ 24 yêu cầu kiểm trạng thái khởi động ấm và lạnh. Toàn bộ 3.600 cặp câu hỏi và biến thể (cùng 150 ca BT gần nhất kiểu SimpleStream, tổng 3.750 lượt tuần tự theo kế hoạch) được chạy ở batch một theo thứ tự ngẫu nhiên. Thêm 480 yêu cầu chạy ở độ đồng thời 2, 4 và 8. Một phép thử ngắn với decode nền 16–64 token đo nhiễu decode lên prefill. Nếu biến thể giàu nhất gây hết bộ nhớ, ô đó được ghi là không khả thi và được chẩn đoán, không thay bằng biến thể khác trong chỉ số đã khóa.

Phương pháp, bước 2. Kiểm chuyển profile sang mô hình phát lại. Trên tập con kiểm chuyển thời gian tách riêng, dự đoán p50 và p95 của thời điểm token đầu phải sai không quá 15% ở hai nhóm kích thước chính. Bảo toàn dung lượng theo cửa sổ phải đúng trong một bước tích phân. Nếu không đạt, chỉ mô hình thời gian được chỉnh trên dữ liệu profile rồi kiểm lại. Lượt chạy không ổn định, codec không khớp hoặc sai số p95 lớn được ghi là chưa kết luận, không tính là bằng chứng chống tiền đề.

Phương pháp, bước 3. Phát lại và so sánh. Cấu hình chính có $K = 8$ UE dùng chung một uplink mô hình hóa và một L4. $K = 4$ và $K = 10$ là độ nhạy. Chúng tôi chạy ít nhất 20 hạt giống (`2026121201` tới `2026121220`), ghép cặp thời điểm đến, câu hỏi, cửa sổ mất sóng và chi phí giữa các nhánh. Ba họ trace CellReplay là tín hiệu yếu (chính), lái xe và đứng yên tín hiệu tốt. Đoạn trace cho tập phát triển và tập xác nhận không chồng nhau. Mỗi trace được dùng làm dịch vụ tiềm năng toàn cell $C_i(t)$, và tổng phần airtime của mỗi UE $x_i(t) = \sum_{r:\,u_r=i} x_r(t)$ được chia với $\sum_i x_i(t) \le 1$. Cách này giữ tranh chấp airtime, khác với việc cho mỗi UE trọn tốc độ của một trace. Bước thời gian là 5 ms, và các ca sát biên được chạy lại ở 1 ms. Deadline chính là 1,0 s, với 0,5 s, tốc độ 0,25/0,5/1 yêu cầu/s/UE và các ô đợt 4–8 câu hỏi đồng thời tách riêng làm độ nhạy.

Trước khi xem đúng/sai của tập xác nhận, chính sách tham chiếu đóng băng theo cấu hình cố định trên tập phát triển xác định các ô tải lưu lượng thường gần dung lượng ($0{,}7 \le \rho_{UL}^{\mathrm{ref}} \le 1{,}3$ và $0{,}7 \le \rho_{GPU}^{\mathrm{ref}} \le 1{,}3$) của 8 UE trong từng họ trace (hồ sơ §8). Các ô tải thấp, các ô chỉ một tài nguyên trội và các ô đợt 4–8 câu hỏi được tách riêng làm đối chứng và độ nhạy. Để một kết luận ở vùng gần dung lượng đủ mẫu, phải có đồng thời ít nhất 100 câu hỏi xác nhận khác nhau xuất hiện trong ít nhất 200 cửa sổ phát lại đủ điều kiện trên ít nhất hai đoạn trace không chồng nhau. Nếu thiếu bất kỳ điều kiện mẫu tối thiểu nào trong ba điều kiện này, kết luận về vùng gần dung lượng được ghi là chưa kết luận.

Năm nhánh được so. A0 là uplink kiểu PF, bằng chứng gần nhất đồng loạt và vLLM FCFS. B0 là luật tĩnh tinh chỉnh mạnh nhất trên tập phát triển (chọn tốt nhất giữa biến thể đồng loạt, bảng biến thể theo lớp và bảng biến thể theo bậc tải) cộng EDF có phá hòa theo thời gian phục vụ ngắn hơn (SPT) và bỏ job quá hạn ở GPU (hồ sơ §7–8). Bdec là tổ hợp tách rời với phân bổ radio kiểu DemandToken đã tinh chỉnh biên an toàn theo bậc tải, kế thừa cấu hình của B0 khi B0 thắng trên tập phát triển, cộng EDF và bỏ job quá hạn ở GPU, có thêm phép cắt bỏ dùng FCFS. J là luật chung nhân quả, dùng cùng ước lượng chất lượng, byte và thời gian như Bdec cộng trạng thái uplink và GPU hiện tại, tìm nhìn trước trên tập biến thể nhỏ và trả cả thời gian quyết định. H là oracle hindsight. Bdec có thêm một độ nhạy dùng chất lượng hindsight chỉ phía radio, để lợi thế của ước lượng nhu cầu không bị nhầm thành lợi thế của ghép hai tài nguyên. Về hai lối thoát bổ sung trong hồ sơ §5 và §8, cắt token sau upload trên GPU (FastV [19], VisionZip [20]) chỉ được đưa vào Gate 0 nếu đo được độ chính xác và thời gian phục vụ trên cùng Qwen2.5-VL-3B trong trần 8 GPU-giờ. Nếu không đủ ngân sách sàng lọc, Gate 0 ghi rõ thiếu bằng chứng cho lối thoát này và chuyển nó sang đối chứng bắt buộc ở Nội dung V. VLM chạy trực tiếp trên thiết bị đích (trả một token nhãn) không có phần cứng thiết bị (như Jetson Orin NX) trong vòng Gate 0 nên bị loại khỏi phép đo Gate 0 và được nêu rõ là giới hạn phạm vi cho tới khi đo được trên thiết bị đích với cùng câu hỏi có nhãn.

Phương pháp, bước 4. Cận và kiểm tra oracle. Với các cửa sổ chính, chúng tôi giải một bài toán lập lịch rời rạc theo thời gian trên cùng tập biến thể $\mathcal{K}_r$, có biến nhận và chọn biến thể, ràng buộc upload trước prefill, airtime từng bước, các mẫu batch đo được, dung lượng KV và deadline. Khi đánh giá chế độ triển khai chính M1, oracle H dùng cùng phân bổ airtime kiểu PF như các nhánh M1, còn cận có quyền chia airtime cho phần mở rộng M2 được báo riêng. Nghiệm hậu kiểm khả thi cao nhất $H_{\mathrm{feas}}$ được phát lại để xác minh tính khả thi. Một cận trên lạc quan $H_{\mathrm{ub}}$ nới ràng buộc thứ tự và KV nhưng giữ cùng ngân sách tài nguyên. Chúng tôi kiểm $H_{\mathrm{ub}}$ không thấp hơn mọi nhánh khả thi, và công bố đầy đủ $H_{\mathrm{feas}}$, $H_{\mathrm{ub}}$ cùng khoảng cách $H_{\mathrm{ub}} - H_{\mathrm{feas}}$. Một oracle bị ràng buộc sai có thể làm phán quyết dừng sai, nên bước kiểm tra này bắt buộc.

Chỉ số và độ bất định. Chỉ số chính là

$$G = \frac{1}{|\mathcal{R}|} \sum_{r \in \mathcal{R}} \mathbb{1}[\text{nhãn cuối đúng}] \cdot \mathbb{1}[T_r \le D]$$

trên mọi yêu cầu đến, với mẫu số chính xác. Chúng tôi báo thêm độ chính xác, TTFT p50/p95/p99, tỷ lệ kịp deadline, thời gian trả lời hoàn chỉnh và số liệu theo lớp và theo UE. Khoảng tin cậy 95% dùng bootstrap khối ghép cặp theo mã video và nhóm hạt giống trace. Các lượt phát lại lặp cùng một nhãn trả lời không được coi là bằng chứng độc lập.

Ngưỡng dừng viết trước. Đặt $\Delta H_{\mathrm{feas}} = H_{\mathrm{feas}} - B0$ và $\Delta H_{\mathrm{ub}} = H_{\mathrm{ub}} - B0$ theo điểm phần trăm, và $B_{\max} = \max(B0, Bdec)$, với mọi chính sách chọn trên tập phát triển. Toàn bộ các điều kiện dừng dùng một định nghĩa gộp ô duy nhất theo hồ sơ §8 là trung bình đều trên các ô tải lưu lượng thường 1,0 s chính đủ điều kiện (khóa trước theo cấu hình cố định). Mỗi ô chính và các ô đợt 4–8 câu hỏi (độ nhạy) được công bố riêng.

Bảng 7. Điều kiện dừng của Gate 0 (khóa trước khi chạy, theo hồ sơ §8).

| Điều kiện | Luật dừng |
|---|---|
| 1. Độ đàn hồi bằng chứng | Dừng nếu ít hơn 30% câu hỏi xác nhận đổi đúng/sai giữa 2 frame 224² và 16 frame 672² (cặp nhãn chính xác, cả hai chiều, cận trên 95% dưới 30%). Dừng cả khi biến thể giàu nhất theo từng lớp (khóa trước trên tập phát triển) không tăng độ chính xác được 5 điểm phần trăm ở lớp nào so với chế độ rẻ tốt nhất chọn trên tập phát triển. Báo thêm lật có lợi ròng (tỷ lệ chuyển từ sai sang đúng trừ tỷ lệ chuyển từ đúng sang sai để phát hiện đoán mò trên trắc nghiệm bốn lựa chọn), tổng số lật trên cả 12 biến thể và chi tiết theo lớp. |
| 2. Dư địa hindsight | Áp dụng luật ba trạng thái trên trung bình đều các ô tải lưu lượng thường 1,0 s chính đủ điều kiện (công bố riêng từng ô). Dừng khi cận trên $\Delta H_{\mathrm{ub}} = H_{\mathrm{ub}} - B0 < 5$ điểm phần trăm (xác nhận khi cận trên khoảng tin cậy 95% ghép cặp của $\Delta H_{\mathrm{ub}}$ dưới 5 điểm phần trăm). Chỉ được đi tiếp ở ĐK 2 khi nghiệm hậu kiểm khả thi đạt $\Delta H_{\mathrm{feas}} = H_{\mathrm{feas}} - B0 \ge 5$ điểm phần trăm (với cận dưới khoảng tin cậy 95% ghép cặp của $\Delta H_{\mathrm{feas}}$ không thấp hơn 5 điểm phần trăm và đủ mẫu tối thiểu), và đề tài chỉ đi tiếp khi các điều kiện khác cùng đạt. Ở giữa hai mức trên (khoảng giữa $\Delta H_{\mathrm{feas}}$ và $\Delta H_{\mathrm{ub}}$ hoặc khoảng tin cậy 95% cắt qua 5 điểm phần trăm, hay không ô chính nào đủ mẫu tối thiểu) là chưa kết luận, khi đó dừng và báo cáo đầy đủ trong trần 8 GPU-giờ. Luật ba trạng thái này áp dụng theo nguyên tắc FIX_COMMON, thay cho đề xuất cũ dùng riêng cận trên. Cận trên $H_{\mathrm{ub}}$, nghiệm khả thi $H_{\mathrm{feas}}$ và khoảng cách $H_{\mathrm{ub}} - H_{\mathrm{feas}}$ đều được công bố. Các ô đợt 4–8 câu hỏi và ngưỡng 8 điểm cho lớp yếu hơn chỉ là độ nhạy, không dùng để thoát dừng. |
| 3. Tổ hợp tách rời đã đủ | Trên các ô chính đủ điều kiện có $\Delta H_{\mathrm{feas}} \ge 5$ điểm phần trăm, phán quyết ĐK 3 dùng mẫu số nghiệm khả thi $H_{\mathrm{feas}} - B0$: dừng tiền đề ghép nếu $\max(0, Bdec - B0)/(H_{\mathrm{feas}} - B0) \ge 0{,}80$ ở trung bình chính với cận dưới 95% ghép cặp không thấp hơn 0,80, đi tiếp khi cận trên 95% dưới 0,80, và chưa kết luận nếu khoảng tin cậy 95% cắt qua 0,80. Tỷ số bảo thủ dùng mẫu số $H_{\mathrm{ub}} - B0$ trong cùng phép bootstrap ghép cặp chỉ báo cáo kèm để kiểm độ nhạy mẫu số cùng phần dư $H_{\mathrm{feas}} - B_{\max}$, $H_{\mathrm{ub}} - B_{\max}$ và độ chặt bộ giải, không làm nới phán quyết dừng. |

Mỗi điều kiện dừng trả về một trong ba trạng thái là dừng, đi tiếp hoặc chưa kết luận. Riêng ở ĐK 2, phép kiểm dùng đồng thời cả cận trên $\Delta H_{\mathrm{ub}}$ (để xác nhận dừng dưới 5 điểm phần trăm) lẫn nghiệm khả thi $\Delta H_{\mathrm{feas}}$ (để cho phép đi tiếp từ 5 điểm phần trăm trở lên), còn ở ĐK 3 phán quyết dựa trên mẫu số nghiệm khả thi $H_{\mathrm{feas}} - B0$ và tỷ số bảo thủ dùng $H_{\mathrm{ub}} - B0$ chỉ báo cáo kèm. Nếu khoảng tin cậy 95% cắt qua ngưỡng, khoảng giữa $\Delta H_{\mathrm{feas}}$ và $\Delta H_{\mathrm{ub}}$ ở ĐK 2 cắt qua 5 điểm phần trăm, hoặc mẫu không đủ điều kiện tối thiểu (ít nhất 100 câu hỏi xác nhận khác nhau trên ít nhất 200 cửa sổ thuộc ít nhất hai đoạn trace không chồng nhau), điều kiện đó được ghi là chưa kết luận. Nếu kết quả vẫn ở trạng thái chưa kết luận trong trần ngân sách 8 GPU-giờ của Gate 0 thì đề tài dừng và báo cáo đầy đủ, không tăng ngân sách và không đổi ô hay tham số để cứu. Để được đi tiếp sang thiết kế hệ thống, cả ba điều kiện dừng phải ở trạng thái đi tiếp (không có điều kiện dừng nào xác nhận và không có điều kiện nào chưa kết luận), đồng thời luật chung nhân quả J phải hơn $B_{\max}$ ít nhất 4 điểm phần trăm trên trung bình chính của tập xác nhận và cận dưới khoảng tin cậy 95% ghép cặp của $J - B_{\max}$ phải lớn hơn 0.

Căn cứ của ngưỡng. Ngưỡng 5 điểm nghĩa là mức cải thiện tối thiểu để hiện thực bộ điều khiển chung là cứu thêm 1 trên 20 yêu cầu so với B0 (hồ sơ §8). So với mức 62,00% của luật tĩnh L trong phép tính trên giấy, 5 điểm tương ứng khoảng 8,1% tương đối (ước lượng, $5/62{,}00 \approx 0{,}081$), gần mức mặc định khoảng 10% tương đối của quy trình. Ngưỡng 80% bảo đảm rằng khi tổ hợp tách rời đã lấy phần lớn lợi ích, đề tài không quy lợi ích đó cho việc ghép hai tài nguyên. Ngưỡng 4 điểm cho J đến từ kiểm tra khả năng thu hồi nhân quả của đề xuất Codex.

Khi không qua. Nếu bất kỳ điều kiện dừng nào được xác nhận hoặc kết quả vẫn chưa kết luận trong trần 8 GPU-giờ, chúng tôi báo kết quả đầy đủ (số đo, khoảng tin cậy, nghiệm khả thi và cận bộ giải, các ô đã chạy) và quay lại bước chọn bài toán. Hai hướng dự phòng đã có trong bước chọn bài toán của nhóm là RQ-B (SameCell) và RQ-C (IndexShare). Chúng tôi không hạ bandwidth, không tăng tải GPU, không đổi deadline và không đổi tập câu hỏi để tạo dư địa. Bài học E5 cho thấy dư địa tạo bằng tham số khắc nghiệt không có nguồn sẽ bị người phản biện bác. Ranh giới dư địa đo được vẫn là một kết quả có thể báo cáo, và tác giả quyết định có dùng nó làm kết quả chính hay không (hồ sơ §9, câu hỏi 3).

Đầu vào. 300 câu hỏi OVO-Bench và video (bản tải công khai khoảng 44 GB bản gốc), Qwen2.5-VL-3B, vLLM v0.23.0, sáu trace CellReplay, một máy GCP `g2-standard-8` với một L4.

Đầu ra. Các tệp `manifest.json`, `profiles.csv`, `timing_stress.csv`, `run_log.md`, `replay.csv`, `oracle_bounds.csv` và cấu hình đã kiểm (hồ sơ §8). Một báo cáo Gate 0 với phán quyết cho từng điều kiện.

Tiêu chí hoàn thành. Manifest được khóa trước lượt chạy GPU. Đủ 3.600 profile lưới batch một (cùng 150 ca BT gần nhất kiểu SimpleStream, tổng 3.750 lượt tuần tự theo kế hoạch) và 480 profile đồng thời, hoặc ghi rõ độ phủ nếu chạm trần ngân sách. Mô hình thời gian qua kiểm chuyển. Nghiệm hậu kiểm khả thi và cận trên oracle được chứng nhận. Mỗi điều kiện có phán quyết dừng, đi tiếp hoặc chưa kết luận, và một agent khác chấm lại độc lập.

Ngân sách. Hồ sơ dự trù 3.600 lượt × 1,5 s thời gian máy chiếm trung bình (giả định) = 1,50 GPU-giờ. Phần thêm 150 ca BT gần nhất kiểu SimpleStream ước lượng tốn $150 \times 1{,}5 = 225$ giây máy (khoảng 0,0625 GPU-giờ), được hạch toán trực tiếp vào khoản dự phòng 2,00 giờ chạy lại và đo đạc hiện có (hồ sơ §8) và theo dõi trong trần 8 GPU-giờ. Cộng 1,00 giờ cho kiểm đồng thời và decode, 1,00 giờ khởi động và kiểm dịch vụ, 1,00 giờ cài đặt và truyền dữ liệu, 2,00 giờ chạy lại và đo đạc. Tổng là 6,50 GPU-giờ, khoảng 5,55 USD theo đơn giá on-demand 0,853624312 USD/giờ của `g2-standard-8` ở `us-central1` đã tra ngày 12/12/2026 [28]. Trần là 8 GPU-giờ, tức 6,83 USD tiền tính toán, chưa gồm đĩa, truyền dữ liệu và thuế. Phát lại trên CPU dùng tối đa bốn giờ CPU trong cùng ngày. Sau phép thử 24 yêu cầu, ước lượng được cập nhật theo thời gian đo.

##### Nội dung II. Insight then chốt và mô hình

Mục tiêu. Nội dung II trả lời RQ2. Nội dung này xác định cấu trúc mà CoToken khai thác, đo cấu trúc đó trên dữ liệu Gate 0 trước khi dùng, và nêu điều kiện cấu trúc hỏng.

Insight. Mỗi biến thể bằng chứng có hai giá không tỷ lệ cố định với nhau, giá airtime uplink và giá thời gian GPU. Giá trị biên của bằng chứng khác nhau giữa các câu hỏi. Khi cả hai tài nguyên cùng gần dung lượng, một chính sách định giá theo một tài nguyên, hoặc theo từng tầng riêng rẽ, có thể chọn sai biến thể cho một phần yêu cầu. Một bộ lập ngân sách định giá cả hai tài nguyên theo backlog hiện tại có thể chọn đúng hơn, nếu giá trị biên dự đoán được.

Bằng chứng hiện có cho vế chi phí. Biến thể S (4 frame 448²) và T (16 frame 224²) cùng cho 512 token thị giác, nên cùng có thời gian GPU ước lượng giả định là 161,6 ms trong mô hình roofline ở B2.2 (chưa đo khác biệt mã hóa thị giác thực tế). Ước lượng giả định byte mỗi yêu cầu của S và T lần lượt là 118.076 byte và 158.920 byte (tính bằng số frame nhân trung vị JPEG đo trên 12 mẫu clip Xiph 720p ở mỗi độ phân giải, hồ sơ §4.3, §5). Theo ước lượng này, T cần khoảng 1,35 lần airtime của S ở cùng thời gian GPU mô hình hóa ($158.920/118.076 \approx 1{,}35$). Biến thể giàu R (16 frame 448²) cần 11,89 lần ước lượng byte ($472.304/39.730 \approx 11{,}89$) nhưng chỉ 5,53 lần thời gian GPU mô hình hóa ($468{,}8/84{,}8 \approx 5{,}53$) của L (hồ sơ §5). Với InternVL2.5-4B [29] theo đường một ô có `max_num=1` (`input_size=448`), mọi độ phân giải upload đều thành 256 token mỗi frame, nên độ phân giải upload làm đổi số byte và độ trung thực hình ảnh trong khi giữ số token thị giác không đổi (hồ sơ §4.1). Tỷ lệ byte trên token vì vậy khác nhau giữa biến thể và giữa model.

Bằng chứng hiện có cho vế giá trị. Bảng 8 chép kết quả phép cắt bỏ riêng theo số frame của SimpleStream ở 1 fps (Bảng 2 của bài, gồm cả 16 frame, tách biệt với phép so sánh chính dùng 2, 4 và 8 frame).

Bảng 8. Độ chính xác (%) trong phép cắt bỏ theo số frame gần nhất, OVO-Bench (SimpleStream [6], Bảng 2).

| Model và nhóm OVO-Bench | 2 frame | 4 frame | 8 frame | 16 frame |
|---|---:|---:|---:|---:|
| Qwen2.5-VL-3B, Backward Tracing | 42,09 | 42,89 | 40,98 | 45,75 |
| Qwen2.5-VL-3B, Real-Time Visual Perception | 70,87 | 73,47 | 72,07 | 70,60 |
| Qwen2.5-VL-7B, Backward Tracing | 49,50 | 51,90 | 50,80 | 48,87 |
| Qwen2.5-VL-7B, Real-Time Visual Perception | 75,00 | 78,40 | 76,60 | 74,45 |

Thêm frame không làm độ chính xác tăng đều. Với 3B, đi từ bốn lên mười sáu frame làm BT tăng 2,86 điểm và RTVP giảm 2,87 điểm, nên trung bình gần như không đổi (58,18% và 58,17%, trong đó 58,17% là số in trực tiếp từ Bảng 2 của bài, còn trung bình tính lại từ hai thành phần đã làm tròn là 58,175%). Trung bình gộp có thể che biến thiên theo từng câu hỏi. Bài không công bố tỷ lệ lật đúng/sai theo câu hỏi, và hồ sơ chưa tìm được bảng ghép cặp độ phân giải × số frame theo lớp cho cấu hình 3B này (hồ sơ §4.5). Ảnh hưởng của độ phân giải vì vậy vẫn là giả định cho tới Gate 0.

Cách đo trước khi dùng. Dữ liệu Gate 0 cho bốn phép đo. Thứ nhất, tỷ lệ byte trên token thật của từng biến thể sau mã hóa. Thứ hai, ma trận đúng/sai 300 × 12 theo câu hỏi, từ đó tính tỷ lệ lật, lật có lợi ròng và đường cong giá trị biên theo lớp. Thứ ba, khả năng dự đoán. Một bộ ước lượng huấn luyện trên tập phát triển (dùng kiểm tra chéo nội bộ để không lộ tập xác nhận) từ văn bản câu hỏi, lớp câu hỏi và thống kê rẻ của frame thu nhỏ có sẵn ở client được so với bảng ước lượng chất lượng theo lớp bằng độ chính xác xếp hạng biến thể trên tập xác nhận. Thứ tư, tần suất tài nguyên nghẽn. Trong mô hình phát lại, chúng tôi đếm tỷ lệ cửa sổ mà uplink nghẽn, GPU nghẽn hoặc cả hai.

Khi nào insight hỏng. Insight hỏng trong năm trường hợp, và mỗi trường hợp có một phương án đơn giản thay thế.

1. Phần lớn câu hỏi bão hòa ở vài frame. Khi đó luật tĩnh đủ tốt.
2. Một tài nguyên luôn nghẽn. Khi đó bộ lập lịch một tài nguyên đủ tốt. Trong phép tính trên giấy, ở 4 Mbps bảng tham chiếu có $\rho_{UL}^{\mathrm{ref}} = 1{,}75$ và giảm bằng chứng là đủ, còn ở 16 Mbps $\rho_{UL}^{\mathrm{ref}} = 0{,}44$ nên GPU có thể là ràng buộc trội (hồ sơ §5).
3. Bộ ước lượng không xếp hạng được biến thể. Khi đó bảng ước lượng chất lượng theo lớp thay thế.
4. Batch làm chi phí GPU gần như không phụ thuộc số token trong khoảng tải đang xét. Khi đó giá GPU gần hằng.
5. Cắt token ở GPU (FastV, VisionZip) tách token khỏi byte mà gần như không mất độ chính xác. Khi đó lời giải chỉ phía GPU là đủ cho phần GPU.

Đầu vào của Nội dung II là dữ liệu Gate 0. Đầu ra là đặc tả của bộ ước lượng giá trị bằng chứng, mô hình chi phí đã hiệu chỉnh và báo cáo năm trường hợp hỏng. Tiêu chí hoàn thành là bộ ước lượng hơn bảng ước lượng chất lượng theo lớp trên tập xác nhận về độ chính xác xếp hạng, hoặc ghi rõ rằng CoToken sẽ dùng bảng ước lượng chất lượng theo lớp. Kiểm tra chuyển giao được làm thêm với Qwen2.5-VL-7B-AWQ [30] và InternVL2.5-4B trên một phần lưới (hoặc tập con phân tầng 100 câu nếu thời gian đo thực tế của hai model vượt dự toán).

##### Nội dung III. Thiết kế hệ thống CoToken

Mục tiêu. Nội dung III chỉ bắt đầu khi Gate 0 cho phép đi tiếp. Chúng tôi đề xuất CoToken, một bộ điều phối đặt ở server edge, chọn biến thể bằng chứng và thứ tự prefill cho từng yêu cầu theo trạng thái của cả uplink lẫn GPU. CoToken gồm ba thành phần bắt buộc và một thành phần tùy chọn. Mỗi thành phần trả lời một thách thức đã nêu ở B1.1.

- Thách thức T1. Giá trị của bằng chứng khác nhau giữa câu hỏi và bị ẩn lúc quyết định.
- Thách thức T2. Hai chi phí sinh ra từ một lựa chọn, không tỷ lệ cố định, và tài nguyên nghẽn có thể đổi giữa uplink và GPU.
- Thách thức T3. Dịch vụ uplink dao động dưới giây trong khi deadline ở mức 0,5–1 s.
- Thách thức T4. Bỏ một job quá hạn ở GPU làm mất airtime đã dùng cho job đó (hồ sơ §5, dòng gửi giàu cộng EDF).

Thành phần 1, bộ ước lượng giá trị bằng chứng, trả lời T1. Khi một yêu cầu đến, thành phần này ước lượng $\hat{p}_{r,k}$, xác suất trả lời đúng với từng biến thể $k \in \mathcal{K}_r$. Đầu vào là văn bản câu hỏi, lớp câu hỏi và thống kê rẻ của frame thu nhỏ mà client tính sẵn. Phương án mặc định là bảng ước lượng chất lượng theo lớp học trên tập phát triển. Bộ ước lượng học được chỉ thay bảng ước lượng chất lượng theo lớp khi Nội dung II cho thấy nó xếp hạng tốt hơn trên tập xác nhận.

Thành phần 2, bộ lập ngân sách hai giá, trả lời T2 và T3. Thành phần này đặt hai giá $\lambda_{UL}$ và $\lambda_{GPU}$ tăng theo tỷ số tải hàng đợi hiện hành của từng tài nguyên, rồi chọn cho mỗi yêu cầu biến thể có điểm lớn nhất trong các biến thể khả thi.

$$v_{r,k} = \hat{p}_{r,k} - \lambda_{UL}\,\frac{\hat{a}_{r,k}}{W} - \lambda_{GPU}\,\frac{\hat{g}_{r,k}}{W}, \qquad \lambda_{UL} = \beta_{UL}\,\hat{\rho}_{UL}^{\mathrm{q}}, \qquad \lambda_{GPU} = \beta_{GPU}\,\max\!\left(\hat{\rho}_{GPU}^{\mathrm{q}},\ \frac{M_{\mathrm{used}}}{M}\right)$$

Ở đây $v_{r,k}$ là điểm của biến thể $k$ cho yêu cầu $r$. $\hat{a}_{r,k}$ là thời gian uplink ước lượng từ số byte biết trước và phân vị thấp của dịch vụ uplink đo gần nhất của UE $u_r$. $\hat{g}_{r,k}$ là thời gian GPU ước lượng từ profile batch đã hiệu chỉnh. $\hat{\rho}_{UL}^{\mathrm{q}}$ và $\hat{\rho}_{GPU}^{\mathrm{q}}$ là tỷ số tải hàng đợi và công việc còn lại đã cam kết trong cửa sổ $W$ (chỉ tính phần chưa truyền của các upload dở, tách biệt với $\rho_{UL}^{\mathrm{ref}}, \rho_{GPU}^{\mathrm{ref}}$ ở B2.2). $M_{\mathrm{used}}/M$ là phần bộ nhớ KV đã dùng (gồm cả phiên decode nền). $\beta_{UL}$ và $\beta_{GPU}$ là hai hệ số định giá chỉnh trên tập phát triển (tách biệt với tham số $\beta_{\mathrm{TQRA}}$ của đối chứng DemandToken). Lưu ý rằng đặt $\lambda_{GPU} = 0$ hoặc $\lambda_{UL} = 0$ chỉ triệt tiêu số hạng định giá tương ứng trong hàm điểm $v_{r,k}$, trong khi bước lọc khả thi của Thuật toán 1 vẫn kiểm tra điều kiện hoàn tất hai tầng và KV. Để kiểm nghiệm nhánh chỉ dùng một tài nguyên, Nội dung V tách riêng bản ablation bỏ kiểm tra trạng thái tài nguyên kia ở cả hàm điểm lẫn bước lọc khả thi. Thành phần 2 là dạng tổng quát của luật chung nhân quả J ở Gate 0, theo heuristic tham lam theo giá trị biên trên mỗi đơn vị tài nguyên có định giá.

Thành phần 3, bộ lập lịch prefill theo deadline có giảm cấp, trả lời T4. Thành phần này chạy như một bộ điều khiển đặt trước vLLM và hành động theo thang thời gian từng yêu cầu (khi yêu cầu hoàn tất upload hoặc chạm mốc kiểm tra sát deadline), không can thiệp vào từng bước bên trong engine. Chính sách `priority` của vLLM chỉ sắp thứ tự theo hạng số nhỏ hơn, nên việc từ chối hoặc hủy sớm job quá hạn được hiện thực trong bộ điều khiển (hồ sơ §6). Vì cơ chế chunked prefill của vLLM V1 chỉ cắt lát pha ngôn ngữ và không bảo đảm ngắt được bộ mã hóa thị giác đang chạy trên một video gốc (hồ sơ §6), bộ điều khiển giới hạn số yêu cầu video lớn chạy đồng thời vào vLLM để bảo vệ các phiên decode nền, và đo thời gian chặn decode do bộ mã hóa thị giác qua bộ đếm từng bước. Cơ chế gửi lũy tiến và giảm cấp theo tiền tố là giả thuyết có điều kiện sau Gate 0, chỉ kích hoạt nếu đo xác nhận được độ chính xác của các tiền tố hợp lệ. Chỉ các tiền tố thuộc lưới đã đo $\{2, 4, 8, 16\}$ frame được phép dùng (không dùng các cỡ 6, 10, 12 hoặc 14 frame ngoài lưới). Với RTVP, gửi frame gần nhất trước tạo các tiền tố lồng nhau tự nhiên. Với BT, thứ tự xen kẽ chưa tự bảo đảm tái hiện đúng các mốc lấy đều của từng kích thước nhỏ hơn, nên giảm cấp tiền tố cho BT chỉ bật sau khi xác minh các tập frame lồng nhau hoặc đo profile riêng cho từng tiền tố. Khi chế độ tiền tố chưa được xác nhận, Thành phần 3 chỉ thực hiện sắp thứ tự prefill theo deadline, giới hạn video lớn đồng thời và hủy sớm khi cận dưới thời điểm xong vượt deadline.

Thành phần 4, cầu nối tín hiệu chuẩn, là mở rộng tùy chọn ngoài đường găng và chỉ dùng ở chế độ triển khai M2. Thành phần này gửi gợi ý chia airtime cho RAN phần mềm và có thể đọc BSR hoặc DSR nếu RAN phơi ra. Nếu RAN bỏ qua gợi ý, CoToken chạy nguyên vẹn như ở chế độ triển khai chính M1.

Bảng 9. Thành phần của CoToken và thách thức tương ứng.

| Thành phần | Thách thức | Thang thời gian | Đầu vào | Nơi chạy | Phương án khi ước lượng sai | Bảo vệ luồng khác |
|---|---|---|---|---|---|---|
| 1. Bộ ước lượng giá trị bằng chứng | T1 | Một lần khi yêu cầu đến | Văn bản câu hỏi, lớp, thống kê frame thu nhỏ | Server edge, CPU | Quay về bảng ước lượng chất lượng theo lớp khi sai số xếp hạng trên dữ liệu theo dõi vượt ngưỡng chỉnh trước | Không tiêu tài nguyên dùng chung đáng kể. Overhead được tính vào TTFT. |
| 2. Bộ lập ngân sách hai giá | T2, T3 | Khi yêu cầu đến và mỗi $\Delta$ (giả định khởi đầu 100 ms theo cửa sổ trace, tinh chỉnh trên tập phát triển) | $\hat{p}_{r,k}$, số byte, dịch vụ uplink đo theo UE, hàng đợi prefill, KV trống, deadline | Server edge, CPU | Dùng phân vị thấp của dịch vụ uplink làm biên an toàn. Khi dự đoán thời điểm xong sai quá ngưỡng, quay về biến thể của B0. | Mức sàn airtime tối thiểu cho các UE khác. Trần số token và giới hạn video lớn đồng thời. |
| 3. Bộ lập lịch prefill theo deadline có giảm cấp | T4, T3 | Theo yêu cầu (khi upload xong hoặc chạm mốc kiểm tra trước vLLM) | Hàng đợi, deadline, trạng thái bộ mã hóa và số frame đã nhận | Server edge, trước vLLM | Hủy sớm khi cận dưới đã trễ deadline. Chỉ giảm xuống tiền tố thuộc lưới đã đo $\{2, 4, 8, 16\}$ frame nếu giả thuyết tiền tố được xác nhận sau Gate 0. | Giới hạn số yêu cầu video lớn chạy đồng thời vào vLLM để giảm chặn decode do bộ mã hóa thị giác (chunked prefill chỉ cắt pha ngôn ngữ). Đo thời gian chặn decode bằng bộ đếm từng bước. |
| 4. Cầu nối tín hiệu chuẩn (tùy chọn, ngoài đường găng) | T3 | Mỗi $\Delta$ | BSR, DSR, gợi ý airtime | RAN phần mềm và server edge | Bỏ qua, chạy như chế độ triển khai chính M1 | Không vượt mức sàn airtime của các UE khác |

Thuật toán 1 mô tả thành phần chính.

```text
Thuật toán 1. Bộ lập ngân sách hai giá của CoToken
Chạy tại thời điểm hiện tại t_now khi có yêu cầu đến và sau mỗi chu kỳ Δ.
Đầu vào gồm tập yêu cầu đang upload dở Q_tx (đã cam kết biến thể, mỗi j ∈ Q_tx còn
thời gian airtime toàn cell a_rem[j] > 0 và mốc bắt đầu t_start[j] = t_now nếu đang
truyền), tập yêu cầu chưa quyết định Q_new, trạng thái hàng đợi GPU và phiên decode
nền, phân vị thấp dịch vụ uplink đo được Ĉ_i^low của từng UE, mức sàn airtime theo
UE, giới hạn video lớn đồng thời và các hệ số β_UL, β_GPU.

1   ρ̂_UL^q  ← tổng a_rem[j] của các yêu cầu j ∈ Q_tx trong cửa sổ W, chia cho W
2   ρ̂_GPU^q ← tổng thời gian GPU còn lại của Q_tx và hàng đợi GPU trong cửa sổ W, chia cho W
3   Sắp Q_new theo deadline (t_r + D) tăng dần
4   for r in Q_new do
5       λ_UL  ← β_UL · ρ̂_UL^q
6       λ_GPU ← β_GPU · max(ρ̂_GPU^q, M_used / M)
7       A ← ∅
8       t_start ← max(t_now, t_r + δ_pre)
9       for k in K_r (biến thể nhân quả khả thi có frame trước t_r) do
10          â_{r,k} ← 8 · B_{r,k} / Ĉ_{u_r}^low
11          if chế độ triển khai chính M1 (luật PF giữa các UE đang truyền) then
12              Q_sim ← bản sao các luồng j ∈ Q_tx có a_rem[j] > 0 (giữ thứ tự hàng mỗi UE)
13              thêm r (với a_rem[r] ← â_{r,k}, t_start[r] ← t_start) vào cuối hàng UE u_r trong Q_sim
14              τ ← t_now
15              while r ∈ Q_sim do
16                  Q_act ← {j ∈ Q_sim | t_start[j] ≤ τ}
17                  t_next_arr ← min({t_start[j] | j ∈ Q_sim, t_start[j] > τ} ∪ {+∞})
18                  if Q_act = ∅ then
19                      τ ← t_next_arr
20                  else
21                      N_act ← số UE phân biệt trong Q_act                     # luôn ≥ 1 vì Q_act ≠ ∅
22                      dt_fin ← min_{j đầu hàng mỗi UE trong Q_act} (a_rem[j] · N_act)
23                      dt ← min(t_next_arr − τ, dt_fin)
24                      τ ← τ + dt
25                      giảm a_rem[j] đi dt / N_act cho luồng đầu hàng mỗi UE trong Q_act, bỏ luồng xong
26              ê_{r,k} ← τ
27          else                                                                # mở rộng tùy chọn M2
28              ê_{r,k} ← max(t_start, t̂_ul_free) + â_{r,k}
29          f̂_{r,k} ← ước lượng thời điểm token đầu từ max(ê_{r,k}, t̂_gpu_free) và mẫu batch đo ĝ_{r,k}
30          thỏa_deadline ← (f̂_{r,k} + δ_post − t_r ≤ D)
31          thỏa_sàn_UL   ← phần airtime còn lại trong W vẫn đủ mức sàn tối thiểu cho các UE khác
32          thỏa_GPU_KV   ← (M_used + m_{r,k} ≤ M) và không vượt giới hạn video lớn đồng thời
33          if thỏa_deadline và thỏa_sàn_UL và thỏa_GPU_KV then
34              v ← p̂_{r,k} − λ_UL · â_{r,k} / W − λ_GPU · ĝ_{r,k} / W
35              thêm (k, v) vào A
36      if A rỗng then
37          từ chối r sớm, báo client, ghi rõ lý do (deadline, sàn airtime hoặc KV/video lớn)
38      else
39          k* ← biến thể có v lớn nhất trong A, hòa thì chọn ĝ_{r,k} nhỏ hơn
40          cam kết k* cho r, thêm r (với a_rem[r] ← â_{r,k*} và t_start[r] ← t_start) vào Q_tx
41          cập nhật ρ̂_UL^q, ρ̂_GPU^q, M_used và mốc rảnh dự kiến cho vòng lặp tiếp theo
42  gửi k* cho client (hoặc quảng bá cặp giá (λ_UL, λ_GPU) mỗi Δ để giảm 1 RTT; gửi thêm thứ tự
    lũy tiến chỉ khi chế độ tiền tố đã được xác nhận sau Gate 0)
43  gửi hạng ưu tiên theo deadline cho bộ lập lịch prefill theo deadline có giảm cấp
```

Với $n = |Q_{\mathrm{new}}|$ yêu cầu chưa quyết định, $m = |\mathcal{K}| = 12$ biến thể và $q = |Q_{\mathrm{tx}}|$ yêu cầu đang upload dở, bước sắp theo deadline tốn $O(n \log n)$ nếu hàng chờ chưa sắp sẵn. Ở chế độ triển khai mở rộng M2, mỗi cặp $(r, k)$ kiểm tra trong $O(1)$ nên tổng độ phức tạp là $O(n \log n + nm)$. Ở chế độ triển khai chính M1, vòng mô phỏng các mốc bắt đầu và mốc xong của $Q_{\mathrm{tx}}$ cho mỗi cặp $(r, k)$ đi qua tối đa $2(q + 1)$ sự kiện (tốn $O((q + 1)^2)$ khi quét trực tiếp hoặc $O((q + 1)\log(q + 1))$ khi dùng hàng đợi ưu tiên), cho tổng độ phức tạp $O(n \log n + nm(q + 1)\log(q + 1))$ với $q$ bị chặn bởi số yêu cầu đang truyền đồng thời (nhỏ trong cell 4–10 UE). Thời gian quyết định đo được sẽ được cộng vào TTFT của mọi yêu cầu.

Tích hợp DT, 6G/AI-RAN, LLM, RL và world model. CoToken chỉ dùng VLM làm workload. VLM có lý do ở đây vì cùng một camera phục vụ nhiều loại câu hỏi khác nhau (theo kết quả chọn hướng của nhóm). Các hướng còn lại chưa được dùng, vì các lý do sau.

- LLM làm bộ điều khiển không hợp vòng quyết định theo yêu cầu. Khảo sát của nhóm ghi LLM điều khiển chỉ hợp ở thang giây tới phút. Có thể xem xét dùng LLM ngoại tuyến để sinh bộ ước lượng nhẹ nếu chi phí suy luận của bộ ước lượng phù hợp với deadline.
- RL và world model chưa có lý do. Heuristic tham lam theo giá trị biên phải thắng trước, và cả ba agent ở bước sinh ý tưởng cùng không chọn RL làm phương pháp lõi. Khảo sát ghi world model có 0 hệ thống đo thật trong lĩnh vực này. Điều kiện để dùng RL sau là khoảng cách đo được giữa CoToken và cận oracle còn lớn và trạng thái vượt khả năng tìm kiếm trên tập biến thể nhỏ.
- Digital twin chỉ có chỗ hẹp. Mô hình phát lại đã hiệu chỉnh có thể làm bộ đánh giá bóng (shadow) để thử chính sách trước khi triển khai, không nằm trên đường điều khiển. Điều kiện là độ trung thực đã kiểm (sai số p50 và p95 trong 15%).
- 6G/AI-RAN là lõi của hướng dự phòng RQ-B. Ở CoToken, GPU edge không chạy lớp vật lý. MIG cũng không phải nút chỉnh theo yêu cầu. L4 và T4 không có trong danh sách GPU hỗ trợ MIG [31]. Tín hiệu chuẩn DSR và PDU set chỉ vào CoToken qua Thành phần 4.

##### Nội dung IV. Hệ thực nghiệm

Mục tiêu. Nội dung IV dựng bốn tầng thực nghiệm. Mỗi tầng hỗ trợ một loại phát biểu, và bản thuyết minh không dùng một tầng để phát biểu điều mà tầng đó không đo.

Bảng 10. Các tầng thực nghiệm và loại phát biểu mỗi tầng hỗ trợ.

| Tầng | Thành phần | Phát biểu được hỗ trợ | Giới hạn |
|---|---|---|---|
| 1. Profile GPU thật | Một L4 trên GCP `g2-standard-8`, vLLM v0.23.0, Qwen2.5-VL-3B BF16, OVO-Bench | Độ chính xác theo biến thể, thời gian từng tầng, hành vi ở độ đồng thời 2/4/8 | Một model, một loại GPU, câu hỏi benchmark |
| 2. Mô hình phát lại theo trace và nguyên mẫu M1 thật (đường găng) | Bộ thực thi mô hình phát lại hai tầng bằng Python trên CPU (hiệu chỉnh từ Tầng 1, trace CellReplay) và nguyên mẫu M1 thật (4–10 client, định hình uplink bằng CellReplay/tc, CoToken đặt trước vLLM trên một L4) | So sánh chính sách, dư địa, cận oracle, độ nhạy trong mô hình phát lại. Tích hợp thực, overhead quyết định, chặn decode do mã hóa thị giác và độ khớp thời điểm của nguyên mẫu M1 thật. | Kết quả chính ở chế độ triển khai M1 (không sửa RAN). Dịch vụ uplink ghép từ trace đơn liên kết, không phải dung lượng nhiều UE đo ngoài thực địa. |
| 3. Stack RAN phần mềm (tùy chọn, ngoài đường găng) | srsRAN Project 25.10 với srsUE và Open5GS qua ZMQ, hoặc OAI RF Simulator, nối với vLLM trên L4 cho chế độ triển khai M2 | Kiểm chứng bổ sung telemetry RAN và gợi ý chia airtime M2 nếu còn thời gian sau nguyên mẫu M1 thật | 2–3 UE theo tài liệu chính thức. Không nằm trên đường găng hoàn thành đề tài. |
| 4. Kiểm chuyển giao | Qwen2.5-VL-7B-AWQ, InternVL2.5-4B (tập con phân tầng). Video-MME và Kaggle T4 là tùy chọn. | Mức giữ của kết luận khi đổi model và (nếu chạy tùy chọn) đổi tập dữ liệu | Một phần lưới. Hạn mức Kaggle chưa kiểm và không đưa vào đường găng. |

Tầng 1. Máy `g2-standard-8` có 8 vCPU, 32 GiB RAM và một L4 24 GB GDDR6 (hồ sơ §6). Tài liệu vLLM yêu cầu compute capability từ 7.5 trở lên và nêu tên L4 và T4. Danh sách model hỗ trợ có Qwen2.5-VL với văn bản, ảnh và video [18]. Trọng số BF16 của Qwen2.5-VL-3B có tổng 7.509.245.952 byte. Với 36 KiB KV mỗi token, tám lịch sử đầy 8.192 token chiếm 2,25 GiB. Ước lượng bộ nhớ cho thấy cấu hình 3B có thể chạy trên L4 với một model và ngữ cảnh giới hạn. Qwen2.5-VL-7B [32] có trọng số BF16 16.584.333.312 byte (khoảng 15,45 GiB) và 56 KiB KV mỗi token, nên Tầng 4 dùng bản AWQ khi cần thêm bộ nhớ (hồ sơ §6). Giấy phép của Qwen2.5-VL-3B và bản AWQ [33] là Qwen Research License. Bản 7B và 7B-AWQ dùng Apache-2.0, InternVL2.5-4B dùng MIT.

Tầng 2 (đường găng). Bộ thực thi mô hình phát lại theo trace nhận trực tiếp trace, profile chi phí và danh sách yêu cầu đến. Trace CellReplay [7] phân biệt độ trễ nền đo bằng probe nhẹ và cơ hội giao gói khi tải nặng (§§3–4). Tệp cơ hội giao gói công khai ghi mốc thời gian theo ms, và mã phát lại phục vụ 1.400 byte mỗi cơ hội. Nhóm đếm cơ hội trong cửa sổ 1 s để có dịch vụ uplink bão hòa của sáu kịch bản (Phụ lục B). Hai nguồn thực địa cho thang tốc độ. Candal-Ventureira và cộng sự [34] đo p50/p10 uplink tới MEC là 106,000/104,000 Mbps trên mạng thương mại NSA 60 MHz và 56,900/56,500 Mbps trên mạng riêng SA 50 MHz (§5, Bảng 5). Khan và cộng sự [35] đo chênh lệch trung vị uplink giữa 5G băng trung và LTE là 2,69 Mbps (Bay Area), 3,91 Mbps (Vancouver) và 13,65 Mbps (Boston) (§§II, IV). Không nguồn nào đo dịch vụ uplink theo UE trong một tải giống CoToken (hồ sơ §4.4). Trên cùng tầng đường găng này, chúng tôi dựng nguyên mẫu M1 thật gồm 4–10 tiến trình client gửi frame qua định hình uplink CellReplay/tc tới bộ điều phối CoToken đặt trước vLLM thật trên một GPU L4, giúp đo overhead thực, hàng đợi vLLM và mức chặn decode từ bộ mã hóa thị giác ở quy mô 4–10 UE mà không phụ thuộc vào độ ổn định của stack RAN phần mềm.

Tầng 3 (tùy chọn, ngoài đường găng). Tài liệu chính thức của srsRAN [36] ghi flowgraph GNU Radio “allows connecting three UEs” và mô tả đây là thiết lập minh họa, chưa tối ưu, có cảnh báo về khả năng mở rộng. Ví dụ chính thức của OAI [37] cho ba container nrUE dùng chung một gNB, mỗi UE cần địa chỉ server rfsim và định danh thuê bao riêng. Vì srsRAN đã chuyển sang OCUDU (bản 25.10 phải ghim, giấy phép AGPL-3.0 cho srsRAN Project, srsUE và Open5GS) và giới hạn 2–3 UE lệch xa quy mô 8–10 UE của bài toán, Tầng 3 và chế độ triển khai M2 được tách khỏi đường găng thành phần mở rộng tùy chọn. Nếu còn thời gian sau nguyên mẫu M1 thật, Tầng 3 chạy thử 2–3 UE để kiểm telemetry và độ khớp thời điểm với Tầng 2.

Tầng 4. Kiểm chuyển giao dùng Qwen2.5-VL-7B-AWQ và InternVL2.5-4B trên tập con phân tầng. InternVL2.5-4B đáng chú ý vì ở đường một ô có `max_num=1` (`input_size=448`), độ phân giải upload làm đổi số byte và độ trung thực hình ảnh trong khi giữ cố định 256 token thị giác mỗi frame, nên tỷ lệ byte trên token khác hẳn Qwen (hồ sơ §4.1). Video-MME [38] là kiểm tra chéo tùy chọn ngoài đường găng. Kho chính thức ghi chỉ dùng cho nghiên cứu học thuật và bản quyền video thuộc chủ sở hữu, nên nhóm không công bố video hay media dẫn xuất. Dữ liệu OVO-Bench có hai ghi chú giấy phép khác nhau (CC BY-NC-SA 4.0 trong README, CC BY-SA 4.0 trên Hugging Face), nên nhóm theo điều khoản chặt hơn cho tới khi đối chiếu xong (hồ sơ §6). T4 16 GB GDDR6 [39] trên Kaggle là tài nguyên tùy chọn ngoài đường găng, chỉ dùng cho thử AWQ và kiểm độ chính xác phụ nếu khả dụng. Mọi số chính đo trên L4.

##### Nội dung V. Đánh giá

Mục tiêu. Nội dung V trả lời RQ3 bằng một lượt xác nhận duy nhất trên tập xác nhận, sau khi thẻ dự đoán đã khóa.

Thang baseline. Mọi chính sách dùng cùng trace, cùng dung lượng uplink, cùng GPU, model và kiểu số, cùng danh sách yêu cầu đến, cùng tập biến thể nhân quả, cùng giới hạn decode và cùng tập phát triển, trừ khi baseline thử thêm tài nguyên. Mọi chính sách sử dụng ước lượng chất lượng đều chia sẻ chung một bộ ước lượng $\hat{p}_{r,k}$ và dùng chung một ngân sách tinh chỉnh trên tập phát triển. Mọi chính sách có cơ chế từ chối ở client khi ngay cả cận dưới thời điểm xong đã trễ deadline (hồ sơ §7). Bảng 11 ghi cách tinh chỉnh từng baseline.

Bảng 11. Thang baseline và cách tinh chỉnh.

| Baseline | Mô tả | Chuyển thể | Cách tinh chỉnh |
|---|---|---|---|
| A0, mặc định sản xuất | Uplink kiểu PF, bằng chứng gần nhất đồng loạt, vLLM FCFS với continuous batching và chunked prefill | Không | Không tinh chỉnh, cấu hình mặc định |
| B0, luật tĩnh tinh chỉnh | Biến thể đồng loạt, bảng biến thể theo lớp hoặc bảng biến thể theo bậc tải, cộng EDF phá hòa SPT và bỏ job quá hạn | Tự hiện thực | Trên tập phát triển |
| SimpleStream [6] | $N$ frame gần nhất ở 1 fps, không truy xuất, không bộ nhớ | Hiện thực lại thuật toán theo §3 của bài | Trên tập phát triển ($N$ và độ phân giải) |
| Bdec, tổ hợp tách rời | Phân bổ radio kiểu DemandToken [8] (TQRA theo Phương trình (39)–(48), kế thừa cấu hình B0 khi thắng trên tập phát triển) cộng EDF và bỏ job quá hạn ở GPU | Ghi là “DemandToken-style”, vì đường chấm điểm và dạng dữ liệu gửi khác bài gốc | Trên tập phát triển (tham số cân bằng thỏa mãn $\beta_{\mathrm{TQRA}}$ của TQRA, mức sàn, biên an toàn) |
| B0+Prefix và Bdec+Prefix (nếu giữ tiền tố sau Gate 0) | Cấp cùng cơ chế giảm cấp theo tiền tố đã đo cho cả B0 và Bdec, dùng chung $\hat{p}_{r,k}$ | Bật khi và chỉ khi giả thuyết tiền tố được xác nhận sau Gate 0 | Chung ngân sách trên tập phát triển |
| Luật bảng hai chiều theo $(\hat{\rho}_{UL}^{\mathrm{q}}, \hat{\rho}_{GPU}^{\mathrm{q}})$ | Luật chung đơn giản tra bảng biến thể rời rạc hai chiều theo mức tải ước lượng của cả uplink và GPU | Tự hiện thực | Trên tập phát triển (ngưỡng phân vùng tải và bảng biến thể) |
| Pendulum-style [5] | Chọn biến thể theo đường cong nhu cầu quanh đổi cảnh tối thiểu chi phí tài nguyên tuyến tính ghép | Chuyển thể từ backbone CNN sang lưới biến thể VLM trên một GPU | Trên tập phát triển |
| Robot-fleet pacing-style [23] | Giãn thời điểm upload để tránh đồng bộ đợt và chọn kích thước batch trên một GPU chung | Chuyển thể từ bài arXiv 2612.03963 sang trace uplink di động, giữ quy tắc biến thể cố định | Trên tập phát triển (ngưỡng giãn upload và kích thước batch) |
| EQAVC-style [12] | Chọn mức nén theo bằng chứng trễ của server và khả năng kịp deadline cho từng luồng | Phát lại từng luồng dưới airtime chung, chuyển thể từ H.264 QP sang lưới biến thể và chất lượng JPEG | Trên tập phát triển |
| RPS-Serve/EAServe-style và ModServe-style [16], [17], [15] | Lập lịch và gom batch theo phương thức và từng pha mã hóa thị giác, prefill, decode trên một GPU, giữ bằng chứng đầu vào không đổi | Một GPU thay cụm nhiều node | Trên tập phát triển |
| SMEC-style [13] | Cấp RB theo deadline, lập lịch edge theo tầng, bỏ sớm | Thay frame bằng profile yêu cầu VLM, giữ quy tắc bằng chứng cố định | Trên tập phát triển |
| Artic-style (độ nhạy tùy chọn) [2] | Trần tốc độ ở camera, phản hồi độ tự tin, QP theo vùng | Phát lại chính sách từng luồng dưới airtime chung, tùy chọn ngoài đường găng | Trên tập phát triển |
| Cắt token ở GPU | Gửi giàu, cắt bằng FastV [19] hoặc VisionZip [20] | Đo lại độ chính xác trên cùng backbone | Trên tập phát triển (tỷ lệ cắt) |
| Thêm tài nguyên | Hai GPU, gấp đôi băng thông, hoặc cả hai | Không | Trên tập phát triển |
| VLM trên thiết bị | Trả một token nhãn tại thiết bị | Đo trên thiết bị đích nếu có | Không tinh chỉnh |
| J, luật chung nhân quả | Luật nhìn trước chung trên tập biến thể nhỏ của Gate 0 | Không | Trên tập phát triển |
| H, oracle hindsight ($H_{\mathrm{feas}}$ và cận trên $H_{\mathrm{ub}}$) | Thấy đúng/sai, thời điểm đến và trace tương lai, dùng đúng quyền airtime của chế độ triển khai đang xét | Không | Hậu kiểm. Chỉ làm tham chiếu trên, không dùng chọn tham số. |
| Bdec với chất lượng hindsight chỉ phía radio | Tách lợi thế ước lượng nhu cầu khỏi lợi thế ghép | Không | Hậu kiểm, độ nhạy |
| CoToken (của chúng tôi) | Ba thành phần ở Nội dung III, dùng chung $\hat{p}_{r,k}$ với các đối chứng | Không | Chung ngân sách trên tập phát triển ($\beta_{UL}$, $\beta_{GPU}$, $\Delta$, ngưỡng dự phòng) |

Chỉ số. Chỉ số chính giữ nguyên là $G$ trên mọi yêu cầu đến (không đổi hàm mục tiêu thành sàn công bằng). Để phát hiện lách chỉ số (ví dụ bỏ đói lớp BT có độ chính xác nền thấp hoặc bỏ đói UE kênh yếu để đẩy $G$ trung bình lên), chúng tôi báo bắt buộc các chỉ số đi kèm sau: $G$ và tỷ lệ nhận yêu cầu của lớp kém nhất (RTVP so với BT), $G$ của UE có $G$ thấp nhất, phân bố số yêu cầu bị từ chối theo lớp và theo UE, và chênh lệch giữa UE cao nhất với UE có $G$ thấp nhất. Các chỉ số phụ khác gồm độ chính xác theo lớp, TTFT p50/p95/p99, tỷ lệ kịp deadline, thời gian trả lời hoàn chỉnh, số byte và số giây GPU bị lãng phí cho yêu cầu không kịp, chiếm dụng KV, thời gian chặn decode do bộ mã hóa thị giác và thời gian quyết định của CoToken.

Vùng tải đánh giá. Có ít nhất bốn vùng tải. Vùng tải chính là vùng gần dung lượng (ô lưu lượng thường khóa trước). Ba vùng tải đối chứng là uplink trội, GPU trội và tải thấp. Mỗi vùng tải chạy với deadline 1,0 s và 0,5 s, và với $K = 4, 8, 10$. Số cửa sổ của mỗi ô tải được báo kèm, để người đọc thấy vùng tải nào xuất hiện thường trong trace.

Ablation. Mỗi thành phần và cơ chế quyết định có một ablation. Thành phần 1 được thay bằng bảng ước lượng chất lượng theo lớp. Thành phần 2 được kiểm tra cả bản bỏ một số hạng giá ($\lambda_{GPU} = 0$ hoặc $\lambda_{UL} = 0$, vẫn giữ phép lọc khả thi hai tầng) lẫn bản thuần một tài nguyên (bỏ cả kiểm tra hàng đợi GPU ở bước lọc khi kiểm nhánh chỉ nhìn uplink, hoặc bỏ kiểm tra uplink khi kiểm nhánh chỉ nhìn GPU). Thành phần 3 được kiểm bằng cách thay bằng bỏ job quá hạn không giảm cấp (khi chế độ tiền tố được kích hoạt sau Gate 0). Thành phần 4 tắt tương ứng chế độ triển khai chính M1. Bổ sung thêm bốn ablation bắt buộc: (1) tách riêng từng quyết định gồm chỉ nhận hay từ chối với biến thể tĩnh, chỉ chọn biến thể với nhận mặc định, và chỉ sắp thứ tự prefill theo deadline, (2) bỏ thành phần chiếm dụng bộ nhớ KV ($M_{\mathrm{used}}/M$) khỏi $\lambda_{GPU}$, (3) quét chu kỳ cập nhật $\Delta$ (giả định 50 ms, 100 ms và 200 ms trên tập phát triển) so với chỉ quyết định khi có yêu cầu đến, và (4) đo tác động của sai số ước lượng tốc độ uplink $\hat{C}_{u_r}$ bằng nhiễu có kiểm soát và so dùng trung vị với phân vị thấp của $\hat{C}_{u_r}$.

Độ nhạy. Độ trễ cố định $\delta$ quét 25–150 ms. Tốc độ yêu cầu 0,25/0,5/1 yêu cầu/s/UE, đợt 4–8 câu hỏi đồng thời (tách riêng khỏi ô chính), mất sóng đồng bộ giữa UE. Chế độ sinh đầu ra dài 16–32 token (giả định) được chạy làm độ nhạy bên cạnh phép thử decode nền 16–64 token để đo áp lực decode và bộ nhớ KV khi câu trả lời dài hơn một token nhãn. Codec JPEG so với H.264 và HEVC intra, với kích thước giả định bằng 0,50–1,20 lần và 0,35–0,90 lần trung vị JPEG (hồ sơ §4.3), rồi đo lại trên clip pilot. Model 3B, 7B-AWQ và InternVL2.5-4B.

Overhead và chi phí cho luồng khác. Thời gian quyết định của CoToken được cộng vào TTFT. Chúng tôi báo TPOT của các phiên decode nền (kèm thời gian chặn decode do bộ mã hóa thị giác), $G$ của lớp kém nhất, $G$ của UE có $G$ thấp nhất, và ở mở rộng tùy chọn M2 là airtime của các luồng không thuộc CoToken.

Giao thức. Tập phát triển và tập xác nhận tách theo nhóm video. Thẻ dự đoán ghi trước kết quả kỳ vọng, ngưỡng và cách chấm, và được commit trước lượt xác nhận. Lượt xác nhận chạy một lần. Một agent khác chấm lại độc lập từ dữ liệu thô, và mọi hạt giống, mọi ô âm và mọi ô bão hòa đều được công bố. Không chỉnh tham số sau khi đã xem tập xác nhận.

#### B2.4. Kế hoạch tiến độ và cổng dừng

Bảng 12 chia chín tháng theo tháng. Gate 0 kéo dài 4–5 tuần đầu là Nội dung I. Đường găng của Nội dung IV là nguyên mẫu M1 thật, còn Tầng 3 (stack RAN phần mềm) và chế độ triển khai M2 là mở rộng tùy chọn ngoài đường găng. Mỗi cổng có điều kiện đi tiếp viết trước.

Bảng 12. Kế hoạch tiến độ (01/2027–09/2027).

| Thời gian | Việc | Sản phẩm | Điều kiện đi tiếp |
|---|---|---|---|
| Tháng 1, tuần 1 | Khóa manifest câu hỏi, cài vLLM v0.23.0 trên L4, phép thử 24 yêu cầu, cập nhật ước lượng thời gian | `manifest.json`, `run_log.md` | Phép thử chạy ổn định. Ước lượng cập nhật không vượt trần 8 GPU-giờ. |
| Tháng 1, tuần 2–3 | Profile 3.600 cặp lưới (cùng 150 ca BT gần nhất kiểu SimpleStream, tổng 3.750 lượt tuần tự theo kế hoạch) ở batch một và 480 yêu cầu đồng thời. Dựng mô hình phát lại bậc 0–4 | `profiles.csv`, `timing_stress.csv` | Kiểm chuyển profile đạt (p50 và p95 trong 15% trên tập con kiểm chuyển thời gian) |
| Tháng 1, tuần 4 đến Tháng 2, tuần 1 (Gate 0) | Phát lại, tính và xác minh nghiệm hậu kiểm khả thi $H_{\mathrm{feas}}$ cùng cận trên $H_{\mathrm{ub}}$, phán quyết ba trạng thái (dừng, đi tiếp, chưa kết luận), chấm lại độc lập | `replay.csv`, `oracle_bounds.csv`, báo cáo Gate 0 | Cả ba điều kiện dừng ở Bảng 7 ở trạng thái đi tiếp (đủ mẫu tối thiểu ít nhất 100 câu xác nhận trên ít nhất 200 cửa sổ thuộc ít nhất hai đoạn trace, không điều kiện nào dừng hoặc chưa kết luận), đồng thời $J - B_{\max} \ge 4$ điểm phần trăm và cận dưới 95% ghép cặp lớn hơn 0. Nếu dừng hoặc chưa kết luận trong trần 8 GPU-giờ thì dừng, báo kết quả và quay lại bước chọn bài toán. |
| Tháng 2, tuần 2 đến hết Tháng 3 | Nội dung II. Bộ ước lượng giá trị bằng chứng, mô hình chi phí, kiểm chuyển sang 7B-AWQ và InternVL2.5-4B (tập con phân tầng) | Đặc tả bộ ước lượng, báo cáo năm trường hợp hỏng | Gate 1. Bộ ước lượng hơn bảng ước lượng chất lượng theo lớp trên tập xác nhận, hoặc chốt dùng bảng ước lượng chất lượng theo lớp. Kiểm chuyển không đảo chiều kết luận Gate 0. |
| Tháng 4 | Nội dung III. Hiện thực CoToken trong mô hình phát lại và bộ điều phối đặt trước vLLM. Ablation trên tập phát triển | Mã CoToken, kết quả phát triển | Gate 2. CoToken không thua J trên tập phát triển. Chi phí cho luồng khác nằm trong ngưỡng đặt trước. |
| Tháng 5 | Nội dung IV (đường găng). Dựng và chạy nguyên mẫu M1 thật (4–10 client, định hình uplink CellReplay/tc, CoToken và vLLM trên L4), so thời điểm từng tầng với mô hình phát lại | Mã nguyên mẫu M1 thật, báo cáo đối chiếu thời điểm | Gate 3 (tiêu chí đề xuất tương đồng ngưỡng kiểm chuyển 15% của hồ sơ §8). Sai số tương đối p50 và p95 của thời gian từ phát câu hỏi tới token đầu giữa nguyên mẫu M1 thật và mô hình phát lại không quá 15%. Nếu không đạt, hiệu chỉnh lại mô hình thời gian và giữ phát biểu theo số đo nguyên mẫu. |
| Tháng 6 | Khóa và commit thẻ dự đoán. Chạy lượt xác nhận duy nhất trên tập xác nhận. Chấm lại độc lập | Thẻ dự đoán, kết quả xác nhận | Kết quả chấm lại khớp với kết quả gốc |
| Tháng 7 | Độ nhạy (gồm sinh 16–32 token giả định và ô đợt tách riêng), overhead, chi phí luồng khác, phân tích nguyên nhân. Tùy chọn ngoài đường găng: thử tích hợp Tầng 3 (srsRAN hoặc OAI ZMQ 2–3 UE và M2) tối đa hai tuần | Báo cáo phân tích (và báo cáo tùy chọn Tầng 3 nếu chạy) | Mọi phát biểu có số, đối chứng và điều kiện. Mở rộng Tầng 3 chỉ dùng khi khớp thời điểm p50/p95 trong 15% (tiêu chí đề xuất) trong tối đa hai tuần tính từ lúc khởi chạy mở rộng, nếu không thì dừng mở rộng và giữ phát biểu trong phạm vi Tầng 1 và nguyên mẫu M1 thật. |
| Tháng 8 | Viết bài long paper, đóng gói mã và dữ liệu được phép công bố | Bản thảo, gói mã | Review độc lập của ba agent, Claude kiểm cuối |
| Tháng 9 | Sửa theo góp ý của cán bộ hướng dẫn, báo cáo tổng kết, nộp bài | Bản nộp, báo cáo NCKH | Cán bộ hướng dẫn đồng ý nộp |

Nếu Gate 0 dừng đề tài sau 4–5 tuần đầu, phần thời gian còn lại được dành cho hướng mà tác giả chọn lại. Hai hướng sẵn có trong bước chọn bài toán của nhóm là RQ-B và RQ-C, mỗi hướng cũng bắt đầu bằng một phép thử tiền đề có cổng dừng.

#### B2.5. Tài nguyên tính toán và dự toán

Mọi số chính chạy trên GCP với máy `g2-standard-8` (một L4) ở `us-central1`. Đơn giá on-demand là 0,853624312 USD/giờ, đã tra ngày 12/12/2026 trên trang giá accelerator-optimized của Google Cloud [28]. Giá này chỉ tính tiền tính toán GPU. Chi phí đĩa lưu trữ, máy ảo CPU, truyền dữ liệu và thuế hiện ghi là chưa tính vì hồ sơ chưa tra đơn giá (không tự đặt giá). Bảng 13 là dự toán. Ngoài dòng Gate 0, các dòng còn lại là ước lượng của thuyết minh, sẽ được cập nhật theo thời gian đo ở Gate 0.

Bảng 13. Dự toán GPU-giờ và chi phí tính toán.

| Hạng mục | GPU-giờ | Cách tính | Chi phí (USD) |
|---|---:|---|---:|
| Gate 0 (Nội dung I) | 6,5 (trần 8) | Theo hồ sơ §8 (3.600 cặp lưới, 150 ca BT gần nhất tính vào 2,00 giờ dự phòng đo đạc) | 5,55 (trần 6,83) |
| Nội dung II, kiểm chuyển hai model | 8,0 | Ước lượng. 300 câu × 12 biến thể × 2 model = 7.200 lượt × 1,5 s = 3,0 giờ, cộng 5,0 giờ phụ (thu gọn xuống tập con phân tầng 100 câu nếu thời gian đo 7B-AWQ/InternVL gần gấp đôi 3B như Phụ lục B.6) | 6,83 |
| Nội dung III, kiểm CoToken trước vLLM | 20 | Ước lượng. 10 cấu hình × 2 giờ | 17,07 |
| Nội dung IV, nguyên mẫu M1 thật nối vLLM trên L4 (Tầng 3 RAN phần mềm tùy chọn) | 30 | Ước lượng. 15 phiên × 2 giờ | 25,61 |
| Nội dung V, lượt xác nhận và độ nhạy | 20 | Ước lượng. 10 cấu hình × 2 giờ | 17,07 |
| Dự phòng 20% | 16,9 | 20% của 84,5 | 14,43 |
| Tổng tính toán GPU | 101,4 | | 86,56 |
| Đĩa lưu trữ (khoảng 44–144 GB), máy ảo CPU, truyền dữ liệu và thuế | Chưa tính | Hồ sơ chưa tra đơn giá. Không tự đặt giá, sẽ tra và bổ sung khi lập dự toán chính thức. | Chưa tính |

Mỗi dòng chi phí tính toán GPU bằng GPU-giờ nhân 0,853624312 USD/giờ. Ví dụ, $101{,}4 \times 0{,}853624312 \approx 86{,}56$ USD.

Tài nguyên miễn phí và máy cá nhân được dùng như sau. Mô hình phát lại, xử lý trace và tính cận chạy trên CPU của máy cá nhân hoặc máy ảo CPU. Gate 0 dùng tối đa bốn giờ CPU (hồ sơ §8). Kaggle T4 là tài nguyên tùy chọn ngoài đường găng cho thử AWQ. Một báo cáo thứ cấp năm 2026 [40] mô tả hai T4, khoảng 30 GPU-giờ mỗi tuần và giới hạn 12 giờ mỗi phiên. Trang chính thức của Kaggle [41] không cho đọc được văn bản hạn mức khi hồ sơ kiểm, nên hạn mức này chưa xác nhận và không được đưa vào dự toán hay đường găng. Mỗi job Kaggle được coi là một T4 và phải lưu checkpoint. Colab chưa được tra hạn mức trong hồ sơ nên không đưa vào kế hoạch. Chi phí đĩa cho OVO-Bench (khoảng 44 GB bản gốc, khoảng 144 GB bản đã cắt) và chi phí máy ảo CPU hiện ở trạng thái chưa tính, sẽ được tra đơn giá chính thức và điền sau: [điền].

#### B2.6. Kiến thức cần chuẩn bị và phân công

Kiến thức tác giả cần chuẩn bị gồm năm nhóm.

1. Lập lịch. EDF và bỏ job quá hạn, luật Johnson cho hai máy nối tiếp, lập lịch rời rạc theo thời gian bằng quy hoạch nguyên hỗn hợp (MILP) để tính nghiệm hậu kiểm khả thi và cận trên oracle.
2. Phục vụ VLM. Continuous batching, chunked prefill, khối KV và chính sách `priority` của vLLM V1. Bộ xử lý video của Qwen2.5-VL và trường `video_grid_thw`.
3. Uplink 5G NR và định hình mạng. Bộ lập lịch PF, báo cáo BSR và DSR, khái niệm PDU set. Cách chạy định hình lưu lượng CellReplay/tc cho nguyên mẫu M1 thật và (tùy chọn) srsRAN hoặc OAI qua ZMQ.
4. Trace và phát lại. Ý nghĩa cơ hội giao gói của CellReplay và cách ghép trace thành dịch vụ toàn cell có airtime chung.
5. Thống kê và giao thức. Bootstrap khối ghép cặp, khoảng tin cậy, thẻ dự đoán khóa trước, quy tắc viết 3C.

Bảng 14. Phân công theo vai trò hiện hành.

| Ai | Làm gì |
|---|---|
| Tác giả | Quyết phạm vi. Duyệt manifest, ngưỡng và thẻ dự đoán trước khi chạy. Chọn hướng khi Gate 0 dừng đề tài. Tự trả lời Phụ lục C. Đọc phần mô hình, đánh giá và hạn chế của năm bài cốt lõi theo khảo sát gồm SMEC [13], ARMA [4], Pendulum [5], AVA [22] và một bài AI-RAN trong báo cáo khảo sát (thuộc hướng dự phòng, ngoài danh mục trích chính). |
| Cán bộ hướng dẫn | Góp ý phạm vi, venue và bản thảo. Đồng ý trước khi nộp. |
| Claude | Điều phối, viết văn bản thuyết minh và bài báo, kiểm số và trích dẫn, kiểm cuối sau mỗi review. Khi Codex hết hạn mức, Claude dừng và báo tác giả, không làm thay phần mã. |
| Codex | Viết mã, chạy profile trên GCP và Kaggle, dựng mô hình phát lại và cận oracle, tra cứu tài liệu, chấm lại độc lập. Tối đa ba phiên Codex chạy cùng lúc, kể cả review (giới hạn vận hành dự kiến của nhóm). |
| Gemini | Phản biện độc lập thiết kế, ngưỡng và kết quả. |

Mỗi tài liệu trích trong bài báo phải được tải về, và hai agent (Claude và Codex) cùng kiểm câu, mục và mục tham khảo với PDF trước khi đưa vào bài. Máy ảo GPU được tắt sau mỗi lượt chạy.

#### B2.7. Rủi ro và phương án

Bảng 15. Rủi ro, dấu hiệu sớm và phương án (hồ sơ §9 cùng các rủi ro của thuyết minh).

| Rủi ro | Dấu hiệu sớm | Phương án |
|---|---|---|
| Luật đơn giản có thể đã lấy gần hết lợi ích. Trong phép tính trên giấy theo giả định ở 8 Mbps và deadline 1 s, dư địa của oracle hindsight so với luật tĩnh L là 3,36 điểm phần trăm, dưới ngưỡng 5 điểm của Gate 0. Proxy chỉ radio cộng EDF và bỏ job quá hạn thua luật tĩnh L (dựng Bdec đầy đủ đòi hỏi tinh chỉnh theo mô tả Gate 0). Nội dung I kiểm tra dư địa bằng profile đo trên GPU L4. | Điều kiện 2 hoặc 3 của Gate 0 bị xác nhận, hoặc chưa kết luận trong trần 8 GPU-giờ | Dừng, báo ranh giới dư địa, quay lại bước chọn bài toán. Không làm tham số khắc nghiệt hơn. |
| Trung bình bão hòa che biến thiên ghép cặp. Với 3B, trung bình bốn và mười sáu frame chỉ khác 0,01 điểm. | Tỷ lệ lật dưới 30% hoặc lật có lợi ròng gần 0 | Báo lật theo câu, lật có lợi ròng và theo lớp. Tinh chỉnh bảng biến thể theo lớp mạnh nhất. Giữ các ca âm. |
| VLM trả lời từ ngữ cảnh ngôn ngữ hoặc frame cũ, làm độ chính xác bị thổi phồng | Độ chính xác khi không có video gần độ chính xác có video | Chẩn đoán không video và dịch mốc thời gian. Chia theo video. Báo lượng video thật mỗi lượt gọi. |
| Proxy codec, token và chi phí hỏng khi batch hỗn hợp | Sai số p95 vượt 15% ở kiểm chuyển | Đo byte, lưới bộ xử lý, mã hóa thị giác, prefill, token đầu và KV thật. Kiểm dịch vụ còn lại theo độ đồng thời. |
| Mô hình phát lại nhầm tốc độ thực địa với dung lượng cell. Chồng lấn giữa UE chỉ đến từ đợt tổng hợp. | Cửa sổ đủ điều kiện chỉ xuất hiện trong đợt | Áp airtime chung. Tách cửa sổ thường và cửa sổ đợt. So với mốc thời gian của nguyên mẫu M1 thật (và tùy chọn stack RAN phần mềm nếu chạy) trước khi ngoại suy. |
| Baseline hoặc oracle bị ràng buộc nhầm, tạo khoảng cách giả | Cận trên $H_{\mathrm{ub}}$ thấp hơn một nhánh khả thi | Dùng chung tín hiệu, tập biến thể, ngân sách tinh chỉnh và phép đo. Chứng nhận $H_{\mathrm{feas}}$ và $H_{\mathrm{ub}}$. Công bố mọi hạt giống, kể cả ô bão hòa. |
| Không có mức TTFT chung giữa thiết bị, hoặc VLM trên thiết bị đã đủ | Độ chính xác một token trên thiết bị gần edge | Giữ deadline là thiết lập thí nghiệm. Đo thiết bị đích với độ chính xác có nhãn. |
| Giấy phép dữ liệu và model hỗn hợp | Điều khoản mâu thuẫn giữa README và trang dữ liệu | Giữ điều khoản theo từng clip, lưu mã băm. Chỉ công bố đường dẫn và số tổng hợp khi được phép. |
| Codex hết hạn mức hoặc Kaggle không cấp GPU | Lỗi hạn mức khi khởi chạy | Dừng, báo tác giả, chờ đổi tài khoản. GPU chính ở GCP, Kaggle T4 chỉ là tùy chọn. |
| Trễ tiến độ ở nguyên mẫu M1 thật hoặc mở rộng tùy chọn Tầng 3 | Gate 3 chính chưa khớp trong 15%, hoặc mở rộng tùy chọn Tầng 3 quá hai tuần (giả định kế hoạch, tính từ lúc khởi chạy sau lượt xác nhận) | Hiệu chỉnh lại mô hình thời gian của M1 thật. Dừng ngay mở rộng tùy chọn Tầng 3 và M2, giữ toàn bộ phát biểu trong phạm vi Tầng 1 và nguyên mẫu M1 thật. |

Danh sách cần kiểm thêm (chưa kiểm chứng toàn văn, không trích trong B4). Thứ nhất, bảy bài ứng viên giữ lại từ nhật ký tìm kiếm học thuật nhưng chưa kiểm toàn văn cần được sàng lọc cùng một lượt quét bổ sung nguồn IEEE và ACM 2025–2026 qua Crossref: `HETEROVLM`, `FRESHLATENT`, `EfficientStream`, `ComVLA`, `EvoPrune`, `Recall Before Glimpse` và `IHS-LM`. Thứ hai, lối thoát mã hóa liên frame theo luồng kết hợp bộ nhớ đệm tại edge (streaming inter-frame và cache edge) chưa có hồ sơ đo trong hồ sơ hiện tại, cần kiểm thêm trước khi chốt phạm vi đối chứng ở giai đoạn bài báo.

Hồ sơ còn ba câu hỏi mở cần tác giả trả lời trước khi mở rộng phạm vi (hồ sơ §9). Thứ nhất, ở ứng dụng dự kiến, bao nhiêu phần câu hỏi thật cần chi tiết hoặc lịch sử, và trace thời điểm đến nào cho biết tần suất cửa sổ gần dung lượng. Thứ hai, TTFT có đủ cho giao diện dự kiến không, hay thời gian trả lời nói hoàn chỉnh cần là mục tiêu riêng. Thứ ba, nếu tổ hợp tách rời đã lấy lợi ích chung, ranh giới dư địa đo được có đủ làm kết quả chính không.

### B3. Kết quả dự kiến

#### B3.1. Đóng góp khoa học dự kiến

Đề tài dự kiến bốn đóng góp. Mỗi đóng góp gắn với một RQ con và với điều kiện của cổng tương ứng.

1. Ranh giới dư địa (RQ1, có trong mọi trường hợp). Chúng tôi đo dư địa của một ngân sách chung cho uplink và GPU so với luật tĩnh tinh chỉnh và tổ hợp tách rời ở cùng tài nguyên, trên GPU L4 thật, câu hỏi có nhãn và trace uplink công khai, kèm nghiệm hậu kiểm khả thi $H_{\mathrm{feas}}$ và cận trên $H_{\mathrm{ub}}$ được chứng nhận. Nếu Gate 0 dừng đề tài (kể cả khi chưa kết luận trong trần 8 GPU-giờ), đóng góp này là một kết quả âm có điều kiện rõ, cho biết ở vùng tải nào luật đơn giản đã đủ.
2. Bộ profile ghép cặp (RQ2, phần đo có trong mọi trường hợp). Chúng tôi công bố ma trận 300 câu hỏi × 12 biến thể (cùng 150 ca BT gần nhất) với đúng/sai, byte, token và thời gian từng tầng trên L4, cùng tỷ lệ lật và lật có lợi ròng theo lớp. Khảo sát ghi chưa thấy dữ liệu công khai đồng bộ từ uplink tới hàng đợi GPU và chất lượng (hạn chế L7). Nếu qua Gate 0, đóng góp này có thêm đánh giá khả năng dự đoán giá trị biên của bằng chứng.
3. CoToken (RQ3, nếu qua Gate 0). Chúng tôi đề xuất CoToken, gồm bộ ước lượng giá trị bằng chứng, bộ lập ngân sách hai giá và bộ lập lịch prefill theo deadline có giảm cấp (phần giảm cấp tiền tố chỉ kích hoạt khi tiền tố đã đo được xác nhận sau Gate 0). Mục tiêu là tăng $G$ ít nhất 4 điểm phần trăm so với $B_{\max}$ trên tập xác nhận khóa trước với cận dưới khoảng tin cậy 95% ghép cặp lớn hơn 0. Đây là mục tiêu, chưa phải kết quả.
4. Nguyên mẫu M1 thật (RQ3, nếu qua Gate 0 và Gate 3). Chúng tôi dựng và đánh giá nguyên mẫu M1 thật gồm 4–10 client, định hình uplink CellReplay/tc và bộ điều phối CoToken đặt trước vLLM trên một L4, đo overhead quyết định, chặn decode từ bộ mã hóa thị giác và độ khớp thời điểm với mô hình phát lại mà không cần sửa bộ lập lịch của RAN. Tích hợp srsRAN hoặc OAI cho 2–3 UE ở chế độ triển khai M2 là mở rộng tùy chọn ngoài đường găng.

#### B3.2. Sản phẩm dự kiến

Sản phẩm gồm ba loại. Thứ nhất là mã nguồn của bộ profile, mô hình phát lại hai tầng, bộ tính nghiệm khả thi và cận oracle, và bộ điều phối CoToken đặt trước vLLM cho nguyên mẫu M1 thật. Thứ hai là bộ dữ liệu profile, gồm manifest câu hỏi, mã băm clip, các tệp CSV về chi phí và đúng/sai, không kèm video. Video và media dẫn xuất chỉ được công bố khi giấy phép cho phép. Thứ ba là một bài long paper cho bài toán này.

Venue mục tiêu là IEEE INFOCOM. Pendulum, hệ thống radio và compute gần nhất cho phân tích video, được công bố ở INFOCOM 2026 với đánh giá gồm phát lại có định hình lưu lượng và một phép thử OTA n78 (hồ sơ §2). R15-019, bài gần nhất về VLM trên RAN, ở INFOCOM Workshops 2026. Trong phép đếm tiêu đề 2024–2026 của nhóm, INFOCOM là venue có nhiều tiêu đề LLM/VLM ở edge nhất (20 lượt khớp). Hệ thực nghiệm của đề tài gồm GPU thật, trace công khai, nguyên mẫu M1 thật và (tùy chọn) stack RAN phần mềm, phù hợp với mức đánh giá này.

Venue dự phòng là tạp chí IEEE Transactions on Mobile Computing (TMC). TMC là venue có nhiều tiêu đề nhất cho suy luận ở edge (80 lượt khớp) và đứng thứ hai cho LLM/VLM ở edge (19 lượt khớp) trong cùng phép đếm. ACM MobiSys và USENIX NSDI là venue của ARMA, SMEC và AVA. Các bài này có testbed OTA hoặc srsRAN đầy đủ (hồ sơ §2, §7), nên chỉ được cân nhắc nếu mở rộng tùy chọn Tầng 3 đạt quy mô gần các bài đó. Hạn nộp của các venue chưa được tra trong hồ sơ: [điền].

#### B3.3. Khả năng ứng dụng

Nếu Gate 0 xác nhận còn dư địa và lượt xác nhận đạt mục tiêu, kết quả áp dụng trước hết cho các dịch vụ hỏi đáp video ngắn (câu trả lời một hoặc vài token nhãn, đánh giá trong phạm vi phát lại đơn liên kết ghép airtime) trên điện thoại, kính thông minh, robot và camera giám sát khi nhiều thiết bị dùng chung một cell. Việc mở rộng sang trả lời hội thoại dài, nhiều cell hoặc môi trường di động thực địa cần thí nghiệm bổ sung ngoài phạm vi đề tài. Ở chế độ triển khai chính M1, CoToken chỉ cần sửa ứng dụng client và server edge, không sửa firmware UE hay bộ lập lịch của nhà mạng. Nhà cung cấp dịch vụ MEC có thể dùng ranh giới dư địa để quyết định khi nào luật tĩnh đủ và khi nào cần bộ điều phối chung. Nếu Gate 0 cho thấy luật tĩnh đã đủ, kết quả đó cũng giúp nhà cung cấp tránh xây một bộ điều khiển phức tạp không cần thiết. Bộ profile ghép cặp có thể dùng lại cho các nghiên cứu về chọn bằng chứng thị giác dưới ràng buộc tài nguyên.

### B4. Tài liệu tham khảo

[1] P. Dai et al., “A Low-Latency Interactive System for Real-Time Video Understanding Based on VLMs,” arXiv, 2026, arXiv:2609.13986.

[2] J. Wu et al., “Artic: AI-oriented Real-time Communication for MLLM Video Assistant,” ACM SIGCOMM, 2026, doi: 10.1145/3789240.3829189.

[3] H. Yet et al., “SLA-Aware Distributed LLM Inference Across Device-RAN-Cloud,” IEEE INFOCOM Workshops, 2026, doi: 10.1109/INFOCOM59046.2026.11571434.

[4] J. Yi et al., “Towards End-to-End Latency Guarantee in MEC Live Video Analytics with App-RAN Mutual Awareness,” ACM MobiSys, 2025, doi: 10.1145/3711875.3729139.

[5] J. Yi et al., “Pendulum: Network-Compute Joint Scheduling for Efficient and Accurate MEC Live Video Analytics,” IEEE INFOCOM, 2026, doi: 10.1109/INFOCOM59046.2026.11571217.

[6] Y. Shen et al., “A Simple Baseline for Streaming Video Understanding,” arXiv, 2026, arXiv:2604.02317.

[7] W. Sentosa et al., “CellReplay: Towards accurate record-and-replay for cellular networks,” USENIX NSDI, 2025. [Online]. Available: <https://www.usenix.org/conference/nsdi25/presentation/sentosa>

[8] N. Yan et al., “Demand-Aware Visual-Token Transmission for Multi-User Wireless-Edge VLM Inference,” arXiv, 2026, arXiv:2612.12334.

[9] J. Zhang et al., “Task-Oriented Multimodal Token Transmission in Resource-Constrained Multiuser Networks,” IEEE Wireless Communications Letters, 2026, doi: 10.1109/LWC.2025.3628928.

[10] C. S.-H. Hsu et al., “Progressive Semantic Communication for Efficient Edge-Cloud Vision-Language Models,” IEEE GLOBECOM, 2026, arXiv:2604.26508.

[11] F. Yang et al., “LAST: The Last Query Token Guides Visual Token Pruning for Edge–Cloud Collaborative MLLM Inference,” arXiv, 2026, arXiv:2607.27952.

[12] H. Wang et al., “Evidence-QoE-Aware Video Delivery for Real-Time AI Video Chat,” MSWiM proceedings, 2026. [Online]. Available: <https://mswimconf.com/2026/proceedings/mswim/0213_1189018.pdf>

[13] X. Zhang and D. Kim, “Enabling SLO-Aware 5G Multi-Access Edge Computing with SMEC,” USENIX NSDI, 2026. [Online]. Available: <https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao>

[14] M. Zhang et al., “ViTrail: Transmission–Inference Co-Design for Vision Transformer–Based Mobile Video Analytics,” arXiv, 2026, arXiv:2601.21362.

[15] H. Qiu et al., “ModServe: Modality- and Stage-Aware Resource Disaggregation for Scalable Multimodal Model Serving,” ACM SoCC, 2025, doi: 10.1145/3772052.3772254.

[16] K. Papaioannou and T. D. Doudali, “Rocks, Pebbles and Sand: Modality-aware Scheduling for Multimodal Large Language Model Inference,” ACM SIGOPS ATC, 2026, doi: 10.1145/3828523.3857088.

[17] K. Zhu et al., “EAServe: Encode-Aware Disaggregated Serving for Multimodal Large Language Models,” ACM PACT, 2026, doi: 10.1145/3838684.3846886.

[18] vLLM contributors, “vLLM official source and engine documentation,” Project documentation. [Online]. Available: <https://docs.vllm.ai/en/v0.23.0/configuration/engine_args/>

[19] L. Chen et al., “An Image is Worth 1/2 Tokens After Layer 2: Plug-and-Play Inference Acceleration for Large Vision-Language Models,” ECCV, 2024, arXiv:2403.06764.

[20] S. Yang et al., “VisionZip: Longer is Better but Not Necessary in Vision Language Models,” CVPR, 2025, arXiv:2412.04467.

[21] Y. Li et al., “OVO-Bench: How Far is Your Video-LLMs from Real-World Online Video Understanding?,” CVPR, 2025, arXiv:2501.05510.

[22] Y. Yan et al., “AVA: Towards Agentic Video Analytics with Vision Language Models,” USENIX NSDI, 2026. [Online]. Available: <https://www.usenix.org/conference/nsdi26/presentation/yan>

[23] Y. Aun et al., “Feed the Hungriest Robot First, but Not All at Once: De-synchronising Uploads for Robot Fleets Sharing Wi-Fi and an Edge GPU,” arXiv, 2026, arXiv:2612.03963.

[24] B. Liu et al., “WiLLM: an Open Framework for LLM Services over Wireless Systems,” arXiv, 2025, arXiv:2506.19030.

[25] Xiph.org, “Derf's Test Media Collection,” Xiph.org. Accessed: 2026-12-12. [Online]. Available: <https://media.xiph.org/video/derf/>

[26] Qwen Team, “Qwen2.5-VL-3B-Instruct model and processor config,” Hugging Face, 2025. [Online]. Available: <https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct>

[27] NVIDIA, “NVIDIA L4 Tensor Core GPU specifications,” Vendor documentation. Accessed: 2026-12-12. [Online]. Available: <https://www.nvidia.com/en-us/data-center/l4/>

[28] Google Cloud, “G2 machine types and accelerator-optimized VM pricing,” Product documentation. Accessed: 2026-12-12. [Online]. Available: <https://cloud.google.com/products/compute/pricing/accelerator-optimized>

[29] OpenGVLab, “InternVL2.5-4B model and processor config,” Hugging Face, 2024. [Online]. Available: <https://huggingface.co/OpenGVLab/InternVL2_5-4B>

[30] Qwen Team, “Qwen2.5-VL-7B-Instruct-AWQ model card,” Hugging Face, 2025. [Online]. Available: <https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct-AWQ>

[31] NVIDIA, “NVIDIA Multi-Instance GPU supported GPUs,” Vendor documentation. Accessed: 2026-12-12. [Online]. Available: <https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-gpus.html>

[32] Qwen Team, “Qwen2.5-VL-7B-Instruct model and processor config,” Hugging Face, 2025. [Online]. Available: <https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct>

[33] Qwen Team, “Qwen2.5-VL-3B-Instruct-AWQ model card and license,” Hugging Face, 2025. [Online]. Available: <https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct-AWQ>

[34] D. Candal-Ventureira et al., “Is the edge really necessary for drone computing offloading? An experimental assessment in carrier-grade 5G operator networks,” Software: Practice and Experience, 2023, doi: 10.1002/spe.3161.

[35] I. Khan et al., “How Mature is 5G Deployment? A Cross-Sectional Year-Long Study of 5G Uplink Performance,” IFIP Networking, 2024, doi: 10.23919/IFIPNetworking62109.2024.10619877.

[36] Software Radio Systems, “srsRAN gNB with srsUE multi-UE emulation,” Project documentation. [Online]. Available: <https://docs.srsran.com/projects/project/en/latest/tutorials/source/srsUE/source/index.html>

[37] OpenAirInterface Software Alliance, “OAI 5G NR SA tutorial to deploy multiple OAI nrUE,” Project documentation. [Online]. Available: <https://github.com/OPENAIRINTERFACE/openairinterface5g/blob/develop/doc/NR_SA_Tutorial_OAI_multi_UE.md>

[38] C. Fu et al., “Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis,” CVPR, 2025, arXiv:2405.21075.

[39] NVIDIA, “NVIDIA T4 Tensor Core GPU specifications,” Vendor documentation. Accessed: 2026-12-12. [Online]. Available: <https://www.nvidia.com/en-us/data-center/tesla-t4/>

[40] Fastero, “Kaggle GPU: Two T4s, About 30 Hours a Week, and the P100 Is Gone (2026),” Product blog, 2026. Accessed: 2026-12-12. [Online]. Available: <https://fastero.com/blog/kaggle-gpu>

[41] Kaggle, “Kaggle Notebooks and GPU usage documentation,” Product documentation. Accessed: 2026-12-12. [Online]. Available: <https://www.kaggle.com/docs/notebooks> (chưa kiểm được toàn văn)

[42] NVIDIA, “TensorRT Edge-LLM performance benchmarks,” Vendor documentation. [Online]. Available: <https://nvidia.github.io/TensorRT-Edge-LLM/0.12.0/user_guide/performance/performance-benchmarks.html>

## Phụ lục

### Phụ lục A. Bảng so sánh chi tiết các công trình gần nhất

Bảng A1 mở rộng Bảng 1 với giả định, đánh giá, số chính và câu tự giới hạn của từng bài (nguồn: hồ sơ §2–3 và §7, mức đọc theo sổ nguồn của hồ sơ).

Bảng A1. So sánh chi tiết.

| Công trình (venue, mức đọc) | Quyết định gì | Giả định chính | Đánh giá | Số chính (locator) | Câu tự giới hạn | Mã công khai |
|---|---|---|---|---|---|---|
| DemandToken [8] (arXiv 2026, toàn văn) | Chia băng thông, chọn token đã chiếu theo nhu cầu, mức sàn max-min | Thời gian server là phần trừ cố định. Mô hình không dây trừu tượng. Ảnh tĩnh. | LLaVA-v1.5-7B, 5.000 cặp TextVQA, 24 yêu cầu đồng thời | 78% so với 65% ở 60 MHz. 95 MHz so với 175 MHz cho 85% đạt mục tiêu (§VII-D, Hình 7) | “rather than whether each individual sample is answered correctly” (§VII-D, tr. 11) | Chưa thấy mã chính thức |
| Zhang và cộng sự [9] (IEEE WCL 2026, đọc theo mục) | Băng thông, công suất phát và độ dài token nén giữa các thiết bị | Nhiều thiết bị cung cấp các phương thức cho một câu trả lời hợp nhất. Không có lập lịch prefill dùng chung. | Qwen2.5-1.5B có adapter trên MUSIC-AVQA | Phương trình (16) cân bằng độ trễ truyền xấu nhất và hàm mất mát kiểm định (§§II, IV–V) | Không có luồng hỏi đáp video độc lập theo từng người dùng (hồ sơ §3) | Có (TokCom-MLMs) |
| Progressive Semantic Communication [10] (IEEE GLOBECOM 2026, đọc theo mục) | Truyền lũy tiến biểu diễn thị giác đã lượng tử hóa từ encoder edge tới VLM đám mây | Băng thông hạn chế, truyền tách tầng một chiều | Độ nhất quán ngữ nghĩa và chi phí hệ thống | Truyền lũy tiến biểu diễn lượng tử hóa (§§III–IV) | Không phân xử cell dùng chung và hàng đợi prefill đồng thời trước EDF (hồ sơ §3) | Chưa kiểm |
| LAST [11] (arXiv 2026, đọc theo mục) | Chấm điểm và lọc token thị giác bằng mô hình ngôn ngữ nhỏ theo câu hỏi trước khi gửi mô hình lớn | Giảm truyền và tính toán tách tầng | Bảng 1–3 trong bài | Giảm token truyền và prefill theo câu hỏi (Method, Bảng 1–3) | Không có lập lịch cell dùng chung hay so deadline trên server dùng chung (hồ sơ §3) | Chưa kiểm |
| Robot fleet [23] (arXiv 2026, đọc theo mục) | Thời điểm upload và kích thước batch cho 2–16 robot VLA | Wi-Fi mô phỏng. GPU mô hình hóa từ profile L40S. Kích thước quan sát là cấu hình quét. | So với EDF, đo tình trạng chờ và tuổi | Kích thước 25/300/600 KB (§§2–5, 8, Bảng 1) | Kiểm chứng ở mức tác vụ để ngỏ (hồ sơ §3) | Chưa kiểm |
| ARMA [4] (MobiSys 2025, toàn văn) | Bitrate và DNN theo GoP, chia ngân sách độ trễ, thứ tự RB và GPU | CNN, thời gian suy luận theo profile từng model và số vật thể theo nội dung, edge dành riêng, một ứng dụng mỗi UE (§9.2) | n78 TDD, USRP X310, Pixel 6a, tám RTX 2080 Ti | 97,2% trong SLO, p95 138,81 ms so với 193,80 ms (§8.2.1, tr. 10) | “leave ARMA’s latency model extension for VLMs as future work” (§9.1, tr. 12) | ARMA đầy đủ chưa kiểm |
| Pendulum [5] (INFOCOM 2026, toàn văn) | Bitrate luồng và chọn backbone CNN | GPU dành riêng, thời gian cố định mỗi DNN | Tám RTX 2080 Ti, định hình LTE, OTA n78 | mIoU 0,81 so với 0,17 (Hình 13). Giảm 25% chi phí so với bản tách rời (Hình 23) | “Extending Pendulum to such pipelines is left for future work” (§VIII) | Chưa kiểm |
| SMEC [13] (NSDI 2026, đọc theo mục) | Cấp RB theo deadline, lập lịch edge theo tầng, bỏ sớm | Không đo chất lượng tác vụ | srsRAN, GPU thật | 91,2% so với 60,4% của Tutti và 59,3% của Default (§7.3) | Nhận diện yêu cầu, ước lượng thời gian xử lý, công bằng, handover liên cell (§8, theo tổng hợp khảo sát của nhóm) | Có (gNB fork, edge manager) |
| ModServe [15] (SoCC 2025, toàn văn) | Pool theo tầng, định tuyến, batch, co giãn | Đầu vào đa phương thức cố định đã ở server | 128 A100, trace thật 0–16 ảnh/yêu cầu | 3,3 và 5,5 lần thông lượng so với vLLM (Hình 15) | “which we leave to future work as we do not observe TBT degradation in LMM characterization” (§4.3, tr. 9) | Có (MIT) |
| RPS-Serve [16] (ACM SIGOPS ATC 2026, đọc theo mục) | Lập lịch tài nguyên theo phương thức (gồm bộ mã hóa thị giác và prefill) giữa video, ảnh và văn bản | Yêu cầu và media đã ở sẵn trên server | Một server chia sẻ nhiều phương thức | Lập lịch theo phương thức cho mã hóa thị giác và prefill (§§3–4) | Không điều khiển bằng chứng gửi qua uplink không dây (hồ sơ §3) | Chưa kiểm |
| EAServe [17] (ACM PACT 2026, đọc theo mục) | Vị trí đặt và gom batch cho encode, prefill và decode theo goodput có tính phần cứng | Quy mô phần cứng lớn hơn, đầu vào và mạng không dây ngoài bộ tối ưu | Workload ảnh, video và âm thanh | Tối ưu đặt và batch theo goodput (§§3–4) | Bằng chứng đầu vào và đường không dây nằm ngoài bộ tối ưu (hồ sơ §3) | Chưa kiểm |
| R15-019 [3] (INFOCOM Workshops 2026, toàn văn) | So tầng, lượng tử hóa, vị trí cố định | MIG cố định, một ảnh, downlink bão hòa | OAI/Aerial GH200, Jetson Orin NX, AWS H100, tới 20 client | 3B-AWQ edge 391 ± 29 ms, Hit@0.5/1.0 98,3%/100,0% (Bảng IV) | “Future work should test additional traces/WAN routes and add admission control that bounds per-slice queueing” (§VI, tr. 6) | Script và log |
| Artic [2] (SIGCOMM 2026, toàn văn) | Trần bitrate phiên, QP theo vùng | Suy luận MLLM ngoài phép đo độ trễ | WebRTC H.265, trace 5G qua Mahimahi, DeViBench, GLM-4.6V-Flash 9B | 79,62% lên 84,80%, giảm 135,31 ms độ trễ frame (§7.4, Hình 13(a)) | “We do not use the full end-to-end latency since it is dominated by MLLM inference time, which is orthogonal to the RTC design” (§7.1, tr. 10) | Có (Apache-2.0) |
| SimpleStream [6] (arXiv 2026, toàn văn) | Số frame gần nhất tại thời điểm hỏi (2/4/8 ở so sánh chính, 16 ở ablation) | Một luồng, không radio, không bộ lập lịch dùng chung | 13 baseline VLM, OVO-Bench, StreamingBench | Qwen2.5-VL-7B bốn frame 65,13% và 78,47% (Bảng 1) | “our conclusions are coupled to the capabilities of this backbone family” (§8, tr. 11) | Có (chưa khai báo giấy phép) |
| LiveVLM [1] (arXiv 2026, toàn văn) | So đường truyền, backend cố định mỗi client | Không quét tranh chấp nhiều phiên | Sáu backend, RTX 5880 Ada | 0,92–0,98 s tới văn bản đầu qua WebRTC (Bảng 4, tr. 8) | “OVO-Bench and StreamingBench scores are cited from original papers or official reports and are not reproduced in this framework” (tr. 10) | Chưa kiểm |
| AVA [22] (NSDI 2026, toàn văn) | Lập chỉ mục sự kiện, chọn hành động truy xuất | Không radio, không chính sách prefill cho nhiều client | LVBench, VideoMME-Long, AVA-100 | 62,3%, 64,1%, 75,8% (Hình 7). 101,5 s tìm kiếm agent (Bảng 2) | “While effective, this method is computationally expensive” (§8, tr. 14) | Có |
| ViTrail [14] (arXiv 2026, toàn văn) | Downsample theo vùng, chất lượng JPEG, thời điểm offload | Một đường ống, ViTDet-L, đầu vào 1080p | Jetson Orin Nano, RTX 5090, 60 trace 4G/5G | Độ chính xác hiển thị 0,640 so với 0,621. Trung vị 281 ms so với 453 ms (Bảng II, Hình 7) | Độ phân giải dưới 1080p nằm ngoài phạm vi (§VI-F, tr. 11) | Chưa kiểm |
| EQAVC [12] (MSWiM 2026, đọc theo mục) | QP theo khối H.264 từ bằng chứng trễ của server | Một camera và một đường truyền, vòng suy luận cố định 0,5 s | Các phiên hỏi đáp đã thử | 67,3% đúng ở 1,01 s so với 59,7% ở 1,17 s (§V-B, Hình 3(a)) | Không có hàng đợi prefill dùng chung (hồ sơ §3) | Chưa kiểm |
| WiLLM [24] (arXiv 2025, đọc theo mục) | Giao diện điều khiển mạng không dây và dịch vụ LLM tương tác phân biệt | LLM văn bản qua mạng di động | Đánh giá phục vụ tương tác phân biệt | Kiến trúc giao diện điều khiển không dây và LLM (§§3–6) | Không so độ đúng câu trả lời theo bằng chứng thị giác từng câu (hồ sơ §3) | Chưa kiểm |
| FastV [19] (ECCV 2024) và VisionZip [20] (CVPR 2025, đọc theo mục) | Cắt token thị giác ở lớp ngôn ngữ đầu (FastV) hoặc chọn và gộp trước prefill (VisionZip) | Áp dụng sau khi đã upload đủ ảnh hoặc video lên GPU | Lối thoát chỉ phía GPU | Giảm số token prefill trên cùng dữ liệu upload (hồ sơ §3) | Không giảm byte uplink. Cần đo lại độ chính xác trên backbone đích. | Có |

### Phụ lục B. Tính toán trên giấy

Mọi số trong phụ lục này lấy từ hồ sơ §4–5 và phần tính toán đi kèm hồ sơ, thống nhất quy ước làm tròn nửa lên hai chữ số thập phân. Dòng nào là giả định được ghi rõ.

B.1. Số token thị giác của Qwen2.5-VL khi gửi như một video gốc, theo công thức $n = (F/2)(s/28)^2$ (hồ sơ §4.1).

| Số frame | 224² | 448² | 672² |
|---:|---:|---:|---:|
| 2 | 64 | 256 | 576 |
| 4 | 128 | 512 | 1.152 |
| 8 | 256 | 1.024 | 2.304 |
| 16 | 512 | 2.048 | 4.608 |

Gửi cùng các frame dưới dạng ảnh rời cho $F \times (s/28)^2$ token, gấp đôi, vì temporal patch chỉ áp trong một mục. Với InternVL2.5-4B theo đường một ô có `max_num=1` (`input_size=448`), mỗi frame cho $(448/14)^2 \times 0{,}5^2 = 256$ token, tức 512, 1.024, 2.048 và 4.096 token cho 2, 4, 8 và 16 frame, nên độ phân giải upload làm đổi số byte và độ trung thực hình ảnh trong khi giữ số token thị giác không đổi.

B.2. Số byte JPEG đo được (chất lượng 75, 4:2:0, Pillow 12.3.0, 12 mẫu mỗi độ phân giải từ ba clip Xiph 720p ở các mốc 0 s, 0,5 s, 1,0 s và 1,5 s, không gồm đóng gói truyền) và khoảng giả định cho codec intra (hồ sơ §4.3).

| Độ phân giải | JPEG min / trung vị / max (byte/frame) | H.264 intra, giả định (byte/frame) | HEVC intra, giả định (byte/frame) |
|---:|---:|---:|---:|
| 224² | 7.420 / 9.932,5 / 14.509 | 4.966–11.919 | 3.476–8.939 |
| 448² | 26.077 / 29.519 / 50.715 | 14.760–35.423 | 10.332–26.567 |
| 672² | 54.885 / 60.404,5 / 99.771 | 30.202–72.485 | 21.142–54.364 |

Khoảng H.264 bằng 0,50–1,20 lần trung vị JPEG và khoảng HEVC bằng 0,35–0,90 lần trung vị JPEG. Hai khoảng này là giả định độ nhạy, vì hồ sơ không tìm được bảng intra khớp kích thước và clip.

B.3. Dịch vụ uplink bão hòa từ trace CellReplay, cửa sổ 1 s không chồng, mỗi cơ hội giao gói 1.400 byte, giữ cửa sổ không có sự kiện và bỏ cửa sổ cuối không đủ (hồ sơ §4.4, bảng tổng hợp của hồ sơ).

| Kịch bản UL | Số cửa sổ 1 s | p05 / p10 / p50 / p95 (Mbps) |
|---|---:|---:|
| T-Mobile tín hiệu yếu | 893 | 4,816 / 8,570 / 9,554 / 10,756 |
| T-Mobile lái xe | 1.964 | 15,365 / 22,269 / 45,842 / 65,632 |
| T-Mobile đứng yên tín hiệu tốt | 1.138 | 49,822 / 50,867 / 53,116 / 54,926 |
| Verizon đông người | 1.120 | 37,442 / 40,364 / 41,401 / 48,049 |
| Verizon đứng yên tín hiệu tốt | 1.125 | 63,950 / 65,115 / 66,730 / 67,894 |
| Verizon đi bộ | 1.375 | 31,596 / 52,828 / 55,776 / 69,292 |

Ở cửa sổ 100 ms, trace tín hiệu yếu có p10/p50 là 7,504/9,296 Mbps và 14,58% cửa sổ dưới 8 Mbps. Trace lái xe có p10/p50 là 20,608/45,696 Mbps và 4,21% cửa sổ dưới 8 Mbps. Đây là phép đo một liên kết, băng tần và tải nền của từng tệp không được ghi.

B.4. Các biến thể dùng trong phép tính, với $W = D - 0{,}050$ s (độ trễ cố định giả định theo hồ sơ §4.6, §5), $a_k = 8B_k/(C \times 10^6)$ ở $C = 8$ Mbps và $g_k$ theo mô hình giả định ở B2.2 (hồ sơ §5). Biến thể giàu ký hiệu là R để tránh trùng với oracle hindsight H.

| Biến thể | Frame × cạnh | Ước lượng giả định byte JPEG mỗi yêu cầu | Token thị giác | $a_k$ ở 8 Mbps | $g_k$ (giả định) | Độ dư khi chạy một mình, $D = 1$ s |
|---|---:|---:|---:|---:|---:|---:|
| L, thấp | 4 × 224 | 39.730 | 128 | 39,7 ms | 84,8 ms | 825,5 ms |
| S, không gian | 4 × 448 | 118.076 | 512 | 118,1 ms | 161,6 ms | 670,3 ms |
| T, thời gian | 16 × 224 | 158.920 | 512 | 158,9 ms | 161,6 ms | 629,5 ms |
| R, giàu | 16 × 448 | 472.304 | 2.048 | 472,3 ms | 468,8 ms | 8,9 ms |
| Gửi giàu R, giả định giữ 25% token thị giác ở GPU | 16 × 448 | 472.304 | 512 sau cắt ($2.048 \times 0{,}25$) | 472,3 ms | 161,6 ms | 316,1 ms |

Ví dụ tính với $g_R$ là thời gian GPU $g_k$ tại biến thể giàu R: $g_R = 0{,}040 + (96 + 2.048)/5.000 = 0{,}4688$ s. Độ dư khi chạy một mình của L là $950 - 39{,}7 - 84{,}8 = 825{,}5$ ms. Ở 4 Mbps, biến thể giàu R một mình cần $944{,}6 + 468{,}8 + 50 = 1.463{,}4$ ms, vượt deadline 1 s. Ở 8 Mbps với deadline 0,5 s, độ dư của L còn 325,5 ms và của R là −491,1 ms.

B.5. Phép tính tám yêu cầu đến cùng lúc (hồ sơ §5). Tám yêu cầu gồm ba câu hỏi thời gian thực thường, hai câu hỏi thời gian thực cần chi tiết và ba câu hỏi truy ngược. Xác suất đúng mượn từ Bảng 2 của SimpleStream cho 3B, gồm 0,7347/0,7060 (bốn/mười sáu frame) cho thời gian thực và 0,4289/0,4575 cho truy ngược. Mức tăng +0,12 cho câu hỏi chi tiết ở 448², mức tăng 0 cho các trường hợp khác và mức giảm 0,02 khi cắt token ở GPU là giả định. Uplink và GPU đều phục vụ tuần tự và có thể chồng việc giữa các yêu cầu.

- Luật tĩnh L ở 8 Mbps có $\rho_{UL} = 0{,}318/0{,}95 = 0{,}335$ và $\rho_{GPU} = 0{,}678/0{,}95 = 0{,}714$. Kỳ vọng đúng và đúng hạn là $(5 \times 0{,}7347 + 3 \times 0{,}4289)/8 = 62{,}00\%$.
- Bảng biến thể theo lớp tốt nhất khi chạy một mình có $\sum a = 3 \times 0{,}03973 + 2 \times 0{,}118076 + 3 \times 0{,}15892 = 0{,}832102$ s và $\sum g = 3 \times 0{,}0848 + 5 \times 0{,}1616 = 1{,}0624$ s, nên $(\rho_{UL}^{\mathrm{ref}}, \rho_{GPU}^{\mathrm{ref}}) = (0{,}876,\ 1{,}118)$. Chất lượng kỳ vọng khi không có ràng buộc là 66,08% (làm tròn nửa lên từ 66,075%), nên luật tĩnh L mất 4,07 điểm chất lượng trong hỗn hợp giả định.
- Oracle hindsight ở 8 Mbps chọn hai biến thể S và một biến thể T, đạt 65,36%. Chênh lệch là $65{,}36 - 62{,}00 = 3{,}36$ điểm so với luật tĩnh L và $65{,}36 - 60{,}36 = 5{,}00$ điểm so với phân bổ chỉ phía radio cộng EDF.
- Ở 4 Mbps, bảng biến thể tham chiếu có $\rho_{UL}^{\mathrm{ref}} = 1{,}75$, và giảm bằng chứng là đủ. Ở 16 Mbps, tỷ số tương ứng là 0,44, nên GPU có thể là ràng buộc trội.
- Với deadline 0,5 s ở 8 Mbps, luật tĩnh L đạt 29,09% và oracle hindsight đạt 36,74% (làm tròn nửa lên từ 36,735%), mỗi chính sách bốn yêu cầu kịp.

Oracle hindsight trong ví dụ liệt kê mọi tổ hợp lớp và biến thể được nhận, sắp theo luật Johnson cho hai máy để tối thiểu thời điểm xong cuối, nên là bộ tối ưu chính xác cho ví dụ hai máy cùng thời điểm đến và cùng deadline. Ví dụ không có tốc độ kênh khác nhau giữa UE, hiệu ứng batch, yêu cầu đến lệch thời điểm và biên an toàn radio đã tinh chỉnh.

B.6. Độ nhạy của tốc độ prefill trên L4 (giả định, hồ sơ §4.2). Với hiệu suất 12,5–50% của 121 TFLOP/s, tốc độ prefill khoảng 2.520–10.080 token/s cho 3B, 1.080–4.320 token/s cho 7B và 1.890–7.560 token/s cho InternVL 4B. Ở hiệu suất 25%, với bốn frame 448² của Qwen (512 token thị giác), $g$ là 162 ms cho 3B và 321 ms cho 7B. Với bốn ô 448² của InternVL2.5-4B theo đường `max_num=1` (1.024 token thị giác), $g$ là 336 ms. Nếu tải đồng thời chỉ để lại 50% năng lực prefill, ba giá trị này thành 283 ms (3B, 512 token), 603 ms (7B, 512 token) và 633 ms (InternVL 4B, 1.024 token) trước khi tính hàng đợi. Để đối chiếu, bảng TensorRT Edge-LLM của NVIDIA [42] cho Qwen2.5-VL-7B trên Jetson AGX Thor ghi 83,1 ms prefill ở độ dài 2.048 với batch một. Engine, độ chính xác số và phần cứng của bảng này khác L4.

B.7. VLM trên thiết bị (R15-019, Bảng IV). Jetson Orin NX với 3B-AWQ có 352 ± 15 ms tới byte đầu và 5.195 ± 178 ms cho trả lời hoàn chỉnh. Độ dư trung bình ở 1 s là $1.000 - 352 = 648$ ms cho byte đầu và $1.000 - 5.195 = -4.195$ ms cho trả lời hoàn chỉnh.

B.8. Ngân sách Gate 0. $3.600 \times 1{,}5\ \text{s} = 5.400\ \text{s} = 1{,}50$ GPU-giờ. Phần thêm 150 ca BT bốn frame 224² gần nhất kiểu SimpleStream (đưa tổng kế hoạch tuần tự lên 3.750 lượt) ước lượng $150 \times 1{,}5 = 225\ \text{s} \approx 0{,}0625$ GPU-giờ, hạch toán vào khoản dự phòng 2,00 giờ chạy lại và đo đạc hiện có. Cộng $1{,}00 + 1{,}00 + 1{,}00 + 2{,}00 = 5{,}00$ giờ phụ, tổng 6,50 GPU-giờ. $6{,}50 \times 0{,}853624312 \approx 5{,}55$ USD. Trần $8 \times 0{,}853624312 \approx 6{,}83$ USD.

### Phụ lục C. Ba câu hỏi kiểm tra cho tác giả

Tác giả trả lời bằng lời của mình trước khi bản này được xem là đã xác nhận.

1. Trong phép tính trên giấy ở 8 Mbps và deadline 1 s, vì sao phân bổ chỉ phía radio cộng EDF (60,36%) lại thấp hơn luật tĩnh L (62,00%)? Kết quả này nói gì về điều kiện để CoToken có dư địa?
2. Biến thể S (4 frame 448²) và T (16 frame 224²) cùng 512 token thị giác nhưng khác số byte. Vì sao cặp này là phép thử trực tiếp cho tiền đề “hai chi phí”? Trường hợp nào làm tiền đề này sai với InternVL2.5-4B theo đường `max_num=1`?
3. Giả sử Gate 0 cho nghiệm hậu kiểm khả thi $\Delta H_{\mathrm{feas}} = H_{\mathrm{feas}} - B0 = 6$ điểm phần trăm và $Bdec - B0 = 5$ điểm phần trăm ở trung bình chính (tỷ số điểm $5/6 \approx 83{,}33\%$). Theo các luật ba trạng thái đã khóa ở Bảng 7, đề tài làm gì tiếp theo nếu cận dưới khoảng tin cậy 95% ghép cặp của tỷ số thu hồi không thấp hơn 80%, và làm gì nếu khoảng tin cậy đó cắt qua 80% trong trần 8 GPU-giờ? Vì sao không được hạ ngưỡng hay hạ bandwidth để tạo thêm dư địa?

### Phụ lục D. Nguồn gốc

| Mục | Nội dung |
|---|---|
| Người soạn | Bản v1 do Claude (agent con) soạn theo brief `BRIEF.md` (Brief W, 12/12/2026), Codex hoàn thiện phần còn thiếu và mục B4. Bản v2 sửa theo review Gemini và Codex, do Gemini viết theo danh sách sửa của Claude ngày 12/12/2026 (`FIX_LIST.md`, `FIX_COMMON.md`, `G_FIX_BRIEF.md`). |
| Đầu vào | `W_OUTLINE.md`, `RULE_3C.md`, `SELECTION.md`, `CLAUDE_NOTE.md`, `dossier/` (DOSSIER.md, refs.csv, SEARCH_LOG.md, calc/), `ideation/`, `inputs/`, `review/` |
| Hồ sơ bằng chứng | D_A_CoToken, do Codex lập ngày 12/12/2026. Mười bài gần nhất đọc toàn văn phần chính. Chưa có review PDF độc lập bởi agent thứ hai cho hồ sơ này (`dossier/SEARCH_LOG.md`). |
| Khảo sát | 2026-12-11_p3_survey, 211 công trình, 108 bài lõi (`inputs/SURVEY_REPORT.md`) |
| Phép tính | Do Codex chạy trong hồ sơ (`measure_anchors.py`, `escape_options.py`), log kiểm ở `dossier/calc/verification.log`. Thuyết minh chỉ làm thêm các phép trừ, chia và nhân đã ghi “ước lượng”. |
| Người kiểm | Bản v1 được Codex kiểm số liệu, trích dẫn và văn phong (`review/CHECK.md`, 12/12/2026), Gemini phản biện nội dung độc lập (`review/CRITIQUE_gemini.md`, 12/12/2026), và Claude chốt danh sách sửa (`FIX_LIST.md`, 12/12/2026). Bản v2 chờ Codex dựng lại B4 và kiểm tự động, Claude kiểm cuối và tác giả duyệt. |
| Trạng thái | CHƯA XÁC NHẬN. Tác giả chưa duyệt và chưa trả lời Phụ lục C. Chưa chạy GPU cho Gate 0. |
| Ngày | 12/12/2026 |
