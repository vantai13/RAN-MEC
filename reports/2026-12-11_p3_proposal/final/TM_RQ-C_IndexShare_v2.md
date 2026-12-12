# THUYẾT MINH ĐỀ TÀI NGHIÊN CỨU KHOA HỌC SINH VIÊN

Bản AI soạn (Claude, 11–12/12/2026) từ khảo sát 2026-12-11_p3_survey và hồ sơ D_C_IndexShare. CHƯA XÁC NHẬN: tác giả chưa duyệt và chưa trả lời câu hỏi kiểm tra ở Phụ lục C.

Phần còn thiếu và danh mục tài liệu do Codex hoàn thiện ngày 12/12/2026.

Bản v2 sửa theo review Gemini và Codex, do Gemini viết theo danh sách sửa của Claude ngày 12/12/2026.

Trường Đại học Công nghệ Thông tin, Đại học Quốc gia Thành phố Hồ Chí Minh

## A. THÔNG TIN CHUNG

### A1. Tên đề tài

Tiếng Việt: INDEXSHARE: CHIA NGÂN SÁCH UPLINK VÀ GPU GIỮA LẬP CHỈ MỤC SỚM VÀ KÉO MUỘN ĐỂ TRẢ LỜI CÂU HỎI VỀ SỰ KIỆN ĐÃ QUA TRÊN NHIỀU CAMERA CHẠY LIÊN TỤC

Tiếng Anh: INDEXSHARE: SHARING UPLINK AND EDGE GPU BUDGETS BETWEEN EAGER INDEXING AND LAZY PULLS FOR PAST-EVENT VIDEO QUESTION ANSWERING OVER MANY ALWAYS-ON CAMERAS

(tên tạm, chờ tác giả)

### A2. Thời gian thực hiện

9 tháng, từ 01/2027 đến 09/2027 (đề xuất).

### A3. Kinh phí

[điền]. Dự toán tính toán (giờ GPU nhân đơn giá) ở mục B2.5.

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

Nhiều camera hiện chạy liên tục cả ngày. Đó là camera giám sát công trường, camera cố định ở cổng ra vào, kính thông minh hoặc robot tuần tra. Người dùng muốn hỏi bằng ngôn ngữ tự nhiên về những gì camera đã thấy. Mô hình thị giác và ngôn ngữ (vision-language model, VLM) chạy trên máy chủ biên (edge) có thể trả lời các câu hỏi này với độ trễ thấp hơn so với gửi toàn bộ video lên đám mây.

Đề tài phân biệt hai loại câu hỏi. Câu hỏi tức thời (real-time question) cần bằng chứng trong một cửa sổ ngắn ngay trước thời điểm hỏi, ví dụ "người đứng ở cổng đang cầm gì". Câu hỏi về sự kiện đã qua (past-event question), gọi tắt là câu hỏi quá khứ, cần bằng chứng trước thời điểm hỏi và nằm ngoài cửa sổ ngắn đó, ví dụ "chiếc xe tải màu đỏ rời cổng lúc nào". OVO-Bench và AVA-100 đánh giá theo hai giao thức khác nhau. OVO-Bench chấm riêng nhóm truy ngược (backward tracing) và nhóm nhận thức tức thời (real-time perception) trên tiền tố video tại thời điểm hỏi [1]. AVA xây đồ thị tri thức sự kiện cho video đã lưu dài hơn 10 giờ để trả lời câu hỏi quá khứ và đạt 75,8% độ chính xác QA ngoại tuyến trên tập AVA-100 (§7.3, Phụ lục A) [2].

Đề tài xét một cấu hình triển khai cụ thể. $N$ camera gửi dữ liệu qua một uplink dùng chung tới một máy chủ edge có một GPU. GPU làm hai việc cùng lúc. Việc thứ nhất là lập chỉ mục liên tục, tức biến frame thành mô tả văn bản, vector đặc trưng hoặc trạng thái mô hình để tra lại về sau. Việc thứ hai là trả lời câu hỏi tương tác. Hai việc tranh nhau thời gian GPU và bộ nhớ GPU. Frame phục vụ hai việc tranh nhau dung lượng uplink. Mỗi camera giữ video gốc trong một vùng đệm vòng (ring buffer) cục bộ, nên edge có thể kéo lại frame độ phân giải cao khi có câu hỏi.

Yêu cầu về độ trễ có neo trong tài liệu. Yet và cộng sự dùng hai mức ngân sách 0,5 s và 1,0 s cho toàn bộ câu trả lời trên một testbed 5G SA. Bảng IV của họ báo mô hình LLM 3B FP16 đặt ở edge có thời gian trả lời đầy đủ 490 ± 35 ms (trung bình ± độ lệch chuẩn), và chỉ số thời gian tới byte phản hồi thứ nhất là 159 ± 30 ms. Edge của họ là GH200 có chia MIG (§III-E đến §IV, Bảng II và IV, tr. 4 đến 5) [3]. Đề tài giả định hạn chót (deadline) 1 s cho TTFT, tức thời gian từ lúc phát câu hỏi tới token trả lời thứ nhất, áp dụng cho cả hai loại câu hỏi. Đây là giả định của đề tài, chưa phải yêu cầu đo từ người dùng thật. Tách biệt với TTFT, đề tài ghi thêm tỷ lệ hoàn tất đầy đủ và đúng trong 1 s và trong 4 s (tử số là số câu trả lời vừa đầy đủ vừa đúng trước mốc, mẫu số là tổng số câu hỏi đã phát), đồng thời báo riêng tỷ lệ hoàn tất đầy đủ bất kể đúng sai trên cùng mẫu số, vì OVO-Bench đo thời gian phản hồi trung bình khoảng 4 s ở 64 frame cho FlashVStream trên một A100 và Qwen2-VL-7B cùng các đối chứng khác trên bốn A100 (§4, Hình 6) [1].

Uplink di động dao động mạnh. ARMA đo thông lượng uplink 5G MEC thương mại (trung bình ± độ lệch chuẩn) đạt 21,4 ± 19,4 Mbit/s khi đi bộ trong nhà và 116,2 ± 14,5 Mbit/s khi đứng yên ngoài trời (§2, Bảng 1) [4]. Trong phép phát lại E1 của nhóm, 14,7% cửa sổ 100 ms của trace tín hiệu yếu không đủ dung lượng cho 8 Mbit/s (file kết quả `inputs/PRIOR_EVIDENCE.md`, mục E1). Hồ sơ lưu ý rằng thống kê ở cửa sổ 100 ms của E1 không suy ra xác suất trễ hạn chót 1 s (hồ sơ §1).

Chủ đề đang được quan tâm mạnh. Theo phép đếm tiêu đề trên DBLP ở 16 hội nghị và tạp chí lớn, số tên bài về LLM và VLM ở edge tăng từ 7 (2024) lên 23 (2025) và 50 (2026). Nếu chuẩn hóa theo số bản ghi của 12 venue có đủ dữ liệu ba năm, tỷ lệ tăng từ 1,28‰ lên 6,58‰ và 14,79‰. Trong cùng phép đếm, tên bài về phân tích video (video analytics) là 21, 34 rồi 18 (file `inputs/S3_TREND.md`). Đây là số đếm tiêu đề, chưa phải số hệ thống có kết quả đo. Trong bảng khảo sát 108 bài lõi của nhóm, 12 bài thuộc nhóm VLM hoặc LLM xử lý video, và chưa bài nào mô hình ràng buộc chung cả radio lẫn GPU giữa nhiều người dùng (file `inputs/SURVEY_REPORT.md`, mục 4, hạn chế L1).

Vấn đề quan trọng lúc này vì chi phí lập chỉ mục bằng VLM cao hơn nhiều so với chỉ mục CNN trước đây, nhưng mức độ căng thẳng phụ thuộc mạnh vào dạng đầu vào và biểu diễn lưu trữ. Với Qwen2.5-VL ở kích thước 448×448, patch 14 và gộp không gian 2, một ảnh tĩnh tạo $(448/28)^2 = 256$ token thị giác, còn một tensor video ghép cặp (patch thời gian 2 ở 1 frame/s) tạo 128 token mỗi giây nguồn [5]. Hồ sơ ước lượng rằng 16 lượt gọi mỗi giây với mô hình 7B cần khoảng 57,3 TFLOP/s ở mức ảnh tĩnh (47,4% mốc đỉnh tính toán dày 121 TFLOP/s dùng cho một GPU L4) và khoảng 28,7 TFLOP/s ở mức video ghép cặp chỉ riêng cho bước prefill ngôn ngữ, chưa tính bộ mã hóa ảnh, bước giải mã và hiệu suất thực (hồ sơ §4.1 và §4.6). Về bộ nhớ, ước lượng KV thô BF16 của mô hình 7B ở 1 frame/s là 14,68 MB/s mỗi camera cho ảnh tĩnh 256 token và 7,34 MB/s cho video ghép cặp 128 token. Với 16 camera ở mức ảnh tĩnh, một vùng dự trữ KV 6 GiB (giả định) đầy sau 27,4 s (hồ sơ §4.2, ước lượng). Ngược lại, nếu lưu văn bản chú thích thay vì KV thô, Aperture báo chỉ cần 0,74 đến 0,75 MB/giờ cho chú thích và 102 đến 111 MB/giờ cho chỉ mục thị giác trên CG-Bench và Video-MME (§5.5) [6]. Lập chỉ mục mọi thứ ở độ trung thực cao vì vậy chủ yếu chịu áp lực tính toán GPU trên một máy chủ edge. Ngược lại, chỉ kéo video khi có câu hỏi cũng đối mặt giới hạn băng thông khi câu hỏi mơ hồ hoặc đến theo cụm. Kéo rộng 60 ảnh JPEG 45 kB (giả định, tổng 21,6 Mbit) cần ít nhất 36 Mbit/s goodput tầng ứng dụng dành riêng để kịp cửa sổ 600 ms. Kéo chọn lọc 8 ảnh JPEG 45 kB (tổng 2,88 Mbit) ở mức goodput tầng ứng dụng giả định 8 Mbit/s (sau dự trữ 0,384 Mbit/s tức thời) mất 378 ms cho một lượt đơn lẻ nên kịp cửa sổ 600 ms, nhưng hai lượt đồng thời cần 756 ms và vượt cửa sổ ngay cả trước thời gian chờ (hồ sơ §5, ước lượng).

Mục tiêu của đề tài là trả lời đúng và kịp hạn chót các câu hỏi quá khứ trên nhiều camera, không làm câu hỏi tức thời rơi dưới sàn chất lượng, với một GPU edge và một uplink dùng chung. Mục tiêu này khó vì năm lý do.

1. Lệch thang thời gian. Chi phí lập chỉ mục trả theo từng frame, theo giây. Giá trị của nó chỉ hiện ra nếu sau đó vài phút hoặc vài giờ có câu hỏi về đúng thời điểm đó.
2. Khác biệt giữa camera. Mật độ sự kiện và số câu hỏi khác nhau theo camera và theo thời gian. Một mức lập chỉ mục chung cho mọi camera lãng phí ở camera tĩnh và thiếu ở camera bận.
3. Tranh chấp GPU. Lập chỉ mục chạy nền và trả lời câu hỏi chạy trên cùng GPU. Một kernel lập chỉ mục đang chạy thì không ngắt được, nên nó chặn câu hỏi đến sau.
4. Tranh chấp uplink khi kéo. Một sự cố có thể sinh nhiều câu hỏi cùng lúc. Các lượt kéo frame độ phân giải cao khi đó tranh cùng uplink trong cùng cửa sổ hạn chót.
5. Thông tin tách rời. Camera thấy cảnh thay đổi với chi phí thấp. Edge thấy lịch sử câu hỏi và tải GPU. Không bên nào thấy đủ để tự quyết định.

Đề tài không bắt đầu từ giải pháp. Nội dung I đo trước xem năm nguồn khó này có tạo ra khoảng dư thật so với luật đơn giản tốt nhất hay không. Nếu không, đề tài dừng và báo kết quả.

#### B1.2. Tổng quan tình hình nghiên cứu

Phần này chia tài liệu theo bảy nhánh. Mỗi nhánh nêu các công trình quyết định gì, giả định gì, đánh giá thế nào và số chính kèm vị trí trong bài. Mức đọc lấy từ hồ sơ (`dossier/refs.csv`): 11 tài liệu được đọc toàn văn và 22 tài liệu được đọc theo mục.

##### Nhánh 1. Truy vấn hồi cứu trên video đã ghi, dùng chỉ mục rẻ

Focus tinh chỉnh CNN chuyên biệt rẻ lúc nạp rồi dùng CNN tham chiếu kiểm các đại diện chưa chắc chắn lúc truy vấn [7]. Trên 14 luồng 12 giờ ở mục tiêu 95% recall và precision so với CNN tham chiếu, Focus giảm chi phí nạp trung bình 48 lần so với Ingest-heavy và truy vấn nhanh hơn NoScope 125 lần (§6.2), nhưng tự nêu không đánh giá 5% lớp thấp nhất (§6.1, tr. 11).

Boggart xây chỉ mục chuyển động và quỹ đạo trên CPU không phụ thuộc mô hình, rồi lấy mẫu sai số và lan truyền kết quả kiểm chứng lúc truy vấn [8]. So với CNN tham chiếu (Bảng 2), phân loại nhị phân người đạt 92% độ chính xác với 6% giờ GPU của cách chạy toàn bộ frame, khung bao người đạt 91% với 27%, và dựng chỉ mục CPU nhanh hơn chỉ mục GPU của Focus 58% (§6.3).

DIVA giữ video cục bộ ở camera, dựng mốc thưa lúc ghi và tải lên tinh chỉnh qua nhiều lượt lúc truy vấn (§§4 đến 6) [9]. Trên 15 video 48 giờ ở mức 99% số mẫu dương được tìm ra, một phép truy xuất mất khoảng 1.900 s, và bài báo cáo tốc độ nhanh hơn thời gian thực 89 lần (§8.1, tr. 10), đồng thời lưu ý truy vấn khoảng rất ngắn cỡ vài phút có thể kém hiệu quả (§3).

Reducto lọc frame ngay trên camera theo đặc trưng khác biệt giữa các frame cho pipeline phân tích video trực tiếp [10]. Ở mục tiêu độ chính xác 90%, trung vị số frame bị lọc là 51 đến 97% tùy loại truy vấn CNN đã biết trước (§5.1, Hình 10a).

Ba công trình Focus, Boggart và DIVA quyết định phần nào lập chỉ mục sớm và phần nào kiểm lại lúc truy vấn, cùng giả định truy vấn hồi cứu tập đóng trên video đã ghi. Riêng Reducto thuộc nhóm phân tích trực tiếp, lọc frame theo ngưỡng sai khác cho tác vụ CNN cố định. Không công trình nào trong bốn bài xét câu hỏi tương tác có hạn chót khoảng 1 s trong lúc nhiều camera vẫn đang nạp dữ liệu qua một uplink chung.

##### Nhánh 2. VLM cho video dài và phân tích video kiểu agent

AVA chia video thành đoạn theo ngữ nghĩa và cập nhật đồ thị tri thức sự kiện (EKG) lúc nạp, rồi lúc truy vấn dùng truy xuất ba góc nhìn, tìm trên đồ thị và trả lời có kiểm tính nhất quán (§§4 đến 5) [2]. AVA đạt 62,3% trên LVBench, 64,1% trên VideoMME-Long và 75,8% trên AVA-100 (tóm tắt và §7.3). Dựng đồ thị đạt 4,4 fps trên một RTX 4090 khi đầu vào 2 fps (§7.3.5, Hình 11). Trên A100, bước truy xuất mất 0,44 s và bước tìm kiểu agent với Qwen2.5-14B mất 101,5 s (Bảng 2, tr. 13). Đây là thời gian từng giai đoạn, chưa phải TTFT hay cam kết dịch vụ. §8 gọi cách tìm trên đồ thị cố định là "computationally expensive" (tr. 14). AVA giả định frame đã có sẵn ở edge, mỗi video một chỉ mục, và không có uplink camera hay tải câu hỏi cạnh tranh trong thí nghiệm.

ForeSea tìm kiếm trên nhiều camera giám sát với bằng chứng có gắn thời điểm, lọc theo vệt di chuyển, chỉ mục vector và chạy VLM trên đoạn video đã truy xuất (§§3 đến 5) [11]. Bài giải quyết truy xuất trên kho lưu trữ. Câu hỏi tương tác phát ra trong lúc đang nạp chung nằm ngoài thiết lập.

##### Nhánh 3. VLM xử lý luồng video và bộ nhớ trong một luồng

ReKV mã hóa từng khối frame, đẩy KV cache ra RAM hoặc đĩa và truy xuất một số khối cố định theo câu hỏi (§3) [12]. Trên RVS-Ego, LLaVA-OV-7B đạt 63,7% so với 56,2% lấy mẫu đều và 57,3% của Flash-VStream-7B. Phép đo hồ sơ trên một video 1 giờ ở 0,5 fps đầu vào cho 11 fps, 3,3 s từ câu hỏi tới trả lời xong, đỉnh 38 GB GPU và 18,8 GB/giờ KV đẩy ra (Bảng 5, tr. 8). Thiết lập chỉ có một luồng, không có mạng camera.

VideoLLM-online (bản arXiv nâng cấp dùng Llama-3) huấn luyện quyết định nói hay im ở từng frame để mô hình 7B hội thoại trên một luồng video (§§3 đến 4) [13]. Trên một A100, bài đạt hơn 10 fps trên phần lớn video Ego4D (§4.4, Bảng 1d), với TimeDiff 2,32 s và độ trôi chảy 42,6% so với 2,52 s và 37,7% của hội thoại theo từng frame (Bảng 1a).

Một nhóm công trình giới hạn bộ nhớ trong một luồng. Flash-VStream bản 2024 giới hạn bộ nhớ STAR ở 681 token (§4.1) [14]. Flash-VStream bản ICCV 2025 chạy song song nạp và trả lời [15]. StreamMem nén KV mà không biết câu hỏi tương lai [16]. LiveVLM truy xuất KV theo luồng [17]. StreamingVLM giữ trạng thái có giới hạn [18]. Dispider tách cảm nhận, quyết định và phản hồi [19]. Memryoshka chọn độ chính xác số học thích ứng và đọc theo câu hỏi trong một bộ nhớ đóng gói (§§3 đến 5) [20]. Các cơ chế này giúp đạt độ trễ tương tác, nhưng một ngân sách bộ nhớ trong một luồng không quyết định được nên tải frame của camera nào lên.

SimpleStream chỉ đưa 2, 4 hoặc 8 frame gần nhất ở 1 fps vào VLM, không có bộ nhớ riêng [21]. Với Qwen3-VL-8B và 4 frame, hệ đạt 67,7% trên OVO-Bench và 80,59% trên StreamingBench. Với 8 frame, điểm truy ngược là 54,9%, so với 52,0% của StreamForest và 49,4% của HERMES (Bảng 1 đến 2, §4.2). Biến thể Qwen2.5-VL-7B với 4 frame có TTFT 35 ms ở 16 frame và 33 ms ở 64 frame (Bảng 3, tr. 6). Kết quả 54,9% xác lập độ chính xác trên benchmark khi không giữ frame nào ngoài cửa sổ gần. Giả thuyết của hồ sơ là một phần câu hỏi truy ngược có thể trả lời được từ bằng chứng hiện tại, tri thức sẵn có của mô hình hoặc đoán (hồ sơ §2.3). Để kiểm giả thuyết này, cần các phép đối chứng tách biệt gồm chỉ cửa sổ gần, chỉ câu hỏi (không video) và hoán đổi lịch sử.

##### Nhánh 4. Benchmark cho video trực tuyến và video dài

OVO-Bench cố định đoạn video nhìn thấy được tại thời điểm hỏi [1]. Nhóm truy ngược gồm trí nhớ theo giai đoạn, nhận diện chuỗi hành động và phát hiện ảo giác (§3.1.1). Bảng 1 báo 63,00% cho Gemini 1.5 Pro ở 1 fps và 92,81% cho người. Phụ lục §9 thừa nhận ràng buộc gán nhãn "hinder diversity and can cause potential bias" (tr. 14).

StreamingBench có 900 video, ba nhóm và 18 tác vụ [22]. Gemini 1.5 Pro đạt 67,07%, LLaVA-OneVision đạt 56,36%, và mẫu người đạt 91,66% (§4.2). §5 kết luận mô hình tốt nhất "falls significantly short of human-level performance" (tr. 11).

AVA-100 có 120 câu hỏi trên 99,2 giờ video, tức 1,21 câu hỏi có nhãn mỗi giờ video, với 7 đến 22 câu mỗi video (AVA, Phụ lục A, Bảng 5) [2]. Cả ba benchmark cố định video và thời điểm nhãn. Không benchmark nào có radio hay GPU dùng chung.

##### Nhánh 5. Chỉ mục ở thiết bị và kéo bằng chứng có chọn lọc cho VLM

Aperture là đối thủ trực tiếp nhất về mặt cơ chế [6]. Một Jetson AGX Orin nạp từng phiên ghi theo thời gian thực, kết nối tới Qwen3.5-27B trên đám mây qua đường truyền định dạng 14 Mbit/s lên, 113 Mbit/s xuống và RTT 24 ms (§4, §5.1). Aperture quyết định có chú thích một đoạn lúc nạp hay không, và lúc truy vấn có leo thang từ văn bản lên điểm ảnh cùng số frame tải lên theo ngân sách còn lại hay không (§§3.2 đến 3.5). Ở ngân sách 4,5 s cho câu trả lời đầy đủ ở dịch vụ đám mây trên một phiên thiết bị, độ chính xác tăng 3,2 và 3,1 điểm phần trăm còn uplink trung bình mỗi truy vấn giảm 44% và 64% so với FrameFetch trên CG-Bench và Video-MME (tóm tắt, §§4 đến 5.2, Hình 8). Do mọi câu hỏi đều phát sau khi phát lại xong video (§5.1, tr. 9), thí nghiệm không đặt một GPU edge dùng chung vào cảnh vừa nạp liên tục vừa trả lời câu hỏi tức thời.

Venus (bản arXiv v2) phân đoạn cảnh và gom cụm ngay trên Jetson AGX Orin với đường truyền cố định 100 Mbit/s, giữ bộ nhớ khung hình phân cấp và chọn frame đa dạng theo từng câu hỏi gửi lên đám mây (§§III đến V) [23]. UniOVA chia bước mã hóa ảnh theo vùng quan tâm và truy xuất theo câu hỏi giữa camera, Jetson và A100, giảm 37,1% đến 95,8% chi phí truyền so với LongVA với độ trễ đầu cuối 3,67 đến 8,18 s tùy băng thông [24]. Trong các mục đã kiểm của UniOVA, chưa thấy thí nghiệm tranh chấp nhiều camera. QuickGrasp tăng tốc token hóa video và chọn xử lý cục bộ hay ở edge cho từng truy vấn [25]. Storing Less, Finding More so lọc theo độ tương tự trên luồng với lấy mẫu đều, ngẫu nhiên và chọn ngoại tuyến ở cùng mật độ lưu trữ, báo Hit@5 cho truy xuất frame trên camera biên (§§2 đến 4) [26]. Hit@5 chỉ đo truy xuất, chưa đo câu trả lời đúng kịp hạn khi nhiều camera cạnh tranh.

##### Nhánh 6. Chia GPU giữa nạp và trả lời, và phục vụ mô hình đa phương thức

StreamAhead là đối thủ trực tiếp nhất về phía GPU [27]. Bộ lập lịch chia luồng thành các đoạn mã hóa độc lập, quyết định mức tính trước từ frame thô kèm khóa truy xuất qua đặc trưng ảnh tới KV dùng lại được, đặt biểu diễn ở RAM hoặc GPU và ưu tiên việc của câu hỏi tại ranh giới kernel (§§III đến VI). Trên một RTX 6000 Ada 48 GiB với một luồng đầu vào, hệ đạt TTFT trung bình 273,1 ms ở 8 fps (so với 771,3 ms của ReKV và 678,7 ms của StreamingVLM, Bảng IV), TTFT p95 330 ms ở 30 fps (so với 1.283 ms khi chỉ làm phần bắt buộc, Bảng V), cùng 76,9% nhận thức và 53,5% truy ngược với Qwen3-VL-8B (Bảng I). Mức thông lượng 30 fps với TTFT p95 330 ms cho thấy StreamAhead đã rất gần bài toán về phía lập lịch một GPU cho một luồng, dù không suy trực tiếp sang nhiều luồng trên L4 (hồ sơ §2.10 và §4.6). Phần khác biệt của IndexShare nằm ở phối hợp ngân sách uplink dùng chung và phân bổ giữa nhiều camera có mật độ sự kiện cùng nhu cầu hỏi khác nhau.

CrossInfer quản lý ngữ cảnh video có phiên bản để CPU, GPU và NPU chồng lấp nạp và trả lời, đạt thông lượng cao hơn 19,6% so với engine đơn tốt nhất có dùng lại ngữ cảnh trên hai luồng RK3588 [28]. Remembrall chia thời gian GPU giữa huấn luyện lại và suy luận CNN trực tiếp trên Jetson Nano (§§4 đến 5) [29]. ModServe tách tài nguyên theo phương thức và giai đoạn [30]. HorizonServe phối hợp lập lịch yêu cầu với chia sẻ GPU theo SLO [31]. Trong các mục đã kiểm của nhánh này, chưa thấy công trình nào quyết định phần uplink cho bằng chứng quá khứ của nhiều camera.

##### Nhánh 7. Điều phối radio và GPU cho phân tích video trực tiếp

ARMA chia ngân sách trễ giữa RAN và edge cho phân tích video CNN trực tiếp với 4 UE qua sóng thật (§8.2.1) và để phần mở rộng mô hình trễ cho VLM cho công trình sau (§9.1, tr. 12) [4]. Yet và cộng sự đánh giá suy luận LLM phân tán trên testbed 5G SA dùng GH200 chia MIG, phát lại yêu cầu ở nhịp 0,5 s với tới 20 tiến trình song song (hồ sơ §1, đọc §§III-E đến IV, Bảng II và IV) [3]. Ngoài độ trễ toàn câu và mốc tới byte đầu, bài còn đo các chỉ số hệ thống như RTT và công suất, nhưng trong các mục đã kiểm chưa thấy chấm độ chính xác QA. Artic thích nghi truyền khung hình thời gian thực cho trợ lý video dùng MLLM [32]. Bằng chứng quá khứ chưa thấy trong các mục đã kiểm của nhánh này.

##### Bảng so sánh các công trình gần nhất

Bảng dưới đây so các công trình gần nhất theo tiêu chí của câu hỏi nghiên cứu. "Có" nghĩa là công trình quyết định hoặc đo đúng tiêu chí đó trong thí nghiệm. "Một phần" nghĩa là chỉ trong một luồng, một thiết bị hoặc chỉ lúc truy vấn. Bốn cột tiêu chí đầu lấy từ bảng so sánh và mô tả thiết lập của hồ sơ (§2 và §3). Hai cột cuối là tổng hợp của bản thảo dựa trên hồ sơ.

| Công trình | Quyết định uplink | Quyết định GPU | Đo chất lượng câu trả lời | Nạp và trả lời tranh cùng GPU | Nhiều camera chung tài nguyên | Câu hỏi quá khứ phát ra trong lúc đang nạp |
|---|---|---|---|---|---|---|
| AVA [2] | Không | Một phần (nạp và truy xuất cục bộ) | Có | Không | Không | Không |
| ReKV [12] | Không | Một phần (đặt KV, truy xuất) | Có | Không | Không | Một phần (một luồng) |
| SimpleStream [21] | Không | Một phần (cửa sổ cố định) | Có | Không | Không | Một phần (không giữ lịch sử) |
| VideoLLM-online [13] | Không | Một phần (nói hay im) | Một phần (độ trôi chảy, thời điểm) | Không | Không | Một phần (một luồng) |
| OVO-Bench [1] | Không | Không | Có | Không | Không | Có (nhãn thời điểm) |
| Focus [7] | Không | Một phần (kiểm bằng CNN) | Có (so CNN tham chiếu) | Không | Không | Không |
| Boggart [8] | Không | Một phần (frame đại diện) | Có (so CNN tham chiếu) | Không | Không | Không |
| DIVA [9] | Một phần (thứ tự tải khi truy vấn) | Một phần | Có | Không | Không | Không |
| Aperture [6] | Một phần (số frame lúc truy vấn) | Một phần (nhịp chú thích và leo thang từ văn bản lên điểm ảnh ở thiết bị) | Có | Không | Không | Không |
| Venus [23] | Một phần (chọn frame gửi đám mây khi hỏi, đường truyền cố định 100 Mbit/s) | Một phần (phân đoạn, gom cụm và bộ nhớ phân cấp trên thiết bị) | Có | Không | Không | Chưa kiểm (đọc §§III đến V) |
| UniOVA [24] | Một phần (mã hóa theo vùng quan tâm và truy xuất theo câu hỏi) | Một phần (chia mã hóa và truy xuất giữa edge và đám mây) | Có | Không | Không (chưa thấy trong mục đã kiểm) | Chưa kiểm (trễ đầu cuối 3,67 đến 8,18 s) |
| Storing Less [26] | Không (lọc lưu trữ trên camera biên) | Một phần (lọc theo độ tương tự trên luồng) | Một phần (chỉ đo Hit@5 truy xuất) | Không | Không | Không |
| StreamAhead [27] | Không | Có | Có | Có (một luồng) | Không | Một phần (một luồng) |
| CrossInfer [28] | Không | Có | Chưa kiểm | Có (hai luồng, một SoC) | Một phần | Chưa kiểm |
| IndexShare (ours, dự kiến) | Có | Có | Có | Có | Có | Có |

Không dòng nào trong các công trình đã kiểm có "Có" ở cả sáu cột. Dòng IndexShare là thiết kế dự kiến, chưa có kết quả đo. Phụ lục A cho bảng chi tiết hơn, gồm giả định mà đề tài bỏ đi ở từng bài.

#### B1.3. Khoảng trống và phạm vi phát biểu

Bảng khảo sát của nhóm có 211 công trình và nguồn. 108 bài thuộc bài toán lõi, tức các bài có cột ứng dụng C1 khác `na` và `nr`. Bản thảo đếm lại trực tiếp trên `inputs/merged.csv` và ra cùng mẫu số 108 như báo cáo khảo sát. Bảng sau dùng mẫu số này.

| Tiêu chí (cột trong bảng khảo sát) | Số đếm | Cách đọc |
|---|---|---|
| Ứng dụng là VLM hoặc LLM xử lý video (C1) | 12/108 | Nhánh VLM còn mỏng trong mẫu |
| Trong 12 bài đó, có ràng buộc chung radio và compute giữa người dùng (C6) | 0/12 | Hạn chế L1 của báo cáo khảo sát |
| Mô hình bộ nhớ hoặc KV cache như một tài nguyên (C4 có `memory-KV`) | 7/108 | Gồm AVA, ModServe, Gemel và bốn bài phục vụ LLM |
| Trong 7 bài đó, cùng mô hình uplink radio (C4 có `UL-radio`) | 0/7 | Bộ nhớ và uplink chưa được xét cùng nhau |
| Quyết định cấu hình, lập lịch uplink trong RAN, chia băng thông hoặc nhận và bỏ yêu cầu, cùng với `memory-KV` (C3 × C4) | 0 ở mỗi ô | Bảng ô thưa của review R15 |
| Quyết định lọc hoặc chọn frame (C3 có `frame-filter`) | 26/108 | Nhánh A và G của khảo sát |
| Trong 26 bài đó, có ràng buộc chung radio và compute (C6) | 0/26 | Lọc frame chưa gắn với tranh chấp hai tài nguyên |
| So với EDF hoặc bỏ job quá hạn (C15) | 3/108 | Hạn chế L8, rủi ro cho mọi hướng |
| Báo oracle hoặc cận trên (C16) | 17/108 | Đa số bài không cho biết khoảng dư còn lại |

Số đếm chỉ mô tả các nguồn đã kiểm. Báo cáo khảo sát ghi nhánh VLM chưa bão hòa, vì review R15 vẫn tìm thêm được bài (file `inputs/SURVEY_REPORT.md`, mục 9). Ô trống vì vậy có nghĩa là chưa thấy trong nguồn đã kiểm.

Hồ sơ tìm thêm công trình 2025 đến 2026 ngày 12/12/2026 bằng 24 truy vấn học thuật (S01 đến S24) và 48 bước tra cứu trực tiếp (W01 đến W48). 11 truy vấn không trả bản ghi nào vì lỗi công cụ, gồm HTTP 429 của Semantic Scholar, phản hồi rỗng của dblp và CAPTCHA của Google Scholar. 13 truy vấn còn lại sàng 112 bản ghi, có lặp giữa các truy vấn. Truy vấn S24 tìm đúng giao điểm "phân bổ chung uplink và GPU cho nhiều camera, câu hỏi video quá khứ" và trả về 10 bản ghi lệch chủ đề (file `dossier/SEARCH_LOG.md`). Phân rã gần nhất là Aperture cộng StreamAhead. Aperture biến bằng chứng cục bộ rẻ và kéo có chọn lọc lúc truy vấn thành một phương án trực tiếp thay cho nạp ở edge. StreamAhead biến việc chia lịch nạp và trả lời trên một GPU, kèm tính trước thích ứng, thành kỹ thuật đã có cho một luồng (hồ sơ §3).

Các bài gần nhất tự ghi phạm vi của mình như sau.

- Aperture: "Every query is posed after the replay of its video" (§5.1, tr. 9) [6].
- StreamAhead: "Offline profiles also assume a stable workload" (§VIII, tr. 10) [27].
- ReKV: "our method retrieves a fixed number of frames" (Phụ lục C, tr. 16) [12].
- AVA gọi cách tìm cố định trên đồ thị là "computationally expensive" (§8, tr. 14) [2].

Đề tài bỏ ba giả định của các bài gần nhất. Thứ nhất, Aperture cho mỗi lượt phát lại một phiên thiết bị có GPU/NPU mạnh và chỉ phát câu hỏi sau khi phát lại xong. IndexShare khóa phạm vi vào camera IP không có NPU và kính công suất thấp, với câu hỏi đến trong lúc mọi camera vẫn đang nạp lên một GPU edge và một uplink dùng chung. Với lớp thiết bị có NPU chạy được Aperture, Aperture là đối chứng chính. Thứ hai, StreamAhead đạt TTFT p95 330 ms ở 30 fps trên một RTX 6000 Ada nhưng chỉ xét một luồng đầu vào, không phân bổ uplink và dùng hồ sơ đo ngoại tuyến cho tải ổn định (hồ sơ §2.10). Đóng góp của IndexShare vì vậy nằm ở phối hợp ngân sách uplink dùng chung và phân bổ giữa nhiều camera có mật độ sự kiện cùng tải câu hỏi khác nhau. Thứ ba, AVA xây một đồ thị tri thức sự kiện riêng cho từng video đã lưu sẵn ở edge và thực hiện tìm kiếm trên đồ thị, còn ReKV chạy trên một luồng video đã tách sẵn và truy xuất một số khối cố định theo câu hỏi. Cả hai đều không mô hình uplink từ nhiều camera, trong khi IndexShare coi việc tải frame nào lên, khi nào và ở độ phân giải nào là biến quyết định.

Định vị của đề tài như sau. Với từng thành phần, mức định vị là GẦN: chỉ mục rẻ, kéo có chọn lọc, chia GPU giữa nạp và trả lời, bộ nhớ có giới hạn đều đã có trong các công trình kể trên. Với giao điểm của bốn điều kiện, gồm uplink chung, GPU edge chung, nhiều camera không NPU và hai loại câu hỏi có hạn chót, mức định vị là CHƯA THẤY trong các nguồn đã kiểm (tính đến 12/12/2026). Kết luận này bị giới hạn bởi độ phủ của lượt tìm nêu trên và bởi các thí nghiệm mà các bài tự báo. Đề tài không phát biểu về một kiến trúc bộ nhớ, một mô hình VLM hay một chỉ mục rẻ hơn. Đóng góp dự kiến nằm ở cách chia hai ngân sách giữa lập chỉ mục sớm và kéo muộn theo camera và theo thời gian, và ở phép đo cho biết khi nào việc chia này có ích.

#### B1.4. Câu hỏi nghiên cứu

Ký hiệu dùng trong các câu hỏi được định nghĩa trước. $N$ là số camera, đánh chỉ số $n = 1, \dots, N$. Lập chỉ mục sớm (eager indexing) là gửi ảnh nhỏ (payload đã mã hóa từ frame độ phân giải thấp) hoặc vector đặc trưng từ camera lên xử lý trên edge ngay khi frame đến, trước khi biết câu hỏi. Kéo muộn (lazy pull) là tải frame độ phân giải cao từ vùng đệm vòng của camera sau khi câu hỏi đến. $f_n$ là tốc độ lập chỉ mục sớm của camera $n$, tính bằng frame/s. $D = 1$ s là hạn chót TTFT giả định (hồ sơ §1). Tỷ lệ đúng kịp hạn (correct-on-time rate) của câu hỏi quá khứ, ký hiệu $R^{\mathrm{qk}}$, là số câu trả lời vừa đúng vừa có TTFT $\le D$ chia cho tổng số câu hỏi quá khứ đã phát, kể cả câu bị bỏ hoặc không được trả lời. $R^{\mathrm{tt}}$ định nghĩa tương tự cho câu hỏi tức thời. $A^{\mathrm{tt}}_{\mathrm{solo}}$ và $A^{\mathrm{qk}}_{\mathrm{solo}}$ lần lượt là độ chính xác của câu hỏi tức thời và câu hỏi quá khứ khi chạy một mình với đủ bằng chứng nhân quả. Sàn chất lượng của câu hỏi tức thời là $R^{\mathrm{tt}} \ge \beta A^{\mathrm{tt}}_{\mathrm{solo}}$ với $\beta = 0{,}9$ (giả định của hồ sơ §1, dùng làm ràng buộc cứng trong thiết kế chính và đánh giá). Sàn minh họa của câu hỏi quá khứ là $R^{\mathrm{qk}} \ge \beta A^{\mathrm{qk}}_{\mathrm{solo}}$ (hồ sơ §1), dùng cho phép kiểm dừng nhóm lối thoát ở Gate 0 và làm mốc báo cáo trong Nội dung V, trong khi bài toán tối ưu chính trực tiếp cực đại hóa $R^{\mathrm{qk}}$. Oracle biết trước câu hỏi (future-question oracle) là chính sách hậu kiểm khả thi biết trước mọi câu hỏi sẽ đến và khoảng bằng chứng đã kiểm tay, nhưng chịu cùng ràng buộc GPU, uplink, vùng đệm và thứ tự đến nhân quả của frame như mọi chính sách khác.

Câu hỏi chính. Khi $N$ camera chạy liên tục dùng chung một uplink và một GPU edge, và GPU vừa lập chỉ mục liên tục vừa trả lời câu hỏi tương tác, việc chia ngân sách uplink và GPU giữa lập chỉ mục sớm độ phân giải thấp và kéo muộn độ phân giải cao theo từng camera và theo thời gian, trước khi biết câu hỏi nào sẽ đến, có nâng $R^{\mathrm{qk}}$ so với luật đơn giản mạnh nhất đã tinh chỉnh ở cùng ngân sách, trong khi vẫn giữ $R^{\mathrm{tt}} \ge \beta A^{\mathrm{tt}}_{\mathrm{solo}}$ hay không?

RQ1 (khoảng dư và điểm bão hòa). Ở cùng ngân sách GPU, lập chỉ mục đều kèm EDF đã tinh chỉnh cách oracle biết trước câu hỏi bao nhiêu điểm phần trăm về độ chính xác câu hỏi quá khứ và về $R^{\mathrm{qk}}$? Đối chứng gồm lập chỉ mục đều kèm EDF, bộ chỉ mục rẻ kèm VLM lúc truy vấn, lọc theo thay đổi độc lập, và kéo muộn thuần ghép làn tức thời. Điều kiện gồm quy mô giả định $N \in \{4, 8, 16, 32\}$ camera trên một GPU L4, goodput tầng ứng dụng giả định 2, 8 và 24 Mbit/s cùng một trace tín hiệu yếu (hồ sơ §1), và năm bậc độ khó ở Nội dung I. RQ1 cũng đo $N$ nhỏ nhất làm hàng đợi lập chỉ mục tăng liên tục.

RQ2 (tín hiệu dự báo). Một tín hiệu nhân quả gồm điểm thay đổi cảnh tính rẻ tại camera và lịch sử câu hỏi đã thấy có dự báo được cặp (camera, thời điểm) sẽ bị hỏi tốt hơn phân bổ đều không? Đại lượng đo là recall của khoảng bằng chứng đã kiểm tay ở cùng số frame được lập chỉ mục, so với phân bổ đều và với oracle. Điều kiện gồm ba kịch bản đến của câu hỏi: phẳng, gieo theo số nhãn của benchmark, và theo cụm hai đến bốn câu cùng lúc.

RQ3 (hệ thống). IndexShare của chúng tôi có nâng $R^{\mathrm{qk}}$ so với đối chứng mạnh nhất ở cùng ngân sách GPU và uplink, trong ít nhất hai chế độ tải và đường truyền, trong khi giữ sàn của câu hỏi tức thời và có chi phí điều khiển đo được không? Đại lượng đo là chênh lệch $R^{\mathrm{qk}}$ ghép cặp, với khoảng tin cậy 95% bootstrap theo cụm video.

#### B1.5. Kết quả sơ bộ và quá trình hình thành hướng

Hướng nghiên cứu hình thành qua ba bước. Mọi số trong mục này là kết quả khảo sát, phép đo cũ của nhóm hoặc tính toán trên giấy của hồ sơ. Đề tài chưa chạy thí nghiệm nào trên GPU cho câu hỏi này.

Bước thứ nhất là khảo sát 2026-12-11_p3_survey. Ba lane Codex, một lane Gemini độc lập và một review độc lập R15 cùng mã hóa 211 công trình theo một bảng tiêu chí chung, trong đó có 108 bài lõi. Khảo sát chỉ ra ba hạn chế liên quan trực tiếp. L1 là chưa có bài nào kết hợp VLM với tranh chấp cả uplink lẫn GPU giữa nhiều người dùng (0/12). L2 là các hệ thống radio và compute giả định GPU riêng và thời gian suy luận cố định. L8 là chỉ 3/108 bài so với EDF hoặc bỏ job quá hạn (file `inputs/SURVEY_REPORT.md`, mục 4).

Bước thứ hai là đối chiếu với bằng chứng cũ của nhóm (file `inputs/PRIOR_EVIDENCE.md`). Trong E1, khi chỉ đếm frame trễ hạn, một luật tĩnh hạ bitrate xuống 2 Mbit/s kèm bỏ frame cũ ngang hoặc tốt hơn mọi bộ điều khiển thích nghi đã thử, ví dụ 2,01% so với 2,68% trên trace tín hiệu yếu. Trong E2, bất kỳ một luật đơn giản nào trong năm luật (bỏ frame cũ, bỏ job quá hạn, EDF, ưu tiên tĩnh, xoay vòng theo UE) gỡ 89 đến 93% thiệt hại chéo giữa người dùng trên một GPU. Trong E4, ở lại edge nguồn và chuyển tiếp token đạt SLO ở 21.600/21.600 trường hợp. Bài học E5 là khoảng dư cần một trong các nguồn sau: khác biệt giữa người dùng hoặc yêu cầu, tranh chấp trên trạng thái dùng chung, thông tin bị che, hoặc lệch thang thời gian. Làm tham số khắc nghiệt hơn mà không có nguồn thì không được chấp nhận. Chất lượng tác vụ là chiều mà các luật hạn chót đơn giản hy sinh và chưa được đo. Vì luật đơn giản đã gỡ phần lớn frame trễ khi chỉ đếm hạn chót, câu hỏi này nhắm các nguồn khó khác. Thước đo chính là câu trả lời vừa đúng vừa kịp hạn. Nguồn khó gồm lệch thang thời gian giữa lập chỉ mục và câu hỏi, khác biệt giữa camera, tranh chấp trạng thái GPU và thông tin tách rời giữa camera và edge.

Bước thứ ba là chọn hướng từ ba đề xuất độc lập. Codex, một phiên Claude con và Gemini nhận cùng brief và cùng đầu vào, làm trong ba workspace riêng (file `SELECTION.md`). Phiên Claude con xếp IndexShare thứ nhất với 21/25 điểm. Codex có phần câu hỏi truy ngược trong đề xuất thứ nhất của nó. Lý do chọn chính là luật đơn giản mạnh nhất cho câu hỏi tức thời, SimpleStream, có giới hạn cấu trúc vì không giữ bằng chứng nào ngoài cửa sổ gần. Lập luận rằng khoảng dư không đến từ tham số khắc nghiệt chỉ áp dụng khi so với nhánh không có lịch sử này. Ngược lại, khoảng dư so với bộ chỉ mục rẻ (79% so với sàn minh họa 76,5%) và hướng chỉ mục cục bộ kiểu Aperture vẫn phụ thuộc vào các tham số giả định của hồ sơ (như tải GPU $\rho = 1{,}40$ và độ lệch giả định 75% câu hỏi vào nhóm camera bận), nên phải kiểm trực tiếp ở Gate 0. Rủi ro chính mà cả quá trình chọn ghi nhận là câu hỏi trong benchmark có thể không lệch theo camera và thời gian như ngoài thực tế.

Hồ sơ đã phân tích các tệp nhãn công khai (hồ sơ §4.3). Tệp `ovo_bench_new.json` của OVO-Bench có 1.640 dòng, trong đó 631 câu truy ngược trên 275 đường dẫn video phân biệt. 55 đường dẫn có nhiều nhãn nhất, tức 20% số đường dẫn, chứa 343/631 = 54,4% số câu truy ngược. Thời điểm phát câu hỏi của ba tác vụ EPM, ASI, HLD có trung vị 193, 96 và 258,5 s, và tối đa 1.198, 588 và 1.136 s tính từ đầu đoạn video. Các dòng truy ngược không có trường thời điểm của bằng chứng. StreamingBench có 2.500 câu nhận thức tức thời trên 500 ID video trong tệp CSV (5 câu mỗi ID video), gồm 407 câu gắn nhãn Prior và 2.093 câu gắn nhãn Concurrent, phát ở thời điểm 1 đến 1.440 s với trung vị 240 s. Hai đơn vị đường dẫn video và ID video chỉ đo mức tập trung của nhãn trong tệp benchmark, chưa phải số camera hay số video gốc xác nhận độc lập. Độ lệch thật của nhu cầu ngoài triển khai và khoảng cách thật giữa lúc hỏi và lúc xảy ra sự kiện vẫn là giả định cho tới khi được gán nhãn hoặc đo riêng.

Tính toán trên giấy về các lối thoát (hồ sơ §5, toàn bộ bảng tải GPU, uplink và mô hình chất lượng ở Phụ lục B) chỉ ra ranh giới giữa vùng bài toán có thể tồn tại và vùng biến mất. Ở điểm giả định 16 camera, 1 frame/s, mô hình 7B ($\rho = 1{,}40$), lập chỉ mục đều kèm EDF ở tải mục tiêu 0,8 chỉ phủ một nửa sự kiện, lọc theo thay đổi chỉ có lợi khi câu hỏi lệch về nhóm camera bận, còn bộ chỉ mục rẻ đạt trên sàn minh họa nếu bằng chứng đã ở edge và kịp hạn. Ở goodput tầng ứng dụng giả định 8 Mbit/s, kéo muộn 8 ảnh kịp cửa sổ 600 ms khi đơn lẻ nhưng quá hạn khi hai câu đến cùng lúc. Mọi con số này đều tính trên giả định có nhãn, chưa phải phép đo, và được đo lại trên GPU thật ở Nội dung I.

### B2. Mục tiêu, nội dung và kế hoạch thực hiện

#### B2.1. Mục tiêu

Đề tài có bốn mục tiêu đo được. Mục tiêu MT1 là điều kiện để làm ba mục tiêu sau.

1. MT1 (Gate 0, RQ1). Trong ba tuần đầu, đo khoảng dư giữa luật đơn giản mạnh nhất và oracle biết trước câu hỏi cho câu hỏi quá khứ, đo điểm bão hòa của một GPU L4 khi lập chỉ mục liên tục, và đo khả năng của kéo muộn thuần trên đường truyền tín hiệu yếu. Sản phẩm là báo cáo Gate 0 với giá trị của ba ngưỡng dừng viết trước và quyết định đi tiếp hoặc dừng.
2. MT2 (RQ2). Đo độ lệch của câu hỏi theo camera và theo thời gian, đo khả năng dự báo của tín hiệu nhân quả, và xác định vùng mà kéo muộn không kịp hạn chót theo goodput tầng ứng dụng, số câu hỏi đồng thời và tầm của vùng đệm vòng.
3. MT3 (RQ3). Thiết kế và hiện thực IndexShare với ba thành phần, chạy trên một GPU L4 với uplink phát lại, và đo chi phí điều khiển (thời gian CPU mỗi cửa sổ quyết định, byte tín hiệu điều khiển mỗi camera mỗi phút).
4. MT4 (RQ3). Đánh giá IndexShare theo thang đối chứng ở ít nhất hai chế độ, với ablation từng thành phần, phân tích độ nhạy và chi phí cho câu hỏi tức thời. Công bố mã, cấu hình và nhật ký đủ để chấm lại.

#### B2.2. Đối tượng và phạm vi

Đối tượng nghiên cứu là dịch vụ hỏi đáp video tương tác trên nhiều camera chạy liên tục, với một uplink dùng chung và một GPU edge dùng chung. Phạm vi gồm hai loại câu hỏi đã định nghĩa ở B1.4 và một lớp mô hình VLM cỡ 3B đến 7B bản AWQ dự kiến chạy được trên một GPU L4 24 GB. Đề tài khóa phạm vi thiết bị mục tiêu vào các camera IP không có NPU và kính thông minh công suất thấp, không chạy được chú thích VLM cục bộ. Với lớp thiết bị có NPU hoặc SoC mạnh đủ chạy Aperture (như Jetson AGX Orin [6]), chỉ mục cục bộ kiểu Aperture là đối chứng chính cần so trực tiếp.

Bảng sau nêu ai sở hữu gì và đề tài được thay đổi phần nào.

| Thành phần | Chủ sở hữu | Đề tài thay đổi | Đề tài giữ nguyên |
|---|---|---|---|
| Camera hoặc thiết bị đeo | Chủ camera | Ứng dụng lớp trên: vùng đệm vòng, bộ chấm thay đổi cảnh, mã hóa ảnh nhỏ hoặc trích vector rẻ | Firmware, bộ mã hóa video phần cứng, hệ điều hành |
| Mạng truy nhập vô tuyến (RAN) | Nhà mạng | Không thay đổi | Bộ lập lịch của vendor, cấu hình cell, giao diện chuẩn |
| Máy chủ edge và GPU | Nhà vận hành edge | Bộ phân bổ chỉ mục, bộ kéo muộn, hàng đợi GPU | Trọng số VLM, runtime phục vụ (vLLM) ngoài phần cấu hình |
| Người dùng | Người hỏi | Không thay đổi | Nội dung và thời điểm câu hỏi |

Đề tài không đọc và không ghi tín hiệu RAN chuẩn. Hướng dùng báo cáo trạng thái trễ (Delay Status Report, DSR) và PDU set đã bị loại ở bước chọn bài toán, vì hai agent độc lập cùng chỉ ra một lối thoát rẻ: ứng dụng gắn thời điểm chụp, báo trước kích thước frame rồi dùng EDF (file `SELECTION.md`). IndexShare quyết định ở lớp ứng dụng frame nào được gửi, nên chỉ cần goodput tầng ứng dụng đo được ở lớp ứng dụng. Nếu triển khai sau này có tín hiệu RAN, đó là phần mở rộng tùy chọn.

Thang thời gian có bốn mức. Frame đến bộ lập chỉ mục ở 1 frame/s mỗi camera (giả định của hồ sơ). Bộ phân bổ quyết định theo từng cửa sổ $\Delta$, là tham số thiết kế do đề tài đặt (giả định thiết kế, khởi điểm $\Delta = 1$ s để bám thang giây của hạn chót và dao động uplink, chọn cuối cùng trên tập phát triển cùng cơ chế cấp sàn số nguyên). Câu hỏi đến theo sự kiện và cần TTFT $\le 1$ s. Vùng đệm vòng giữ video gốc từ vài phút tới vài ngày tùy loại camera. Với điện thoại hoặc kính, hồ sơ giả định vùng đệm 0,5 đến 2 GB và bitrate 4 đến 16 Mbit/s, cho tầm $\text{dung lượng} \times 8 / \text{bitrate} = 250$ đến $4.000$ s ở các góc cực trị (hồ sơ §4.5, ước lượng).

##### Mô hình bài toán

Thời gian chia thành các cửa sổ quyết định $t = 1, 2, \dots$ với khoảng $[t_{\mathrm{đầu}}, t_{\mathrm{cuối}}) = [(t - 1)\Delta, t\Delta)$ độ dài $\Delta$. Câu hỏi $q$ được phát ở thời điểm $a_q$, nhắm camera $n_q$, thuộc lớp $\kappa_q \in \{\mathrm{qk}, \mathrm{tt}\}$ và có khoảng bằng chứng $E_q$. Hệ thống không biết $E_q$. Khoảng này chỉ dùng để chấm điểm và cho oracle. Chính sách $\sigma$ của hệ thống chọn bốn nhóm biến quyết định.

- $x_{n,\ell,t} \in \mathbb{Z}_{\ge 0}$ là số nguyên frame của camera $n$ được lập chỉ mục sớm ở bậc $\ell$ trong cửa sổ $t$, với tổng hạn mức của camera là $x_{n,t} = \sum_{\ell \in \mathcal{L}} x_{n,\ell,t}$. Tập bậc $\mathcal{L} = \{\mathrm{re}, \mathrm{3B}, \mathrm{7B}\}$ gồm vector đặc trưng rẻ, chú thích bằng VLM 3B và chú thích bằng VLM 7B.
- $P_q$ là tập frame độ phân giải cao được kéo muộn từ vùng đệm vòng của camera $n_q$ cho câu hỏi $q$, với $k_q = |P_q|$ (và $P_q = \emptyset$, $k_q = 0$ khi $z_q = \text{hạ cấp}$ hoặc $z_q = \text{bỏ}$).
- $o_q$ là thứ tự ưu tiên của câu hỏi $q$ trong hàng đợi uplink và hàng đợi GPU, quyết định trực tiếp các thời gian chờ $W^{\mathrm{ul}}_q(o)$ và $W^{\mathrm{gpu}}_q(o)$ ở (8).
- $z_q \in \{\text{phục vụ}, \text{hạ cấp}, \text{bỏ}\}$ là quyết định nhận câu hỏi. Hạ cấp nghĩa là trả lời chỉ từ chỉ mục đã có mà không kéo thêm ảnh độ phân giải cao.

Các quyết định lập chỉ mục sớm $x$ cập nhật kho chỉ mục $\mathcal{B}_t$ tại edge. Khác với phân tích nút cổ chai KV thô ở B1.1, IndexShare lưu trong $\mathcal{B}_t$ các vector đặc trưng và văn bản chú thích kèm dấu thời gian và con trỏ về vùng đệm vòng camera, không lưu KV thô lâu dài trên VRAM. Nếu camera tính được vector CLIP cục bộ ở Thành phần 1 thì camera gửi thẳng vector kích thước $s_{\mathrm{vec}}$ (Mbit) lên edge (chi phí GPU $c_{\mathrm{re}} \approx 0$ cho mã hóa ảnh ở edge). Nếu camera chỉ tính hiệu frame OpenCV thì camera gửi ảnh nhỏ $s_{\mathrm{th}}$ (Mbit) lên edge để trích vector ở bậc $\mathrm{re}$. Các bậc chú thích $\mathrm{3B}$ và $\mathrm{7B}$ nhận ảnh nhỏ $s_{\mathrm{th}}$ từ camera. Ký hiệu chung kích thước payload gửi lên ở bậc $\ell$ là $s_\ell$ (Mbit). Khi câu hỏi $q$ đến ở thời điểm $a_q$, câu trả lời $\hat{y}_q = \hat{y}_q(\mathcal{B}_{a_q}, P_q)$ được sinh bởi VLM từ bằng chứng truy xuất trong $\mathcal{B}_{a_q}$ cùng tập ảnh kéo muộn $P_q$. Gọi $\mathcal{Q}^{\mathrm{pv}}_t = \{q \in \mathcal{Q}_t : z_q \in \{\text{phục vụ}, \text{hạ cấp}\}\}$ là tập câu hỏi không bị bỏ được xử lý trong cửa sổ $t$.

Bài toán là

$$\max_{\sigma \in \mathcal{S}_{\mathrm{nq}}} \quad R^{\mathrm{qk}}(\sigma) = \frac{1}{|\mathcal{Q}^{\mathrm{qk}}|} \sum_{q \in \mathcal{Q}^{\mathrm{qk}}} \mathbb{1}\left[z_q \ne \text{bỏ}\right] \cdot \mathbb{1}\left[\hat{y}_q(\mathcal{B}_{a_q}, P_q) = y_q\right] \cdot \mathbb{1}\left[T_q \le D\right]$$

với các ràng buộc sau, đúng cho mọi cửa sổ $t$:

$$\sum_{n=1}^{N} \sum_{\ell \in \mathcal{L}} x_{n,\ell,t}\, c_\ell + \sum_{q \in \mathcal{Q}^{\mathrm{pv}}_t} c_q(k_q) \le \bar{\rho}\, \Delta \qquad (1)$$

$$\sum_{n=1}^{N} \sum_{\ell \in \mathcal{L}} x_{n,\ell,t}\, s_\ell + r^{\mathrm{tt}} \Delta + \sum_{q \in \mathcal{Q}^{\mathrm{pv}}_t} k_q\, s_{\mathrm{e}} \le C_t\, \Delta \qquad (2)$$

$$\forall f \in P_q: \quad a_q - H_{n_q} \le \tau(f) \le a_q \qquad (3)$$

$$R^{\mathrm{tt}}(\sigma) \ge \beta\, A^{\mathrm{tt}}_{\mathrm{solo}} \qquad (4)$$

$$d^{\mathrm{np}}_j \le \theta \quad \text{với mọi lượt chạy lập chỉ mục } j \qquad (5)$$

$$M^{\mathrm{w}} + M^{\mathrm{idx}}_t + M^{\mathrm{kv}}_t \le M^{\mathrm{gpu}} \qquad (6)$$

$$x_{n,\ell,t} \in \mathbb{Z}_{\ge 0}, \qquad x_{n,t} = \sum_{\ell \in \mathcal{L}} x_{n,\ell,t} \le \lfloor F \Delta \rfloor, \qquad \sigma_t \text{ chỉ dùng } \mathcal{I}_{t_{\mathrm{đầu}}} \qquad (7)$$

Các ràng buộc có ý nghĩa như sau. (1) giới hạn tổng thời gian GPU cho lập chỉ mục sớm và các câu hỏi không bị bỏ trong $\bar{\rho}\Delta$. (2) chuẩn hóa toàn bộ vế truyền về đơn vị Mbit theo hệ thập phân ($1\ \mathrm{kB} = 0{,}008\ \mathrm{Mbit}$: $s_{\mathrm{th}} = 0{,}096$ Mbit cho ảnh nhỏ 12 kB giả định, $s_{\mathrm{e}} = 0{,}36$ Mbit cho ảnh bằng chứng 45 kB giả định, dải quét giả định 0,24 đến 0,52 Mbit tương ứng 30 đến 65 kB). (3) chỉ cho phép kéo frame đã ghi và còn trong vùng đệm vòng tầm $H_{n_q}$, phân biệt các frame trùng dấu thời gian làm tròn bằng cặp (dấu thời gian chụp $\tau(f)$, chỉ số thứ tự frame). (4) là ràng buộc cứng cho câu hỏi tức thời trong thiết kế chính, còn sàn câu hỏi quá khứ $R^{\mathrm{qk}} \ge \beta A^{\mathrm{qk}}_{\mathrm{solo}}$ dùng cho phép kiểm dừng nhóm lối thoát ở Gate 0 và làm mốc báo cáo. (5) chặn thời gian chiếm GPU không ngắt được của mỗi lượt lập chỉ mục. (6) giới hạn bộ nhớ kho chú thích và vector $M^{\mathrm{idx}}_t$ bằng cơ chế đào thải FIFO theo độ tuổi. (7) khóa miền nguyên $x_{n,\ell,t}$ và điều kiện nhân quả tại đầu cửa sổ $t_{\mathrm{đầu}}$: chính sách chụp trạng thái ở $t_{\mathrm{đầu}}$, chỉ dùng dữ liệu có dấu thời gian $\le t_{\mathrm{đầu}}$ (giữ nhất quán trong chính sách triển khai, hệ phát lại và thứ tự đến nhân quả của frame ở oracle hậu kiểm), còn frame đến trong $[t_{\mathrm{đầu}}, t_{\mathrm{cuối}})$ tuân theo hạn mức đã phát.

TTFT của một câu hỏi được tách thành các giai đoạn đo được:

$$T_q = d^{\mathrm{fix}} + d^{\mathrm{ret}}_q + W^{\mathrm{ul}}_q(o) + d^{\mathrm{ul}}_q + W^{\mathrm{gpu}}_q(o) + c_q(k_q) \qquad (8)$$

Trong (8), $d^{\mathrm{fix}}$ (giả định 80 ms) là thời gian điều khiển và trả kết quả cố định, $d^{\mathrm{ret}}_q$ (giả định 120 ms) là truy xuất và mã hóa ở thiết bị, còn $W^{\mathrm{ul}}_q(o)$ và $W^{\mathrm{gpu}}_q(o)$ là thời gian chờ hàng đợi uplink và GPU dưới thứ tự ưu tiên $o$. Thời gian truyền ảnh kéo $d^{\mathrm{ul}}_q$ bằng $k_q s_{\mathrm{e}} / C^{\mathrm{kéo}}_t$ (đơn vị giây, Mbit chia Mbit/s) khi $k_q > 0$ và $C^{\mathrm{kéo}}_t > 0$, và bằng $0$ khi $k_q = 0$. Khi $C^{\mathrm{kéo}}_t = 0$ (goodput tầng ứng dụng còn cho kéo muộn bằng 0, ví dụ lúc $C_t \le r^{\mathrm{tt}}$ hoặc rơi về 0 trên trace tín hiệu yếu), hệ thống không kéo ảnh mà chuyển ngay sang nhánh hạ cấp ($z_q = \text{hạ cấp}$, $P_q = \emptyset$, $k_q = 0$). Với mọi câu hỏi ở nhánh $z_q = \text{hạ cấp}$, ta đặt $d^{\mathrm{ret}}_q = 0$, $W^{\mathrm{ul}}_q(o) = 0$ và $d^{\mathrm{ul}}_q = 0$ nên không bao giờ xảy ra phép chia cho 0. Với $c_q = 200$ ms (giả định), phần còn lại cho truyền và chờ là $1000 - 80 - 120 - 200 = 600$ ms (hồ sơ §5). Nếu câu hỏi đến khi một lượt lập chỉ mục không ngắt được dài 75 ms (giả định độ nhạy) đang chạy, phần còn lại là 525 ms. Với lượt chạy 250 ms (giả định độ nhạy), phần còn lại là 350 ms.

Tải GPU trung bình ở trường hợp tải đều một bậc có dạng $\rho = N f c_i + \lambda c_q$, với $f = x_{n,t}/\Delta$ (frame/s), $c_i$ là trường hợp một bậc của $c_\ell$ và $\lambda$ là tốc độ câu hỏi (hồ sơ §5). Nếu $\rho > 1$ và hệ thống nhận mọi việc, hàng đợi tăng không giới hạn. Nếu $\rho < 1$, vẫn cần thử với cụm câu hỏi.

Bảng sau chuẩn hóa mọi ký hiệu của bài toán (1) đến (9) và các thuật toán, tách lịch sử câu hỏi $\mathcal{H}_t$ khỏi tầm vùng đệm $H_n$ và điểm thay đổi $g_n$ khỏi kích thước payload $s_{\mathrm{th}}, s_{\mathrm{e}}$.

| Ký hiệu | Ý nghĩa | Đơn vị | Giá trị mặc định hoặc cách khóa |
|---|---|---|---|
| $N$, $n$, $F$ | Số camera, chỉ số camera và tốc độ frame tối đa mỗi camera | camera / frame/s | $N \in \{4, 8, 16, 32\}$, $F = 1$ giả định (hồ sơ §1) |
| $\Delta$, $t_{\mathrm{đầu}}$ | Độ dài cửa sổ quyết định và thời điểm đầu cửa sổ $t$ | s | Giả định thiết kế, khởi điểm 1 s, chọn trên tập phát triển |
| $\mathcal{L}$, $x_{n,\ell,t}$, $x_{n,t}$ | Tập bậc $\{\mathrm{re}, \mathrm{3B}, \mathrm{7B}\}$, hạn mức nguyên bậc $\ell$ và tổng $x_{n,t} = \sum_\ell x_{n,\ell,t}$ | frame | Biến quyết định nguyên $\le \lfloor F\Delta \rfloor$ |
| $f_{\min}$ | Sàn tốc độ lập chỉ mục sớm tối thiểu mỗi camera | frame/s | Tham số thiết kế, cấp nguyên so le pha, khóa trên tập phát triển |
| $c_\ell$, $c_q(k_q)$ | Thời gian GPU cho một frame bậc $\ell$ và cho câu hỏi có $k_q$ ảnh | GPU-s | Giả định 0,010 / 0,040 / 0,075 và 0,20, đo trên L4 ở Gate 0 |
| $s_{\mathrm{th}}, s_{\mathrm{vec}}, s_{\mathrm{e}}, s_\ell$ | Kích thước ảnh nhỏ, vector CLIP, ảnh bằng chứng và payload bậc $\ell$ | Mbit | Giả định $s_{\mathrm{th}}=0{,}096$, $s_{\mathrm{e}}=0{,}36$, $s_{\mathrm{vec}}$ đo khi mã hóa |
| $C_t$, $C^{\mathrm{kéo}}_t$ ($C_r$) | Goodput tầng ứng dụng chung ở cửa sổ $t$ và phần còn cho kéo muộn | Mbit/s | Giả định 2, 8, 24 Mbit/s và trace CellReplay ($C_r$ ở tải đều Phụ lục B) |
| $r^{\mathrm{tt}}$, $r^{\mathrm{kéo}}_t$ | Goodput dự trữ cho câu hỏi tức thời và phần dự trữ động cho kéo muộn | Mbit/s | $r^{\mathrm{tt}}=0{,}384$ giả định (hồ sơ §5), $r^{\mathrm{kéo}}_t$ tính theo (10) |
| $H_n$, $\mathcal{H}_t$, $g_n$ | Tầm vùng đệm camera $n$, lịch sử câu hỏi tới $t_{\mathrm{đầu}}$, điểm thay đổi camera $n$ | s / tập / số thực | $H_n$ ước lượng 250 đến 4.000 s (hồ sơ §4.5), $\mathcal{H}_t, g_n$ đo trực tuyến |
| $\tau(f), P_q, k_q, k_{\max}, d^{\mathrm{ul}}_q$ | Thời điểm chụp frame $f$, tập ảnh kéo, số ảnh kéo, trần ảnh mỗi câu và thời gian truyền ảnh kéo | s / tập / ảnh / s | $k_{\max}$ khóa trên tập phát triển (mốc tính giấy giả định 8 ảnh, hồ sơ §5), $d^{\mathrm{ul}}_q = 0$ khi $k_q = 0$ hoặc $C^{\mathrm{kéo}}_t = 0$ |
| $D$, $\beta$, $\theta$ | Hạn chót TTFT, hệ số sàn chất lượng và trần lượt lập chỉ mục không ngắt | s / tỷ số / ms | $D=1$ s và $\beta=0{,}9$ giả định (§1), $\theta$ quét hai điểm độ nhạy giả định 75 và 250 ms (§5) rồi đo trên L4 |
| $\bar{\rho}, \rho_{\min}, \rho_{\max}, \delta$ | Trần tải GPU vận hành, cận dưới, cận trên và bước điều chỉnh mỗi cửa sổ | tỷ số | Khởi điểm $\bar{\rho}=0{,}8$ giả định (§5), $\rho_{\min}, \rho_{\max}, \delta$ khóa tập phát triển |
| $\tau_{\mathrm{bv}}, W_{\mathrm{tt}}, m_{\min}, W$ | Ngưỡng TTFT p95 tức thời, cửa sổ đo p95, số câu tối thiểu và độ dài cửa sổ trượt đo goodput | ms / cửa sổ / câu / cửa sổ | Giả định thiết kế do đề tài đặt (chưa có trong hồ sơ), chọn trên tập phát triển ở Gate 0. $W$ đếm số cửa sổ liên tiếp trước $t_{\mathrm{đầu}}$, lấy một mẫu goodput mỗi cửa sổ có truyền tải |
| $K$, $h_n$ | Số mục đứng đầu trong recall@K và hệ số phủ thêm trong $(0, 1)$ (tùy chọn khi $\lfloor F\Delta \rfloor > 1$) | mục / tỷ số | $K \in \{1, 4, 8\}$ khóa tập phát triển, $h_n$ (giả định thiết kế) chỉ bật khi $\lfloor F\Delta \rfloor > 1$ (như $F\Delta \ge 2$) |
| $M^{\mathrm{w}}, M^{\mathrm{idx}}_t, M^{\mathrm{kv}}_t, M^{\mathrm{gpu}}$ | Bộ nhớ GPU trọng số, kho chú thích và vector, KV câu đang chạy và VRAM | GB | Tổng giới hạn theo L4 (24 GB, hồ sơ §6), đào thải FIFO cho $M^{\mathrm{idx}}_t$ |

Bài toán (1) đến (8) là bài toán trực tuyến có hai tài nguyên, trong đó giá trị của mỗi quyết định lập chỉ mục chỉ biết sau khi câu hỏi đến. Oracle biết trước câu hỏi giải bản ngoại tuyến khả thi của cùng bài toán, với cùng tập hành động, cùng thứ tự đến nhân quả của frame và cùng các ràng buộc (1) đến (7). Oracle chỉ cho trần trong tập hành động đó, chưa phải mục tiêu đạt được.

#### B2.3. Nội dung và phương pháp nghiên cứu

##### Nội dung I. Phép đo tiền đề và cổng dừng (Gate 0)

Mục tiêu của Nội dung I là trả lời RQ1 trước khi thiết kế hệ thống. Câu hỏi của phép đo là: lập chỉ mục sớm tốn kém có bảo vệ câu trả lời đúng kịp hạn cho câu hỏi quá khứ đủ để biện minh cho việc chia GPU edge và uplink hay không, sau khi đã thử lập chỉ mục đều kèm EDF đã tinh chỉnh, bộ chỉ mục rẻ và kéo muộn thuần (hồ sơ §8)? Mọi lựa chọn dưới đây được khóa trước khi chạy đo hiệu năng.

Đầu vào gồm hai nguồn dữ liệu. Nguồn thứ nhất là 8 video của AVA-100 và 120 nhãn của chúng [2]. Đề tài chọn các đoạn phát lại dài 12 phút có chồng lấp trên đồng hồ gốc của video, ghi rõ từng đoạn và mọi nhãn bị loại. Lượt đo thời gian dùng tốc độ phát gốc. Thời điểm phát câu hỏi được dựng theo hướng nhân quả từ tham chiếu bằng chứng đã kiểm, chia theo bốn tầng khoảng cách giữa lúc hỏi và lúc xảy ra sự kiện: không quá 8 s, từ trên 8 đến 60 s, từ trên 60 đến 600 s, và trên 600 s. Với câu hỏi về sự kiện cách hơn 12 phút, đề tài dựng trước một chỉ mục và vùng đệm ban đầu từ đoạn video sớm hơn, có ghi thời gian và chi phí. Câu hỏi AVA gốc vốn phát sau khi ghi xong được gắn nhãn riêng là thời điểm phát tổng hợp. Nguồn thứ hai là các đoạn truy ngược và nhận thức tức thời của OVO-Bench [1]. Mục tiêu là 200 câu phân biệt, giữ riêng cho đánh giá, ở mỗi lớp, tối thiểu 160 câu mỗi lớp có thể kiểm bằng chứng. Các phần dữ liệu được chia theo video gốc để tránh rò rỉ giữa tinh chỉnh và đánh giá. Ba hạt giống ngẫu nhiên 17, 31 và 53 quyết định độ lệch thời gian video, pha lấy mẫu và thứ tự tải. Một tập con câu hỏi quá khứ được kiểm tay thời điểm bằng chứng và có thêm phép đối chứng không lịch sử hoặc sai thời điểm. Báo cáo ghi số câu đã kiểm, phân bố tuổi của bằng chứng, video thiếu hoặc không truy cập được, lỗi mô hình và mọi thay đổi mẫu số.

Tải câu hỏi có ba kịch bản. Kịch bản phẳng là đối chứng. Kịch bản gieo theo nhãn lấy số câu hỏi của từng video trong benchmark làm trọng số. Kịch bản cụm phát hai đến bốn câu hỏi trên các camera khác nhau cùng lúc. Báo cáo tách độ lệch của nhãn benchmark khỏi độ lệch do kịch bản áp đặt, vì đây là hai đại lượng khác nhau. Mỗi kịch bản báo phân bố số câu hỏi theo camera, tỷ lệ câu đến từ 20% camera nhiều câu nhất, và số câu phát cùng số khoảng bằng chứng mỗi phút.

Phía GPU bắt đầu với quy mô giả định 8 camera đồng thời trên một GPU L4 thuê từ GCP (hồ sơ §1 và §8). Phép quét dùng quy mô giả định $N = 4, 8, 16, 32$ camera, tốc độ nạp giả định 1 ảnh/s mỗi camera, bằng video gốc hoặc bản sao có tên với pha lệch nhau. Đề tài đo Qwen2.5-VL 3B và 7B bản AWQ, ảnh tĩnh 448×448, 8, 16 hoặc 32 token đầu ra (mặc định giả định 16 token cho mỗi lượt chú thích, hồ sơ §4.1), batch 1, 4 hoặc 8. Tốc độ câu hỏi sinh giả định quét 0,1, 1 và 2 câu/s để đo đường cong phục vụ (hồ sơ §1 và §4.6). Nếu cần giữ tốc độ đến, đề tài thêm câu hỏi nền không chấm điểm và không tính chúng là quan sát độc lập. Phép đo này cũng ghi thời gian thực tế của mỗi lượt lập chỉ mục không ngắt được $d^{\mathrm{np}}_j$ trên vLLM để kiểm ngưỡng $\theta$ trên L4. Do hồ sơ không chốt giá trị cố định cho các tham số vLLM, đề tài bật chunked prefill (`enable_chunked_prefill = true`), dùng dải `max_tokens` lập chỉ mục $\{8, 16, 32\}$ (mặc định giả định 16) cùng dải cỡ lô $\{1, 4, 8\}$ của hồ sơ §8, và chọn trên tập phát triển ở Gate 0 các tham số `max_num_batched_tokens`, `max_num_seqs`, `max_model_len` và `max_tokens` của câu hỏi tương tác rồi khóa trong tệp cấu hình cùng phiên bản vLLM để tái lập.

Phía uplink dùng một bộ định dạng dùng chung, bảo toàn công việc (work-conserving), ở ba mức goodput tầng ứng dụng giả định 2, 8 và 24 Mbit/s làm đối chứng minh bạch (hồ sơ §1 và §8). Đề tài chạy thêm một đường truyền ổn định, một uplink tín hiệu yếu phát lại bằng CellReplay [33] và các cửa sổ xấu hơn của nó nếu có. Workspace hiện chỉ có bản tóm tắt E1, chưa có tệp trace E1 gốc. Vì vậy Gate 0 dùng trace tín hiệu yếu CellReplay làm trace thay thế đã khai báo cho phép kiểm G3, đồng thời giữ phép kiểm trên đúng trace E1 gốc ở trạng thái chờ. Kích thước frame và đoạn video nén lấy từ lần mã hóa thật, có tính chi phí tìm, giải mã và truyền. Phép phát lại này kiểm khả năng truyền, chưa kiểm hành vi lập lịch của RAN thật.

Phép đo chạy ba bước (hồ sơ §8).

1. Thử nhỏ về phục vụ và độ chính xác. Trên một L4, đề tài kiểm bốn chế độ bằng chứng: không lịch sử, chỉ cửa sổ gần, ảnh nhỏ và toàn bộ bằng chứng nhân quả, mỗi lớp 20 câu hỏi. Nhật ký ghi phiên bản mô hình, backend, thời gian từng giai đoạn, độ dài lượt lập chỉ mục không ngắt được dưới cấu hình vLLM để kiểm $\theta$, VRAM, kích thước mã hóa và việc bằng chứng có đổi câu trả lời hay không. Đề tài tìm $N$ nhỏ nhất làm hàng đợi tăng liên tục, lỡ mục tiêu nạp, thiếu bộ nhớ hoặc làm TTFT của câu hỏi tức thời xấu đi. Hai phép đối chứng là chỉ mục chạy không và không trả lời.
2. Phép thử ghép cặp. Cùng tập câu hỏi đã chấm được chạy qua lập chỉ mục đều kèm EDF, lọc theo thay đổi độc lập ở từng camera, bộ chỉ mục rẻ kèm VLM (gồm cả biến thể chỉ mục rẻ trên GPU và biến thể chỉ mục rẻ chạy trên CPU có tính chi phí xử lý CPU theo hồ sơ §4.1, §6 và §9), kéo muộn thuần (gồm cả kéo ảnh JPEG và kéo đoạn nén theo hồ sơ §5 và §8), và nhánh chỉ mục cục bộ kiểu Aperture và Venus (mô phỏng có khai báo dùng thời gian cục bộ đo được và tính đủ tải thiết bị theo hồ sơ §5 và §7). SimpleStream chạy làm làn câu hỏi tức thời và làm đối chứng không lịch sử. Một mốc tham chiếu có đủ bằng chứng chạy một mình và bộ tối ưu hậu kiểm khả thi (oracle biết trước câu hỏi) chạy với cùng ngân sách GPU, byte và thứ tự đến nhân quả của frame. Cận nới lỏng (nếu tính thêm) chỉ báo cáo kèm, không dùng cho quyết định dừng.
3. Chỉ số. Báo recall@K của bằng chứng so với khoảng sự kiện đã kiểm (với $K$ là số mục chỉ mục đứng đầu được truy xuất, khóa trong dải $K \in \{1, 4, 8\}$ trên tập phát triển và chấm trúng khi ít nhất một mục rơi vào bất kỳ khoảng bằng chứng đã kiểm nào của câu hỏi đó), độ chính xác của hai lớp câu hỏi, tỷ lệ đúng kịp hạn ($R^{\mathrm{qk}}, R^{\mathrm{tt}}$), tỷ lệ hoàn tất đầy đủ và đúng trong 1 s và 4 s (tử số là số câu vừa đầy đủ vừa đúng trước mốc, báo tách biệt với tỷ lệ hoàn tất đầy đủ bất kể đúng sai và tách biệt với TTFT), TTFT p50, p95, p99, độ trễ chỉ mục p95, số frame được nhận mỗi giây ở từng camera, độ tăng hàng đợi, thời gian GPU được cấp và thời gian GPU bận, đỉnh VRAM, và byte tải lên trung bình cùng p95 mỗi câu hỏi và mỗi phút camera. Mọi tỷ lệ dùng chung mẫu số là tổng số câu hỏi đã phát, kể cả câu bị bỏ. Chênh lệch chất lượng chính dùng ước lượng ghép cặp và khoảng tin cậy 95% bằng bootstrap theo cụm video.

Phép đo có thang độ khó. Mỗi bậc thêm đúng một nguồn khó và đi kèm heuristic tự nhiên của bậc đó. Khoảng dư được đo ở từng bậc giữa heuristic đã tinh chỉnh và bộ tối ưu hậu kiểm khả thi. Các mức goodput trong bảng là mức đối chứng giả định theo hồ sơ §1.

| Bậc | Nguồn khó thêm vào | Heuristic tự nhiên của bậc | Đại lượng đo ở bậc này |
|---|---|---|---|
| 0 | Không có. Một camera, GPU riêng, goodput tầng ứng dụng 24 Mbit/s (giả định), câu hỏi có ghi thời điểm | Kéo muộn theo thời điểm, SimpleStream cho câu hỏi tức thời | Kiểm thiết bị đo. Kỳ vọng không có khoảng dư |
| 1 | Câu hỏi mơ hồ không ghi thời điểm (lệch thang thời gian) | Lập chỉ mục đều kèm EDF đã tinh chỉnh, bộ chỉ mục rẻ | Khoảng cách tới oracle về recall và độ chính xác |
| 2 | Nhiều camera chung một GPU, nạp và trả lời tranh GPU | Lập chỉ mục đều kèm EDF với lượt lập chỉ mục có giới hạn, thêm GPU | Điểm bão hòa, TTFT câu hỏi tức thời |
| 3 | Uplink chung dao động, kéo theo cụm | Kéo muộn có thứ tự theo hạn chót, dự trữ cho câu hỏi tức thời | Tỷ lệ lượt kéo trễ hạn theo goodput tầng ứng dụng và cỡ cụm |
| 4 | Khác biệt giữa camera về mật độ sự kiện và số câu hỏi | Lọc theo thay đổi độc lập ở từng camera, kiểu Reducto | Khoảng dư còn lại sau heuristic |

Ngưỡng dừng được viết trước khi đo. Hồ sơ giữ nguyên ba ngưỡng số từ đề xuất ideation (I_claude, RQ2 §10). Một quy tắc gộp duy nhất được áp dụng: mỗi cổng xét riêng trên từng ô khóa đã ấn định trước khi chạy, dùng bộ tối ưu hậu kiểm khả thi (cận nới lỏng chỉ báo cáo kèm). Điều kiện dừng và điều kiện đi tiếp được định nghĩa đối xứng trên cùng chỉ số. Riêng cổng khoảng dư G1 dùng cùng cặp chỉ số độ chính xác câu hỏi quá khứ và $R^{\mathrm{qk}}$ cho cả hai chiều: dừng nếu chênh lệch điểm không vượt 5 điểm phần trăm ở ít nhất một trong hai chỉ số, đi tiếp chỉ khi chênh lệch điểm vượt 5 điểm phần trăm đồng thời có cận dưới khoảng tin cậy 95% ghép cặp theo cụm video lớn hơn 0 ở cả hai chỉ số, còn nếu chênh lệch điểm vượt 5 điểm phần trăm nhưng cận dưới khoảng tin cậy 95% không lớn hơn 0 ở ít nhất một chỉ số trong trần 8 giờ GPU thì dừng và báo trạng thái chưa kết luận.

| Cổng | Điều kiện dừng và điều kiện đi tiếp (đối xứng, cùng chỉ số) | Cách hiểu |
|---|---|---|
| G1. Khoảng dư lập chỉ mục | Xét riêng từng ô trong tổ hợp ô khóa do đề tài chọn từ các giá trị và kịch bản trong hồ sơ §8, khóa trước khi chạy và chờ tác giả xác nhận ($N = 16$ camera giả định ở tốc độ nạp giả định 1 frame/s, goodput tầng ứng dụng giả định 8 Mbit/s và trace tín hiệu yếu CellReplay, kịch bản gieo theo nhãn và kịch bản cụm). Ở cùng ngân sách GPU, so bộ tối ưu hậu kiểm khả thi với luật đơn giản có lịch sử mạnh nhất đã tinh chỉnh (lập chỉ mục đều kèm EDF, Reducto hoặc bộ chỉ mục rẻ) trên cùng cặp chỉ số độ chính xác câu hỏi quá khứ và $R^{\mathrm{qk}}$. Dừng nếu chênh lệch điểm không quá 5 điểm phần trăm ở độ chính xác câu hỏi quá khứ hoặc ở $R^{\mathrm{qk}}$. Đi tiếp chỉ khi chênh lệch điểm lớn hơn 5 điểm phần trăm và cận dưới khoảng tin cậy 95% ghép cặp lớn hơn 0 ở cả hai chỉ số (nếu vượt 5 điểm phần trăm nhưng cận dưới khoảng tin cậy 95% không lớn hơn 0 thì dừng và báo chưa kết luận) | Còn ít chỗ cho một chính sách phân bổ phức tạp trong tập hành động này nếu dừng. Báo song song độ chính xác câu hỏi quá khứ, $R^{\mathrm{qk}}$, phép so riêng giữa lập chỉ mục đều kèm EDF và bộ tối ưu hậu kiểm khả thi (khớp RQ1 và hồ sơ §8), kết quả riêng trên tập con câu hỏi thật sự cần lịch sử (đã loại các câu mà SimpleStream trả lời đúng không cần lịch sử) và khoảng cách recall bằng chứng. Nếu recall chênh lớn mà độ chính xác không đổi, kiểm độ đủ của bằng chứng và lỗi mô hình trước |
| G2. Tranh chấp GPU | Xét cùng chỉ số thời gian GPU được cấp riêng cho lập chỉ mục ở quy mô 32 camera, 1 frame/s với bậc mô hình và chất lượng chính đã thống nhất. Dừng nếu một L4 lập chỉ mục được ít nhất 32 camera ở 1 frame/s với dưới 50% thời gian GPU được cấp riêng cho lập chỉ mục (cận 15,625 ms mỗi frame). Đi tiếp khi thời gian GPU được cấp riêng cho lập chỉ mục từ 50% trở lên hoặc hàng đợi tăng liên tục, lỡ mục tiêu nạp ở quy mô đó | Quy mô chính còn dư năng lực trung bình nếu dừng (nếu trần 50% tính trên tổng tải gồm cả tải giả định 0,20 GPU-s/s của câu hỏi tương tác thì cận cho lập chỉ mục giảm còn 9,375 ms mỗi frame). Ghi TTFT p95 của câu hỏi tức thời và mọi vi phạm sàn do cụm câu hỏi. Một mô hình nhỏ không đạt chất lượng thì không thỏa điều kiện dừng của cổng này |
| G3. Kéo muộn rộng | Tách thành hai phép kiểm riêng trên cùng chỉ số tỷ lệ câu hỏi có TTFT $\le 1$ s của kéo muộn thuần: (a) phép kiểm thay thế đã khai báo trên trace tín hiệu yếu CellReplay (quyết định G3 khi chưa có tệp trace E1 gốc) và (b) phép kiểm chính xác trên trace E1 gốc (giữ trạng thái chờ khi chưa có tệp gốc). Ở mỗi phép kiểm, dừng nếu kéo muộn thuần đạt TTFT $\le 1$ s cho ít nhất 95% câu hỏi, và đi tiếp khi tỷ lệ nhỏ hơn 95% (nếu khoảng tin cậy 95% cắt qua 95% khiến không phân định được trong trần 8 giờ GPU thì dừng và báo chưa kết luận) | Lý do về độ trễ uplink để lập chỉ mục sớm không còn nếu dừng. Nếu đạt ngưỡng dừng trên trace CellReplay thay thế thì dừng ngay tiền đề trễ uplink ở điều kiện đó, không đổi trace để cứu. Khi chưa có tệp trace E1 gốc, báo cáo ghi rõ phép kiểm (b) ở trạng thái chờ (chưa kết luận đối với riêng điều kiện E1 gốc). Báo riêng nhóm câu có mốc thời gian rõ và nhóm câu mơ hồ, tỷ lệ trượt do tuổi bằng chứng hay thiếu dung lượng, và kiểm riêng sàn đúng kịp hạn $R^{\mathrm{qk}}$ |

Ngoài ba cổng, đề tài kiểm các lối thoát đơn giản như một nhóm và xét quyết định dừng riêng cho từng chế độ trên các ô đã khóa (Chế độ A và Chế độ B), không dùng góc tham số giả định cực đoan (như 32 camera ở goodput tầng ứng dụng giả định 2 Mbit/s) để cứu tiền đề. Nếu một bộ chỉ mục rẻ (GPU hoặc CPU) đạt sàn của cả hai lớp câu hỏi ($R^{\mathrm{tt}} \ge \beta A^{\mathrm{tt}}_{\mathrm{solo}}$ và $R^{\mathrm{qk}} \ge \beta A^{\mathrm{qk}}_{\mathrm{solo}}$) tại một chế độ đã khóa thì tiền đề phân bổ bị đóng tại chế độ đó, kể cả khi đường lập chỉ mục 7B quá tải. Riêng nhánh chỉ mục cục bộ kiểu Aperture và Venus đánh giá trực tiếp lớp thiết bị có NPU: nếu nhánh này đạt sàn hai lớp thì tiền đề đóng với thiết bị có NPU và phạm vi khóa chặt vào camera IP không NPU và kính công suất thấp. Nếu đủ bằng chứng mà độ chính xác câu hỏi quá khứ trên tập con đã kiểm không tăng, thì mục tiêu lập lịch giữa camera chưa được xác nhận và bộ dữ liệu cần xem lại. Mỗi cổng báo kèm độ bất định ghép cặp và số nhóm video độc lập.

Căn cứ của ngưỡng 5 điểm phần trăm ở G1 là đề xuất viết trước trong ideation, được hồ sơ giữ nguyên. Trong mô hình chất lượng minh họa, độ chính xác đủ bằng chứng của oracle được giả định là 85%. Ngưỡng 10% tương đối, mức mặc định của dàn ý, khi đó tương ứng 8,5 điểm phần trăm. Ngưỡng 5 điểm phần trăm vì vậy cho đi tiếp dễ hơn ngưỡng 10% tương đối. Bản thảo giữ nguyên mọi ngưỡng số của hồ sơ §8 (5 điểm phần trăm ở G1, 32 camera dưới 50% thời gian GPU lập chỉ mục ở G2, 95% ở G3). Tổ hợp ô khóa G1 nêu ở bảng trên là lựa chọn của đề tài từ các giá trị trong hồ sơ §8, khóa trước khi chạy và chờ tác giả xác nhận ở Phụ lục C. Mọi ý kiến siết ngưỡng từ phản biện (như tăng ngưỡng G1 hoặc bổ sung mốc ở 16 camera giả định) không đưa vào ngưỡng khóa của bản này và được ghi thành câu hỏi mở cho tác giả cân nhắc trước khi đo.

Nếu bất kỳ cổng nào dừng, đề tài báo kết quả đầy đủ và quay lại bước chọn bài toán. Đề tài không làm tham số khắc nghiệt hơn để cứu tiền đề: không hạ goodput tầng ứng dụng, không tăng số camera vượt vùng có nguồn, không thu nhỏ GPU, không đổi ô hoặc đổi tập câu hỏi sau khi thấy kết quả. Nếu khoảng tin cậy 95% không phân định được ngưỡng (gồm trường hợp cận dưới khoảng tin cậy 95% ghép cặp ở G1 không lớn hơn 0 hoặc khoảng tin cậy cắt qua ngưỡng ở G3) trong ngân sách 8 giờ GPU của Gate 0, đề tài dừng và báo cáo trạng thái chưa kết luận, không tự tăng ngân sách hay đổi ô để cứu. Riêng đối với hai phép kiểm tách biệt của G3, khi workspace chưa có tệp trace E1 gốc thì phép kiểm trên trace tín hiệu yếu CellReplay thay thế quyết định cổng G3 của Gate 0, còn phép kiểm trên trace E1 gốc được ghi riêng ở trạng thái chờ (chưa kết luận đối với riêng điều kiện E1 gốc).

Ngân sách của Gate 0 là một máy `g2-standard-4` có một L4, kỳ vọng 6 giờ GPU tính tiền và trần 8 giờ. Phân bổ dự kiến là 1,5 giờ cho môi trường và đo hồ sơ phục vụ, 3,5 giờ cho các cửa sổ ghép cặp theo thời gian thực và trace phục vụ, 1 giờ cho chạy lại và tính chỉ số. Chi phí tính toán dự kiến là $6 \times 0{,}706832276 = 4{,}24$ USD, trần $8 \times 0{,}706832276 = 5{,}65$ USD, chưa gồm đĩa, mạng và thuế (đơn giá dự toán vùng Iowa trong hồ sơ §8). Tải dữ liệu và tách frame bằng CPU làm trước khi bật máy tính tiền. Nếu sắp chạm trần 8 giờ, đề tài ưu tiên ba cổng và giữ mọi nhánh đã chạy xong.

Đầu ra của Nội dung I gồm cấu hình bất biến, danh sách media và nhãn, thời điểm và byte của từng frame và từng câu hỏi, nhật ký thời gian GPU và bộ nhớ, điểm ghép cặp và bảng bootstrap. Tiêu chí hoàn thành là một báo cáo Gate 0 có giá trị của ba cổng và phép kiểm nhóm lối thoát, kèm khoảng tin cậy và số nhóm video, được một agent khác chấm lại độc lập, và một quyết định đi tiếp, dừng hoặc không kết luận do tác giả ghi.

##### Nội dung II. Insight then chốt và mô hình

Mục tiêu của Nội dung II là trả lời RQ2 và đo insight trước khi thiết kế dùng nó. Insight của đề tài là một giả thuyết, chưa được đo. Giá trị biên của việc lập chỉ mục sớm một cặp (camera, thời điểm) ở bậc $\ell$ tách riêng phần giá trị của con trỏ truy xuất (khi kéo muộn kịp hạn) và phần giá trị của nội dung chú thích (khi kéo muộn thất bại):

$$v_{n,\ell,t} = \pi_{n,t} \left[ (1 - \phi_{n,t})\,\Delta A^{\mathrm{tr}}_\ell + \phi_{n,t}\,\Delta A^{\mathrm{ct}}_\ell \right] \qquad (9)$$

Trong (9), $\pi_{n,t}$ là xác suất một câu hỏi quá khứ về sau nhắm đúng camera $n$ ở cửa sổ $t$. $\phi_{n,t}$ là xác suất có điều kiện, khi có câu hỏi quá khứ nhắm đúng cặp $(n, t)$, rằng kéo muộn không đưa được bằng chứng đó về kịp hạn chót (do câu hỏi mơ hồ, nhiều lượt kéo cùng lúc, uplink yếu hoặc bằng chứng đã rời vùng đệm vòng). $\Delta A^{\mathrm{tr}}_\ell$ là mức tăng độ chính xác mà con trỏ ở bậc $\ell$ mang lại khi kéo muộn kịp hạn, nhờ định vị đúng frame để kéo thay vì kéo mù. $\Delta A^{\mathrm{ct}}_\ell$ là mức tăng độ chính xác khi trả lời trực tiếp từ nội dung chỉ mục bậc $\ell$ mà không kéo được ảnh độ phân giải cao. Với bậc chỉ lưu con trỏ vector $\mathrm{re}$, $\Delta A^{\mathrm{ct}}_{\mathrm{re}} = 0$ vì vector không tự trả lời được câu hỏi khi không kéo ảnh, còn với bậc chú thích $\mathrm{3B}$ và $\mathrm{7B}$ thì $\Delta A^{\mathrm{ct}}_\ell \ge 0$ được ước lượng từ phép đo trả lời chỉ bằng chú thích so với không có bằng chứng sớm trên tập con đã kiểm. Hồ sơ nêu điều kiện cần cho khoảng dư phân bổ: giá trị biên của recall phải khác nhau giữa các cặp (camera, thời điểm), và phải có một bộ dự báo triển khai được (hồ sơ §5). Phân bổ đều chỉ tối ưu khi toàn bộ giá trị biên trên mỗi đơn vị tài nguyên (gồm $\pi_{n,t}$, $\phi_{n,t}$, mức tăng độ chính xác và chi phí GPU cùng uplink) đối xứng giữa các camera và các thời điểm.

Đề tài đo từng thành phần trước khi dùng.

- Đo $\pi$. Đề tài đo mức tập trung của câu hỏi theo camera và thời gian trong ba kịch bản tải, và đo khả năng dự báo của tín hiệu nhân quả. Tín hiệu gồm điểm thay đổi cảnh $g_n$ tính bằng hiệu frame OpenCV hoặc khoảng cách vector CLIP ViT-B/32 ở camera, và lịch sử câu hỏi $\mathcal{H}_t$ đã thấy ở edge. Đại lượng là recall@K của khoảng bằng chứng đã kiểm tay (chấm trúng khi ít nhất một trong $K$ mục đứng đầu rơi vào bất kỳ khoảng bằng chứng đã kiểm nào của câu hỏi) khi chọn $K$ frame theo tín hiệu, so với $K$ frame chọn đều và $K$ frame của oracle, ở cùng $K$.
- Đo $\phi$. Từ nhánh kéo muộn thuần của Gate 0 và từ mô hình sự kiện đã hiệu chỉnh, đề tài đo tỷ lệ lượt kéo trễ hạn có điều kiện trên các câu hỏi nhắm từng cặp theo goodput tầng ứng dụng giả định (2, 8, 24 Mbit/s đặt bằng bộ định dạng) và trace tín hiệu yếu CellReplay, theo số câu hỏi đồng thời (1 đến 4), theo việc câu hỏi có ghi thời điểm hay không, và theo tuổi của bằng chứng so với tầm vùng đệm $H_n$.
- Đo $\Delta A^{\mathrm{tr}}_\ell$ và $\Delta A^{\mathrm{ct}}_\ell$. Trên tập con đã kiểm, đề tài tách riêng độ chính xác khi dùng chỉ mục bậc $\mathrm{re}$, $\mathrm{3B}$ hoặc $\mathrm{7B}$ làm con trỏ dẫn đường kéo muộn ($\Delta A^{\mathrm{tr}}_\ell$) và khi trả lời trực tiếp từ chú thích không kéo thêm ($\Delta A^{\mathrm{ct}}_\ell$), so với không có bằng chứng sớm.

Insight hỏng trong năm trường hợp, và mỗi trường hợp chỉ ra một thiết kế đơn giản hơn nên dùng. Khi $\pi$, $\phi$, mức tăng độ chính xác và chi phí tài nguyên cùng đối xứng giữa các camera, phân bổ đều là tối ưu (được kiểm chứng bằng đối chứng lập chỉ mục đều kèm EDF). Khi $\phi$ gần 0, tức đường truyền tốt và câu hỏi có ghi thời điểm, số hạng chú thích $\phi \Delta A^{\mathrm{ct}}_\ell$ tiến về 0 và kéo muộn thuần theo thời điểm là đủ. Khi $\Delta A^{\mathrm{tr}}_{\mathrm{re}}$ và độ chính xác của bộ chỉ mục rẻ đủ gần bậc 7B, bộ chỉ mục rẻ là đủ. Khi điểm thay đổi cảnh không báo trước câu hỏi mở, bộ dự báo không hơn phân bổ đều. Bằng chứng của Reducto về lọc frame là cho truy vấn CNN cố định [10], nên chưa chuyển sang được câu hỏi mở. Khi bằng chứng đã rời vùng đệm, $\phi = 1$ nên con trỏ vector đơn thuần không giúp kéo được ảnh ($\Delta A^{\mathrm{ct}}_{\mathrm{re}} = 0$) và chú thích lập chỉ mục sớm là đường duy nhất, còn bài toán phân bổ giữa camera vẫn còn.

Mô hình của Nội dung II là một mô hình sự kiện rời rạc đã hiệu chỉnh. Mô hình dùng đường cong phục vụ GPU đo được theo bậc và batch, trace uplink đo được, và các giá trị $\phi$, $\Delta A^{\mathrm{tr}}_\ell$, $\Delta A^{\mathrm{ct}}_\ell$ đo được. Mô hình phục vụ ba việc: quét nhiều chế độ với chi phí thấp, tính oracle hậu kiểm khả thi trong tập hành động bằng một bộ giải ngoại tuyến nhỏ hoặc liệt kê có giới hạn, và kiểm bộ dự báo trước khi chạy trên GPU.

Tiêu chí đi tiếp của Nội dung II là đề xuất của bản thảo, chờ tác giả chốt trước khi đo. Bộ dự báo nhân quả phải có recall bằng chứng cao hơn phân bổ đều ở cùng $K$, với khoảng tin cậy 95% bootstrap theo cụm video không chứa 0, trong cả kịch bản gieo theo nhãn và kịch bản cụm. Bộ dự báo cũng phải lấp được ít nhất một phần ba khoảng cách recall giữa phân bổ đều và oracle. Mức một phần ba là ngưỡng thiết kế do đề tài đặt (chưa có căn cứ chuẩn trong hồ sơ), chọn để bảo đảm phần lợi ích thu hồi được đủ bù chi phí điều khiển và được tác giả chốt trước khi đo. Nếu không đạt, đề tài không xây bộ phân bổ dựa trên dự báo. Kết quả đo khi đó vẫn là đóng góp đo lường, và tác giả quyết định dừng hay chuyển sang phạm vi hẹp hơn.

Đầu ra của Nội dung II gồm báo cáo insight với các thành phần đã đo, đặc tả bộ dự báo, và mô hình sự kiện đã hiệu chỉnh cùng phép kiểm mô hình tái lập được các điểm đo của Gate 0.

##### Nội dung III. Thiết kế hệ thống đề xuất

Nội dung III chỉ bắt đầu khi Gate 0 cho đi tiếp và Nội dung II xác nhận ít nhất một phần insight. Chúng tôi đề xuất IndexShare gồm ba thành phần. Mỗi thành phần trả lời một thách thức đã nêu ở B1.1 và chạy ở một thang thời gian riêng.

Thành phần 1 là bộ chấm thay đổi và vùng đệm vòng tại camera. Ở mỗi frame, camera tính một điểm thay đổi cảnh rẻ $g_n$, bằng hiệu frame OpenCV hoặc khoảng cách vector CLIP ViT-B/32 giữa hai frame liền nhau. Camera giữ video gốc trong vùng đệm vòng với tầm $H_n$. Đầu mỗi cửa sổ $t$, camera nhận từ edge hạn mức số nguyên $x_{n,t} = \sum_{\ell \in \mathcal{L}} x_{n,\ell,t}$ và chọn tối đa $x_{n,t}$ frame có điểm thay đổi cao nhất với một khoảng cách tối thiểu giữa chúng. Nếu camera đã tính vector CLIP cục bộ thì gửi thẳng vector kích thước $s_{\mathrm{vec}}$ kèm dấu thời gian và con trỏ cho bậc $\mathrm{re}$ (không gửi ảnh nhỏ lên GPU để mã hóa lại). Nếu camera chỉ tính hiệu frame thì gửi ảnh nhỏ $s_{\mathrm{th}} = 0{,}096$ Mbit lên edge. Các bậc chú thích $\mathrm{3B}$ và $\mathrm{7B}$ luôn nhận ảnh nhỏ $s_{\mathrm{th}}$. Cuối mỗi cửa sổ, camera gửi kèm một bản tóm tắt điểm $g_n$ ước lượng 16 byte payload (tính từ schema gồm mã camera 2 byte, dấu thời gian cửa sổ 4 byte, điểm thay đổi cực đại và trung bình 8 byte dạng hai số float32, cùng số frame vượt ngưỡng và cờ vùng đệm 2 byte, chưa tính tiêu đề truyền vận). Thành phần này trả lời thách thức thông tin tách rời và tạo nguồn cho kéo muộn. Nếu điểm thay đổi không có hoặc không mang thông tin, camera lấy mẫu đều với pha lệch giữa các camera.

Thành phần 2 là bộ phân bổ chỉ mục ở edge. Tại đầu mỗi cửa sổ $t_{\mathrm{đầu}}$ độ dài $\Delta$ (tham số thiết kế, giả định thiết kế do đề tài đặt, khởi điểm 1 s và chọn cuối cùng trên tập phát triển), bộ phân bổ chỉ dùng thông tin $\mathcal{I}_{t_{\mathrm{đầu}}}$ (dấu thời gian không vượt $t_{\mathrm{đầu}}$) để ước lượng $v_{n,\ell,t}$ theo (9). Goodput tầng ứng dụng $C_t$ (Mbit/s) được ước lượng trên một cửa sổ trượt độ dài $W$ cửa sổ quyết định liên tiếp ngay trước $t_{\mathrm{đầu}}$ ($W$ là giả định thiết kế do đề tài đặt vì hồ sơ không có giá trị, chọn trên tập phát triển ở Gate 0 cùng mức phân vị thấp $q_C$). Cách lấy mẫu là ghi nhận một mẫu goodput cho mỗi cửa sổ có truyền tải tích cực bằng tổng Mbit payload tầng ứng dụng nhận thành công chia thời gian truyền thực tế trong cửa sổ đó, bỏ qua cửa sổ im lặng, rồi lấy phân vị $q_C$ trên các mẫu hợp lệ trong $W$ cửa sổ gần nhất (nếu chưa có mẫu trong $W$ cửa sổ gần nhất thì giữ giá trị ước lượng hợp lệ gần nhất). Bộ phân bổ phân bổ động phần goodput tầng ứng dụng dự trữ cho kéo muộn $r^{\mathrm{kéo}}_t$ (Mbit/s) từ phần goodput còn lại $\max(0, C_t - r^{\mathrm{tt}})$ theo ước lượng tải cụm câu hỏi quá khứ $\hat{\lambda}^{\mathrm{qk}}_t$, số câu đang chờ kéo $q^{\mathrm{chờ}}_t$, số ảnh mục tiêu mỗi câu $\bar{k} \le k_{\max}$ và kích thước ảnh bằng chứng $s_{\mathrm{e}}$ (Mbit):

$$r^{\mathrm{kéo}}_t = \min\!\left(\alpha_{\mathrm{kéo}}\,\max\!\left(0,\, C_t - r^{\mathrm{tt}}\right),\; \max\!\left(r^{\mathrm{kéo}}_{\min},\; \frac{\left(\hat{\lambda}^{\mathrm{qk}}_t \Delta + q^{\mathrm{chờ}}_t\right) \bar{k}\, s_{\mathrm{e}}}{\Delta}\right)\right) \qquad (10)$$

với $r^{\mathrm{kéo}}_{\min} \ge 0$ và tỷ lệ trần $\alpha_{\mathrm{kéo}} \in (0, 1]$ là tham số thiết kế khóa trên tập phát triển. Nhờ thừa số $\max(0, C_t - r^{\mathrm{tt}})$, (10) luôn bảo đảm $r^{\mathrm{kéo}}_t \ge 0$ và trả $r^{\mathrm{kéo}}_t = 0$ khi $C_t \le r^{\mathrm{tt}}$. Khi cụm câu hỏi tăng, (10) nâng $r^{\mathrm{kéo}}_t$ lên tới trần $\alpha_{\mathrm{kéo}}\max(0, C_t - r^{\mathrm{tt}})$ và co ngân sách lập chỉ mục sớm $U = \max(0, (C_t - r^{\mathrm{tt}} - r^{\mathrm{kéo}}_t)\Delta)$. Khi goodput giảm xuống gần hoặc dưới $r^{\mathrm{tt}}$, trần tỷ lệ giữ $r^{\mathrm{kéo}}_t$ không âm và không vượt quá phần goodput còn lại, đồng thời co $U$ về $0$. Về sàn bảo vệ $f_{\min} \in [0, \lfloor F\Delta \rfloor / \Delta]$, bộ phân bổ đặt hạn mức sàn bằng $0$ khi $f_{\min} = 0$ (không chia cho 0 trong ablation bỏ sàn). Khi $f_{\min} > 0$, bộ phân bổ cấp sàn số nguyên theo bộ đếm tích lũy pha so le $x_{\mathrm{sàn}}[n] = \lceil t f_{\min}\Delta - (n - 1)/N \rceil - \lceil (t - 1) f_{\min}\Delta - (n - 1)/N \rceil$, cho tổng $\lceil T f_{\min}\Delta - (n - 1)/N \rceil$ frame mỗi camera và $\lceil T N f_{\min}\Delta \rceil$ frame toàn hệ thống sau $T$ cửa sổ nên tốc độ trung bình dài hạn đạt đúng $f_{\min}$ (không bị tụt dưới sàn khi $0 < f_{\min}\Delta < 1$ như phép chia lấy trần chu kỳ) và tổng cấp sàn toàn hệ thống không bao giờ thấp hơn $T N f_{\min}\Delta$, luôn kiểm tra đủ $G, U \ge 0$ trước khi cấp. Bộ phân bổ đồng thời quản lý giới hạn bộ nhớ kho chú thích và vector $M^{\mathrm{idx}}_t$ trong (6) bằng đào thải FIFO theo độ tuổi. Một vòng phản hồi theo dõi TTFT p95 của câu hỏi tức thời trên cửa sổ trượt $W_{\mathrm{tt}}$ (chỉ cập nhật khi có ít nhất $m_{\min}$ câu hỏi tức thời trong cửa sổ trượt): khi vượt ngưỡng bảo vệ $\tau_{\mathrm{bv}}$ (ms) thì giảm $\bar{\rho}$ đi bước $\delta$ nhưng không thấp hơn cận dưới $\rho_{\min}$, ngược lại tăng thêm $\delta$ nhưng không vượt cận trên $\rho_{\max}$. Thành phần này trả lời ba thách thức: lệch thang thời gian (qua $\pi$), khác biệt giữa camera (qua phân bổ không đều) và tranh chấp GPU (qua trần và vòng phản hồi). Bộ dự báo $\pi$ là một hồi quy logistic nhẹ dùng tần suất câu hỏi có làm trơn từ $\mathcal{H}_t$ và điểm thay đổi $g_n$, được khớp trên tập phát triển trong cùng ngân sách tinh chỉnh và so với phân bổ đều cùng hai biến thể đơn tín hiệu.

Thành phần 3 là bộ kéo muộn và lập lịch hạn chót. Câu hỏi tức thời đi theo đường SimpleStream: vài frame gần nhất, goodput tầng ứng dụng dự trữ $r^{\mathrm{tt}}$ và ưu tiên cao nhất trên GPU. Câu hỏi quá khứ trước hết tra kho chú thích và vector $\mathcal{B}_{a_q}$ để tìm các thời điểm ứng viên. Bộ kéo muộn cập nhật thời gian thực tế còn lại tới hạn tuyệt đối $a_q + D$ theo (8), gồm thời gian chờ hàng đợi uplink, thời gian chờ GPU và chi phí phục vụ $c_q(k + 1)$ theo đúng số ảnh ứng viên, rồi kéo tăng dần từng ảnh cho tới khi hết thời gian dư hoặc đạt giới hạn $k_{\max}$. Khi $C^{\mathrm{kéo}}_t \le 0$ hoặc lượt kéo không kịp hạn, câu hỏi được hạ cấp ngay ($z_q = \text{hạ cấp}$) và trả lời trực tiếp từ chỉ mục mà không chia cho $C^{\mathrm{kéo}}_t$. Khi nhiều câu hỏi cùng chờ kéo, bộ kéo muộn xếp thứ tự theo lợi ích kỳ vọng có trọng số hạn chót. Trên GPU, câu hỏi chạy theo EDF, quá hạn $a_q + D$ thì đặt $z_q = \text{bỏ}$. Do đề tài không sửa lõi vLLM và hồ sơ không ấn định giá trị cố định cho các tham số động cơ phục vụ, cấu hình vLLM để thực thi ngưỡng $\theta$ tuân theo quy tắc chọn tái lập trên tập phát triển ở Gate 0 rồi khóa cùng phiên bản vLLM: bật chunked prefill (`enable_chunked_prefill = true`), dùng trần sinh `max_tokens` cho chú thích lập chỉ mục theo dải $\{8, 16, 32\}$ (mặc định giả định 16 token, hồ sơ §4.1 và §8), quét cỡ lô lập chỉ mục nền trong dải $\{1, 4, 8\}$ (hồ sơ §8) cùng `max_num_batched_tokens` và `max_num_seqs` (chọn trên tập phát triển ở Gate 0), và đặt `max_model_len` cùng `max_tokens` câu hỏi tương tác (chọn trên tập phát triển ở Gate 0) đủ chứa tối đa $k_{\max}$ ảnh và câu trả lời dưới trần VRAM 24 GB của L4. Quy tắc khóa là chọn cặp (`max_num_batched_tokens`, `max_num_seqs`) cho thông lượng lập chỉ mục cao nhất mà độ dài thực đo p99 của mỗi lượt lập chỉ mục không ngắt được $d^{\mathrm{np}}_j$ (gồm cả bộ mã hóa ViT và bước giải mã trong lô) không vượt $\theta$ (kiểm trên hai điểm độ nhạy giả định 75 và 250 ms của hồ sơ §5) và chỉ đẩy lô lập chỉ mục nền khi hàng đợi câu hỏi tương tác rảnh. Thành phần này trả lời hai thách thức: tranh chấp GPU và tranh chấp uplink khi kéo theo cụm.

Bảng sau tóm tắt ba thành phần.

| Thành phần | Thách thức trả lời | Thang thời gian | Đầu vào | Nơi chạy | Dự phòng khi ước lượng sai | Bảo vệ luồng khác |
|---|---|---|---|---|---|---|
| 1. Bộ chấm thay đổi và vùng đệm vòng | Thông tin tách rời, nguồn cho kéo muộn | Mỗi frame | Frame gốc, hạn mức nguyên $x_{n,t}$ từ edge | Ứng dụng trên camera | Lấy mẫu đều có pha lệch khi điểm không mang thông tin | Chỉ gửi trong hạn mức, gửi thẳng vector nếu tự tính CLIP |
| 2. Bộ phân bổ chỉ mục | Lệch thang thời gian, khác biệt giữa camera, tranh chấp GPU | Mỗi cửa sổ $\Delta$ (tham số thiết kế, khởi điểm 1 s) | Tóm tắt điểm $g_n$, lịch sử $\mathcal{H}_t$, $\hat{c}_\ell$ đo trực tuyến, goodput tầng ứng dụng $C_t$, TTFT p95 tức thời | Edge, CPU | Sàn nguyên $f_{\min}$ so le pha, co trọng số về phân bổ đều khi tỷ lệ trúng thấp | Trần $[\rho_{\min}, \rho_{\max}]$, vòng phản hồi $\tau_{\mathrm{bv}}$, $r^{\mathrm{kéo}}_t$ động, đào thải FIFO cho $M^{\mathrm{idx}}_t$ |
| 3. Bộ kéo muộn và lập lịch hạn chót | Tranh chấp GPU, tranh chấp uplink khi kéo theo cụm | Mỗi câu hỏi | Kho chỉ mục $\mathcal{B}_{a_q}$, thời gian còn lại tới $a_q + D$ theo (8), hàng đợi uplink và GPU | Edge (GPU, CPU) và camera | Hạ cấp ($z_q = \text{hạ cấp}$) trả lời từ chỉ mục, frame gần nhất cho câu hỏi tức thời | Dự trữ $r^{\mathrm{tt}}$, EDF có hết hạn, cấu hình chunked prefill và batch vLLM cho $\theta$ |

Thuật toán 1 mô tả thành phần chính, bộ phân bổ chỉ mục. Đây là thuật toán tham lam theo giá trị biên, là heuristic tự nhiên của bài toán ba lô hai tài nguyên. Đề tài chọn nó trước mọi phương pháp học phức tạp hơn.

```text
Thuật toán 1. Bộ phân bổ chỉ mục của IndexShare (chụp trạng thái tại đầu cửa sổ t_dau)
Đầu vào: tóm tắt điểm {g_n}, lịch sử câu hỏi H_hist (dấu thời gian <= t_dau),
         thời gian GPU đo được c_l và kích thước payload s_l (Mbit) cho từng bậc l,
         goodput tầng ứng dụng ước lượng C_t (Mbit/s, phân vị q_C trên các mẫu hợp lệ trong W cửa sổ gần nhất),
         ước lượng tốc độ câu hỏi lambda_t, lambda_qk_t, hàng chờ kéo q_cho_t, thời gian GPU c_q,
         dự trữ tức thời r_tt (Mbit/s), trần rho_bar trong [rho_min, rho_max],
         sàn f_min trong [0, floor(F * Delta) / Delta], F, Delta, hệ số phủ h_n trong (0, 1) (tùy chọn khi x_cap > 1)
Đầu ra:  hạn mức số nguyên x[n][l] cho mọi camera n và bậc l

1.  khởi tạo x[n][l] := 0 với mọi camera n và bậc l, x_cap := floor(F * Delta)
2.  tính r_keo_t (Mbit/s) theo (10) từ max(0, C_t - r_tt), lambda_qk_t, q_cho_t và s_e
3.  G := max(0, rho_bar * Delta - lambda_t * c_q * Delta)       # GPU-s còn cho lập chỉ mục
4.  U := max(0, (C_t - r_tt - r_keo_t) * Delta)                 # Mbit còn cho lập chỉ mục sớm
5.  nếu f_min <= 0: đặt x_san[n] := 0 với mọi camera n
    ngược lại: với mỗi n = 1..N, đặt x_san[n] := ceil(t * f_min * Delta - (n - 1) / N)
                                               - ceil((t - 1) * f_min * Delta - (n - 1) / N)
6.  sắp xếp các camera n có x_san[n] > 0 theo thứ tự lâu chưa được lập chỉ mục nhất và duyệt lần lượt:
7.      nếu G <= 0 hoặc U <= 0: dừng vòng sàn và ghi nhận thiếu ngân sách sàn
8.      nếu c_re > 0: cap_g := floor(G / c_re), ngược lại: cap_g := x_cap
9.      q_cap := min(x_san[n], x_cap, cap_g, floor(U / s_re))
10.     x[n][re] := q_cap, G := G - q_cap * c_re, U := U - q_cap * s_re
11. với mỗi cặp (n, l): ước lượng pi[n] từ H_hist và g_n, phi[n] từ C_t và H_n
12.     v[n][l] := pi[n] * ((1 - phi[n]) * dA_tr[l] + phi[n] * dA_ct[l])
13. nếu x_cap > 1: với mỗi cặp (n, l) có x[n][re] > 0, đặt v[n][l] := v[n][l] * (1 - h_n)^(x[n][re])
14. lập tập ứng viên khả dụng A gồm các cặp (n, l) thỏa tổng x[n][.] < x_cap
15. lặp khi G > 0 và U > 0 và A khác rỗng:
16.     loại khỏi A các cặp có c_l > G hoặc s_l > U hoặc tổng x[n][.] >= x_cap
17.     nếu A rỗng: dừng
18.     tính lại điểm v[n][l] / max(c_l / G, s_l / U) cho mọi (n, l) trong A và chọn cặp cực đại (n*, l*)
19.     nếu thêm mục làm M_idx_t vượt giới hạn trong (6): đào thải mục cũ nhất theo FIFO
20.     x[n*][l*] := x[n*][l*] + 1, G := G - c_{l*}, U := U - s_{l*}
21.     nếu x_cap > 1: với mọi bậc l' thuộc L, đặt v[n*][l'] := v[n*][l'] * (1 - h_{n*})
22. nếu số câu tức thời trong cửa sổ trượt W_tt >= m_min:
23.     nếu TTFT_p95_tuc_thoi > tau_bv: rho_bar := max(rho_bar - delta, rho_min)
24.     ngược lại: rho_bar := min(rho_bar + delta, rho_max)
25. trả về x
```

Trong Thuật toán 1, mọi payload $s_\ell$ đã quy đổi sang Mbit, công thức (10) bảo đảm $r^{\mathrm{kéo}}_t \ge 0$ ngay cả khi $C_t < r^{\mathrm{tt}}$, nhánh $f_{\min} = 0$ đặt $x_{\mathrm{sàn}}[n] = 0$ mà không chia cho 0, và điều kiện $G, U \ge 0$ được kiểm trước khi cấp cả phần sàn lẫn phần tham lam. Khi $0 < f_{\min}\Delta < 1$, công thức hiệu trần ở bước 5 cấp đúng $\lceil T f_{\min}\Delta - (n - 1)/N \rceil$ frame cho mỗi camera và $\lceil T N f_{\min}\Delta \rceil$ frame toàn hệ thống sau $T$ cửa sổ (ví dụ kiểm công thức với $\Delta = 1$ s giả định thiết kế và $f_{\min} = 0{,}9$ frame/s minh họa, mỗi camera nhận đúng 9 frame trong 10 cửa sổ, đạt trung bình 0,9 frame/s thay vì 0,5 frame/s). Đường giảm dần theo $(1 - h_n)$ ở bước 13 và bước 21 chỉ bật khi $x_{\mathrm{cap}} = \lfloor F\Delta \rfloor > 1$ (cửa sổ nhiều giây có $F\Delta \ge 2$ cho phép một camera nhận từ 2 frame trở lên trong một cửa sổ), còn khi $x_{\mathrm{cap}} = 1$ (như $F\Delta = 1$) thì không chạy. Do điểm ưu tiên $v_{n,\ell,t} / \max(c_\ell / G, s_\ell / U)$ thay đổi theo cả $G$ và $U$ sau mỗi bước cấp, thuật toán không dùng hàng đợi ưu tiên tĩnh bị cũ khóa mà tính lại trực tiếp trên tập ứng viên khả dụng $A$. Độ phức tạp mỗi cửa sổ tính cả bước sắp xếp vòng sàn là $O(N \log N + K_{\mathrm{bước}} \cdot N |\mathcal{L}|)$, với số bước cấp tối đa $K_{\mathrm{bước}} \le N \lfloor F\Delta \rfloor$. Tại quy mô tối đa giả định $N = 32$, $|\mathcal{L}| = 3$ và $F\Delta = 1$ ($N |\mathcal{L}| = 96$, $K_{\mathrm{bước}} \le 32$), cận trên số phép so sánh mỗi cửa sổ gồm: sắp xếp tối đa 32 camera cho vòng sàn cần tối đa $32 \times 5 = 160$ phép, kiểm $f_{\min}$, lọc và duyệt vòng sàn cùng kiểm $x_{\mathrm{cap}}$ và dựng tập $A$ cần tối đa $1 + 32 + 6 \times 32 + 1 + 96 = 322$ phép, vòng tham lam qua tối đa 32 bước cấp (mỗi bước kiểm điều kiện vòng lặp và bộ nhớ 6 phép, tỉa 3 điều kiện trên tối đa 96 cặp hết 288 phép, tính `max` và chọn cực đại trên tối đa 96 cặp hết 192 phép, cộng 486 phép mỗi bước) cộng một lượt tỉa kết thúc tối đa $3 \times 96 + 4 = 292$ phép cần tối đa $32 \times 486 + 292 = 15.844$ phép, và vòng phản hồi ở bước 22 đến 24 cần 3 phép. Tổng cận trên là $160 + 322 + 15.844 + 3 = 16.329$ phép so sánh mỗi cửa sổ (ngoài phần đào thải FIFO ở bước 19 vốn tốn $O(1)$ khấu hao cho mỗi mục lưu vào kho). Đề tài vẫn đo trực tiếp thời gian CPU của Thuật toán 1 ở Nội dung V để đối chiếu với độ dài cửa sổ $\Delta$.

```text
Thuật toán 2. Bộ kéo muộn (chạy khi câu hỏi q đến tại thời điểm a_q)
1.  nếu q là câu hỏi tức thời: phục vụ bằng vài frame gần nhất, dùng r_tt, ưu tiên GPU cao nhất, dừng
2.  ứng viên := tra kho chỉ mục B_{a_q} của camera n_q, xếp theo độ liên quan
3.  khởi tạo P_q := rỗng, k := 0
4.  nếu ứng viên rỗng hoặc C_keo_t <= 0: đặt z_q := hạ cấp, trả lời từ chỉ mục, dừng
5.  dự_báo_1 := (a_q + D - t_hiện_tại) - d_fix - d_ret - W_ul_ước_lượng - W_gpu_ước_lượng - c_q(1)
6.  nếu dự_báo_1 < s_e / C_keo_t: đặt z_q := hạ cấp, trả lời từ chỉ mục, dừng
7.  xếp q vào hàng đợi kéo theo lợi ích kỳ vọng chia thời gian còn lại tới hạn tuyệt đối a_q + D
8.  lặp khi k < k_max và còn ứng viên:
9.      cập nhật t_hiện_tại, C_keo_t, W_ul_ước_lượng và W_gpu_ước_lượng cho kích thước batch ứng viên (k + 1)
10.     nếu C_keo_t <= 0: dừng kéo
11.     dư_k1 := (a_q + D - t_hiện_tại) - d_fix - d_ret_thêm - W_ul_ước_lượng - W_gpu_ước_lượng - c_q(k + 1)
12.     nếu dư_k1 >= s_e / C_keo_t: kéo ứng viên kế tiếp vào P_q, đặt k := k + 1
13.     ngược lại: dừng kéo
14. nếu k > 0: đặt z_q := phục vụ, ngược lại: đặt z_q := hạ cấp
15. đưa q cùng P_q vào hàng đợi GPU theo EDF với hạn chót tuyệt đối a_q + D
16. nếu tới hạn tuyệt đối a_q + D mà chưa có token trả lời thứ nhất: đặt z_q := bỏ, hủy q và ghi là sai
```

IndexShare không dùng học tăng cường (RL), LLM làm bộ điều khiển, world model hay digital twin trên đường điều khiển. Lý do được nêu cụ thể theo từng hướng. LLM và VLM là workload của đề tài, tức mô hình được phục vụ. Đề tài để việc sinh cấu hình bằng LLM ngoài vòng quyết định mỗi giây. RL chưa có lý do: thuật toán tham lam theo giá trị biên là heuristic tự nhiên phải được thử trước, và trong 108 bài lõi chỉ 13 bài dùng DRL, đa số trên mô phỏng hoặc trace (file `inputs/SURVEY_REPORT.md`, mục 1). World model chưa có hệ thống đo vòng kín nào trong lĩnh vực này theo khảo sát S2. Hướng 6G và AI-RAN là lõi của câu hỏi RQ-B (SameCell), nằm ngoài câu hỏi này. Mô hình sự kiện ở Nội dung II là công cụ đánh giá ngoại tuyến, không nằm trên đường điều khiển. Có ba điều kiện để xét lại. Thứ nhất, nếu thuật toán tham lam còn cách oracle một khoảng đo được, và nguyên nhân là quyết định giữ hay bỏ chỉ mục có phần thưởng trễ nhiều giờ, thì một phương pháp học tuần tự đáng được thử, luôn so với thuật toán tham lam. Thứ hai, nếu GPU edge nằm trong một trạm AI-RAN dùng chung với xử lý lớp vật lý, ngân sách lập chỉ mục của IndexShare trở thành tải nền mà bộ lập lịch AI-RAN phải nhường, và hai câu hỏi RQ-B và RQ-C khi đó gặp nhau. Thứ ba, nếu cần chỉnh trọng số chính sách ở thang phút theo ý định của người vận hành, LLM có thể sinh cấu hình ngoài vòng quyết định mỗi giây.

##### Nội dung IV. Hệ thực nghiệm

Hệ thực nghiệm có bốn tầng. Mỗi tầng hỗ trợ một loại phát biểu và không hỗ trợ một số phát biểu khác. Bảng sau ghi rõ ranh giới này.

| Tầng | Công cụ và cấu hình | Phát biểu được hỗ trợ | Phát biểu không được hỗ trợ |
|---|---|---|---|
| A. Tính toán trên giấy | `dossier/calc/escape_options.py`, 147 dòng kết quả | Điểm gãy về dung lượng và thời gian còn lại với giả định có nhãn | Độ chính xác thật, thời gian phục vụ thật |
| B. Mô hình sự kiện đã hiệu chỉnh | Chạy trên CPU máy cá nhân, dùng đường cong phục vụ và trace đo ở tầng C, D | Quét chế độ, oracle trong tập hành động, độ nhạy, phát biểu "trong mô hình" | Hiệu ứng của kernel thật, bộ nhớ thật |
| C. GPU thật | GCP `g2-standard-4` với một L4, vLLM phục vụ Qwen2.5-VL 3B và 7B AWQ, Kaggle T4 cho thử nhỏ | Thời gian phục vụ, tranh chấp GPU, độ chính xác với mô hình thật | Hành vi trên GPU lớn hơn, MIG trên GH200 |
| D. Uplink phát lại | Bộ định dạng goodput tầng ứng dụng dùng chung 2, 8, 24 Mbit/s (giả định), trace CellReplay, tùy chọn srsRAN ZMQ ngoài đường găng | Khả năng truyền dưới dao động thực tế, cùng thời điểm câu hỏi cho mọi nhánh | Lập lịch RAN thật nhiều UE, thời gian truyền trên không thật |

Cấu hình dự kiến dùng một L4 cho phép đo chính và một T4 cho thử nhỏ (hồ sơ §6). Khả năng tương thích của backend attention và lượng tử hóa AWQ trên T4 (`sm75`) được kiểm ngay ở tuần 1 trước khi dựa vào T4 cho phát triển. Máy `g2-standard-4` có 4 vCPU và 16 GiB RAM, dễ nghẽn CPU và không đủ đệm toàn bộ kho video cùng KV không giới hạn của nhiều camera. Đề tài thực hiện tiền xử lý ngoại tuyến (giải mã video, tách frame, chuẩn bị nhãn và dựng cửa sổ câu hỏi ngắn) trên máy cá nhân trước khi bật máy L4, chỉ tải tập con dữ liệu cần cho Gate 0, dùng vùng đệm vòng trên đĩa có giới hạn bộ nhớ host và xóa tệp tạm sau phiên. Nếu cần thêm RAM và vCPU, phương án dự phòng là `g2-standard-8` theo đơn giá có trong hồ sơ ở mục B2.5.

Phần mềm và mô hình được ghi phiên bản. Đề tài kiểm điều khoản sử dụng của từng checkpoint trước khi phân phối. Đề tài chọn vLLM làm máy chủ chính. Mỗi lượt chạy lưu commit SHA trên Hugging Face, kiểu dữ liệu, prompt, giới hạn token và đỉnh bộ nhớ được cấp và được giữ. Đối chứng ReKV với mô hình 7B có đỉnh 38 GB theo Bảng 5 của bài, vượt L4, còn bản 0.5B có đỉnh 19 GB nên có thể vừa nếu giới hạn truy xuất và bộ nhớ host [12]. VideoLLM-online chạy demo trên RTX 3090, cùng lớp bộ nhớ với L4, nhưng thông lượng và bộ nhớ trên L4 chưa được kiểm [13]. Cả hai nhánh này đặt ngoài đường găng lượt chính trên L4.

Phía uplink dùng CellReplay, với kho mã GPL-3.0, vì bài báo định nghĩa trễ nền và cơ hội phát gói phụ thuộc tải (§§3 đến 4) [33]. srsRAN Project với ZMQ chạy trên CPU là tùy chọn ngoài đường găng. Đề tài không đặt srsRAN trên đường găng của Gate 0 hay Nội dung V, và nếu chạy chỉ dùng để kiểm hành vi lớp ứng dụng qua một RAN phần mềm, không dùng để kết luận về thời gian truyền trên không.

Dữ liệu tách rõ nhóm lõi trên đường găng và nhóm tùy chọn ngoài đường găng. Nhóm lõi gồm AVA-100 (30,40 GB theo danh mục hồ sơ §6, kiểm quyền video gốc trước khi phân phối lại) và tập con cần thiết của OVO-Bench (mã MIT, theo điều khoản chặt hơn CC BY-NC-SA 4.0 cho nghiên cứu nội bộ, chỉ tải phần video đã chọn thay vì toàn bộ 199,62 GB [1]). Nhóm tùy chọn ngoài đường găng gồm StreamingBench (mã MIT, 202,55 GB, chưa thấy giấy phép chung cho dữ liệu [22]), MEVA (kèm bộ sinh câu hỏi CrossView cho tối đa 16 góc camera được nhắc ở hồ sơ §6 nhưng giấy phép mã chưa kiểm) và ForeSeaQA dùng làm đối chứng kiểu giám sát nếu còn thời gian (hồ sơ §6 và §9).

##### Nội dung V. Đánh giá

Mục tiêu của Nội dung V là trả lời RQ3 với một giao thức tách phát triển và xác nhận. Mọi nhánh dùng cùng đoạn video nhân quả, cùng prompt, cùng bộ chấm, cùng chuỗi câu hỏi đến, cùng kích thước vùng đệm và cùng phép chia video. Giao thức tách riêng hai phép so: phép so với mặc định sản xuất (dùng FCFS trên GPU, ngoại lệ không nhận trợ giúp EDF) và phép so cô lập quyết định phân bổ, nơi mọi nhánh còn lại nhận chung các trợ giúp (EDF có hết hạn ở GPU, dự trữ goodput tầng ứng dụng $r^{\mathrm{tt}}$, giới hạn lượt lập chỉ mục $\theta$ và frame gần nhất cho câu hỏi tức thời). Mọi nhánh có tinh chỉnh, kể cả bước khớp các bộ ước lượng $\pi, \phi, \Delta A^{\mathrm{tr}}_\ell, \Delta A^{\mathrm{ct}}_\ell$ của IndexShare, đều tinh chỉnh trên các video phát triển tách rời trong cùng một ngân sách tinh chỉnh (tối đa 5 cấu hình trên L4) rồi khóa lại. Byte và thời gian GPU thực dùng được ghi lại. Ở phép so cùng ngân sách, mọi nhánh nhận cùng ngân sách mỗi cửa sổ và phần không dùng vẫn được ghi.

Bảng sau tóm tắt toàn bộ 13 nhánh theo hồ sơ §7, phân rõ 8 nhánh lõi chạy lượt xác nhận chính trên GPU L4 (7 đối chứng lõi cộng IndexShare) và 5 nhánh ngoại tuyến, mô phỏng CPU hoặc tùy chọn để giữ đúng trần ngân sách 220 giờ GPU ở B2.5.

| Đối chứng | Vai trò và phạm vi chạy L4 | Nguồn và trạng thái mã (hồ sơ §7) | Tái hiện trung thực và chuyển thể | Cách tinh chỉnh |
|---|---|---|---|---|
| Mặc định sản xuất | Lõi L4 (1/8), ngoại lệ FCFS tách riêng khỏi phép so EDF | Tự hiện thực | Mọi camera lập chỉ mục tốc độ cố định, FCFS trên GPU | Không tinh chỉnh, cấu hình cố định |
| SimpleStream [21] | Lõi L4 (2/8), làn câu hỏi tức thời và đối chứng không lịch sử | Mã công khai | Giữ cửa sổ 1 fps, không lịch sử, cùng checkpoint chính, kèm phép kiểm không video | Chọn 2, 4 hoặc 8 frame trên tập phát triển (cùng ngân sách) |
| Lập chỉ mục đều kèm EDF | Lõi L4 (3/8), đối chứng chính 1 (hồ sơ §7) | Tự hiện thực | Cùng biểu diễn chỉ mục, pha so le, EDF có hết hạn và giới hạn $\theta$ | Tốc độ đều theo mức tải trên tập phát triển (cùng ngân sách) |
| Lọc theo thay đổi kiểu Reducto [10] | Lõi L4 (4/8), đối chứng chính 2 (hồ sơ §7) | Mã công khai | Giữ logic lọc mỗi camera trên lát hiệu chỉnh, tính đủ chi phí tải hiệu chỉnh, GPU EDF chung, không phân bổ chéo | Đặc trưng và ngưỡng trên tập phát triển (cùng ngân sách) |
| Chỉ mục rẻ kiểu Focus và Boggart [7], [8] | Lõi L4 (5/8), đối chứng chính 3 (hồ sơ §7), gồm biến thể chạy trên GPU và biến thể chạy chỉ mục trên CPU | Boggart công khai (giấy phép chưa kiểm), Focus chưa kiểm | Thay lớp vật thể đóng bằng truy xuất CLIP hoặc văn bản (ghi nhãn chuyển thể), tách con trỏ và bằng chứng cục bộ, tính đủ tải CPU ở nhánh CPU | Ngưỡng truy xuất và $K$ trên tập phát triển (cùng ngân sách) |
| Kéo muộn thuần ghép làn SimpleStream | Lõi L4 (6/8), đối chứng chính 4 (hồ sơ §7) | Tự hiện thực | Kéo theo thời điểm khi câu hỏi có mốc thời gian, quét tăng dần khi mơ hồ, kèm nhánh kéo đoạn nén H.264/GOP đo kích thước GOP thật và chi phí tìm, giải mã, truyền (hồ sơ §5 và §8) | Dùng làn tức thời đã khóa từ SimpleStream và thứ tự kéo theo hạn chót |
| Phân rã gần nhất Aperture + StreamAhead [6], [27], [23] | Lõi L4 (7/8), phân rã gần nhất (kèm nhánh chỉ mục cục bộ kiểu Aperture và Venus cho lớp thiết bị có NPU) | Mã gốc cả ba hệ chưa kiểm | Chuyển thể theo hồ sơ §7: giữ chỉ mục cục bộ (mô phỏng có khai báo với độ trễ và chi phí thiết bị đo được) kết hợp tính trước nhiều mức và ưu tiên câu hỏi trên GPU chung bảo toàn công việc kiểu StreamAhead | Nhịp chú thích, ngưỡng leo thang và mức tính trước trên tập phát triển (cùng ngân sách) |
| IndexShare (ours) | Lõi L4 (8/8), hệ thống đề xuất | Tự hiện thực | Không | Khớp $\pi, \phi, \Delta A^{\mathrm{tr}}_\ell, \Delta A^{\mathrm{ct}}_\ell$ và tham số thiết kế trên tập phát triển trong cùng ngân sách |
| AVA EKG [2] | Tham chiếu chất lượng ngoại tuyến (9/13, chạy tập con, ngoài lượt L4 chính) | Mã MIT | Do bước tìm kiểu agent mất 101,5 s trên A100 không đạt TTFT 1 s, giữ bản gốc làm tham chiếu chất lượng ngoại tuyến trên tập con, bản một lượt có hạn chót là chuyển thể tùy chọn | Theo bài gốc trên tập con |
| Oracle biết trước câu hỏi | Mô phỏng CPU Tầng B (10/13, 0 giờ L4 lượt chính) | Bộ giải ngoại tuyến khả thi tự hiện thực | Cùng ràng buộc nhân quả về frame đến, GPU, byte, vùng đệm và tập hành động khả thi (cận nới lỏng chỉ báo cáo kèm) | Hậu kiểm (biết trước câu hỏi) |
| Lập chỉ mục mọi frame, thêm GPU | Mô phỏng từ hồ sơ L4 (11/13, 0 giờ L4 thêm) | Tự hiện thực và tính toán | Mô phỏng chia GPU bằng đường cong phục vụ đo riêng, tính tiền từng GPU và uplink | Không tinh chỉnh |
| Ghép ngây thơ | Nhánh phát triển và ablation (12/13) | Tự hiện thực | Chỉ mục rẻ, kéo muộn và EDF tinh chỉnh độc lập từng phần | Từng phần trên tập phát triển |
| Kiểu ReKV [12] | Tùy chọn ngoài đường găng (13/13, chỉ chạy nếu còn dự phòng) | Mã công khai (giấy phép chưa kiểm) | Đỉnh 7B gốc 38 GB vượt L4 nên bản 0.5B (19 GB) hoặc chuyển thể 7B có giới hạn chỉ chạy thử nhỏ nếu còn dự phòng | Theo bài gốc nếu chạy |

Bốn đối chứng chính theo hồ sơ §7 được ánh xạ trực tiếp lên các dòng 3 đến 6 của bảng trên: lập chỉ mục đều kèm EDF, lọc theo thay đổi kiểu Reducto, chỉ mục rẻ kèm VLM (GPU và CPU), và kéo muộn thuần ghép làn tức thời của SimpleStream. Nhánh phân rã gần nhất Aperture + StreamAhead nằm ở dòng 7, và AVA EKG (101,5 s trên A100) giữ vai trò tham chiếu chất lượng ngoại tuyến trên tập con. Bộ tối ưu chung nhân quả (chỉ dùng thông tin tại thời điểm quyết định, không có trong hồ sơ §7) được ghi vào danh sách cần kiểm thêm ở B2.7. Mỗi dòng kết quả ghi rõ phần mềm gốc, chuyển thể hay mô phỏng từ hồ sơ đo.

Chỉ số chính là $R^{\mathrm{qk}}$ trên toàn tập câu hỏi quá khứ, kèm báo cáo riêng $R^{\mathrm{qk}}$ trên tập con câu hỏi thật sự cần lịch sử (đã loại các câu mà SimpleStream trả lời đúng khi không có lịch sử). Chỉ số phụ gồm $R^{\mathrm{tt}}$, độ chính xác từng lớp, recall@K của bằng chứng (với $K$ khóa trên tập phát triển), TTFT p50, p95 và p99, tỷ lệ hoàn tất đầy đủ và đúng trong 1 s và 4 s (tử số là số câu vừa đầy đủ vừa đúng trước mốc, báo tách biệt với tỷ lệ hoàn tất bất kể đúng sai và tách biệt với TTFT), độ trễ chỉ mục p95, thời gian GPU được cấp và bận, đỉnh VRAM, byte mỗi câu hỏi và mỗi phút camera, và $R^{\mathrm{qk}}$ của camera kém nhất để đo công bằng.

Đánh giá chạy ở ít nhất hai chế độ với các phối hợp tham số giả định lấy từ hồ sơ (§1, §4 và §8), tách bạch mức goodput tầng ứng dụng cố định với trace phát lại. Chế độ A có 8 camera, goodput tầng ứng dụng ổn định 8 Mbit/s (tham số giả định) và tải câu hỏi gieo theo nhãn. Theo tính toán trên giấy ở Phụ lục B.1 ($\rho = 0{,}80$, một lượt kéo 8 ảnh mất 378 ms), Chế độ A là chế độ ít tranh chấp dùng làm mốc kiểm chứng ổn định với mức lợi dự kiến nhỏ. Chế độ B có 16 camera (giả định), trace tín hiệu yếu CellReplay và tải cụm, đóng vai trò chế độ xung đột chính. Chế độ C ở 32 camera và goodput tầng ứng dụng giả định 24 Mbit/s dùng để kiểm độ nhạy.

Ablation gồm 10 phép bỏ hoặc thay từng phần của IndexShare: (1) bỏ điểm thay đổi (chỉ còn lịch sử câu hỏi), (2) bỏ lịch sử câu hỏi (chỉ còn điểm thay đổi), (3) bỏ thừa số $\phi$, (4) chỉ giữ một bậc chỉ mục, (5) thay kéo tăng dần và xếp theo giá trị bằng kéo FIFO, (6) bỏ vòng phản hồi bảo vệ $\bar{\rho}$, (7) bỏ sàn bảo vệ $f_{\min}$, (8) so cơ chế hạ cấp ($z_q = \text{hạ cấp}$) với bỏ thẳng ($z_q = \text{bỏ}$) khi không kịp kéo, (9) so phân bổ $r^{\mathrm{kéo}}_t$ động theo (10) với dự trữ $r^{\mathrm{kéo}}$ tĩnh, và (10) bỏ giới hạn lượt không ngắt được $\theta$. Phân tích độ nhạy quét các dải tham số giả định theo hồ sơ (§4 đến §5 và §8): $c_\ell$ trong khoảng 0,025 đến 0,200 GPU-s mỗi frame, $s_{\mathrm{e}}$ trong khoảng 0,24 đến 0,52 Mbit (tương ứng 30 đến 65 kB), tốc độ câu hỏi 0,1 đến 2 câu/s, $N$ từ 4 tới 32, $\theta$ ở 75 và 250 ms, tầm vùng đệm 250 đến 4.000 s, đồng thời phân tầng kết quả theo bốn tầng tuổi bằng chứng theo thiết kế. Chi phí điều khiển gồm thời gian CPU của Thuật toán 1 mỗi cửa sổ, byte tóm tắt điểm mỗi camera mỗi phút và thời gian GPU tra chỉ mục. Chi phí cho người dùng khác gồm $R^{\mathrm{tt}}$ so với sàn, TTFT p99 của câu hỏi tức thời và $R^{\mathrm{qk}}$ của camera kém nhất.

Giao thức có bốn bước. Thứ nhất, dữ liệu chia theo video gốc thành tập phát triển và tập xác nhận. Thứ hai, mọi nhánh có tinh chỉnh (gồm cả bước khớp $\pi, \phi, \Delta A^{\mathrm{tr}}_\ell, \Delta A^{\mathrm{ct}}_\ell$ của IndexShare) tinh chỉnh trên tập phát triển với cùng số cấu hình thử, rồi khóa. Thứ ba, một thẻ dự đoán ghi thứ hạng và hướng chênh lệch dự kiến của từng nhánh trên tập xác nhận, được commit với mã băm trước lượt xác nhận. Lượt xác nhận chạy một lần. Thứ tư, một agent khác chấm lại độc lập từ nhật ký thô, và Claude kiểm cuối. Chênh lệch báo bằng ước lượng ghép cặp và khoảng tin cậy 95% bootstrap theo cụm video. Mọi phát biểu chỉ áp dụng cho điều kiện đã đánh giá. Phép so có khoảng tin cậy cắt qua ngưỡng thực tế được báo là không kết luận.

#### B2.4. Kế hoạch tiến độ và cổng dừng

Kế hoạch chạy từ 01/2027 tới 09/2027. Gate 0 ở ba tuần đầu là Nội dung I. Mỗi tháng sau đó có một điều kiện đi tiếp. Nếu Gate 0 dừng, các tháng còn lại không tự động tiếp tục. Tác giả và cán bộ hướng dẫn quay lại bước chọn bài toán và phân bổ lại thời gian.

| Thời gian | Việc | Sản phẩm | Điều kiện đi tiếp |
|---|---|---|---|
| 01/2027, tuần 1 | Chỉ tải tập con dữ liệu cần cho Gate 0, tiền xử lý tách frame ngoại tuyến bằng CPU, kiểm tương thích AWQ và attention trên Kaggle T4 (`sm75`), kiểm nhãn, dựng thời điểm phát câu hỏi theo bốn tầng tuổi, khóa cấu hình đo | Manifest dữ liệu và nhãn, báo cáo kiểm T4, cấu hình khóa | Cấu hình được commit trước lượt đo |
| 01/2027, tuần 2 | Thử nhỏ (kèm đo $\theta$ trên vLLM) và phép thử ghép cặp trên một L4, không quá 8 giờ GPU | Nhật ký thô, điểm ghép cặp | Đủ các nhánh chính hoặc đã ưu tiên ba cổng |
| 01/2027, tuần 3 | Tính chỉ số, bootstrap theo cụm video, chấm lại độc lập | Báo cáo Gate 0 (ghi rõ trạng thái chờ của G3 với trace E1 gốc nếu chưa có tệp gốc) | Không cổng G1, G2, G3 nào dừng trên ô khóa và trace CellReplay thay thế, nhóm lối thoát không đóng tiền đề ở chế độ mục tiêu |
| 01/2027, tuần 4 | Tác giả và cán bộ hướng dẫn duyệt Gate 0, chốt tiêu chí Nội dung II trước khi đo | Quyết định có chữ ký của tác giả | Quyết định đi tiếp |
| 02/2027 | Nội dung II: đo $\pi$, $\phi$, $\Delta A^{\mathrm{tr}}_\ell$, $\Delta A^{\mathrm{ct}}_\ell$, dựng và kiểm mô hình sự kiện | Báo cáo insight, mô hình đã hiệu chỉnh | Tiêu chí Nội dung II đạt |
| 03/2027 | Nội dung III: hiện thực thành phần 1 và 2, kiểm đơn vị, chạy trong mô hình sự kiện | Mã thành phần 1 và 2 | Trong mô hình, IndexShare hơn lập chỉ mục đều kèm EDF trên tập phát triển |
| 04/2027 | Hiện thực thành phần 3, tích hợp vLLM, bộ định dạng uplink và CellReplay | Hệ thống chạy đầu cuối trên L4 | Câu hỏi tức thời giữ sàn trong thử nhỏ |
| 05/2027 | Nội dung IV và V: hiện thực hoặc chuyển thể 7 đối chứng lõi (có Aperture + StreamAhead và chỉ mục rẻ CPU/GPU), AVA ngoại tuyến tập con, ghi nhật ký chuyển thể (srsRAN ZMQ và ReKV là tùy chọn ngoài đường găng) | Thang đối chứng chạy được | Mọi đối chứng lõi chạy được trên tập phát triển |
| 06/2027 | Tinh chỉnh 6 nhánh có tham số (30 giờ GPU L4, cùng tối đa 5 cấu hình mỗi nhánh, gồm khớp $\pi, \phi, \Delta A^{\mathrm{tr}}_\ell, \Delta A^{\mathrm{ct}}_\ell$), khóa cấu hình, viết và commit thẻ dự đoán | Cấu hình khóa, thẻ dự đoán có mã băm | Thẻ được commit trước lượt xác nhận |
| 07/2027 | Lượt xác nhận một lần ở chế độ A và B cho 8 nhánh lõi (48 giờ GPU L4), chấm lại độc lập | Kết quả xác nhận, báo cáo chấm lại | Kết quả chấm lại khớp |
| 08/2027 | 10 ablation trên chế độ xung đột B, độ nhạy và chế độ C, chi phí điều khiển và chi phí cho người dùng khác, viết bản thảo | Bảng, hình, bản thảo đủ các mục | Mọi số trong bản thảo truy được về nhật ký |
| 09/2027 | Hoàn thiện bài, gói mã, kiểm số liệu lần cuối, nộp | Bài long paper, gói mã | Tác giả và cán bộ hướng dẫn duyệt bản nộp |

#### B2.5. Tài nguyên tính toán và dự toán

Dự toán dùng đơn giá on-demand 0,706832276 USD/giờ trong hồ sơ cho máy `g2-standard-4` (một L4, 4 vCPU, 16 GiB RAM) ở vùng Iowa, tại thời điểm tra 12/12/2026 (hồ sơ §6 và §8). Chỉ số giờ của Gate 0 lấy từ hồ sơ. Các dòng khác là ước lượng của bản thảo, kèm cách tính, và sẽ được ước lượng lại sau Gate 0 từ thời gian chạy đo được.

| Hạng mục | Giờ GPU L4 | Cách tính | Chi phí (USD) |
|---|---:|---|---:|
| Nội dung I (Gate 0) | 8 | Trần của hồ sơ, kỳ vọng 6 giờ | 5,65 |
| Nội dung II | 24 | Ước lượng: 3 ngày × 8 giờ đo đường cong phục vụ theo bậc, batch, $N$ và tín hiệu | 16,96 |
| Nội dung III và IV | 40 | Ước lượng: 20 lượt kiểm tích hợp và hồi quy × 2 giờ trên L4. Phần phát triển chạy trên CPU và Kaggle T4 sau kiểm tuần 1 | 28,27 |
| Nội dung V, tinh chỉnh trên tập phát triển (tháng 06) | 30 | Ước lượng: 6 nhánh có tinh chỉnh × 5 cấu hình trên tập phát triển × 1 giờ mỗi lượt (cùng ngân sách tinh chỉnh cho mọi nhánh) | 21,20 |
| Nội dung V, lượt xác nhận chính | 48 | Ước lượng: 8 nhánh lõi chạy L4 (7 đối chứng lõi và IndexShare) × 2 chế độ × 3 hạt giống × 1 giờ mỗi lượt | 33,93 |
| Nội dung V, ablation và độ nhạy | 48 | Ước lượng: 10 ablation × 3 hạt giống trên chế độ xung đột B × 1 giờ (30 giờ), cộng 18 giờ cho quét độ nhạy và chế độ C | 33,93 |
| Tổng | 198 | $198 \times 0{,}706832276$ | 139,95 |
| Trần có dự phòng | 220 | Thêm 22 giờ, khoảng 11,11% | 155,50 |

Bảng trên giữ nguyên trần 220 giờ GPU (155,50 USD) bằng cách cắt số nhánh chạy lượt chính trên L4 thay vì tự đặt trần cao hơn. Nếu chạy đủ toàn bộ 13 nhánh trong bảng Nội dung V trên L4 ở lượt chính ($13 \times 2 \times 3 \times 1 = 78$ giờ, 55,13 USD) thì tổng giờ trước khi tính tinh chỉnh đã lên 198 giờ (139,95 USD, dự phòng 22 giờ, khoảng 11,11%) và sẽ vượt trần 220 giờ ngay khi cộng 30 giờ tinh chỉnh tháng 06. Vì vậy đề tài chỉ đưa 8 nhánh lõi (7 đối chứng lõi và IndexShare) lên lượt chính L4 (48 giờ), giữ 5 nhánh còn lại ở dạng tham chiếu ngoại tuyến tập con (AVA), mô phỏng CPU hoặc hồ sơ đo (oracle, thêm GPU), phát triển nội bộ (ghép ngây thơ) hoặc tùy chọn ngoài đường găng (ReKV). Trong 8 nhánh lõi, mặc định FCFS không tinh chỉnh và kéo muộn thuần dùng làn tức thời đã khóa từ SimpleStream, nên 6 nhánh còn lại dùng chung ngân sách tinh chỉnh 5 cấu hình × 1 giờ trên L4 (30 giờ). Mức 1 giờ mỗi lượt là ước lượng cho phát lại 12 phút của $N$ camera cùng tập câu hỏi OVO-Bench và thời gian nạp mô hình, sẽ được cập nhật bằng thời gian đo thực ở Gate 0.

Chi phí đĩa lưu trữ, lưu lượng mạng ra ngoài, VM CPU riêng và thuế là chưa tính vì hồ sơ không có đơn giá cho các hạng mục này. Đề tài chỉ dùng đơn giá có trong hồ sơ (§6): ngoài `g2-standard-4` ở mức 0,706832276 USD/giờ, phương án dự phòng thêm RAM và vCPU là `g2-standard-8` ở mức 0,853624312 USD/giờ, tức tổng chi phí tính toán tăng khoảng 21% nếu dùng cho toàn bộ giờ (ước lượng: $0{,}853624312 / 0{,}706832276 \approx 1{,}21$).

Đề tài dự kiến dùng một GPU T4 trên Kaggle cho thử nhỏ mô hình 3B và phát triển sau khi kiểm tương thích AWQ và attention ở tuần 1 (nếu backend trên T4 `sm75` không chạy được thì chuyển toàn bộ bước phát triển sang mô hình CPU và lượt kiểm ngắn trên L4). Hạn mức giờ GPU miễn phí hằng tuần của Kaggle và Colab chưa được tra trong hồ sơ, nên cần kiểm trước khi lập lịch. Máy cá nhân thực hiện tiền xử lý ngoại tuyến (giải mã, tách frame, chuẩn bị nhãn), chạy mô hình sự kiện, phát lại uplink và bootstrap trên CPU để giảm tải cho `g2-standard-4`. Do kho dữ liệu gốc lớn (AVA-100 30,40 GB, OVO-Bench 199,62 GB, StreamingBench 202,55 GB theo hồ sơ §6), đề tài loại StreamingBench khỏi đường găng, chỉ tải tập con video cần cho Gate 0 bằng yêu cầu theo phần chia nhỏ, tách frame trước khi bật máy L4 và xóa tệp tạm sau phiên.

#### B2.6. Kiến thức cần chuẩn bị và phân công

Tác giả cần chuẩn bị năm mảng kiến thức. Thứ nhất là lý thuyết hàng đợi cơ bản: tải $\rho$, EDF, hàng đợi không ngắt được. Thứ hai là phục vụ VLM: token thị giác, prefill và decode, KV cache, batching trong vLLM. Thứ ba là mã hóa video: JPEG, GOP, bitrate. Thứ tư là phát lại trace di động theo cách của CellReplay. Thứ năm là thống kê ghép cặp và bootstrap theo cụm. Bài toán ba lô và thuật toán tham lam theo giá trị biên là nền cho Thuật toán 1.

Phân công theo vai trò hiện hành như sau.

| Người hoặc agent | Việc |
|---|---|
| Tác giả (Đoàn Văn Tài) | Quyết phạm vi, chốt mọi ngưỡng trước khi đo, duyệt từng cổng, ghi quyết định đi tiếp hoặc dừng, tự trả lời Phụ lục C |
| Cán bộ hướng dẫn (TS. Huỳnh Văn Đặng) | Duyệt tiền đề sau Gate 0, duyệt định vị và venue |
| Claude | Viết văn bản, điều phối, kiểm cuối mọi kết quả và mọi số trước khi vào văn bản |
| Codex | Viết mã, chạy thí nghiệm trên GCP và Kaggle, tra cứu tài liệu, kiểm chỉ đọc, chấm lại độc lập từ nhật ký thô |
| Gemini | Phản biện độc lập thiết kế và bản thảo |

Sau mỗi lượt chạy, một agent khác lượt chạy đó kiểm độc lập, và Claude kiểm cuối. Không agent nào ghi thay tác giả rằng tác giả đã đọc, đã hiểu hoặc đã duyệt.

#### B2.7. Rủi ro và phương án

| Rủi ro | Dấu hiệu sớm | Phương án |
|---|---|---|
| Câu hỏi trong benchmark không lệch theo camera và thời gian như ngoài thực tế | Ở Gate 0, kịch bản phẳng và kịch bản gieo theo nhãn cho khoảng dư như nhau | Báo riêng độ lệch của nhãn và độ lệch áp đặt. Dùng ForeSeaQA và MEVA làm đối chứng kiểu giám sát tùy chọn. Không phát biểu về độ lệch thật khi chưa có dữ liệu triển khai |
| Cửa sổ gần đạt điểm cao nhờ bằng chứng hiện tại hoặc tri thức sẵn có của mô hình | Đối chứng không lịch sử gần bằng mốc đủ bằng chứng trên câu truy ngược | Kiểm tập con với đủ bằng chứng, chỉ cửa sổ gần, lịch sử bị tráo và chỉ có câu hỏi. Chỉ tính chỉ số bằng chứng trên khoảng đã kiểm |
| Sai nút cổ chai GPU hoặc sai giả định truyền | Thời gian GPU mỗi frame đo được lệch xa các mức giả định 0,040 và 0,075 GPU-s | Đo dưới tải hỗn hợp thật, thêm nhánh chỉ mục trên CPU, ghi từng đoạn tải lên, tìm, giải mã, prefill và chờ |
| Chỉ mục rẻ hoặc chỉ mục cục bộ ở thiết bị lấp khoảng dư | Nhánh chỉ mục rẻ đạt sàn của cả hai lớp ở tải mục tiêu | Đánh giá phiên bản mạnh nhất khả thi, ghi nơi bài toán biến mất. Đây là kết quả dừng hợp lệ |
| Oracle phóng đại khoảng dư | Khoảng cách tới oracle lớn nhưng bộ dự báo nhân quả không lấp được | Oracle chỉ có hành động khả dụng. Tách recall của oracle khỏi độ đúng của mô hình. Kiểm tín hiệu nhân quả trước khi đề xuất bộ điều khiển |
| Lệch dòng thời gian do ghép archive, tải theo khoảng, giấy phép hoặc phát lại nén | Đồng hồ media không khớp nhãn | Khóa manifest và phiên bản, kiểm đồng hồ gốc, giữ đúng thời điểm phát lại, tuân điều khoản nguồn |
| Không có trace E1 gốc | Không tìm được tệp trace trong kho của nhóm | Dùng trace tín hiệu yếu CellReplay thay thế đã khai báo cho quyết định dừng G3, giữ điều kiện E1 gốc ở trạng thái chờ |
| Backend trên Kaggle T4 (`sm75`) không hỗ trợ AWQ hoặc attention đã chọn | Lỗi nạp mô hình khi kiểm tuần 1 | Phát hiện ngay ở tuần 1, chuyển phần phát triển sang mô hình CPU và các lượt kiểm ngắn trên L4 trong trần dự toán |
| Vượt ngân sách GPU | Giờ đã dùng vượt 80% trần của nội dung đang chạy (ngưỡng cảnh báo quản trị nội bộ do đề tài đặt trước để giữ 20% đệm ưu tiên cổng dừng, khóa trong cấu hình ngân sách) | Dừng ở trần 220 giờ, ưu tiên phép đo của cổng và 8 nhánh lõi, cắt nhánh tùy chọn và không tự nâng trần |
| Xuất hiện công trình mở rộng Aperture hoặc StreamAhead sang nhiều camera | Phiên bản sau của hai bài, hoặc bài khác trên arXiv | Tìm lại theo quy trình của hồ sơ mỗi tháng, định vị lại, giữ đóng góp đo lường |

Danh sách công trình và đối chứng cần kiểm thêm ngoài danh mục B4 (không trích dẫn trong bản này vì chưa nằm trong `dossier/refs.csv`) gồm: TrafficLens (tìm thấy ở truy vấn S12 của `dossier/SEARCH_LOG.md`), GOPAgen và AdaAlloc (tìm thấy ở truy vấn S15), bộ sinh câu hỏi CrossView cho tập MEVA (nhắc ở hồ sơ §6 nhưng giấy phép mã chưa kiểm), đối chứng bộ tối ưu chung nhân quả chỉ dùng thông tin tại thời điểm quyết định (nêu ở `inputs/SYSTEM_CHECKS.md` mục 4 nhưng chưa đặc tả trong hồ sơ §7), và đợt rà soát lại kỷ yếu NSDI, MobiCom, MobiSys, INFOCOM giai đoạn 2025 đến 2026 sau khi 11 trên 24 truy vấn học thuật ở `dossier/SEARCH_LOG.md` gặp lỗi công cụ.

### B3. Kết quả dự kiến

#### B3.1. Đóng góp khoa học dự kiến

Mỗi đóng góp gắn với một câu hỏi con và với điều kiện của nó.

1. Đóng góp 1 (RQ1). Chúng tôi đo khoảng dư giữa luật đơn giản mạnh nhất đã tinh chỉnh và oracle biết trước câu hỏi, và điểm bão hòa của một GPU L4, cho câu hỏi quá khứ trên nhiều camera dùng chung uplink và GPU. Đóng góp này có giá trị kể cả khi Gate 0 dừng. Khi đó kết quả là một phép đo âm có điều kiện, chỉ ra vùng tham số mà lập chỉ mục đều kèm EDF, chỉ mục rẻ hoặc kéo muộn đã đủ.
2. Đóng góp 2 (RQ2, nếu qua Gate 0). Chúng tôi đo độ lệch câu hỏi theo camera và thời gian, khả năng dự báo của tín hiệu nhân quả, và vùng hỏng của kéo muộn theo goodput tầng ứng dụng, cỡ cụm câu hỏi và tầm vùng đệm.
3. Đóng góp 3 (RQ3, nếu qua Gate 0 và Nội dung II). Chúng tôi thiết kế và đánh giá IndexShare với ba thành phần, mỗi thành phần trả lời một thách thức đã đo, so với thang đối chứng ở ít nhất hai chế độ.
4. Đóng góp 4. Chúng tôi xây một hệ phát lại có đồng hồ chung cho frame, câu hỏi, byte và thời gian GPU, và công bố nhật ký trong giới hạn giấy phép dữ liệu. Báo cáo khảo sát ghi chưa có dữ liệu công khai đồng bộ theo frame từ uplink tới hàng đợi GPU và chất lượng (hạn chế L7).

#### B3.2. Sản phẩm dự kiến

Sản phẩm gồm mã nguồn của IndexShare, mã hệ phát lại và các chuyển thể đối chứng có ghi rõ chuyển thể. Sản phẩm dữ liệu gồm manifest, thời điểm phát câu hỏi đã dựng, nhãn khoảng bằng chứng đã kiểm tay và nhật ký thô. Video gốc không được phân phối lại khi giấy phép không cho phép. Sản phẩm chính là một bài long paper.

Venue mục tiêu là ACM MobiSys hoặc USENIX NSDI. Lý do nằm ở cách các bài gần nhất được đánh giá ở hai venue này. AVA (NSDI 2026) dùng benchmark công khai cộng một tập dữ liệu do nhóm dựng và đo trên GPU thật [2]. Boggart (NSDI 2023) đánh giá trên 8 cảnh với GPU GTX 1080 [8]. Remembrall (NSDI 2026) đo trên Jetson Nano [29]. ARMA (MobiSys 2025) kết hợp đo uplink 5G thương mại với 4 UE chạy qua sóng thật [4]. Venue dự phòng là IEEE INFOCOM hoặc tạp chí IEEE TMC. Theo phép đếm tiêu đề 2024 đến 2026, INFOCOM có 20 và TMC có 19 tên bài về LLM và VLM ở edge, nhiều nhất trong các venue được đếm. TMC dẫn đầu chủ đề phân tích video với 31 tên bài (file `inputs/S3_TREND.md`). Rủi ro về venue là các hội nghị hệ thống hàng đầu thường đòi hệ thử nghiệm thật. Đánh giá của đề tài dùng GPU thật và uplink phát lại, chưa có RAN thật và camera triển khai thật. Nhận định về yêu cầu của hội đồng chương trình là ý kiến của lane G6 trong khảo sát, chưa được kiểm.

#### B3.3. Khả năng ứng dụng

Kết quả có thể dùng ở ba nhóm ứng dụng: giám sát công trường hoặc cổng ra vào với nhiều camera cố định không có NPU, trợ lý trên kính thông minh công suất thấp và đội robot gửi video về một edge chung. Với nhà vận hành edge, bộ phân bổ của IndexShare là một mô-đun đặt trên máy chủ phục vụ VLM, không cần sửa RAN hay firmware camera. Phép đo của Nội dung I và II còn có giá trị độc lập với hệ thống. Nó cho nhà vận hành biết khi nào nên mua thêm GPU, khi nào một chỉ mục rẻ là đủ, và khi nào phân bổ theo camera đáng làm.

### B4. Tài liệu tham khảo

[1] Y. Li et al., “OVO-Bench: How Far is Your Video-LLMs from Real-World Online Video Understanding?” *CVPR*, 2025, arXiv:2501.05510.

[2] Y. Yan et al., “AVA: Towards Agentic Video Analytics with Vision Language Models,” *NSDI*, 2026, arXiv:2505.00254.

[3] H. Yet et al., “SLA-Aware Distributed LLM Inference Across Device-RAN-Cloud,” *arXiv*, 2026, arXiv:2602.23722.

[4] J. Yi et al., “Towards End-to-End Latency Guarantee in MEC Live Video Analytics with App-RAN Mutual Awareness,” *MobiSys*, 2025, doi: 10.1145/3711875.3729139.

[5] S. Bai et al., “Qwen2.5-VL Technical Report,” *arXiv*, 2025, arXiv:2502.13923.

[6] M. Zhang et al., “Aperture: A Zero-Streaming Edge-Cloud System for Open-World Video Queries,” *arXiv*, 2026, arXiv:2612.10795.

[7] K. Hsieh et al., “Focus: Querying Large Video Datasets with Low Latency and Low Cost,” *OSDI*, 2018, [Online]. Available: <https://www.usenix.org/conference/osdi18/presentation/hsieh>

[8] N. Agarwal et al., “Boggart: Towards General-Purpose Acceleration of Retrospective Video Analytics,” *NSDI*, 2023, [Online]. Available: <https://www.usenix.org/conference/nsdi23/presentation/agarwal-neil>

[9] M. Xu et al., “Video Analytics with Zero-streaming Cameras,” *USENIX ATC*, 2021, arXiv:1904.12342.

[10] Y. Li et al., “Reducto: On-Camera Filtering for Resource-Efficient Real-Time Video Analytics,” *SIGCOMM*, 2020, doi: 10.1145/3387514.3405874.

[11] H. Park et al., “ForeSea: AI Forensic Search with Multi-modal Queries for Video Surveillance,” *arXiv*, 2026, arXiv:2603.22872.

[12] S. Di et al., “Streaming Video Question-Answering with In-context Video KV-Cache Retrieval,” *ICLR*, 2025, arXiv:2503.00540.

[13] J. Chen et al., “VideoLLM-online: Online Video Large Language Model for Streaming Video,” *CVPR*, 2024, arXiv:2406.11816.

[14] H. Zhang et al., “Flash-VStream: Memory-Based Real-Time Understanding for Long Video Streams,” *arXiv*, 2024, arXiv:2406.08085.

[15] H. Zhang et al., “Flash-VStream: Efficient Real-Time Understanding for Long Video Streams,” *ICCV*, 2025, arXiv:2506.23825.

[16] Y. Yang et al., “StreamMem: Query-Agnostic KV Cache Memory for Streaming Video Understanding,” *arXiv*, 2025, arXiv:2508.15717.

[17] Z. Ning et al., “LiveVLM: Efficient Online Video Understanding via Streaming-Oriented KV Cache and Retrieval,” *DAC*, 2026, doi: 10.1145/3770743.3804012.

[18] R. Xu et al., “StreamingVLM: Real-Time Understanding for Infinite Video Streams,” *ICLR*, 2026, arXiv:2510.09608.

[19] R. Qian et al., “Dispider: Enabling Video LLMs with Active Real-Time Interaction via Disentangled Perception, Decision, and Reaction,” *CVPR*, 2025, arXiv:2501.03218.

[20] A. Jeddi et al., “Memryoshka: Adaptive-Fidelity Video Memory for Streaming VLMs,” *arXiv*, 2026, arXiv:2611.35456.

[21] Y. Shen et al., “A Simple Baseline for Streaming Video Understanding,” *arXiv*, 2026, arXiv:2604.02317.

[22] J. Lin et al., “StreamingBench: Assessing the Gap for MLLMs to Achieve Streaming Video Understanding,” *arXiv*, 2024, arXiv:2411.03628.

[23] S. Ye et al., “Venus: An Efficient Edge Memory-and-Retrieval System for VLM-based Online Video Understanding,” *arXiv*, 2025, arXiv:2512.07344.

[24] K. Xiao et al., “UniOVA: Universal On-demand Video Analytics with Edge-Cloud Collaborative Multimodal LLM,” *PACM IMWUT*, 2026, doi: 10.1145/3831640.

[25] M. Zhang et al., “QuickGrasp: Responsive Video-Language Querying Service via Accelerated Tokenization and Edge-Augmented Inference,” *arXiv*, 2026, arXiv:2603.00126.

[26] S. Abdelwahab, “Storing Less, Finding More: How Novelty Filtering Improves Cross-Modal Retrieval on Edge Cameras,” *arXiv*, 2026, arXiv:2603.29631.

[27] H. Fan et al., “StreamAhead: Real-Time Streaming Video Question Answering via Adaptive Precomputation,” *arXiv*, 2026, arXiv:2610.25551.

[28] Y. Li et al., “Shared Context, Separate Engines: Stateful Streaming Inference for Multimodal LLMs on Edge SoCs,” *arXiv*, 2026, arXiv:2610.35309.

[29] M. Ramanujam et al., “Remembrall: Leaning into Memory for Accurate Video Analytics on System-on-Chip GPUs,” *NSDI*, 2026, [Online]. Available: <https://www.usenix.org/system/files/nsdi26-ramanujam.pdf>

[30] H. Qiu et al., “ModServe: Modality- and Stage-Aware Resource Disaggregation for Scalable Multimodal Model Serving,” *arXiv*, 2025, arXiv:2502.00937.

[31] Y. Zhang et al., “HorizonServe: Coordinating Request Scheduling with GPU Sharing for Omni-Model Serving,” *arXiv*, 2026, arXiv:2608.01785.

[32] J. Wu et al., “Artic: AI-oriented Real-time Communication for MLLM Video Assistant,” *arXiv*, 2026, arXiv:2602.12641.

[33] W. Sentosa et al., “CellReplay: Towards accurate record-and-replay for cellular networks,” *NSDI*, 2025, [Online]. Available: <https://www.usenix.org/conference/nsdi25/presentation/sentosa>

## Phụ lục

### Phụ lục A. Bảng so sánh chi tiết các công trình gần nhất

Bảng lấy từ hồ sơ (§2 và §3), giữ thiết lập phần cứng, quyết định, trích dẫn tự giới hạn phạm vi và giả định mà IndexShare bỏ đi. Các số đo chi tiết cùng vị trí trong bài đã trình bày theo từng nhánh ở B1.2 nên không lặp lại.

| Công trình | Thiết lập và phần cứng | Quyết định chính | Câu tự ghi phạm vi | Giả định IndexShare bỏ đi |
|---|---|---|---|---|
| AVA, NSDI 2026 [2] | Video dài lưu sẵn, một EKG/video, 2× A100 hoặc 1× RTX 4090/3090 | Chia đoạn, cập nhật EKG, truy xuất ba góc nhìn và tìm đồ thị | "computationally expensive" (§8, tr. 14) | Frame đã ở edge, không có uplink camera hay câu hỏi cạnh tranh |
| ReKV, ICLR 2025 [12] | Một video 1 giờ RVS-Ego, 0,5 fps, A100 80 GB FP16 | Đẩy KV ra RAM/đĩa, truy xuất số khối cố định theo câu hỏi | "our method retrieves a fixed number of frames" (Phụ lục C, tr. 16) | Một luồng, mọi frame nạp đủ độ trung thực |
| SimpleStream, arXiv 2026 [21] | OVO-Bench và StreamingBench, chỉ thấy tiền tố đã phát | Giữ 2, 4 hoặc 8 frame gần nhất ở 1 fps | "does not introduce a new memory-centric architecture" (§8, tr. 11) | Chỉ có bằng chứng gần, không giữ lịch sử |
| VideoLLM-online, CVPR 2024 (bản arXiv Llama-3) [13] | Hội thoại Ego4D, từng luồng riêng, A100 và RTX 3090 | Nói hay im ở từng frame, giữ trạng thái hội thoại | Thước đo "are not so effective for evaluating more complicated, free-form online conversation scenarios" (§4, tr. 8) | Mỗi GPU một luồng |
| OVO-Bench, CVPR 2025 [1] | Nhãn thời điểm hỏi, FlashVStream trên 1 A100, các mô hình khác trên 4 A100 | Benchmark, không quyết định | Ràng buộc nhãn "hinder diversity and can cause potential bias" (§9) | Không có radio và lập lịch GPU dùng chung |
| StreamingBench, arXiv 2024 [22] | 900 video, 18 tác vụ, cấu hình suy luận theo mô hình | Benchmark, không quyết định | "falls significantly short of human-level performance" (§5, tr. 11) | Không có hàng đợi hay uplink chung |
| Focus, OSDI 2018 [7] | 14 luồng 12 giờ, Tesla P100 trên Azure | CNN rẻ lúc nạp, CNN tham chiếu kiểm lúc hỏi | "We do not evaluate the bottom 5% classes" (§6.1, tr. 11) | Video đã lưu, truy vấn tập đóng, không có hạn chót 1 s |
| Boggart, NSDI 2023 [8] | 8 cảnh, Xeon 5220 và GTX 1080 8 GB | Chỉ mục chuyển động CPU, frame đại diện lúc hỏi | Cải thiện nhãn điểm ảnh "we leave implementing this to future work" (§4, tr. 7) | Truy vấn hồi cứu, không có câu hỏi tức thời tranh GPU |
| DIVA, ATC 2021 [9] | 15 video 48 giờ, Raspberry Pi 3/Odroid và Titan V | Mốc thưa lúc ghi, tải lên tăng dần lúc hỏi (bài báo cáo 89 lần, §8.1) | "querying very short video ranges, e.g., minutes" có thể kém (§3) | Truy vấn sau khi ghi, không có hạn chót 1 s |
| Aperture, arXiv 2026 [6] | Jetson AGX Orin nạp, RTX PRO 6000 đám mây, uplink 14 Mbit/s | Chú thích lúc nạp, leo thang từ văn bản lên điểm ảnh và số frame tải lên | "Every query is posed after the replay of its video" (§5.1, tr. 9) | Thiết bị có NPU mạnh, một phiên mỗi lượt, không có GPU edge chung đang nạp |
| Venus, arXiv 2025 (v2 2026) [23] | Jetson AGX Orin, đường truyền cố định 100 Mbit/s tới đám mây | Phân đoạn cảnh, gom cụm, bộ nhớ phân cấp và chọn frame đa dạng (§§III đến V) | Đường truyền cố định 100 Mbit/s, một thiết bị (đọc §§III đến V) | Uplink ổn định cao, không có nhiều camera cạnh tranh |
| UniOVA, PACM IMWUT 2026 [24] | Nguyên mẫu camera, Jetson và A100 | Mã hóa theo vùng quan tâm, truy xuất theo câu hỏi chia edge và đám mây (§§3 đến 6) | Chưa thấy thí nghiệm tranh chấp nhiều camera trong mục đã kiểm (§§3 đến 6, §8) | Độ trễ nhiều giây, không chia ngân sách giữa nhiều camera |
| Storing Less, arXiv 2026 [26] | Camera biên, mật độ lưu trữ tương đương | Lọc theo độ tương tự trên luồng tại camera (§§2 đến 4) | Chỉ đánh giá truy xuất Hit@5, không đo QA theo hạn chót | Không có lập lịch GPU/uplink chung hay câu hỏi tương tác |
| StreamAhead, arXiv 2026 [27] | Một luồng, RTX 6000 Ada 48 GiB, Qwen3-VL-8B | Mức tính trước theo đoạn, đặt biểu diễn ở RAM/GPU, ưu tiên việc câu hỏi | "Offline profiles also assume a stable workload" (§VIII, tr. 10) | Một luồng, không phân bổ uplink, tải ổn định |

### Phụ lục B. Tính toán trên giấy

Mọi số trong phụ lục này là tính toán từ giả định có nhãn của hồ sơ (§4 đến 5), chạy bằng `dossier/calc/escape_options.py` (147 dòng kết quả, các phép kiểm trong mã đều qua). Đây là tính toán, chưa phải phép đo. Bản thảo đã tính lại các điểm chính.

B.1. Tải GPU. Với $\rho = N f c_i + \lambda c_q$, $f = 1$ frame/s, $\lambda c_q = 1 \times 0{,}20 = 0{,}20$, tải GPU tính bằng GPU-s mỗi giây là:

| Bậc lập chỉ mục | 4 camera | 8 camera | 16 camera | 32 camera |
|---|---:|---:|---:|---:|
| 7B, 75 ms GPU mỗi frame (giả định) | 0,50 | 0,80 | 1,40 | 2,60 |
| 3B, 40 ms GPU mỗi frame (giả định) | 0,36 | 0,52 | 0,84 | 1,48 |
| Chỉ mục rẻ trên GPU, 10 ms mỗi frame (giả định) | 0,24 | 0,28 | 0,36 | 0,52 |

Ở 1 frame/s, với tải câu hỏi tương tác giả định 0,20 GPU-s/s và chi phí 7B giả định 0,075 GPU-s mỗi frame, mô hình 7B không quá tải trung bình khi $N < (1 - 0{,}20) / 0{,}075 = 10{,}67$, tức tối đa 10 camera nguyên. Với trần vận hành giả định 0,8, vừa được 8 camera ở 1 frame/s và 16 camera ở 0,5 frame/s. Ở 16 camera, thời gian phục vụ dưới 50 ms mỗi frame tránh quá tải trung bình, và dưới 37,5 ms giữ được 20% khoảng trống. Ngưỡng G2 (32 camera dùng dưới 50% thời gian GPU cấp riêng cho lập chỉ mục) đòi dưới $0{,}5 / 32 = 15{,}625$ ms mỗi frame ở 1 frame/s. Nếu trần 50% áp cho tổng tải gồm cả tải giả định 0,20 GPU-s/s của câu hỏi tương tác thì phần còn cho lập chỉ mục là 0,30 GPU-s/s, cận giảm còn $9{,}375$ ms mỗi frame.

B.2. Neo cho chi phí lập chỉ mục. AVA dựng đồ thị ở 4,4 fps trên một RTX 4090 với đầu vào 2 fps (§7.3.5) [2]. Aperture báo một lượt chú thích 16 token cho một frame bằng Qwen3.5-2B mất khoảng $23/30 \approx 0{,}77$ s trên Jetson AGX Orin (§2.2) [6]. UniOVA báo ViT-B/32 TensorRT mất 7,52 ms trên Jetson Xavier NX 8 GB (§6.4) [24]. Chưa có số đo khớp cho mô hình 3B hoặc 7B trên một L4. Hồ sơ vì vậy giả định 0,040 GPU-s mỗi frame cho 3B, 0,075 cho 7B có batch, 0,010 cho chỉ mục rẻ, và quét 0,025 đến 0,200.

B.3. Tính toán và bộ nhớ. Ước lượng trong hồ sơ §4.1 và §4.6 cho thấy ở mức ảnh tĩnh 448×448 (256 token), prefill ngôn ngữ của một ảnh với mô hình 7B cần khoảng $2 \times 7 \times 10^9 \times 256 \approx 3{,}58 \times 10^{12}$ FLOP, nên 16 ảnh mỗi giây cần 57,3 TFLOP/s (bằng 47,4% mốc đỉnh dày 121 TFLOP/s dùng cho L4). Song song, ở mức video ghép cặp (patch thời gian 2, 128 token mỗi giây nguồn), 16 luồng chỉ cần khoảng 28,7 TFLOP/s cho prefill ngôn ngữ. Nếu mỗi bước giải mã BF16 đọc 14 GB trọng số không dùng lại ở băng thông tham chiếu 300 GB/s, sàn băng thông là $14 / 300 \approx 46{,}7$ ms mỗi bước batch. Batching chia lượt đọc này cho nhiều chuỗi, nên mức 21,4 bước mỗi giây áp dụng cho các bước batch dùng chung trọng số. Về bộ nhớ, ước lượng KV thô BF16 mỗi token là $\text{số lớp} \times 2 \times \text{số KV head} \times 128 \times 2$ byte, tức 36 KiB (3B) và 56 KiB (7B) mỗi token (hồ sơ §4.2). Ở 1 frame/s, ước lượng KV thô mỗi camera là 9,44 MB/s (3B) và 14,68 MB/s (7B) cho ảnh tĩnh 256 token, còn cho video ghép cặp 128 token giảm một nửa xuống 4,72 MB/s (3B) và 7,34 MB/s (7B). Với 16 camera ở mức ảnh tĩnh và vùng dự trữ 6 GiB (giả định), KV 7B thô đầy sau 27,4 s. ReKV báo 18,8 GB/h và 4,0 GB/h KV đẩy ra cho hai mô hình, tức 5,22 và 1,11 MB/s [12]. Ngược lại, khi lưu văn bản chú thích và chỉ mục thay vì KV thô, Aperture báo chỉ cần 0,74 đến 0,75 MB/giờ cho chú thích và 102 đến 111 MB/giờ cho chỉ mục thị giác trên CG-Bench và Video-MME (§5.5) [6].

B.4. Thời gian còn lại. Với TTFT 1 s, 80 ms cố định, 120 ms truy xuất ở thiết bị và 200 ms phục vụ câu hỏi (đều là giả định), còn 600 ms cho truyền và chờ. Một lượt lập chỉ mục không ngắt được dài 75 ms làm còn 525 ms. Lượt dài 250 ms làm còn 350 ms.

B.5. Uplink. Dự trữ goodput tầng ứng dụng cho câu hỏi tức thời là $1 \times 4 \times 0{,}096 = 0{,}384$ Mbit/s (mỗi ảnh nhỏ giả định 12 kB bằng 0,096 Mbit theo đơn vị thập phân). Với goodput tầng ứng dụng chung $C$ (Mbit/s), phần còn cho kéo ở trạng thái tải đều (ký hiệu $C_r$, tương ứng $C^{\mathrm{kéo}}_t$ trong (8)) là $C_r = C - 0{,}384 - 0{,}096\, N f$ khi gửi ảnh nhỏ 0,096 Mbit. Kéo $k$ ảnh bằng chứng 45 kB (0,36 Mbit mỗi ảnh) mất $0{,}36\, k / C_r$ giây trước khi tính chờ.

| Goodput tầng ứng dụng chung | Phần còn cho kéo, không gửi ảnh nhỏ | Một lượt kéo 8 ảnh | Hai lượt kéo 8 ảnh cùng lúc | Một lượt kéo 60 ảnh |
|---|---:|---:|---:|---:|
| 2 Mbit/s | 1,616 Mbit/s | 1,782 s | 3,564 s | 13,366 s |
| 8 Mbit/s | 7,616 Mbit/s | 0,378 s | 0,756 s | 2,836 s |
| 24 Mbit/s | 23,616 Mbit/s | 0,122 s | 0,244 s | 0,915 s |

Khi thêm 8 ảnh nhỏ mỗi giây, phần còn cho kéo ở 8 Mbit/s giảm xuống 6,848 Mbit/s, và một lượt kéo 8 ảnh mất 421 ms. Ở 8 Mbit/s, một lượt kéo 8 ảnh vừa cửa sổ 600 ms, còn dư 222 ms (không gửi ảnh nhỏ) hoặc 179 ms (có 8 ảnh nhỏ mỗi giây). Hai lượt cùng lúc cần 756 ms hoặc 841 ms nên không cùng kịp, kể cả khi GPU rảnh. Sáu mươi ảnh JPEG là 21,6 Mbit, nên muốn vừa 600 ms cần ít nhất 36 Mbit/s goodput tầng ứng dụng dành riêng cho lượt kéo đó. Nếu ảnh bằng chứng 30 đến 65 kB (0,24 đến 0,52 Mbit), một lượt kéo 8 ảnh cần 3,20 đến 6,93 Mbit/s goodput còn lại. Một đoạn 60 s ở bitrate camera 2,11 Mbit/s là 126,6 Mbit, còn một đoạn 2 s là 4,22 Mbit trước chi phí đóng gói và tìm.

B.6. Mô hình chất lượng minh họa. Một khoảng 1 s chứa bằng chứng cần thiết. Một bộ lấy mẫu tốc độ cố định với pha ngẫu nhiên trúng khoảng đó với xác suất $\min(1, f \times 1\ \mathrm{s})$. Có bằng chứng thì độ chính xác là 85% (giả định), không có thì 25%, mức đoán của câu hỏi bốn lựa chọn. Vì vậy $A(p) = 0{,}25 + 0{,}60\, p$ với $p$ là recall bằng chứng. Sàn minh họa với hệ số sàn giả định $\beta = 0{,}90$ là $0{,}90 \times 0{,}85 = 0{,}765$, đòi $p \ge (0{,}765 - 0{,}25)/0{,}60 \approx 85{,}83\%$ (chính xác khoảng 85,8333%, làm tròn lên 85,9% cho cận cần đạt) khi mọi câu trả lời kịp hạn.

| Lối thoát | Recall $p$ | Độ chính xác khi không trễ hạn | Mất so với 85% | Điều kiện và ghi chú |
|---|---:|---:|---:|---|
| Chỉ cửa sổ gần (SimpleStream) | 0 | 25% | 60 điểm phần trăm | Trên benchmark thật, truy ngược vẫn đạt 54,9% (Bảng 1 đến 2 của SimpleStream) |
| Lập chỉ mục đều kèm EDF, 16 camera, tải giả định 0,8 | 0,50 | 55% | 30 điểm phần trăm | 0,5 frame/s mỗi camera, trước khi kéo thêm |
| Lọc theo thay đổi, câu hỏi lệch về 4 camera bận | 0,70 | 67% | 18 điểm phần trăm | Cùng 8 frame/s tổng. Nếu câu hỏi phân bố đều giữa camera, recall về 50% như phân bổ đều |
| Kéo muộn mù 8 trong 60 frame | 0,133 | 33% | 52 điểm phần trăm | Câu hỏi có thời điểm và 8 frame trúng bằng chứng thì một câu hỏi đơn lẻ đạt 85% ở 8 hoặc 24 Mbit/s |
| Chỉ mục rẻ kèm VLM | 0,90 (giả định) | 79% | 6 điểm phần trăm | Vượt sàn nếu bằng chứng ứng viên đã ở edge và ít nhất $0{,}765/0{,}79 \approx 96{,}84\%$ (chính xác khoảng 96,8354%, làm tròn lên 96,9%) câu trả lời đúng có TTFT kịp hạn. Nếu chỉ giữ con trỏ, phép tính kéo 421 ms áp dụng |
| Lập chỉ mục mọi frame, thêm GPU | 1,00 | 85% | 0 | 16 camera chia đều cho hai L4 cho tải 0,70 mỗi GPU. 32 camera cần ba GPU để qua tải trung bình, bốn GPU để mọi GPU dưới 80%. Uplink ở 32 camera cần 3,456 Mbit/s nên link 2 Mbit/s vẫn quá tải |
| Chú thích cục bộ và kéo có chọn lọc (kiểu Aperture) | Chưa đo | Chưa đo | Chưa đo | Trong Aperture, chỉ nhìn văn bản hoàn tất trung bình 1,52 và 1,27 s với 54,3% và 67,9% trên CG-Bench và Video-MME, ở thí nghiệm ngân sách 4,5 s (Bảng 3). Cần đo lại cho hạn chót 1 s trên L4 |

Theo các phép tính này, bài toán có thể tồn tại ở 16 camera, 1 frame/s, mô hình 7B ($\rho = 1{,}40$). Ở đó phân bổ đều trên một GPU ở tải 0,8 chỉ phủ một nửa sự kiện, còn kéo muộn ngắn kịp khi đơn lẻ ở khoảng 8 Mbit/s nhưng quá tải khi hai câu hỏi đến cùng lúc. Bài toán có thể biến mất ở 4 camera ($\rho = 0{,}50$), khi batching mạnh hơn, khi chỉ mục rẻ đạt sàn của từng lớp, khi câu hỏi có thời điểm và đường truyền tốt, khi thiết bị tự lập chỉ mục, hoặc khi thêm GPU vừa túi tiền trong giới hạn của uplink. Nếu uplink không mang nổi cả bằng chứng nhỏ nhất, hoặc mô hình sai ngay cả khi có đủ bằng chứng, không bộ lập lịch nào sửa được.

B.7. Chi phí. Với đơn giá dự toán 0,706832276 USD/giờ trong hồ sơ, 6 giờ là 4,24 USD, 8 giờ là 5,65 USD, 24 giờ là 16,96 USD, 48 giờ là 33,93 USD, 198 giờ là 139,95 USD và trần 220 giờ là 155,50 USD.

### Phụ lục C. Ba câu hỏi kiểm tra cho tác giả

Tác giả trả lời bằng lời của mình trước khi bản thuyết minh này được xem là đã xác nhận.

1. SimpleStream không giữ frame nào ngoài cửa sổ gần, nhưng vẫn đạt 54,9% trên nhóm truy ngược của OVO-Bench. Điều này có thể do những nguyên nhân nào, và Gate 0 phải thêm phép đối chứng nào để khoảng dư đo được không bị phóng đại hoặc thu nhỏ?
2. Trong $v_{n,\ell,t} = \pi_{n,t}[(1 - \phi_{n,t})\Delta A^{\mathrm{tr}}_\ell + \phi_{n,t}\Delta A^{\mathrm{ct}}_\ell]$, nếu đường truyền tốt và mọi câu hỏi đều ghi thời điểm, thừa số nào gần 0, số hạng chú thích thay đổi ra sao và đối chứng nào khi đó nên thắng? Hãy tự tính lại thời gian kéo 8 ảnh 45 kB (0,36 Mbit mỗi ảnh) ở 8 Mbit/s và ở 24 Mbit/s, với dự trữ 0,384 Mbit/s cho câu hỏi tức thời.
3. Aperture và StreamAhead mỗi bài đã giải quyết phần nào của bài toán, và IndexShare bỏ giả định nào của mỗi bài? Nếu một bài sau này mở rộng StreamAhead sang nhiều camera nhưng vẫn không phân bổ uplink, đóng góp nào của đề tài vẫn còn?

Ghi chú cho tác giả trước khi khóa Gate 0: bản thảo giữ nguyên các ngưỡng số của hồ sơ §8 (5 điểm phần trăm ở G1, 32 camera với dưới 50% thời gian GPU lập chỉ mục ở G2, và 95% ở G3). Hai câu hỏi mở chờ tác giả xác nhận trước khi đo. Thứ nhất, có bổ sung ngưỡng chặt hơn từ phản biện (`review/CRITIQUE_gemini.md`, không áp dụng trong bản này, gồm đề xuất nâng G1 lên 8 điểm phần trăm hoặc đặt thêm mốc dừng ở 16 camera dưới 70% GPU) hay giữ nguyên bộ ngưỡng của hồ sơ. Thứ hai, xác nhận tổ hợp ô khóa cho G1 ($N = 16$ camera giả định ở tốc độ nạp giả định 1 frame/s, goodput tầng ứng dụng giả định 8 Mbit/s và trace tín hiệu yếu CellReplay, kịch bản gieo theo nhãn và kịch bản cụm, xét riêng từng ô) vốn do đề tài chọn từ các giá trị và kịch bản trong hồ sơ §8 để khóa trước khi chạy.

### Phụ lục D. Nguồn gốc

Bản thuyết minh do Claude soạn ngày 12/12/2026 theo brief `BRIEF.md` (Brief W), dàn ý `W_OUTLINE.md` và quy tắc `RULE_3C.md`. Nguồn bằng chứng gồm hồ sơ D_C_IndexShare do Codex chuẩn bị ngày 12/12/2026 (`dossier/DOSSIER.md`, `dossier/refs.csv` với 33 tài liệu, `dossier/SEARCH_LOG.md`, `dossier/calc/`), các tệp khảo sát 2026-12-11_p3_survey trong `inputs/`, ba đề xuất ideation độc lập của Codex, một phiên Claude con và Gemini trong `ideation/`, và tệp chọn hướng `SELECTION.md` (Claude, 12/12/2026). Claude đã tự đếm lại mẫu số 108 và các ô C1, C3, C4, C6, C15, C16 trên `inputs/merged.csv`, và tính lại các số chính của Phụ lục B. Codex hoàn thiện B4 và kiểm trích dẫn, văn phong cùng các số đếm khảo sát chính ngày 12/12/2026. Bản v2 được Gemini chỉnh sửa ngày 12/12/2026 trên tệp có khóa `out/THUYET_MINH.v2.keyed.md` theo đúng danh sách sửa của Claude (`FIX_LIST.md`) dựa trên kiểm tra Codex (`review/CHECK.md`, `review/numbers.csv`, `review/refs_check.csv`) và phản biện Gemini (`review/CRITIQUE_gemini.md`), kèm nhật ký sửa tại `out/FIXLOG_v2.md`. Tác giả chưa duyệt và chưa trả lời Phụ lục C. Những điểm chưa chắc chắn được ghi trong `out/NOTES.md`.
