**Người thực hiện** Codex (job S1, theo brief do Claude soạn). Tác giả chưa đọc.

# S1 · Edge service migration và session continuity

## A. Đã thực hiện

Đã rà thư viện Windows rồi WSL, tìm mới và lần theo trích dẫn của UMS và bài video analytics của Rong. Chốt 23 dòng evidence theo codebook, gồm 20 đọc có mục tiêu và 3 abstract. Phân bố theo năm 2022–2026 lần lượt là **1 / 2 / 6 / 5 / 9**. Các nguồn được chọn gồm 13 bài journal, 7 bài proceedings, 1 workshop và 2 preprint. TREND đối chiếu năm bài gần Paper 3 v07 và mô tả bốn thay đổi một thành phần kèm baseline và kill test. Dòng xuất bản tính theo năm issue/proceedings. Hạng `top_conf` trong codebook được dùng cho nhóm proceedings, gồm cả ISIE. [TREND](TREND.md) · [Bảng](TABLE.md) · [Kiểm kê thư viện](LOCAL.md)

## B. Đã chạy và kiểm tra

- `pdftotext -layout <PDF> <TXT>` để đọc đúng phiên bản, và `pdfinfo <PDF>` để kiểm định dạng và số trang. `python3 S1_migration/evidence/screen.py` tạo ledger của **111 hit, 100 bản ghi duy nhất, 13 hit duy nhất được giữ**. Sáu truy vấn có kết quả, với 11 hit trùng. Hai MCP bị hủy do chế độ exec không nhận interactive approval. Các lỗi tải và cách khôi phục có trong SEARCH_LOG.
- Từ thư mục round 0, chạy `"$model/.venv/bin/python3" -B S1_migration/evidence/g3_ingress_check.py "$model" S1_migration/evidence/G3_INGRESS.csv`, với `model=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/M10_v23`. **PASS** kiểm đủ 144 dòng và tổng từng nhóm frame. Đọc manifest production, ba NR profile, tải 0,9, bốn competitor, seed 28000–28005, hai cửa sổ 100/200 ms, clock release. Lượt này chạy bộ sinh traffic tới ingress gNB. Đánh giá scheduler và thí nghiệm vô tuyến chưa chạy.
- `python3 S1_migration/evidence/verify.py` kiểm schema, số hàng, provenance, đường dẫn, PDF và các cặp replay. **PASS** 23 dòng codebook, 15 PDF, 72 cặp replay và 6 tệp Markdown. [Log tìm kiếm](SEARCH_LOG.md) · [Log replay](evidence/G3_INGRESS.log) · [Log kiểm tra](evidence/VERIFY.log)

## C. Kết quả

| Nguồn | Baseline → cơ chế | Phạm vi |
|---|---|---|
| EdgeWarp, SEC 2025, Table 4 | **82,4 → 6,8 ms** mean blocking state migration | CarMap, 2,3 MB state, 4,1% dynamic state, reactive → presync. Table 6 cho **23–42% → 0%** response deadline miss theo tải control-plane, là phép so sánh riêng. |
| Benke et al., Network 2026, Table 5 | **1.312–1.461 → 911–1.110,5 ms** median HTTP downtime | CRIU post-copy → full dump/restore. TCP kết nối mới đi theo chiều ngược lại: **0 → 800–900 ms** median với chu kỳ probe 50 ms. |
| CSM, TMC 2024 | **<14 ms** downtime của hệ thống đề xuất | Game nhiều người chơi, 5G testbed. Baseline, công cụ và định nghĩa chi tiết còn thiếu full text. |
| M10 G3, replay tại ingress, W=200 ms | **160/219 → 0/219** frame bị bỏ ở nguồn khi break **159 → 0 ms** | Hai trường hợp còn có **2 → 0** frame tới gNB khi budget đã hết. Với break **7 ms**, **0/219** bị bỏ ở nguồn và **1/219** đến khi budget đã hết. Mốc 0 ms là đối chứng độ nhạy. |

Các số theo bài giữ nguyên đơn vị và mốc đo nguồn. Số theo replay là số đếm trên tập seed cố định. Không suy rộng ra ngoài điều kiện thí nghiệm. [Nguồn và vị trí](TREND.md)

## D. Tệp kết quả

- [TABLE.csv](TABLE.csv), [TABLE.md](TABLE.md), [TREND.md](TREND.md), [LOCAL.md](LOCAL.md), [SEARCH_LOG.md](SEARCH_LOG.md), [PAYWALLED.md](PAYWALLED.md).
- [Ledger sàng lọc](evidence/SCREEN.csv), [mã replay](evidence/g3_ingress_check.py), [CSV replay](evidence/G3_INGRESS.csv), [log replay](evidence/G3_INGRESS.log), [manifest M10](../../2026-12-08_p3_math/M10_v23/screen/production_manifest_6.jsonl).
- [Kho S1](/home/vantai/papers/r2/p3loop/S1) có 15 PDF, gồm 8 tải trực tiếp và 7 bản OA có sẵn. Lỗi tải COAT, ICC Kubernetes và CATS-MUP ghi trong PAYWALLED. Không tạo biểu đồ.

## E. Kết luận

Downtime TCP, HTTP, xử lý frame và decode cần các biến đo riêng. G3 stress có mất frame trước RAN trên trace đã chạy. Độ trễ riêng của encoder restart, mốc first-decodable frame và downtime của KubeEdge live migration chưa xác minh được. Cần đọc bản đầy đủ CSM và ReSync trước khi chọn baseline cho thí nghiệm tiếp theo. Cải thiện deadline ứng dụng và chi phí overlap của các phương án mới còn chờ kiểm chứng. [Nguồn còn thiếu](PAYWALLED.md)
