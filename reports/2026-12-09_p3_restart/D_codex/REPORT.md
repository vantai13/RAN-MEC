**Người thực hiện** Codex (job D_codex, theo brief do Claude soạn). Tác giả chưa đọc.

# Chọn hướng nghiên cứu RAN–MEC

Ngày 09/12/2026. Tác giả phụ trách nghiên cứu là Doan Van Tai.

## Cách làm

Chấm A tới F theo K1 tới K7 trong [PLAN.md](../PLAN.md), dùng [FACTS.md](../FACTS.md), các bảng khảo sát đã có, bản PDF trong thư viện và kết quả tra cứu 2022 tới 2026. Mỗi tiêu chí có thang 1 tới 5. Điểm 2 tới 4 biểu thị mức trung gian và chất lượng bằng chứng hiện có. Quy tắc cờ đỏ áp dụng khi K3 hoặc K5 bằng 1. Khi bằng tổng, tôi ưu tiên K3 vì brief yêu cầu khả thi trong khoảng hai tuần. Tôi giữ sáu hướng gốc và dùng cách đánh giá trong PLAN ngày 09/12, theo đính chính của chính PLAN về ngưỡng hiệu quả trong skill tai-paper. Các số thực địa, testbed, replay và mô phỏng được ghi theo đúng loại bằng chứng.

Bảng literature đếm từng công trình đã xác minh trong mẫu có chủ đích, kèm bài lân cận nếu giải quyết một cơ chế có thể dùng làm đối chứng. Một bản arXiv và bản xuất bản tương ứng tính một công trình. Bài hội nghị Tutti và bài tạp chí Sonata có hai DOI và hai dòng nhưng thuộc cùng họ hệ thống. Với các hướng thiếu đúng giao điểm, số bài lân cận được nêu riêng. Thứ tự ưu tiên năm xuất bản, rồi tháng công bố nếu có. Bài ở cùng hội nghị được xếp theo thứ tự liệt kê. Giữ mức đọc theo mục ghi ở mỗi dòng. Xem bộ lọc và số kết quả ở [SEARCH_LOG.md](SEARCH_LOG.md).

## Bảng điểm

| Hướng | K1 | K2 | K3 | K4 | K5 | K6 | K7 | Tổng /35 | Cờ đỏ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A．Lập lịch RAN biết cutover edge | 1 | 2 | 5 | 3 | 1 | 3 | 1 | 16 | Có, K5 |
| B．Di trú state edge gắn handover cho XR/AR | 3 | 3 | 5 | 5 | 2 | 5 | 2 | 25 | Không |
| C．Giữ chuỗi codec qua cutover | 4 | 2 | 3 | 3 | 2 | 4 | 2 | 20 | Không |
| D．Lập lịch RAN và edge compute theo SLO | 5 | 4 | 2 | 5 | 2 | 5 | 2 | 25 | Không |
| E．Lập lịch nhiều lượt di trú dùng chung tài nguyên | 1 | 2 | 3 | 4 | 2 | 3 | 2 | 17 | Không |
| F．Phối hợp RAN khi bảo trì replica edge | 1 | 2 | 2 | 2 | 1 | 3 | 2 | 13 | Có, K5 |

[SCORES.csv](SCORES.csv) ghi 42/42 ô có dòng căn cứ. Hai cờ đỏ dựa trên cận đã thử trong các benchmark cụ thể. D có K3 bằng 2 vì có thể dựng phép kiểm mô hình từ profile hiện hữu. Riêng câu hỏi admission của UE kênh yếu có 0/40 kịch bản đủ dữ liệu uplink đo, theo mục kết quả trong [R2_weakchannel/REPORT.md](../../2026-12-08_ranmec_lever/R2_weakchannel/REPORT.md).

## Literature theo hướng

**A. 6 bài hội nghị hoặc tạp chí lân cận.** Hai bài gần hành động nhất là EdgeWarp ở control plane và Paymard ở MAC. Phép cấp lại PRB theo trạng thái cutover replica trên data plane là *not confirmed in the sources checked*.

| Bài theo thứ tự thời gian | Công bố và bản đã đọc | Căn cứ |
|---|---|---|
| **Casparsen et al., Low-Latency Video Streaming in ORAN** | IEEE Networking Letters 2026, tạp chí [10.1109/LNET.2026.3653203](https://doi.org/10.1109/LNET.2026.3653203). PDF tác giả [arXiv v4](https://arxiv.org/abs/2412.12751v4) | §§II tới IV, Fig. 6 về điều chỉnh uplink phối hợp với upscaling MEC. Phần cuối, PDF tr. 5 nêu “bitrate–compute–quality tradeoff” cần được mô hình hóa dưới giới hạn tài nguyên. |
| **EdgeWarp** | ACM/IEEE SEC, 12/2025, hội nghị [10.1145/3769102.3770610](https://doi.org/10.1145/3769102.3770610). PDF proceedings | §4.5 và §6.6 cho ưu tiên thủ tục handover tại RAN/AMF. §8 bàn cấu hình trọng số để đáp ứng fairness và SLA. |
| **Casparsen et al., Adaptive RAN Slicing of VR Traffic in ORAN** | IEEE OJCOMS 2025, tạp chí [10.1109/OJCOMS.2025.3571498](https://xplorestaging.ieee.org/document/11007140). Accepted manuscript | §VI Figs. 11 tới 16 về trễ và lãng phí tài nguyên của lát VR. §VII nêu hướng “full end-to-end slicing” có phối hợp core, MEC và cloud. |
| Paymard et al., PDU-set Scheduling | IEEE ICC 2024, hội nghị [10.1109/ICC51166.2024.10622463](https://doi.org/10.1109/ICC51166.2024.10622463), PDF [arXiv v1](https://arxiv.org/abs/2311.08969v1) | §§III tới IV, lập lịch PDU set trên tải XR và eMBB. |
| Zipper | USENIX NSDI 2024, PDF [proceedings](https://www.usenix.org/conference/nsdi24/presentation/balasingam) | §§4, 6.2 tới 6.3, MPC cấp băng thông và SLA theo app. |
| EdgeRIC | USENIX NSDI 2024, PDF [proceedings](https://www.usenix.org/conference/nsdi24/presentation/ko) | §§5, 7 và Fig. 13, dùng trạng thái phát video để quyết định ở MAC. |

**B. 8 bài hội nghị hoặc tạp chí.** Mẫu bao phủ ghép handover, di trú state với thông tin di động và các baseline dời state theo SLA.

| Bài theo thứ tự thời gian | Công bố và bản đã đọc | Căn cứ |
|---|---|---|
| **ReSync** | IEEE TMC, 11/2026, tạp chí [10.1109/TMC.2026.3716750](https://www.computer.org/csdl/journal/tm/2026/11/11622883/2inFVAKGXGo). Abstract và References | Abstract mô tả checkpoint/restore có replay và coordinator ghép với handover. Chưa đọc được Discussion. |
| **Trung et al., Stateful Service Segmentation** | IEEE Access 2026, tạp chí [10.1109/ACCESS.2026.3661972](https://ieeexplore.ieee.org/document/11373394). Abstract bản xuất bản | Abstract đề cập service continuity khi dịch chuyển state của các thành phần offload. Chưa dùng số liệu vì chưa xác minh đủ điều kiện toàn văn. |
| **EdgeWarp** | ACM/IEEE SEC, 12/2025, hội nghị [10.1145/3769102.3770610](https://doi.org/10.1145/3769102.3770610). PDF proceedings | §§4.3 tới 4.5 và §6.2 tới §6.6. §8 đề xuất dùng “motion intentions based on destination settings” để cải thiện hint. |
| MOSE | IEEE TNSM, 10/2025, tạp chí [10.1109/TNSM.2025.3579051](https://doi.org/10.1109/TNSM.2025.3579051). PDF bản xuất bản | §§III tới VI, chọn chiến lược sao chép theo downtime, tổng thời gian và bandwidth. |
| Chu et al., SDSM | JNSM, 4/2025, tạp chí [10.1007/s10922-025-09909-0](https://link.springer.com/article/10.1007/s10922-025-09909-0). PDF bản xuất bản | §§4 tới 5 đo chuyển phiên QUIC. §6, tr. 21 nêu “predictive migration strategies” và controller phân tán. |
| Li et al., CSM | IEEE TMC, 6/2024, tạp chí [10.1109/TMC.2023.3331773](https://ieeexplore.ieee.org/document/10314778/). Abstract bản xuất bản | Abstract nêu hai renderer và đồng bộ chuyển phiên ứng dụng với user plane. |
| Rong et al., Live Migration of Video Analytics | IEEE TMC, 3/2024, tạp chí [10.1109/TMC.2023.3246539](https://doi.org/10.1109/TMC.2023.3246539). PDF bản xuất bản | §§IV tới V, warm-up, sync và replay, đo trễ frame khi dời ứng dụng. |
| MoDEMS | IEEE JSAC 2023, tạp chí [10.1109/JSAC.2022.3229425](https://doi.org/10.1109/JSAC.2022.3229425). PDF bản xuất bản | §§IV tới VI, dời workload theo di động và ngân sách máy chủ. |

TARMM là [preprint arXiv v2](https://arxiv.org/abs/2604.24501v2), chưa xác minh được công bố phản biện tại cutoff và không tính vào 8. §§3.5 và 5.1 tới 5.4 tối ưu radio handover cho offload. Các thí nghiệm đó chưa cho một đối chứng di trú state ứng dụng.

**C. 8 bài công bố.** CSM trực tiếp về chuyển renderer. Bảy bài còn lại dùng để hiểu mất frame, phục hồi transport và codec.

| Bài theo thứ tự thời gian | Công bố và bản đã đọc | Căn cứ |
|---|---|---|
| **LADR** | USENIX NSDI 2026, [PDF proceedings](https://www.usenix.org/conference/nsdi26/presentation/wang-jing) đọc qua stream | §§5 tới 6, so Hairpin trong cloud gaming. §6 để ngỏ “machine learning-based loss prediction”. |
| **QCON** | USENIX NSDI 2026, PDF [proceedings](https://www.usenix.org/conference/nsdi26/presentation/lee) | §§5 tới 7 đo tác dụng của đường dự phòng. §8 để ngỏ “Wi-Fi multi-link operation” và streaming qua TCP hoặc QUIC. |
| **Logan** | ACM MobiCom, 12/2024, hội nghị [10.1145/3636534.3690695](https://doi.org/10.1145/3636534.3690695). Abstract bản xuất bản | Abstract nêu codec-aware inpainting và phục hồi nhanh để chặn lỗi lan truyền trong analytics. Discussion chưa kiểm. |
| Korneev et al., How to Model Cloud VR | IEEE OJCOMS 2024, tạp chí [10.1109/OJCOMS.2024.3409472](https://doi.org/10.1109/OJCOMS.2024.3409472). Trích đoạn bản xuất bản | Figs. 1 và 6 ghi kiểu intra refresh theo cột và đánh đổi bitrate với PSNR. |
| Li et al., CSM | IEEE TMC 2024, tạp chí [10.1109/TMC.2023.3331773](https://ieeexplore.ieee.org/document/10314778/). Abstract bản xuất bản | Abstract mô tả dual rendering và chuyển phiên phía UE. Thiếu chi tiết trạng thái decoder. |
| GRACE | USENIX NSDI 2024, PDF [proceedings](https://www.usenix.org/conference/nsdi24/presentation/cheng) | §§3 tới 5 đo codec chịu loss. §6 đề xuất “distilling more lightweight models” và mở rộng ngoài unicast. |
| Hairpin | USENIX NSDI 2024, PDF [proceedings](https://www.usenix.org/conference/nsdi24/presentation/meng) | §4.2 tới §4.5 đo deadline miss của phục hồi. Phụ lục D để ngỏ lựa chọn FEC codec khi tỷ lệ redundancy trên 100% payload. |
| Prism | ACM Multimedia 2022, hội nghị [10.1145/3503161.3547856](https://doi.org/10.1145/3503161.3547856). Abstract bản xuất bản | Abstract nêu split-stream video coding để hạn chế stall của chuỗi decode. |

**D. 7 bài công bố, gồm 2 bài lân cận.** Yeregui xét orchestration edge-cloud và X-OAR xét orchestration truy cập dày. Pendulum và SMEC có đánh giá hai chặng trực tiếp với workload định lượng. Sonata và Tutti cùng họ, với mức đọc ghi bên dưới.

| Bài theo thứ tự thời gian | Công bố và bản đã đọc | Căn cứ |
|---|---|---|
| **Yeregui et al., Context-Aware Edge-Cloud Orchestration** | IEEE TMC 2026, tạp chí online [10.1109/TMC.2026.3752229](https://doi.org/10.1109/TMC.2026.3752229), PDF tác giả [arXiv v2](https://arxiv.org/abs/2602.03262v2) ngày 01/12 | §§III tới V dùng context multi-user XR để chọn tài nguyên edge-cloud. §VI nêu thử trên “a real and complex test environment” có mobility và multi-tenancy. |
| **Pendulum** | IEEE INFOCOM, 18/05/2026, hội nghị [10.1109/INFOCOM59046.2026.11571217](https://doi.org/10.1109/INFOCOM59046.2026.11571217). PDF tác giả đọc qua stream | §§IV tới VII và Fig. 23. §VIII nêu “precise inference latency modeling and control” khi có tác vụ nền. §VI mô tả fallback khi hai chặng đồng thời nghẽn. |
| **SMEC** | USENIX NSDI, 04 tới 06/05/2026, PDF [proceedings](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao) | §§4 tới 7, lập lịch deadline độc lập ở radio và edge. §8 nêu “Admission control for poor wireless channel conditions” và xử lý nghẽn DL. |
| X-OAR | Computer Communications, 2/2026, tạp chí [10.1016/j.comcom.2025.108368](https://www.sciencedirect.com/science/article/pii/S0140366425003251). Abstract bản xuất bản | Abstract mô tả greedy orchestration cho XR trong vùng mật độ cao. |
| Sonata | IEEE Transactions on Networking, 8/2025, tạp chí [10.1109/TON.2025.3542456](https://ieeexplore.ieee.org/document/10909596/). Abstract bản xuất bản | Abstract ghi phối hợp RAN và MEC ở user space cho video analytics. |
| ARMA | ACM MobiSys, 6/2025, hội nghị [10.1145/3711875.3729139](https://doi.org/10.1145/3711875.3729139). PDF tác giả có dấu ACM | §§4 tới 8 đo điều khiển video, RAN và GPU. §9.2 nêu “Handling server resource availability fluctuation”. |
| Tutti | ACM MobiCom 2022, hội nghị [10.1145/3495243.3560538](https://doi.org/10.1145/3495243.3560538). Metadata gốc, đối chứng đọc trong ARMA và SMEC | ARMA §8.1 và SMEC §7.1 mô tả cấu hình đưa vào đánh giá. |

**E. 6 bài công bố.** He và MoDEMS là các đối chiếu gần nhất cho tài nguyên dùng chung trong edge có di động. CASM xét backhaul vệ tinh/UAV. CORMO-RAN và KubeDSM cung cấp cơ chế dùng chung edge compute.

| Bài theo thứ tự thời gian | Công bố và bản đã đọc | Căn cứ |
|---|---|---|
| **CASM** | IEEE IoT Journal, online 26/08/2026, hồ sơ Crossref số 12/2026 [10.1109/JIOT.2026.3727194](https://ieeexplore.ieee.org/abstract/document/11666936/). Abstract bản xuất bản | Abstract ghép quyết định di trú, đường đi và data rate khi backhaul nghẽn. Chưa đọc Discussion. |
| **CORMO-RAN** | IEEE TMC, 11/2026, tạp chí [10.1109/TMC.2026.3715058](https://ieeexplore.ieee.org/abstract/document/11614380). PDF bản xuất bản | §§VII tới IX giới hạn năng lực khi gom xApp và so các kiểu di trú. §VII nêu thiết kế có thể thích ứng với “future SM developments”. |
| **KubeDSM** | Cluster Computing, 7/2026, tạp chí [10.1007/s10586-026-06377-2](https://doi.org/10.1007/s10586-026-06377-2), PDF [arXiv v2](https://arxiv.org/abs/2501.07130v2) | §§5 tới 6, batch placement và di trú để giảm phân mảnh. §7 nêu “migration strategies and QoS configurations” là hướng mở rộng. |
| He et al., Multiple Migration Planning | IEEE TMC, 6/2024, tạp chí [10.1109/TMC.2023.3326610](https://ieeexplore.ieee.org/document/10290920/). PDF bản xuất bản | §§IV tới VI mô hình hóa xung đột tài nguyên pre-copy và replay trace taxi. §VII, tr. 6679 đề xuất “base station clustering for EDC placement” dựa vào di động. |
| Sharghivand et al., Time-Constrained Service Handoff | IEEE TSC, 5 tới 6/2023, tạp chí [10.1109/TSC.2022.3208783](https://ieeexplore.ieee.org/document/9899742/). PDF bản xuất bản đọc qua stream | §§4 tới 6 chọn đường dời VM/container với ràng buộc thời gian và năng lượng, xét tải trên các link. |
| MoDEMS | IEEE JSAC 2023, tạp chí [10.1109/JSAC.2022.3229425](https://doi.org/10.1109/JSAC.2022.3229425). PDF bản xuất bản | §§IV tới VI, mạng tài nguyên và ràng buộc dung lượng cho nhiều người dùng. |

**F. 4 bài công bố lân cận.** Các bài xác minh được xử lý di trú bộ điều khiển, bảo trì thiết bị hoặc đổi fabric. Nghiên cứu cùng KPI frame XR khi bảo trì replica có phối hợp RAN là *not confirmed in the sources checked*.

| Bài theo thứ tự thời gian | Công bố và bản đã đọc | Căn cứ |
|---|---|---|
| **CORMO-RAN** | IEEE TMC 2026, tạp chí [10.1109/TMC.2026.3715058](https://ieeexplore.ieee.org/abstract/document/11614380). PDF bản xuất bản | §§IV, VIII và Figs. 15 tới 17 xét di trú xApp và chu kỳ bảo trì backend. §VII bàn điều kiện mô hình chịu được cơ chế stateful migration tương lai. |
| **Centralium** | ACM SIGCOMM 2025, hội nghị [10.1145/3718958.3750519](https://doi.org/10.1145/3718958.3750519). PDF proceedings | §§5 tới 7 lập kế hoạch đổi fabric, kiểm trạng thái trung gian và bàn “Applying to Other Routing Protocols”. |
| **Crescent** | USENIX NSDI 2024, PDF [proceedings](https://www.usenix.org/conference/nsdi24/presentation/gao-zhaoyu) | §§3 tới 6 mô phỏng mạng sản xuất để kiểm trước thay đổi cấu hình. |
| Gundall et al., Downtime Optimized Live Migration | IEEE ISIE 2022, hội nghị [10.1109/ISIE51582.2022.9831601](https://doi.org/10.1109/ISIE51582.2022.9831601), PDF [arXiv v1](https://arxiv.org/abs/2203.12935v1) | §II Table I và §§VI tới VIII xét bảo trì và đo thời gian ngắt dịch vụ điều khiển công nghiệp. |

## Thang baseline cho hai hướng tốt nhất

[BASELINES.csv](BASELINES.csv) chứa 15 dòng gồm nguồn, trạng thái, bằng chứng tái sử dụng, knobs và thông tin lúc chạy. Chuẩn và các mục USENIX dùng định danh tài liệu hoặc trang proceedings chính thức.

### B. Di trú state edge gắn handover

| Bậc | Phương pháp và vai trò | Mức cài slot Python |
|---|---|---|
| B0 | 3GPP TS 38.331 §5.5.4.4 và TS 38.300 §9.2.3.2.1, A3/TTT rồi di trú phản ứng. TS 23.548 §6.3.4 cho biến thể giữ PSA nguồn và buffer ở đích. EdgeWarp §6.2 Fig. 8 dùng coordinated reactive. | Có, dùng các timer RAN và ngắt đo riêng. |
| B1 | Cold stop-and-copy, Clark NSDI 2005 §2.1 và MOSE §II-A. MOSE §V Tables I–II và §VI-A Table III dùng cold migration. | Có, cần bytes, băng thông và overhead từng pha. |
| B2 | Iterative pre-copy, Clark NSDI 2005 §§2.1 và 4. MOSE §V Tables I–II và §VI-A Table III dùng iterative pre-copy. ReSync Abstract nêu Pre-copy. | Có, cần log bytes sửa, trần vòng và ngưỡng chuyển. |
| B3 | CSM TMC 2024 Abstract, dual rendering và phối hợp phiên phía UE. ReSync References [55] dẫn CSM. | Chưa đủ để tái lập CSM. |
| B4 | MOSE TNSM 2025 §§III tới VI, cold hoặc pre-copy dưới ràng buộc thời gian và bandwidth. CORMO-RAN 2026 §IV triển khai MOSE cho hai arm stateful migration, §V đánh giá các arm. | Có ở mức slot với profile từng pha. |
| B5 | EdgeWarp SEC 2025 §§4 tới 6, hint LSTM và hai pha sync theo độ động của key. | Một phần. Trace hint, nhịp update và load control plane cần hiệu chỉnh. |
| B6 | ReSync IEEE TMC 2026 Abstract, checkpoint/restore với replay và coordinator. | Chưa đủ thuật toán và tham số để tái lập. |
| B7 | Oracle hữu hạn, định nghĩa dưới đây. | Có nếu vét cạn episode ngắn. |

**Oracle B.** Theo từng episode, tối đa hóa số frame trong cohort cố định giao đúng deadline tính từ lúc phát sinh. Cho phép cùng menu bắt đầu copy, hoãn handover trong cửa sổ đã cho phép, chuyển edge sau readiness và fallback như các arm trực tuyến. Cùng trace frame, quỹ đạo, PRB, cell đích trở thành khả dụng đúng thời điểm, dung lượng backhaul, hàm dirty state, chi phí nhân bản nhầm, restore, replay, bộ đệm và mức sàn cho UE đối thủ. Oracle thấy trước các đại lượng này. RLF và giới hạn giữ nguồn áp như nhau. Cả baseline phải có mặt trong không gian nghiệm khả thi. Nếu chỉ vét được menu thu hẹp thì báo tối ưu trong menu và giữ nguyên mẫu số frame. No-cutover cùng workload là đối chứng về số frame mất do đổi edge.

### D. Lập lịch RAN và edge compute theo SLO

| Bậc | Phương pháp và vai trò | Mức cài slot Python |
|---|---|---|
| D0 | Default của SMEC §7.1. PF ở RAN cùng EEVDF và bộ lập lịch mặc định của L4 ở edge. SMEC §§7.2 tới 7.3 Figs. 9 và 13 dùng cấu hình này. | Một phần. PF được mô hình trực tiếp. Lịch edge cần profile đo. |
| D1 | PARTIES ASPLOS 2019, phân hoạch edge theo QoS. SMEC §7.5 Fig. 18 dùng PARTIES với cùng bộ lập lịch RAN SMEC. | Một phần, giữ khâu điều khiển feedback và ngân sách edge. |
| D2 | Tutti MobiCom 2022, ưu tiên uplink theo deadline nhận từ MEC. ARMA §8.1 Fig. 15 và SMEC §7.1 Figs. 9 và 13 dùng phiên bản đối chứng. | Một phần, theo biến thể đánh giá đã đọc. |
| D3 | ARMA MobiSys 2025 §§4 tới 8, chọn bitrate/DNN và phối hợp app với RAN. SMEC §7.1 dùng bản ARMA ghép default ở edge. | Một phần, tính cả chất lượng và chi phí đổi model. |
| D4 | SMEC NSDI 2026 §§4 tới 7, dự đoán budget độc lập ở hai chặng và bỏ sớm request khó kịp. | Một phần, proxy BSR và GPU phải phù hợp log. |
| D5 | Pendulum INFOCOM 2026 §§IV tới VII, chọn bitrate và backbone theo profile, bandwidth và compute. | Một phần, cài quy tắc chọn cấu hình với profile thực nghiệm. |
| D6 | Oracle hữu hạn, định nghĩa dưới đây. | Có trên cửa sổ nhỏ với vét cạn hoặc MILP có cận. |

**Oracle D.** Tối đa hóa tỷ lệ request đã phát sinh hoàn thành đúng hạn và đạt sàn chất lượng, dưới cùng giới hạn UL, DL, CPU/GPU và mức phục vụ best effort. Request bị drop được tính là miss. Dùng cùng menu admission, model, bitrate, lịch phục vụ và chi phí đổi cấu hình. Oracle biết trước arrivals, slot service, độ dài các kernel và chất lượng cấu hình cho từng request. Kernel đã chạy giữ nguyên ràng buộc preemption theo mô hình. Dưới cùng số request đạt, có thể dùng chi phí tài nguyên làm tiêu chí phụ. Oracle toàn phiên khác bài toán chi phí từng cửa sổ ở Pendulum Fig. 23.

## Khoảng cách của baseline mới nhất

### B. ReSync và EdgeWarp

ReSync TMC 2026 là phương pháp công bố gần nhất đã xác minh cho ghép container có state với handover. Abstract báo **giảm downtime tới 90% so với downtime Pre-copy** trên testbed MEC nhỏ. Số tuyệt đối, số lượt, state bytes, lead time, tải, dấu vết di động và khoảng cách tới oracle chưa xác minh được. [ReSync, Abstract IEEE](https://www.computer.org/csdl/journal/tm/2026/11/11622883/2inFVAKGXGo).

EdgeWarp SEC 2025 là phương pháp sát nhất có toàn văn đủ để dựng replay. Bản SEC dùng **LSTM**, chọn tối đa một đích theo mặc định, với N bằng 6 và ngưỡng P bằng 0,37 ở §4.3. Điều kiện đánh giá §6.3 Fig. 9 ghi tỷ lệ dự đoán đúng target trước 100 ms lần lượt **92,9%, 97,7% và 92,4% trên các handover** trong trace lái xe, tàu nhanh và nhóm hỗn hợp. §6.4.1 dùng cấu hình bài mô tả là khoảng **97% dự đoán đúng** ở lead 100 ms. Ba tỷ lệ phân nhóm và số tổng hợp được giữ theo báo cáo gốc. Bài không cho bảng mẫu số để cộng lại ba nhóm. [EdgeWarp, bản SEC §§4.3, 6.3 tới 6.4](https://doi.org/10.1145/3769102.3770610).

| Thiết lập trong EdgeWarp | Đối chứng | EdgeWarp | Đọc so với sàn 0 |
|---|---:|---:|---|
| CarMap 2,3 MB, 4,1% state động, hint trước 100 ms | 82,4 ms | 6,8 ms | Còn 6,8 ms blocking trung bình mỗi HO |
| CarMap 4,3 MB, 47,1% state động, cùng hint | 134,2 ms | 45,5 ms | Còn 45,5 ms mỗi HO |
| CarMap 5,4 MB, 57,3% state động, cùng hint | 158,9 ms | 62,8 ms | Còn 62,8 ms mỗi HO |
| EMP 0,46 MB, 100% state động, cấu hình mặc định | 77 ms | 0,04 ms | Còn 0,04 ms blocking trung bình mỗi HO |
| CarMap thời hạn mạng xấp xỉ 20 ms, tải 20.000, 25.000, 30.000 và 35.000 thủ tục điều khiển mỗi giây | 23%, 30%, 36%, 42% phản hồi trong HO bị miss | 0%, 0%, 0%, 0% | Chạm sàn quan sát ở 4/4 mức tải trong phép so control plane |

Các dòng state lấy ở §6.4 Tables 4 và 5. Table 4 in 82,4 ms ở dòng CarMap 2,3 MB, còn văn bản §6.4.1 ghi 82,3 ms. Tôi dùng trị số trong bảng. Các tỷ lệ miss là phép đo riêng của §6.6.1 Table 6 với Existing 5G dùng OAI/DPDK và trên **phản hồi CarMap trong HO**, bài chưa in mẫu số phản hồi cho từng mức tải. §6.5.1 Fig. 12 cho biết hint dưới 10 ms gần mức reactive, hint 50 ms cải thiện khoảng 1,5 lần median blocking, và trên 100 ms median gần 0 trong panel tải frame lên mỗi 1 s. Bài không cho oracle chung hoặc loss count của XR ở cùng deadline. Băng thông 1 Gb/s thuộc cấu hình harness nội bộ và chưa xác minh là thông số đường link của Table 4 ở §6.1 bản SEC. [EdgeWarp, bản SEC §§6.1, 6.4 tới 6.6](https://doi.org/10.1145/3769102.3770610).

**Bằng chứng mô hình của dự án.** Trong miền neo nguồn, incumbent cũ mất ít nhất 0,5 frame mỗi cutover ở **7/40 cell UMa**, tối đa 4,5 frame mỗi cutover. Kiểm lại CSV xác nhận ngoài miền neo nguồn có **53/176 cell UMa** đạt ngưỡng đó, tối đa 42,125 frame mỗi cutover, làm tròn thành 42 trong FACTS. Ở W200 vùng sao chép dài, trên 25 cell UMa và 191 cặp, incumbent đạt **59,70**, cấu hình tĩnh S_WAIT_P chọn trên train đạt **69,17**, lựa chọn tĩnh tốt nhất nhìn test đạt **71,39**, chọn theo từng seed đạt **71,96** và oracle đã lưu đạt **72,00 frame mỗi cutover**. **24/25 cell** nằm ngoài miền neo nguồn. Tìm kiếm của oracle cũ bị cắt và chỉ cho nghiệm khả thi đã tìm thấy. Mức chênh **0,57 frame mỗi cutover** giữa hai chọn hindsight đo phần thích nghi trong menu cũ. [FACTS.md](../FACTS.md) · [ROUND_3.md, §§5 tới 6](../../2026-12-08_p3_loop/ROUND_3.md) · [CSV theo cell](../../2026-12-08_p3_loop/R3A_rivalhold/results/r3a_b_methods_scored/claude_r3a_cells.csv) · [CSV tách khoảng cách](../../2026-12-08_p3_loop/R3A_rivalhold/results/r3a_b_methods_scored/claude_headroom_decomposition.csv).

### D. Pendulum và SMEC

**Pendulum, khoảng cách chi phí bằng 0 trong bài toán tĩnh đã thử.** Fig. 23 và mục “Iterative max-cost gradient scheduler” báo cùng chi phí tối ưu với vét cạn và dùng **0,004% số lượt tìm của full search**. Chi phí thấp hơn **25% so với chi phí Pendulum-Decoupled**. Cấu hình dùng **10 người dùng**, **4 tới 6 cấu hình Pareto mỗi người** từ MOT/BDD, menu **1 tới 10 Mb/s**, EfficientDet D0 tới D6, sàn **mIoU 0,5 trên thang 0 tới 1** và trần tổng **20 Mb/s** với nghẽn mạng. Mục tiêu là chi phí mạng và compute tại sàn chất lượng, trong một quyết định chọn cấu hình. Fig. 15 báo trễ theo frame dưới 100 ms trên panel được trình bày, chưa cho số miss trên tổng request phát sinh để kết luận tỷ lệ 0. §VI nêu fallback best effort khi hai chặng cùng nghẽn. §VIII nêu giả định edge dành riêng và thời gian inference cố định theo DNN. State bytes, hint lead time và lịch handover nằm ngoài các phép so này. [Pendulum, §§VI tới VIII, Figs. 15 và 23](https://daehyeok.kim/assets/papers/pendulum-infocom26.pdf).

**SMEC, còn miss khi có burst và chất lượng cố định.** Trong §7.3 Fig. 13, tỷ lệ đạt trên request video phát sinh của SS, AR, VC lần lượt **95,3%, 91,2%, 90,4%**, còn cách sàn 0 miss **4,7, 8,8 và 9,6 điểm phần trăm**. Default lần lượt đạt **4,7%** với SS và **59,3%** với AR. SLO 100 ms cho SS và AR, 150 ms cho VC. Cấu hình dynamic có 2 UE SS, 0 tới 2 UE AR và 0 tới 2 UE VC, 6 UE tải nền, AR chạy YOLOv8 large, GPU L4, n78 TDD 80 MHz. §8 xác nhận thử nghiệm không có chuyển cell. §7.3 chưa đối chiếu với oracle xuyên hai chặng. Số địa phương **6/6 workload cell** tĩnh ngang oracle chỉ thuộc phép chọn scheduler trong dữ liệu SMEC và không xác nhận tối ưu theo request. [SMEC, §§7.1, 7.3 và 8](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf) · [Báo cáo replay cũ, §3.3](../../2026-12-08_ranmec_lever/REPORT.md).

## Khuyến nghị và thí nghiệm đầu tiên

**Chọn B.** B và D cùng 25/35, cùng K5 là 2/5. B thắng ở K3 với 5/5 so với 2/5. Một replay ghép cặp trong harness sẵn có có thể kiểm tra ngay giá trị của việc biết trước readiness và gNB đích. B đã có mất frame trong 7/40 cell UMa neo nguồn, có thang từ cơ chế chuẩn tới phương pháp công bố và có đường kiểm bằng vét cạn. ReSync còn là đối chứng cần full text trước khi kết luận về phương pháp.

**Phép kiểm rẻ nhất.** Dùng lại runner hai cell A3/TTT, một UE cần di trú và một UE cạnh tranh. Bắt đầu với CarMap **2,3 MB, 4,1% state động** và **5,4 MB, 57,3% state động** từ Table 4. Giữ 1 Gb/s và old-path penalty trong miền harness làm tham số mô hình. Dùng ba mức lead **0, 50, 100 ms** theo vùng của Fig. 12. Ở 100 ms lấy tỷ lệ đúng theo từng nhóm trace của Fig. 9 hoặc replay đúng hint theo trace nếu lấy được. Dùng lưới lead còn lại như sensitivity với độ đúng báo công khai. Giữ cùng trace và cùng deadline W200. Tách biến thiên có nguồn và giả lập. Lấy seed mới, chốt danh sách trước khi chạy sau khi loại seed train và test cũ, rồi chấm paired theo handover.

Chạy reactive, pre-copy, EdgeWarp hai pha, một cấu hình tĩnh chọn trên train và oracle B. Khi có đầy đủ ReSync, chạy nó trên cùng đầu vào, giữ chi phí replay và thời điểm biết của coordinator. Một bản chạy trước thời điểm đó chỉ trả lời cho EdgeWarp. Đo **oracle trừ baseline mạnh nhất bằng frame đạt trên mỗi cutover**, tỷ lệ miss trên **toàn bộ frame phát sinh của cohort**, bytes liên edge, RLF và điểm phần trăm SLO UE cạnh tranh. Báo kết quả từng cell, số seed và CI ghép cặp khi đủ seed. Kiểm oracle thắng hoặc bằng mọi arm và áp cùng luật chọn ở giới hạn giữ. Các ca ngoài miền neo nguồn chỉ dùng để phân tích độ nhạy. Nếu khoảng cách tiếp tục xấp xỉ **0,5 frame mỗi cutover** trong miền neo nguồn, kiểm liệu phần chênh đến từ hint sai, copy chậm hay lựa chọn giữ và chuyển, trước khi thiết kế thêm cơ chế. Ngưỡng 0,5 dùng để đọc pilot và gắn với độ phân giải trong PLAN, không thiết lập ngưỡng chứng minh phương pháp.

## Giới hạn

- K5 của B và D chỉ có 2/5 vì còn thiếu so sánh cùng mẫu số giữa baseline công bố mới nhất và oracle thực thi được. ReSync và CSM cần toàn văn để xác minh timing và chi phí. Pendulum bằng vét cạn theo mục tiêu chi phí ở một panel hẹp.
- Mẫu literature là mẫu sàng có chủ đích. Cột “dùng làm baseline” chỉ ghi khi xác định được mục evaluation hoặc ghi rõ mức Abstract, tài liệu triển khai, trích dẫn tham khảo. Dùng làm đối chứng sau công bố cho EdgeWarp, ReSync, SMEC và Pendulum là *not confirmed in the sources checked*.
- Các panel B neo CarMap và EMP, chưa có phân phối state và traffic được đo cho XR/AR thật. Mức độ xảy ra của handover kèm dời state, nghẽn liên edge và đối thủ cùng lúc vẫn chưa định lượng tại triển khai.
- Đã dùng PDF có sẵn và đọc LADR, Pendulum và Time-Constrained Service Handoff qua stream. Cơ chế phê duyệt trả về “approval request failed” khi yêu cầu ghi PDF mới vào thư mục ngoài Git. Không có PDF mới trong thư mục đó. [Nhật ký](SEARCH_LOG.md).
- Pha này kiểm metadata, trích đoạn, số cũ và cấu trúc artifact. Phép thử B với các baseline công bố mới chưa chạy. Chưa tạo source mô phỏng, cấu hình thí nghiệm, biểu đồ hay CSV/JSON đo mới. [Tài liệu cần truy cập trường](PAYWALLED.md).
