**Người thực hiện** Claude (tiếp nhận khi Codex hết credit). Tác giả chưa đọc.

# R3A search log (09/12/2026)

Câu hỏi. Đã có công trình nào giữ hoặc chọn thời điểm handover vô tuyến theo độ sẵn sàng của di trú dịch vụ edge, có tính tới deadline từng frame hoặc chi phí cho UE khác chưa? Nguồn tìm được có thể làm hẹp claim của R3A (giữ handover có ngân sách airtime), hoặc buộc đổi baseline gần nhất.

| Key | Loại | Công cụ và query | Bộ lọc | Trả về / giữ | Ghi chú |
|---|---|---|---|---|---|
| q1 | keyword | paper-search search_arxiv · conditional handover service migration edge computing | mặc định | 0 / 0 | Không có kết quả |
| q2 | keyword | paper-search search_arxiv · dual active protocol stack handover edge application migration | mặc định | 0 / 0 | Không có kết quả |
| q3 | keyword | paper-search search_papers (semantic, openalex, crossref, dblp) · joint handover and service migration XR edge deadline | mặc định | 16 / 3 | Semantic Scholar lỗi 429. Giữ ở mức metadata ba bài dưới đây |
| q4 | keyword | paper-search search_papers (openalex, crossref, arxiv) · edge-aware handover target cell selection to avoid service migration MEC | mặc định | 16 / 0 mới | Trùng chủ đề với q3, không thêm bài mới cần giữ |

Bài giữ ở mức metadata (chưa đọc tóm tắt hay toàn văn, chưa tải PDF).
- Guo và Peng, IEEE Internet of Things Journal 2023, 10.1109/jiot.2023.3279842. Liên quan vì ghép quyết định handover với di trú dịch vụ.
- Liang và cộng sự, IEEE Transactions on Wireless Communications 2021, 10.1109/twc.2021.3070974. Liên quan vì tối ưu chung handover và di trú.
- Wang và cộng sự, IEEE/ACM Transactions on Networking 2019, 10.1109/tnet.2019.2916577. Liên quan vì quyết định di trú theo MDP khi người dùng di chuyển.

Closest prior đã dùng làm baseline từ R2A là Ngo và cộng sự (GLOBECOM 2020, 10.1109/GLOBECOM42002.2020.9322368), xem `../R2A_coupling/PRIOR.md`.

Lý do dừng. Chủ đề ghép handover với di trú đã đông ở mức quyết định. Phần mà R3A cần là mức frame và chi phí airtime cho đối thủ, nhưng điều này chưa xác nhận từ các nguồn đã kiểm. Chưa làm forward hay backward chaining từ ba bài trên. Nếu R3A giữ được, bước tiếp theo là đọc tóm tắt ba bài, rồi chaining hai chiều từ Ngo và cộng sự.

## Bổ sung 02:30 (sau R3A-c, để cân nhắc phương án cho tác giả)
| Key | Loại | Công cụ và query | Bộ lọc | Trả về / giữ | Ghi chú |
|---|---|---|---|---|---|
| q5 | keyword | paper-search search_papers (openalex, crossref, arxiv, dblp) · pre-copy live migration stop condition handover edge service migration downtime | mặc định | 16 / 1 | arXiv và dblp trả 0. Phần lớn là live migration VM trong cloud, không xét handover vô tuyến |
| q6 | lookup + keyword | paper-search search_papers (openalex, crossref, arxiv, dblp) · coordinated container migration and base station handover mobile edge computing | mặc định | 15 / 2 mới | Tìm lại Ngo và cộng sự (đã có) |

Giữ ở mức metadata (chưa đọc, chưa tải PDF).
- Scheuer, Pi và Wang, "ReSync: Coordinated Live-Migration for Stateful Containers in Mobile Edge Computing", IEEE TMC 25(11), 2026, 10.1109/tmc.2026.3716750. Liên quan trực tiếp tới phương án (a) và (b) vì phối hợp live migration của container có state ở MEC. Crossref không có tóm tắt, chưa thấy bản OA. Bài này đã nằm trong danh sách cần tải qua trường từ vòng 0 (`../S1_migration/PAYWALLED.md`), được ghi là thiết kế gần nhất về phối hợp replay với thời điểm handover.
- He, Toosi và Buyya, "Efficient Large-Scale Multiple Migration Planning and Scheduling in SDN-Enabled Edge Computing", IEEE TMC 2023, 10.1109/tmc.2023.3326610, có bản arXiv 2111.08936. Liên quan tới phương án nhiều UE cùng di trú qua một backhaul.
- Gundall và cộng sự, ISIE 2022, 10.1109/isie51582.2022.9831601 (arXiv 2203.12935). Live migration tối ưu downtime cho dịch vụ điều khiển thời gian thực. Liên quan một phần vì cũng đổi downtime lấy thời gian migration.

Ngo và cộng sự (GLOBECOM 2020) theo tóm tắt chọn đích và thời điểm cho cả migration lẫn handover một cách phối hợp, kèm delta checkpoint. Phương án (a) (cấu hình tĩnh giữ handover và vòng commit) vì vậy gần với bài này ở mức ý tưởng. Phần khác có thể là chi phí theo frame và đánh đổi break với đường X, nhưng điều này chưa xác nhận từ các nguồn đã kiểm.

Lý do dừng. Đây chỉ là tra nhanh để báo rủi ro trùng prior cho tác giả. Nếu tác giả chọn (a) hoặc (b), bước đầu là đọc ReSync (cần tác giả tải qua trường nếu không có OA) và đọc kỹ Ngo và cộng sự.
