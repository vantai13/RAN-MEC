# R8 · Kiểm tra độc lập công cụ replay uplink T1

**Người phụ trách** Doan Van Tai. Codex thực hiện review kỹ thuật ngày 11/12/2026 theo brief R8. **V1 FAIL** với **0/3 cell, 1/9 phiên held-out** qua gate. Sai số khớp ở cả 18 phiên. Trên các input đã parse, thiếu hụt khớp ở **7.083/15.549 cửa sổ trọn 1 giây**, tổng **1.329.222.436 B** trong các cửa sổ thiếu. Log gNB gốc xác nhận khoảng thiếu PUSCH ở Amarisoft 0421. Nguồn gốc thiếu TBS trên T-Mobile **chưa xác định**. V2 là tự kiểm có tính vòng tròn trên các probe đã tạo trace. [Quy tắc R8](CHOICES.md) · [Số liệu V1](/home/vantai/papers/r2/p3tr/R8/raw/v1.json)

R8 dùng 18 phiên Domino thuộc ba cell, gồm 9 calibration và 9 held-out, với 8.414.927 cặp OWD đủ điều kiện. R8 đọc lại log DCI/PUSCH gốc của 0508, 0509, 0501 và 0421, cùng DCI hai phiên thiếu hụt dài nhất 0504 và 0506. Với 0508, 0509 và 0501, R8 ghép lại từ bản ghi RTP của hai tap do D2 trích từ các member PCAP đã kiểm CRC. R8 đọc thêm byte trực tiếp trong sáu prefix PCAP, khớp khóa RTP, timestamp và kích thước ở **34.659 packet** và kiểm trường IPv4 length khớp wire length trừ 14 B. R8 dùng published join cho 0421 và các cặp đã parse cho chẩn đoán bổ sung 0504/0506. Domino PDC phát hành theo CC BY 4.0. CellReplay ZIP gồm 12 trace-hướng trong sáu môi trường, phân phối cùng repo GPL-3.0. README và ZIP đã kiểm chưa nêu điều khoản riêng cho dữ liệu. [D2 CRC PCAP](/home/vantai/papers/r2/p3disc/D2/raw/gcp/pcap_full.log) · [Domino data README](/home/vantai/papers/r2/rediscovery/datasets/G0P_Domino_PDC/Domino-IMC-Data_readme.txt:41) · [CellReplay artifact và license](https://github.com/williamsentosa95/cellreplay/tree/2ca662cb01a222dd7fcc10f9ed79293803b4ef21)

## 1. Integrity và thứ tự khóa

| Mệnh đề | T1 | R8 | Nhãn |
| --- | --- | --- | --- |
| Manifest báo cáo và manifest raw đúng | `T1/SHA256SUMS` và `raw/SHA256SUMS` | `sha256sum -c` exit 0 ở cả hai, **4/4** và **133/133** mục đúng. `CHOICES.sha256` cũng xác nhận digest `80c4b21d…8003` | VERIFIED |
| CHOICES và checksum có trước score V1 | Khóa trước khi chấm | Cả hai có mtime **13:42:18 +07**, score đầu còn lưu **13:46:35** của lần lỗi schema, score đủ phiên đầu **13:54:44**. Transcript dòng 4559 ghi tạo và kiểm hash trước khối code chấm và launch | VERIFIED |
| Split và rule offset sau score | 9/9, median residual p50 calibration, chặn dưới ở 0 theo cell | Khớp cấu hình, transcript code chấm đầu và `domino.py:299–305` hiện tại. 18/18 nhãn split khớp. Transcript ghi sửa đọc schema và CI, cùng công thức offset và ngưỡng gate qua lần chạy lại | VERIFIED |

Xác minh thứ tự dựa trên mtime/ctime và transcript cục bộ, cộng hash nội dung hiện hành. Các mốc thời gian có độ tin cậy theo lịch sử quan sát được trên máy. [Kiểm manifest báo cáo](/home/vantai/papers/r2/p3tr/R8/raw/report_hash.log) · [Kiểm manifest raw](/home/vantai/papers/r2/p3tr/R8/raw/raw_hash.log) · [Mốc khóa](/home/vantai/papers/r2/p3tr/R8/raw/lock_times.log) · [Transcript T1](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/logs/T1.log:4559) · [Trích transcript](/home/vantai/papers/r2/p3tr/R8/raw/lock_transcript.log)

## 2. V1 · FIFO và calibration tính lại

FIFO độc lập duyệt grant theo thứ tự thời gian. Packet đến cùng timestamp được xếp trước khi cấp byte, phần grant dư bị bỏ sau mỗi cơ hội, và packet chưa giao nhận độ trễ +∞. Phân vị dùng nearest rank, Spearman dùng hạng trung bình kể cả +∞. Mỗi bộ số trong bảng ghi **sai số tuyệt đối tương đối p50 / p95 / p99, rồi ρ**. [FIFO R8](/home/vantai/papers/r2/p3tr/R8/review_v1.py:23) · [T1 sessions.csv](/home/vantai/papers/r2/p3tr/T1/raw/domino/sessions.csv)

| Mệnh đề | T1 | R8 | Nhãn |
| --- | --- | --- | --- |
| Amarisoft 0501, 520.215 cặp | 16,6603% / 20,9317% / 26,5757%, ρ=0,813766 | 16,6603% / 20,9317% / 26,5757%, ρ=0,813766 | MATCH |
| T-Mobile 100 MHz 0508, 103.872 cặp | 12,4117% / 109,4765% / 300,2534%, ρ=0,701666 | 12,4117% / 109,4765% / 300,2534%, ρ=0,701666 | MATCH |
| T-Mobile 15 MHz 0509, 103.317 cặp | 5,6436% / 1.098,5975% / 6.108,9160%, ρ=0,392166 | 5,6436% / 1.098,5975% / 6.108,9160%, ρ=0,392166 | MATCH |
| Offset Amarisoft | 5,0625 ms | residual theo phiên 4,766 / 5,359 ms, median 5,0625 ms | MATCH |
| Offset T-Mobile 100 MHz | 0 ms | median −25.905,093 ms, chặn dưới 0 ms | MATCH |
| Offset T-Mobile 15 MHz | 0 ms | median −48.174,7835 ms, chặn dưới 0 ms | MATCH |
| Gate p50 ≤20%, p95 ≤30% ở mọi phiên held-out của ít nhất hai cell | FAIL. 0/3 cell, 1/9 phiên | FAIL. 0/4 phiên ở 15 MHz, 0/3 ở 100 MHz, 1/2 Amarisoft | MATCH |

Các p50/p95/p99 **đo → replay** tính bằng ms lần lượt là 0501 **46,989 → 39,1605 / 94,166 → 74,4555 / 159,930 → 117,4275**, 0508 **22,503 → 19,710 / 36,258 → 75,952 / 40,256 → 161,126**, và 0509 **26,951 → 28,472 / 42,782 → 512,784 / 49,439 → 3.069,626**. Trên 4.050.341 cặp held-out có 1.187.233 dự đoán còn dở vì hết log và 3.330.321 cặp đến tap trước thời điểm FIFO với offset 0 hoặc chưa được FIFO giao. CI bootstrap 95% của tỷ lệ qua theo cell là [0%; 0%], [0%; 0%] và [0%; 100%] theo thứ tự 15 MHz, 100 MHz, Amarisoft, với 10.000 mẫu cấp phiên và seed 20261211. CI suy biến ở hai cell T-Mobile do mọi phiên trong mẫu đều trượt. CI các phân vị và ρ ở JSON. [Số liệu và CI](/home/vantai/papers/r2/p3tr/R8/raw/v1.json)

## 3. Thiếu TBS và các nguyên nhân cần kiểm

| Mệnh đề | T1 | R8 | Nhãn |
| --- | --- | --- | --- |
| Tổng trên input đã parse, 9 held-out | 7.083/15.549 cửa sổ, 1.329.222.436 B | 7.083/15.549, 1.329.222.436 B, khớp byte IP và TBS từng cửa sổ ở 9/9 phiên | MATCH |
| T-Mobile 100 MHz 0508 từ DCI và hai tap | 16/1.802 cửa sổ, 99.209 B thiếu | 16/1.802, 99.209 B. Tổng 97.092.433 B IP và 190.277.557 B TBS | MATCH |
| T-Mobile 15 MHz 0509 từ DCI và hai tap | 142/1.803 cửa sổ, 1.246.754 B thiếu | 142/1.803, 1.246.754 B. Tổng 96.272.640 B IP và 152.469.016 B TBS | MATCH |
| Amarisoft 0501 từ PUSCH và hai tap | 0/1.642 cửa sổ, 0 B thiếu | 0/1.642, 0 B. Tổng 579.272.821 B IP và 667.403.124 B TBS | MATCH |
| DCI đúng đơn vị, đúng trường và định dạng | `transport_block_size/8` cho 0_0 và 0_1, PUSCH `TB_Len` byte | Kiểm định nghĩa và dòng dữ liệu. 0508, 0509, 0504, 0506 chỉ có 0_1 dương hợp lệ cho C-RNTI đích. Không có dòng trùng theo khóa radio kiểm ở mỗi phiên | VERIFIED |
| Một C-RNTI thứ hai giải thích thiếu hụt lớn | Chưa phân rã mapping RNTI | 0504 và 0506 vẫn thiếu 301.104.430 B và 165.643.839 B ngay cả khi giả cấp toàn bộ grant của các RNTI khác trong cùng log | VERIFIED |
| Có uplink ở carrier khác ngoài log | Chưa xác định | Paper và metadata chưa cho biết cấu hình UL CA/EN-DC/SUL theo phiên. 0504 có một grant 592 B ghi `carrier_index=2`; grant đã được tính | NOT RECOMPUTABLE |
| Miss DCI giải thích thiếu hụt | Chưa định lượng | Mức công bố cho lab và README thấp hơn mức byte cần bù nếu miss rải đều. Thiếu ground truth DCI/TBS của chính các phiên Domino | NOT RECOMPUTABLE |
| Độ lệch clock hoặc K2 giải thích các đợt thiếu dài | Chưa định lượng | Trong 1.125 s ở 0504 và 456 s ở 0506, ngay khi cộng TBS hai biên mỗi bên 1 s vẫn thiếu 368.710.619 B và 87.304.281 B | VERIFIED |

Tỷ lệ thiếu quan sát **45,55%**, CI bootstrap percentile 95% **[23,98%; 64,87%]** khi resample cấp phiên trong từng cell rồi gộp số cửa sổ. Trong mỗi giây nửa mở, R8 chỉ cộng kích thước IP của packet có cả TX và RX trong cùng giây, rồi so với tổng TBS gộp, bao gồm cả grant có dấu phát lại. Các cửa sổ có thừa TBS vẫn ở mẫu số. [V1 JSON](/home/vantai/papers/r2/p3tr/R8/raw/v1.json) · [0508](/home/vantai/papers/r2/p3tr/R8/raw/radio_0508.json) · [0509](/home/vantai/papers/r2/p3tr/R8/raw/radio_0509.json) · [0501](/home/vantai/papers/r2/p3tr/R8/raw/radio_0501.json)

**Parsing.** NR-Scope §3.2.2 tr. 75 quy định TBS theo bit, và ví dụ Appendix B phân biệt `tbs=3240` với `nof_bits=3456`. Tại dòng 773 của 0508, `transport_block_size` = 17.928 bit = 2.241 B, `nof_bits` = 28.080. Tại dòng 6646 của 0509, hai trường tương ứng 13.064 bit = 1.633 B và 22.464 bit. Với 0508 và 0509 có **159.475** và **265.919** grant đích trong các giây trọn, đều 0_1, 0 dòng trùng. Lọc C-RNTI và số PRB/TBS dương khớp `domino.py:113–143`. 0501 có 558.979 dòng PUSCH trong miền giao và 0 dòng trùng theo timestamp, RNTI, PRB, TBS, frame/slot và HARQ. [NR-Scope §3.2.2 và Appendix B](https://paws.princeton.edu/sites/g/files/toruqf1451/files/documents/conext24_short_ngscope5g_camera_ready%20%281%29.pdf#page=3) · [DCI 0508](/home/vantai/papers/r2/rediscovery/datasets/G0P_Domino_PDC/T-Mobile_100MHz/data_exp0508/dcilog.csv:773) · [DCI 0509](/home/vantai/papers/r2/rediscovery/datasets/G0P_Domino_PDC/T-Mobile_15MHz/data_exp0509/dcilog.csv:6646) · [Bộ lọc T1](/home/vantai/papers/r2/p3tr/T1/domino.py:113)

**RNTI.** Notes của cả bốn phiên T-Mobile đã đọc ghi “RNTI stable”. RNTI 18590 (0508), 20440 (0509), 21120 (0504) và 18680 (0506) đều có grant gần đầu và cuối miền quan sát. Domino §5.3 mô tả RNTI có thể đổi khi RRC reconnect, nên notes chỉ là bằng chứng theo phiên. Hai đợt thiếu lớn vẫn tồn tại ngay cả với phép cộng giả toàn bộ C-RNTI đã log, nên việc bỏ một C-RNTI quan sát được chưa đủ giải thích. Kết luận này không định danh RNTI ngoài capture. [Domino §5.3](https://olivermichel.github.io/doc/domino-imc25.pdf#page=10) · [0504](/home/vantai/papers/r2/p3tr/R8/raw/radio_0504.json) · [0506](/home/vantai/papers/r2/p3tr/R8/raw/radio_0506.json)

**Carrier.** Domino Table 1 và §3/Fig. 7 ghi mạng T-Mobile 15 MHz FDD ở 622,85 MHz và 100 MHz TDD ở 2.506,95 MHz. Data README mục Data & File Overview ghi “target UE under a T-Mobile 100MHz cell” và có mục tương ứng cho 15 MHz. Hồ sơ đó thiếu network mode và cấu hình từng UE về leg LTE, UL CA, SUL và cell phụ. NR-Scope là công cụ 5G SA. Paper §7 để việc hợp nhất capture nhiều cell cho future work, còn README hiện tại mục Features 2 và Notice about the base stations mô tả hỗ trợ giải mã CA và phụ thuộc cấu hình RRCReconfiguration. Raw UE đích của 0508, 0509 và 0506 chỉ ghi carrier 0. Dòng 728648 của 0504 có carrier 2, BWP 0, 592 B, đã tính trong tổng. Nếu một UL leg hoàn toàn ngoài log giải thích cả hai đợt dài, nó phải chở ít nhất **2,63 Mbit/s** bình quân ở 0504 (369.255.291 B/1.125 s) và **1,56 Mbit/s** ở 0506 (88.777.034 B/456 s) trước hiệu chỉnh biên. Số cần thiết này có đơn vị IP hữu ích, còn tỷ lệ thực do carrier phụ chưa đo được. [Domino Table 1 và §3](https://olivermichel.github.io/doc/domino-imc25.pdf#page=4) · [Data README](/home/vantai/papers/r2/rediscovery/datasets/G0P_Domino_PDC/Domino-IMC-Data_readme.txt:67) · [NR-Scope §7](https://paws.princeton.edu/sites/g/files/toruqf1451/files/documents/conext24_short_ngscope5g_camera_ready%20%281%29.pdf#page=6) · [NR-Scope README](https://github.com/PrincetonUniversity/NR-Scope/blob/main/README.md#features) · [DCI 0504](/home/vantai/papers/r2/rediscovery/datasets/G0P_Domino_PDC/T-Mobile_15MHz/data_exp0504/dcilog.csv:728648)

**DCI bị bỏ sót.** NR-Scope §5.2.1 tr. 76, Fig. 7 tr. 77 báo DL/UL **0,33%/0,28%** với srsRAN và **0,93%/0,31%** với Amarisoft. README ghi “1.4% DCI missing rate under the 100MHz T-Mobile TDD cell”. Domino không báo miss rate có ground truth cho các phiên đang xét. Nếu mất 1,4% grant và các grant bị mất có TBS trung bình như các grant bắt được, lượng phục hồi dự kiến là `0,014/0,986 × TBS quan sát`. Kết quả khoảng **4,01 MB** trên đợt 0504 nếu mượn tỷ lệ 100 MHz làm minh họa và **3,41 MB** trên đợt 0506. Thiếu thực tế là **369,26 MB** (56,68% IP trong đợt) và **88,78 MB** (26,97%). Miss rate đếm DCI, còn thiếu hụt đo bằng byte. Miss theo đợt, thiên về grant lớn hoặc do cấu hình decoder theo UE vẫn có thể xảy ra. [NR-Scope §5.2.1 và Fig. 7](https://paws.princeton.edu/sites/g/files/toruqf1451/files/documents/conext24_short_ngscope5g_camera_ready%20%281%29.pdf#page=4) · [NR-Scope README](https://github.com/PrincetonUniversity/NR-Scope/blob/main/README.md#features)

**Clock và vị trí tap.** Domino §3/Fig. 7 ghi NTP, peer hữu tuyến ở GCP cho mạng thương mại và tap 5G core bổ sung cho cell riêng. Nếu chênh tương đối giữa đồng hồ tap và thời điểm phát radio bị chặn bởi \(\delta\), mỗi window \([a,b)\) có thể nhận thêm tối đa TBS ở \([a-\delta,a)\) và \([b,b+\delta)\). Cách cộng cả hai biên còn hào phóng hơn dịch đồng hồ hằng. Với ±10 ms, chẩn đoán thêm byte ở cả hai biên từng giây vẫn thiếu **529.779.775 B** (0504) và **151.813.620 B** (0506). Khi gộp đợt liên tục, chỉ còn hai biên ngoài. Với ±1 s, 0504 có **651.446.430 − 282.735.811 = 368.710.619 B** thiếu, 0506 có **329.164.299 − 241.860.018 = 87.304.281 B**. Dịch từng grant theo K trong CSV và kịch bản 0,5 hoặc 1 ms/slot cho 0504/0506 vẫn cho thiếu xấp xỉ 541/168 MB. Trễ WAN thay đổi mẫu OWD và số packet đủ điều kiện trong cùng giây. Khi packet thật đi qua đúng UL được log, radio phải nằm giữa hai tap đã hiệu chỉnh, nên WAN không bổ sung TBS. Dữ liệu không có sai số đồng hồ thực đo từng host, và phép tính biên có điều kiện theo \(\delta\). [Domino §3 và Fig. 7](https://olivermichel.github.io/doc/domino-imc25.pdf#page=4) · [Phép dịch và cộng biên](/home/vantai/papers/r2/p3tr/R8/raw/radio_0504.json) · [Đối chiếu 0506](/home/vantai/papers/r2/p3tr/R8/raw/radio_0506.json)

**Kết luận nguyên nhân T-Mobile — not resolved.** Dữ liệu xác nhận TBS quan sát thiếu so với byte đi qua các tap. Đơn vị, trường TBS, định dạng, duplicate, một RNTI thứ hai trong log và sai lệch đồng hồ/K2 trong phạm vi thử chưa giải thích được các đợt dài. Log chưa đủ để phân biệt thiếu capture/giải mã theo UE, grant ngoài carrier hoặc ngoài cơ chế DCI đang log, và lỗi ước lượng TBS trong decoder.

## 4. Amarisoft · Mô tả

| Mệnh đề | T1 | R8 | Nhãn |
| --- | --- | --- | --- |
| Khoảng 0421 bắt đầu từ cửa sổ đầu | 91 s, 32.128.506 B IP, 0 PUSCH ở mọi RNTI | 91/1.798 giây, 32.128.506 B IP, 0 PUSCH ở mọi RNTI, từ 14:58:55,131152 EDT đến 15:00:26,131152 EDT | MATCH |
| Rotation sát bản ghi đầu 24167 | 15:23:55, gần bản ghi PUSCH đầu 24167 | Rotation đúng là **15:00:26**, dòng 14 của `gnb0_webrtc.log.20250426.15:00:26`, PUSCH đầu **15:00:26,237** ở dòng 182. Rotation 15:23:55 có dòng PUSCH đầu của chính file sau đó 23 phút 29,505 giây | WRONG |
| Sau khi giới hạn ở span PUSCH 24167 | 0421 nguyên phiên trượt, 149.458 cặp | **Post hoc, not a gate result.** 120.993 cặp, offset 5,0625 ms, lỗi p50 **8,92%**, p95 **38,83%**, p99 **47,21%**, ρ **0,605915** | VERIFIED |
| Phạm vi contention ở Amarisoft 0501 | T1 báo phiên qua ngưỡng | 0501 có duy nhất RNTI 17962 trên 558.979 dòng PUSCH trong span gửi. 0421 có hai RNTI theo thời gian, và chỉ 24167 trong span gửi có PUSCH | VERIFIED |

Tap đầu của 0421 đứng trước PUSCH đầu của RNTI 24167 **91,105848 s**. RNTI 24147 kết thúc lúc 14:32:21,571 EDT. R8 tải lại 5 rotation trong ZIP công khai và đọc thêm file gNB cuối tại chỗ. Cả 474.679 cặp RNTI/TBS của gNB theo thứ tự ghi khớp CSV công bố, nhưng 176.356 timestamp trong CSV muộn hơn đúng 0,5 ms so với độ phân giải hiển thị của text log. Raw và CSV vì vậy chênh tổng 96.735 B trong 1.063 giây trọn của miền gửi, tối đa 596 B/cửa sổ. Cả hai cho cùng 91/1.798 cửa sổ thiếu và 32.128.506 B thiếu. Đoạn mô tả từ PUSCH đầu 24167 đến cuối span chung cho p50/p95/p99 **đo → replay** là **39,709 → 36,1665 / 100,752 → 61,6345 / 190,986 → 100,8295 ms**. T1 giữ 0421 nguyên phiên trong gate. [Log và số liệu 0421](/home/vantai/papers/r2/p3tr/R8/raw/radio_0421.json) · [CRC của ZIP rotation](/home/vantai/papers/r2/p3tr/R8/raw/0421_unpack.log) · [File gNB cuối, dòng 14](/home/vantai/papers/r2/rediscovery/datasets/G0P_Domino_PDC/Private_Amarisoft/data_exp0421/gnb0_webrtc.log:14)

Domino §3 mô tả một peer “connected to a 5G network and the other to a wired network”, và §5.1.1 mô tả ví dụ Amarisoft “in the absence of cross traffic”. Thiết lập là cell private với một UE thí nghiệm. Counts gNB xác nhận một UE UL quan sát được trong span của 0501, cùng một UE UL tại một thời điểm ở hai RNTI quan sát được của 0421. Giới hạn của kết quả 0501 là số liệu đó chỉ thử FIFO-over-grants khi không quan sát thấy contention UL liên UE. [Domino §3/Fig. 7](https://olivermichel.github.io/doc/domino-imc25.pdf#page=4) · [§5.1.1/Fig. 13](https://olivermichel.github.io/doc/domino-imc25.pdf#page=8) · [Các RNTI 0501](/home/vantai/papers/r2/p3tr/R8/raw/radio_0501.json)

## 5. V2 · Semantics CellReplay và Hình 10

**V2 có tính vòng tròn khi dùng để đánh giá độ chính xác với mạng thật.** T1 cấp đúng train probe 1.400 B ở timestamp của từng hàng light, khởi tạo lại state cho mỗi hàng, và so với chính base delay và PDO của hàng đó. Kiểm này xác nhận việc đọc và replay train cấu thành trace. Nó không kiểm tra khả năng dự đoán workload độc lập, các light→heavy transition, tác động của F hay bù size. Archive có trace base/light, heavy và bảng offset, thiếu paired live/replay measurements và lịch gửi của từng trial §5.4. [Self-check T1](/home/vantai/papers/r2/p3tr/T1/cellcheck.py:31) · [Inventory và đếm độc lập](/home/vantai/papers/r2/p3tr/R8/raw/cellreplay.json) · [CellReplay §5.4](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=11)

| Mệnh đề | T1 | R8 | Nhãn |
| --- | --- | --- | --- |
| Số probe và phạm vi V2 | 7.435.189 probe, 12/12 trace-hướng, sai lệch tối đa 0 µs | Đếm độc lập có 7.435.189 probe, 12 trace-hướng. Code T1 so OWD với giá trị dựng từ cùng hàng, nên 0 µs chỉ mang nghĩa self-check | MATCH |
| Tái lập các trial live §5.4 | Archive thiếu paired trial | Xác nhận inventory và thiết kế trial độc lập của §5.3–5.4. Đọc được Hình 10 | NOT RECOMPUTABLE |
| §4.3/Fig. 7, nối light rồi heavy | Light PDO lấy hàng mới nhất ≤ t, dịch bởi t+DELAY. Sau light thì dùng heavy tuyệt đối | Khớp paper ở `cellreplay.py:95–104,161–166`. Ví dụ Fig. 7 tại 10 ms có DELAY=22 ms, light 32/35/37 ms rồi heavy 38/39/40/41 ms. Artifact C++ chuyển qua light bypass, khác đường FIFO chung | VERIFIED |
| Quy tắc +1 ms | Heavy bắt đầu ở light cuối +1 ms | `bisect_left` tại `cellreplay.py:104` bao gồm heavy đúng 38 ms và bỏ mọi heavy ở 37 ms như Fig. 7. C++ `cellular_queue.cc:459–466,329–343` không cài cùng biểu thức +1 ms | VERIFIED |
| Nội suy base delay | Nội suy hai sample khi active, giữ cố định đến reset | `cellreplay.py:95–104,137–155` khớp Fig. 7 và §4.3, gồm \(20+(10/50)(30-20)=22\) ms. C++ `cellular_queue.cc:427–433` ép kết quả sang số nguyên ms | VERIFIED |
| §4.4 và Appendix A.1, bù theo kích thước | Bảng 100–1.400 B, nội suy tuyến tính, hiệu chỉnh trước FIFO | `cellreplay.py:27–44,65–69,150–159` khớp nội suy và áp trước PDO theo paper. Clamp đầu mút và giữ thứ tự ready là lựa chọn code. C++ `cellular_queue.cc:530–545,572–590` bù sau lịch release, làm tròn ms và hạn chế reorder. Self-check tắt bù, vì vậy không thử hành vi đó | VERIFIED |
| Queue B và Appendix A.3 | Dùng giới hạn byte do caller chọn | `link.py:70–80,85–97` cài drop overflow và giải phóng từng byte. T1 dùng B đủ cho train lớn nhất tại `cellcheck.py:36–37`, chưa ước lượng B theo công thức RTT min/max × capacity của Appendix A.3 | VERIFIED |
| Idle gap lớn hơn F và reset | Khi staged và FIFO đều rỗng đủ F, packet mới tạo base+PDO mới | `cellreplay.py:119–155,167–168` khớp trường hợp cả hai hàng đợi rỗng hơn F. Đúng mốc F cũng reset trước send. Paper §4.3 nêu hàng PDO, T1 giữ active nếu còn gói pre-delay. C++ `cellular_queue.cc:406–408,470` dùng timestamp release ước lượng, không cùng điều kiện kiểm queue | VERIFIED |
| F mặc định dùng chung cho mọi trace | T1 dùng 7 ms, T0 dùng 5 ms | Hai số đều có nguồn cho phạm vi tương ứng. Table 2, tr. 1185 ghi T-Mobile 5 ms và Verizon 7 ms. CLI artifact mặc định 0 ms hai hướng khi bỏ tùy chọn | WRONG |
| Fig. 10, T-Mobile live median RTT | 51,1 ms | **51,43 ms**, chênh 0,33 ms trong dung sai đọc 0,5 ms | MATCH |
| Fig. 10, Verizon live mean TCT với 200 packet | 84,3 ms | **84,12 ms**, chênh 0,18 ms trong dung sai đọc 0,5 ms | MATCH |

**F.** Footnote 3 của §4.3, tr. 1175 viết “small (e.g., 5 milliseconds)”. Appendix A.2, tr. 1184 dùng mẫu Fig. 8b với \(G_{min}=30\) ms, \(r_{last}=23,23\) ms, rồi “round it to 7 ms”. Cấu hình thực nghiệm cho sáu môi trường có ở Appendix C, Table 2. Với các trace ấy, dùng **5 ms cho cả ba môi trường T-Mobile** và **7 ms cho cả ba môi trường Verizon** khi tái tạo cấu hình paper. Các flag `--long-to-short-timer-up` và `--long-to-short-timer-down` có thể đặt giá trị này. Ví dụ README về T-Mobile driving bỏ cả hai flag, nên nhận 0 ms từ CLI. Đổi F giữa 5 và 7 ms không thay kết quả tự kiểm khi mỗi train bắt đầu với state rỗng. [Paper §4.3, tr. 1175](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=8) · [Appendix A.2, tr. 1184](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=17) · [Table 2, tr. 1185](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=18) · [T0 CHOICES](/home/vantai/brainstorm_idea/r2/reports/2026-12-11_p3_transient/T0/CHOICES.md:15) · [C++ CLI](/home/vantai/papers/r2/p3tr/T0/evidence/cellularshell.cc:107) · [README ví dụ](/home/vantai/papers/r2/p3tr/T1/sources/README.md:48)

Mã và nguồn đối chiếu cho các hàng V2 gồm phép splice, timer, bù size và giới hạn queue. Hai giá trị Hình 10 được đọc lại từ PDF trang 12 ở 220 dpi theo điểm live xanh lá. Tọa độ và phép nội suy tick nằm trong script và CSV. [T1 CellReplay](/home/vantai/papers/r2/p3tr/T1/replay/cellreplay.py:95) · [T1 ByteFIFO](/home/vantai/papers/r2/p3tr/T1/replay/link.py:70) · [Artifact C++](/home/vantai/papers/r2/p3tr/T1/sources/cellular_queue.cc:394) · [Fig. 10, tr. 1179](https://www.usenix.org/system/files/nsdi25-sentosa.pdf#page=12) · [Script đọc hình](/home/vantai/papers/r2/p3tr/R8/review_cell.py:28) · [CSV đọc hình](/home/vantai/papers/r2/p3tr/R8/raw/figure10.csv)

## Điểm cần sửa trước

1. Sửa mốc rotation của 0421 thành **15:00:26 EDT** và dẫn đúng file gNB. Giữ kết quả trên span PUSCH ở mức mô tả, với p95 **38,83%**.
2. Ghi rõ thiếu TBS có thể tái lập và nguồn gốc trên T-Mobile còn mở. Giữ **V1 FAIL** theo gate đã khóa. Giới hạn kết quả 0501 vào span lab quan sát một UE UL.
3. Ghi V2 là kiểm tái tạo probe cấu thành trace. Khi dẫn semantics paper, ghi F theo Table 2 và dẫn rõ các khác biệt với artifact CLI.

**Phép đo tiếp theo duy nhất** là một phiên video UL T-Mobile 15 MHz đo đồng thời tap UE/RX, DCI sniffer và log modem theo component carrier, RNTI, timestamp PUSCH, TBS, K2 và HARQ/NDI. Cùng một phiên cho phép ghép các byte đến với lịch phát modem và định lượng grant ngoài capture hoặc ngoài carrier chính.

- Vì sao đợt thiếu liên tục 1.125 s vẫn còn thiếu khi cộng dung lượng biên ±1 s?
- Vì sao V2 khớp mọi probe dùng tạo trace mà vẫn chưa kiểm được dự báo OWD cho workload live độc lập?

## Lệnh chạy và thời gian

Đơn vị CPU-s là user + system. Wall là thời lượng từng lệnh đo bằng `/usr/bin/time`. Python chạy isolated và một thread BLAS, tối đa ba worker chạy đồng thời. Bảng ghi lượt cuối của mỗi phép kiểm.

| Bước | Lệnh thực tế | CPU-s | Wall s | Kết quả |
| --- | --- | ---: | ---: | --- |
| Manifest báo cáo | `sha256sum -c SHA256SUMS` trong thư mục báo cáo T1 | 0,00 | 0,00 | 4/4 PASS |
| Manifest raw | `sha256sum -c SHA256SUMS` trong `T1/raw` | 0,59 | 0,59 | 133/133 PASS |
| FIFO, gate và bootstrap | `python3 -B -I review_v1.py` | 8,27 | 8,28 | 18/18 phiên khớp, gate FAIL |
| DCI và tap | `python3 -B -I review_raw.py 0508 0509 0504 0506` | 31,93 | 31,94 | 4/4 đếm cửa sổ khớp |
| Tải rotation 0421 | `curl --disable -fSL --retry 1 --max-time 150 --range 9963670281-10127447308` | 2,11 | 56,22 | HTTP 206 |
| Giải ZIP 0421 | `python3 -B -I unpack_0421.py` | 0,85 | 0,85 | CRC và kích thước khớp |
| PUSCH và tap | `python3 -B -I review_raw.py 0501 0421` | 51,92 | 51,93 | 0501 khớp từng cửa sổ, 0421 khớp 91 cửa sổ thiếu |
| Đối chiếu timestamp 0421 | `python3 -B -I review_raw.py 0421` | 28,18 | 28,19 | 474.679 cặp RNTI/TBS khớp theo thứ tự |
| Probe và Fig. 10 | `python3 -B -I review_cell.py` | 1,81 | 1,82 | 12 trace-hướng, 2/2 giá trị hình trong dung sai |
| Sanity checks | `python3 -B -I test_review.py` | 0,80 | 0,80 | 5/5 PASS |

Lượt chính cộng **126,46 CPU-s** và **180,62 s wall theo lệnh**. Các lượt đo được, gồm rerun, cộng **250,68 CPU-s** và **304,90 s wall theo lệnh**. Wall cộng gồm các lệnh chạy chồng nhau. Các bản PDF được đọc bằng `pdftotext -layout`, Hình 10 và Table 2 render bằng `pdftoppm`. SHA256 của lựa chọn, mã, raw và nguồn lưu trong manifest R8.

Lượt FIFO đầu in `held-out MISMATCH` ở chín dòng do bộ so R8 chưa chuẩn hóa tên split `held-out` và `held_out`. Kiểm byte ban đầu cũng lấy timestamp packet đầu thay cho mốc bin của 0501. Sau khi chuẩn hóa nhãn và dùng mốc bin đã ghi, kết quả khớp 18/18 phiên và khớp byte từng cửa sổ ở 9/9 phiên. Lỗi môi trường ban đầu là `/bin/bash: line 2: rg: command not found`; dùng `find` và `grep`. Hai lệnh xem trước ngắt pipe ở `head` báo `gzip: stdout: Broken pipe` và `cut: write error: Broken pipe`. Các phép đọc đầy đủ đã chạy exit 0. [Lượt FIFO đầu](/home/vantai/papers/r2/p3tr/R8/raw/v1_initial.log) · [Lượt cuối](/home/vantai/papers/r2/p3tr/R8/raw/v1.log) · [Test log](/home/vantai/papers/r2/p3tr/R8/raw/tests.log) · [SHA256SUMS](SHA256SUMS)
