# Brief khảo sát độ trùng của hướng 3

Người phụ trách **Doan Van Tai**. Codex soạn và điều phối ngày 07/12/2026. Đây là lượt sàng nguồn cho hướng 3 sau yêu cầu của tác giả. Sản phẩm là mức trùng và trạng thái truy cập, chưa phải bản thuyết minh hoàn chỉnh.

## Câu hỏi cần tìm nguồn

Hướng 3 kiểm trước một phương án chuyển phiên mới giữa hai site MEC. RAN và edge giữ riêng dữ liệu nội bộ, chỉ trao đổi giới hạn tải và phục vụ tại biên theo pha chuyển. Bộ kiểm xét backlog xuyên pha, bất định mốc thời gian và điều kiện ở biên để quyết định có đạt SLO. So khả năng duyệt đúng ca an toàn với giao diện chia thời gian mạnh nhất có cùng số byte và mức duyệt sai. Bản đầu chỉ xét một cell và downlink với traffic envelope kiểm được. Phản hồi TCP là một trục đối chiếu, với giới hạn đầu vào phải bao được hành vi gửi.

Báo mức trùng theo hành động, dữ liệu biên, xử lý quá độ, giao vận và quyết định ở đầu ra. Trùng đồng thời hành động, cách ghép cận và quyết định duyệt sẽ buộc đổi phạm vi. Trùng công cụ hoặc kiến trúc làm thay đổi baseline. Ưu tiên công bố 2024–2026, đọc prior cũ khi làm cùng cơ chế.

## Cách chạy và ghi nhận

1. Xem tài liệu local đã sao chép và mục lục thư viện trước. Dùng tên và mã nguồn có sẵn. Các job độc lập chỉ đọc bản sao trong thư mục làm việc của mình.
2. Hạn chế bốn lượt tra cứu ngoài máy cho mỗi agent. Ưu tiên paper-search, scholar-search hoặc web search chính thức. Ghi chính xác công cụ, loại query, chuỗi query, số mục thực sàng, nguồn giữ và lỗi. Tra DOI hoặc arXiv là lookup. Gộp bản preprint và bản xuất bản.
3. Dùng abstract chính thức cho nguồn mới ở giai đoạn sàng. Được kiểm tình trạng đường dẫn, kể cả HTTP HEAD, nếu không lưu PDF. Chưa tải PDF mới hoặc viết note toàn văn. Ghi publisher/OA/header thất bại, bản thay thế đã xác minh, hoặc chưa kiểm, theo tình trạng thực tế.
4. Mỗi agent đề xuất tối đa ba ứng viên để tổng hợp chung. Đưa URL chính thức và vị trí trong abstract hoặc phần local đã đọc. Nếu tool mạng không chạy, trả kết quả local có provenance và lỗi. 
5. Không sửa repo, không commit, push hoặc SSH. Không liên hệ tác giả và không dùng thư viện lậu. In một báo cáo tiếng Việt ra stdout. Codex thu kết quả và là người duy nhất ghi báo cáo tổng hợp. 

## Phân công độc lập

| Lượt | Trọng tâm |
|:-----|:----------|
| Gemini Neon | Network calculus liên miền. Tìm dịch vụ hai thời điểm, đường bao theo pha, cận quá độ và admission tại biên. |
| Gemini Hydrogen | RAN–MEC thực tế, service relocation và kiểm trước cutover. Tìm paper gần mới, cả hệ thống và kiến trúc. |
| Claude | Phản biện overlap. TCP/ACK và *network calculus*, quyết định theo dữ liệu bị giới hạn, cận trễ và đối chứng đúng. |
| Codex | Đọc PDF local, kiểm định danh bên xuất bản, truy vấn độc lập và kiểm truy cập. Gộp các kết quả, chốt mức trùng và danh sách đọc tiếp. |

Không suy kết luận novelty từ việc không thấy bài trùng. Bằng chứng phải đứng trong phạm vi lượt sàng. 
