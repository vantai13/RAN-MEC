# SYS2 · Kiểm nguồn của phản biện Gemini

Người phụ trách: Doan Van Tai, 07/12/2026. Gemini Hydrogen kiểm hai báo cáo SYS1, thực hiện lookup Becker–Fidler, RFC 9320 và ns-3, rồi đề xuất hai nguồn về hiệu chỉnh xác suất trong wireless. Báo cáo gốc ghi lần lượt 7, 8, 12 kết quả trả về cho các lookup và 5 kết quả sàng cho query keyword. Các lượt có thể chồng lặp. [Bản trả lời Gemini](response.md)

Codex dùng web open từ bốn URL chính thức, giữ lại hai work đã có và hai metadata/abstract mới. Câu hỏi là các work này có trực tiếp xác nhận mô hình grant → whole-SDU → reassembly hoặc hiệu chỉnh joint episode cho deadline cutover hay không.

| Work | Mức đọc và phạm vi |
|---|---|
| Becker & Fidler | Lookup bản tác giả arXiv:1608.04024, abstract. Xác nhận nonstationary service curves và giới hạn probing trong cellular sleep scheduling, tiếp nối hồ sơ SYS1 đã định vị toàn văn. [arXiv](https://arxiv.org/abs/1608.04024) |
| RFC 9320 | Lookup RFC Editor, abstract và §1. Nêu cách tính cận delay/backlog và vai trò reservation. Chỉnh cách gọi trong nhận xét Gemini: RFC này thuộc loại Informational. [RFC Editor](https://www.rfc-editor.org/info/rfc9320/) |
| Su et al., arXiv:2609.26625, v1, 22/09/2026 | Ứng viên AI-A. Abstract nêu post-hoc conformal, interference detection, localization và beam identification. Là nguồn so sánh về chọn rủi ro dưới ràng buộc vận hành. Abstract chưa xác nhận joint service–tail deadline của LTE. [arXiv](https://arxiv.org/abs/2609.26625) |
| Cohen et al., arXiv:2212.07775 | Ứng viên AI-A. Abstract nêu demodulation, modulation classification và channel prediction. Phù hợp làm bối cảnh hiệu chỉnh độ bất định. Abstract chưa xác nhận packet-deadline contract. [arXiv](https://arxiv.org/abs/2212.07775) |

Không tải PDF mới. Giữ hai nguồn đề xuất ở mức metadata/abstract. Các tài liệu ns-3 được đối chiếu theo code được khóa ở checkout của thí nghiệm, nên tránh phát biểu chung về mọi implementation LTE.

## Kiểm tiếp theo câu hỏi của tác giả

Hai query keyword/lookup ngày 07/12/2026 dùng DOI Khaldi + PDF Plymouth/arXiv và DOI Falk + PDF Stuttgart. Tool trả 14 mục hiển thị, trong đó năm trang là các trang của cùng PDF Falk. Hai work đã có trong prior survey được giữ để đối chiếu. Mở DOI qua Web không thành công. Kết quả IEEE Xplore và dblp xác nhận Khaldi, DOI 10.1109/OJCOMS.2026.3686199, xuất bản 21/04/2026. Bản accepted CC BY của tác giả truy cập được dưới dạng văn bản trên ResearchGate. Đọc theo mục VI.A.a, PDF tr. 14 và Hình 13–14. Hệ dùng mạng Containernet với bảy switch, các host MEC thay nhau quảng bá VIP và KPI minh họa dựa trên RTT ICMP. Đây là tiền lệ gần cho validation trước thay đổi MEC. Phần đã đọc dùng phép thử RTT ở emulation Layer 2. Trường hợp whole-SDU submit và downstream tail của LTE cần bằng chứng riêng. [IEEE](https://ieeexplore.ieee.org/abstract/document/11489257/media) · [Bản accepted CC BY](https://www.researchgate.net/publication/404055303_Agentic-AI_Framework_for_Integrated_Design_Implementation_Testing_and_Operation_of_Digital_Twin_Networks)

Bản tác giả Falk, Dürr và Rothermel truy cập được dưới dạng PDF trên Web. Trang 1 và phần §5.1/§7, tr. 4 và 8, định vị service intermittence theo lịch lặp đã biết và so độ chặt với mô hình time-invariant. Cách dùng lịch đã biết là đối chứng liên quan nếu SYS2 nghiên cứu các khoảng lỗ hổng phục vụ. Lỗ hổng ngẫu nhiên qua HARQ cần mô tả riêng. [Bản của Stuttgart](https://www2.informatik.uni-stuttgart.de/bibliothek/ftp/ncstrl.ustuttgart_fi/INPROC-2019-22/INPROC-2019-22.pdf)

Mức đọc của lượt bổ sung là AI đọc theo mục trên bản accepted. Không tải PDF mới. Tác giả chưa cần tự tải cho SYS2. Bản IEEE Version of Record của Khaldi là file ưu tiên nếu cần đối soát trước khi trích trong manuscript. Dừng khi đã xác định rõ phạm vi so sánh với hai work đã biết.
