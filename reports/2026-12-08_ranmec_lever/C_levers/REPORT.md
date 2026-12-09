# Brief C · Xếp hạng đòn bẩy độ trễ RAN–MEC

**Người phụ trách** · Doan Van Tai  
**Nguồn gốc công việc** · Codex, 08/12/2026, [Brief C](../briefs/C_levers.md)

## Kết quả sàng lọc

**6/9 quyết định đạt mức LEVER trong ít nhất một điều kiện đã nêu.** Bằng chứng trực tiếp rõ nhất đến từ đổi cấu hình DNN, điều khiển chung ứng dụng–RAN–GPU và lập lịch GPU khi có tranh chấp. UL grant chủ động có tác động đo được cho traffic nhỏ, dự đoán được. Chọn replica có dư địa từ số đo compute nhưng còn thiếu trace ghép cặp. Kết quả này dùng ngưỡng p95 bằng 10% deadline theo Brief C. Việc giữ ứng viên cho vòng nghiên cứu vẫn cần phép thử riêng của COMMON, với oracle hơn baseline đơn giản tốt nhất ít nhất **+10 điểm phần trăm SLO-hit**. Brief C chưa chấm oracle đó. [Bảng bằng chứng](LEVERS.md#screening-table) · [Brief C](../briefs/C_levers.md) · [COMMON](../briefs/COMMON.md)

### Xếp hạng theo bằng chứng hiện có

Ưu tiên số đo p95 từ can thiệp trực tiếp, sau đó xét tỷ lệ so với deadline và mức độ khớp giữa workload đo và ứng dụng đích. Các phép đọc hình dùng số làm tròn theo độ phân giải. ID theo bảng chi tiết. [Tiêu chí và các mốc deadline](LEVERS.md#reference-deadlines)

| Hạng | Quyết định | Kết quả chính và điều kiện |
|---:|---|---|
| 1 | **Đổi cấu hình DNN (6) · LEVER** | ARMA với 4 UE OTA, LiteReconfig so với Static giảm **≈95–115 ms E2E p95**, tương ứng khoảng **63–77% SLO 150 ms** (calculation). Hai policy vẫn có p95 cao hơn SLO. [ARMA §8.2.1, Figs. 15–17](https://daehyeok.kim/assets/papers/arma-mobisys25.pdf#page=10) |
| 2 | **Điều khiển chung bitrate, DNN và lịch RAN/GPU (9) · LEVER** | ARMA so với VideoEdge giảm **193,80 → 138,81 ms E2E p95**, tức **54,99 ms** hay **36,66% SLO 150 ms** (calculation). Đây là tác động của cả hệ thống trên cùng kịch bản 4 UE OTA. [ARMA §8.2.1, Fig. 15](https://daehyeok.kim/assets/papers/arma-mobisys25.pdf#page=10) |
| 3 | **Chia sẻ GPU, batching và priority (2) · LEVER** | Ở Orion, default CUDA Streams so với Orion đầy đủ giảm **≈40–80 ms inference p95** trên hai ví dụ ResNet có job training chạy chung (calculation từ hình). SMEC cho thấy dư địa **17,3–27,9 ms** ở inference p95 khi đổi từ GPU có stress về no-stress (calculation), vượt mốc sàng lọc **10 ms** ở AR. [Orion §6.4, Fig. 14](https://anakli.inf.ethz.ch/papers/orion_eurosys24.pdf#page=13) · [SMEC AR Dallas](smec_ar_dallas.csv) |
| 4 | **Thích nghi bitrate theo băng thông (5) · LEVER** | Trong ARMA, Static **≈310 ms** và AWStream **≈290 ms** E2E p95. Mức giảm khoảng **20 ms** (calculation từ hình) gần ngưỡng **15 ms**. Cần tính chất lượng và số frame hữu ích theo cùng nhu cầu gốc. [ARMA §8.2.1, Figs. 15–17](https://daehyeok.kim/assets/papers/arma-mobisys25.pdf#page=10) |
| 5 | **UL grant chủ động (3) · LEVER cho traffic nhỏ có thể dự đoán** | Trong AUGUSTE với một UE, probe ICMP 300 byte có p95 RTT khoảng **24 → 10–15 ms**, giảm **≈9–15 ms** (calculation từ hình). Giảm này vượt mốc **5 ms** của ngân sách RTT 50 ms. Hiệu quả p95 ứng dụng cho camera frame lớn trong cell bận còn thiếu phép so sánh. [AUGUSTE §§IV–V, Figs. 6–9](https://arxiv.org/html/2606.03664) |
| 6 | **Chọn replica edge (1) · LEVER có điều kiện** | Dư địa inference **17,3–27,9 ms p95** so với mốc **10 ms** của AR. Điều kiện gồm replica warm chạy cùng model, đường truyền tương đương và tải lệch giữa các replica tại cùng thời điểm. SMEC đo từng mức stress ở lượt riêng. [SMEC Appendix A.2, Fig. 25](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=18) · [SMEC AR Dallas](smec_ar_dallas.csv) |
| 7 | **Đồng bộ state trước handover (7) · WEAK cho p95 toàn phiên** | EdgeWarp giảm **75,6–96,1 ms** ở **trung bình** thời gian migration blocking qua ba profile CarMap (calculation). Điều này lớn so với ngân sách mạng khoảng **20 ms**. Riêng đổi mốc cutover khi hai replica đã sẵn sàng, dùng cùng bearer, có **NO LEVER** ở điều kiện mô phỏng trước với chênh đường truyền **0,5 ms**. [EdgeWarp §6.4.1, Table 4 và Fig. 11](https://arxiv.org/pdf/2412.10927#page=10) · [Nghiên cứu trước, §3.3](../../2026-12-08_huong3_deep_read/REPORT.md#33-các-hành-động-hệ-thống-không-có-đòn-bẩy-vật-lý) |
| 8 | **Placement theo cell sau handover (8) · WEAK** | So sánh endpoint edge/cloud thực tế cho khoảng cách **≈3,6–17,1 ms ở median RTT** (calculation), nằm quanh mốc **5–10 ms** của gaming 50–100 ms. Cần RTT đồng thời đến nhiều site trên cùng hành trình để đo p95 do placement. [From Cloud to Edge §3.2, Figs. 2 và 4](https://xumengwei.github.io/files/IMC21-edge.pdf#page=5) |
| 9 | **DL priority/PRB reservation (4) · WEAK cho phản hồi AR nhỏ** | Probe 5 kB có dư địa minh họa **0–7,2 ms** nếu bỏ phần tail DL vượt median (calculation), dưới mốc **10 ms** cho AR. Với payload 200 kB, p95 DL quan sát được là **20–213 ms** theo thành phố. Để quy hiệu ứng cho priority cần số đo đối chứng dưới tải DL. [SMEC §2.3.1, Fig. 2 và Appendix A.3](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=4) · [Số đo theo chiều truyền](smec_direction.csv) |

### Số liệu kiểm lại từ log thật

SMEC AR Dallas, SLO **100 ms**. Mỗi mức có bốn log E2E và bốn log inference. Tỷ lệ đạt là phép tính trên số **phản hồi được ghi log**. Inference bỏ frame warmup chỉ số 0 trong từng log, còn **7.196 mẫu/mức**. [CSV AR Dallas](smec_ar_dallas.csv) · [Mã tính](check_smec.py)

| Mức tranh chấp GPU | p95 inference (ms) | p95 E2E (ms) | Phản hồi đạt SLO |
|---|---:|---:|---:|
| `nostress` | 15,730 | 90,965 | 6.892/7.104 (97,02%) |
| `sm-20` | 33,025 | 117,493 | 6.234/6.878 (90,64%) |
| `sm-40` | 38,343 | 118,060 | 6.019/7.053 (85,34%) |
| `sm-60` | 43,610 | 238,882 | 3.993/7.103 (56,22%) |

Trace UDP đo riêng UL/DL có **12.363 probe hoàn tất từ 36 log** ở Dallas, Nanjing và Seoul. Bản partial bỏ mẫu đầu trong mỗi log UL vì dùng chung quy tắc bỏ hai dòng đầu của DL. Sau khi sửa parser, **18 probe UL** được tính lại (calculation). Số đo AR vẫn khớp qua **48 log và 28.138 phản hồi E2E**. Các mẫu liên tiếp có thể phụ thuộc nhau. CSV dùng thống kê mô tả trên log, với mẫu số khác nhau giữa các lượt. [CSV UL/DL](smec_direction.csv) · [Log kiểm chứng](verification.log)

## Tái lập và phần còn thiếu

- Chạy tại thư mục vòng đánh giá bằng `python3 C_levers/check_smec.py | tee C_levers/verification.log`. Script dùng Python standard library và đọc các tệp đo đã có. Đã đối chiếu lại số dòng, p50/p95 và SLO-hit với log gốc bằng phép nội suy viết riêng. [Mã và đường dẫn đầu vào](check_smec.py) · [Log kiểm chứng](verification.log)
- Hồ sơ có [bảng chi tiết và nguồn theo mục/hình](LEVERS.md), [CSV AR Dallas](smec_ar_dallas.csv), [CSV probe UL/DL](smec_direction.csv) và [nguồn PDF đã lưu](/home/vantai/papers/r2/ranmec/C_levers). Các dataset và phần dữ liệu bổ sung cần có để kiểm từng quyết định nằm ở bảng chi tiết.
- Kết quả xác nhận thang độ trễ đáng kiểm cho những can thiệp đã nêu. Với các bài toán còn thiếu đối chứng, phép thử cần dùng cùng request hoặc frame đầu vào, có chính sách default và các baseline đơn giản mạnh, ghi rõ cách tính request mất hoặc stale và giữ điều kiện chất lượng/tài nguyên tương đương. Chưa có kết quả oracle theo COMMON hoặc mô phỏng mới trong Brief C. [Điều kiện kiểm theo từng quyết định](LEVERS.md#evidence-by-decision)
