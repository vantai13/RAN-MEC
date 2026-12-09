# Dataset thứ hai cho phép thử đòn bẩy RAN–MEC

**Người phụ trách Doan Van Tai** · 08/12/2026 · Báo cáo khảo sát do Codex hoàn thiện theo `briefs/B_datasets.md`.

**Kết luận.** Ghép **SMEC và mẫu Cloud Gaming NSDI ’25** để kiểm tra mô tả mức đóng góp của các thành phần độ trễ trong hai ứng dụng độc lập. Mẫu gaming có **189/200** quan sát vượt mốc **100 ms**. Trong kịch bản đặt phần mạng bằng 0 và giữ phần còn lại cố định, **120/200** vẫn vượt mốc, gồm **100/100** quan sát mobile cloud gaming. Trace chưa đủ để chấm một chính sách chọn server, lập lịch radio hay đổi thời điểm migration. **Chưa đánh giá được ngưỡng +10 điểm phần trăm so với chính sách đơn giản tốt nhất trên hai dataset.** [Kết quả tính](first_look/latency_summary.csv) · [Quy tắc vòng khảo sát](../briefs/COMMON.md)

## Xếp hạng theo khả năng trả lời

| Hạng | Bản tải đã kiểm | Câu hỏi trả lời được | Câu hỏi còn thiếu dữ liệu |
|---:|---|---|---|
| 1 | **Cloud Gaming NSDI ’25** · 16.075 B | Bao nhiêu quan sát vượt 100 ms, phần nào nằm lại ngoài mạng và kết quả khác nhau ra sao giữa các loại gaming/RAT. | Phân chia RAN/transport hoặc client/edge, và thay đổi deadline outcome khi cùng request được áp dụng một quyết định cụ thể. [§2.1–2.2 và mẫu](https://mcglatency.github.io/#measurement-results-in-the-wild) |
| 2 | **VERA** · 56.728.670 B | Xem tác động các cấu hình đã đo như chia CPU cho LTE vBS/FFmpeg, giới hạn MCS và bitrate lên probe latency, buffer và chất lượng video. | Deadline E2E từng frame và chi phí cho các giai đoạn mất kết nối bị loại khỏi dữ liệu. [VERA, Test parameters và Dataset fields](https://github.com/corrado113/VERA/blob/2d56053389c542cecd3f01938eaebd44360943f1/README.md) |
| 3 | **WolfLatency** · 1.021.669 B | RTT probe theo tuyến di chuyển, chất lượng sóng và cell trên mạng thương mại. | Tác động của chuyển máy chủ hay handover đến deadline ứng dụng khi thiếu log compute và endpoint thay thế ghép cặp. [WolfLatency, How it works và Datasets](https://github.com/GTA-UFRJ/WolfLatency/blob/927e337cc536533078ac5dc6383465bf6693e64e/README.md) |
| 4 | **DAUS 2026** · 106.234 B | Access/throughput và RTT probe theo vị trí UGV trên private 5G. | Thời gian xử lý tại MEC, SLO từng frame và lợi ích của offload hay đổi bitrate cho cùng workload. [DAUS dataset và bài](https://zenodo.org/records/18465652) |

Checksum, dung lượng và địa chỉ tải của từng tệp trong [manifest](first_look/data_manifest.json). Licenses, fields, độ phân giải, đồng bộ, ID, truy cập và các ứng viên còn lại nằm trong [danh mục](DATASETS.md). [Nhật ký tìm kiếm](SEARCH_LOG.md) ghi số mục của từng query hoặc batch theo cách công cụ trả kết quả.

### Ứng viên cho từng loại quyết định

- **Chọn MEC/cloud region.** Ưu tiên IoT–MEC của Telenor/UiT. Hồ sơ công bố có đo RTT và inference execution theo paper, với các endpoint cloud/MEC và log tách theo server. Zenodo mở metadata và preview, nhưng tải `data.zip` trong môi trường này trả HTTP 403. Chưa kiểm được việc ghép client/server log và so cùng điều kiện giữa các endpoint. XGain UC1 có workload video gần SMEC hơn, nhưng schema và khóa frame chưa xác minh do tệp mô tả trả HTTP 403. [IoT–MEC, Files](https://zenodo.org/records/18435283) · [Bài IoT, §4.2 và §5](https://arxiv.org/pdf/2607.03993) · [XGain, metadata](https://api.datacite.org/dois/10.5281/zenodo.15477381) · [Log truy cập](first_look/download_followup.log)
- **Chuyển hoặc nhân bản link.** ULR-MC5G phù hợp để kiểm deadline gói và chi phí nhân bản trên hai operator 5G NSA, nhờ sequence, UL/DL và KPI thời gian tương ứng. Chưa lấy được CSV từ IEEE DataPort. Bài descriptor mô tả UDP echo và không cung cấp thời gian compute. [Descriptor, §II–IV và Bảng I–II](https://vbn.aau.dk/ws/files/851947341/Open_Access_Article.pdf#page=5) · [IEEE DataPort](https://doi.org/10.21227/xp31-0x80)
- **Phân bổ PRB hay lập lịch radio.** EDAF có phân rã sâu trong RAN bằng probe theo gói với PTP. Colosseum Twinning có chạy các cấu hình phân PRB và scheduler PF/RR, kèm timestamp gửi/nhận gói MGEN. Hai nguồn giúp kiểm cơ chế phía radio. Muốn chấm deadline offload vẫn cần timeline xử lý ứng dụng cùng request. Archive DETERMINISTIC6G D4.3 dung lượng 2,9 GB, vượt giới hạn brief; có bản OAI nhỏ hơn trong danh mục. [EDAF, §II–III](https://arxiv.org/pdf/2401.09856) · [Colosseum, §4–5.1](https://arxiv.org/pdf/2409.16217) · [D4.3, Files](https://zenodo.org/records/15019096)

## Phân rã lần đầu trên Cloud Gaming

**Đơn vị quan sát và mốc trễ.** Một dòng là một quan sát tương tác trong CSV công khai. `interactive latency` đo từ thao tác đến phản hồi trên màn hình bằng camera. `network latency` ghi từ widget phía client, nên phương pháp và độ chính xác có thể khác nhau theo nền tảng. `non-network latency` là hiệu chiều dài hai khoảng đo, gộp các bước client và server, gồm cả chờ đồ họa/hiển thị. CSV thiếu số đo riêng cho radio, transport đường dây, queue và inference. Dùng mốc QoE **100 ms** của bài gaming và chấm trễ khi latency >100 ms như cấu hình hiện có. Không có quan sát E2E đúng 100 ms, nên dùng ≥100 ms cũng cho cùng số đếm trong mẫu. [Bài, §1 tr. 595, §2.1 tr. 597 và §2.2 tr. 598](https://www.usenix.org/system/files/nsdi25-li-yang.pdf#page=2) · [Cấu hình tính](first_look/analysis_metadata.json)

**Calculation** trên toàn bộ CSV phát hành. Percentile nội suy tuyến tính, đơn vị ms. CCG là chế độ cloud gaming cho trò chơi console theo phân loại trong bài. MCG là chế độ mobile cloud gaming theo cách phân nhóm trong bài. Cột cuối đặt giá trị mạng xuống 0 cho từng dòng và giữ phần còn lại đã quan sát.

| Nhóm | n | Tương tác E2E p50 / p95 / p99 (ms) | Mạng p50 / p95 / p99 (ms) | Phần còn lại p50 / p95 / p99 (ms) | Quan sát >100 ms | Mạng = 0, vẫn >100 ms |
|---|---:|---:|---:|---:|---:|---:|
| Toàn mẫu | 200 | 137,68 / 192,23 / 199,65 | 26,48 / 46,85 / 50,44 | 110,41 / 157,50 / 166,64 | 189/200 (94,5%) | 120/200 (60,0%) |
| 5G | 68 | 135,51 / 193,18 / 208,92 | 24,68 / 48,27 / 51,51 | 108,34 / 155,63 / 165,24 | 65/68 (95,6%) | 40/68 (58,8%) |
| 4G | 77 | 136,06 / 187,18 / 197,83 | 27,55 / 43,71 / 47,43 | 108,44 / 155,09 / 165,11 | 73/77 (94,8%) | 45/77 (58,4%) |
| Wi-Fi | 55 | 141,87 / 190,59 / 196,90 | 26,29 / 46,59 / 49,29 | 115,25 / 160,45 / 166,66 | 51/55 (92,7%) | 35/55 (63,6%) |
| CCG | 100 | 118,81 / 142,10 / 159,18 | 25,72 / 46,15 / 49,46 | 91,59 / 107,07 / 109,44 | 89/100 (89,0%) | 20/100 (20,0%) |
| MCG | 100 | 162,26 / 197,51 / 206,36 | 27,86 / 47,66 / 50,44 | 135,68 / 164,62 / 167,50 | 100/100 (100%) | 100/100 (100%) |

[Kết quả đủ 22 nhóm](first_look/latency_summary.csv) · [CSV nguồn ghim commit](https://raw.githubusercontent.com/MCGlatency/MCGlatency.github.io/8ac8cc0ad056389daf1aef089779e427de3ec551/data/data_sample.csv) · [Kiểm tra phép tính và checksum](first_look/verification.log)

- **Calculation.** Nếu triệt tiêu toàn bộ phần mạng dưới giả định trên, tỷ lệ đạt mốc tăng từ **11/200 (5,5%)** lên **80/200 (40,0%)**, chênh **+34,5 điểm phần trăm**, với **69/69** dòng đổi nhãn thuộc CCG. Riêng 5G, tăng từ **3/68** lên **28/68**, có **25** dòng đổi nhãn và tất cả thuộc CCG. MCG 5G còn **33/33** trễ. Đây là cận trong phép trừ cố định cho các cải thiện chỉ tác động lên phần mạng đã ghi, lấy hành vi quan sát làm mốc. Thay đổi thật có thể làm thay đổi các stage khác, chẳng hạn chờ VSync. Số này chưa so oracle khả thi với các chính sách đơn giản. [CSV tính lại](first_look/latency_summary.csv) · [Bài, §2.2 và §3](https://www.usenix.org/system/files/nsdi25-li-yang.pdf#page=5)
- **Phạm vi.** Artifact gọi CSV là một phần kết quả phát hành. Bài báo cáo **20.096** bản ghi hợp lệ sau lọc, còn file ghim có **200** quan sát. Mẫu thiếu session/device/server ID, thứ tự theo timestamp chính xác và các arm ghép cặp. `frame_trace/` chỉ có mã instrumentation và hướng dẫn tại commit đã kiểm. Tỷ lệ trên là mô tả của mẫu; artifact chưa công bố cách lấy mẫu, còn CSV thiếu nhãn cụm để ước lượng khoảng tin cậy đại diện cho toàn bộ nghiên cứu. Không dùng số thập phân trong CSV để suy ra độ chính xác vật lý của từng thành phần. [Bài, §2.1–2.2](https://www.usenix.org/system/files/nsdi25-li-yang.pdf#page=4) · [Artifact](https://mcglatency.github.io/) · [Cây frame_trace](https://github.com/MCGlatency/MCGlatency.github.io/tree/8ac8cc0ad056389daf1aef089779e427de3ec551/frame_trace)

## Ghép với SMEC và điều kiện chấm đòn bẩy

**Cặp dùng được ngay là SMEC + Cloud Gaming**, để đối chiếu deadline và sức ép latency trong các hệ độc lập. Trên SMEC giữ SLO của từng app và chỉ dùng các nhóm frame mà job A xác minh được khả năng ghép E2E với processing. Trên gaming giữ mốc QoE của bài, trình bày CCG/MCG, từng RAT và phần dư cùng dòng. Hai bên dùng các mốc đo khác nhau, nên không gộp tỷ lệ thành một mẫu, không đồng nhất phần dư gaming với edge compute SMEC, và không ghép tùy ý UL/DL probe của SMEC với request gaming. [Kiểm kê và phương pháp của job A](../A_smec/inventory.md) · [Audit khóa nối SMEC](../A_smec/join_audit.csv) · [Cloud Gaming §2.1](https://www.usenix.org/system/files/nsdi25-li-yang.pdf#page=4)

**Ứng viên cho phép thử chọn nơi chạy là SMEC + IoT–MEC, có điều kiện.** Trước khi chấm, cần đo hoặc xác minh cùng workload và điều kiện thời gian trên các điểm đích khả thi, xác định ID/sync của log, deadline riêng của ứng dụng và chi phí thực khi đổi endpoint. Job A phân biệt các mức tranh chấp SMEC theo lần chạy; chúng cung cấp regime để khảo sát, nhưng chưa cung cấp lựa chọn server thay thế quan sát đồng thời cho cùng request. Cần trace ghép cặp hoặc can thiệp đo mới ở những phần còn thiếu trên cả hai dataset. Giữ cố định định nghĩa một action khi so default, các lựa chọn cố định, một policy nhân quả đơn giản dùng lịch sử, và oracle biết trước kết quả trong tập hành động khả thi. Chỉ giữ action nếu oracle hơn baseline đơn giản tốt nhất ít nhất **+10 điểm phần trăm** theo brief, báo cáo theo từng dataset và giữ mẫu số gồm cả các trường hợp rớt/timeout theo định nghĩa SLO đã khóa. [SMEC inventory](../A_smec/inventory.md) · [IoT–MEC paper §4.2, §5](https://arxiv.org/pdf/2607.03993) · [Ngưỡng vòng khảo sát](../briefs/COMMON.md)

## Tái lập và kiểm chứng

Thư mục dữ liệu là `/home/vantai/papers/r2/ranmec/datasets/`. Các bản tải dùng lại từ lượt trước gồm `cloud_gaming.csv`, `vera.csv`, `wolf.zip` và `daus.zip`. Chạy tại thư mục vòng khảo sát:

```bash
python3 B_datasets/code/first_look.py /home/vantai/papers/r2/ranmec/datasets/cloud_gaming.csv B_datasets/first_look
python3 B_datasets/code/verify_outputs.py B_datasets/first_look
```

Tái lập vào thư mục tạm cho CSV và JSON giống từng byte. Kiểm tra integrity **PASS 4/4** bản tải. Script chấm lại bằng cách tính riêng **PASS 22/22 nhóm**, đối chiếu cả ba quantile mỗi thành phần và số vượt mốc. Reviewer độc lập kiểm lại các dòng nguồn và đối chiếu với paper. Phép tính sử dụng tất cả dòng của sample, không chạy simulation và không dùng seed. [Code](code/) · [Metadata cấu hình](first_look/analysis_metadata.json) · [Log tái lập](first_look/reproduction.log) · [Log kiểm chứng](first_look/verification.log)
