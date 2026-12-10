# Nhật ký sàng G0-L

Người phụ trách Doan Van Tai. Codex theo brief G0-L, 10/12/2026. Câu hỏi là liệu đã có giải pháp hồi chậm ở đầu cuối WebRTC sau sự cố radio, đánh giá trên 5G thương mại, và cặp đối chứng đủ mạnh nào cần giữ. Kết quả có thể thu hẹp H-AMP. Ưu tiên 2022–2026 và giữ baseline cũ được brief gọi trực tiếp.

| Loại | Đường vào và công cụ | Đã sàng, giữ | Giới hạn |
|---|---|---|---|
| Rà thư viện | G0-L cache, hồ sơ L3/V1/QCON và log chạy trước. Đọc trích xuất trang đầu của 41 PDF bằng pdftotext, mở các mục thực nghiệm của nguồn gần khi có. | 41 PDF local, 39 record riêng sau gộp 2 bản Teleop và 2 bản Vidaptive. Trong 39 record có 3 chuẩn, 36 công trình. | Mức đọc/locator ở TABLE.csv. Bản đọc Teleop là preprint, Vidaptive dùng VoR. |
| Lookup | Web Search theo PAVE 11571323, Converge, L4Span, OnRL, Loki, Sprout, Verus, OCC, SCReAM. Trang nhà xuất bản, trường tác giả, proceedings và RFC khi có. | 9 công trình thêm được ghi, riêng OCC/L4Span đi vào record của PDF local. Mustang HKUST, PAVE SNU, Converge ACM, Sprout USENIX, Verus SIGCOMM, OnRL PDF, Loki ACM, SCReAM-LTE Wiley, Demystifying ACM. | Kết quả công cụ là hỗn hợp trùng và ngoài vùng, đếm số đã giữ riêng. Hai bản full text Mustang/PAVE chưa xác nhận truy cập. |
| Lookup | Mã nguồn Gitiles WebRTC đã ghim SHA và RFC 8298. | 2 record nền, ngoài số công trình nghiên cứu. | Mã không chứng minh tính năng được bật trên một sản phẩm hay phiên. |
| Loại ở bước sàng | Kết quả tìm có paper về fast-reroute ECMP, video live streaming không tương tác và bài báo phổ thông. | Giữ 0 từ nhóm ngoài câu hỏi, không tính vào 45 công trình. | Dừng sàng nội dung nếu ngoài phạm vi. |

Tổng hiện tại 50 record, **45 công trình riêng** và 5 chuẩn/mã. Lookup và rà thư viện không chứng minh đã bao phủ lĩnh vực. Các dòng abstract hoặc metadata chưa dùng để khẳng định vắng mặt một metric ở toàn bài. Xem thêm vòng khảo sát trước tại `../../L3_survey/SEARCH_LOG.md`.

Lookup bổ sung theo tiêu đề chính xác cho Khan, MacMillan và Drucker. Bản Khan trích arXiv 2403.00752 và đối chiếu bản MeditCom trên trang Northeastern. MacMillan kiểm VoR ở trang tác giả, DOI 10.1145/3487552.3487842. WebRTC BBR kiểm DOI 10.1109/COMSNETS63942.2025.10885565 ở hồ sơ Stony Brook. Cập nhật đúng ba record cũ, không tăng tổng.

## Trích dẫn xuôi

- Semantic Scholar, một hop, 12 kết quả tối đa mỗi seed, trường title/year/externalIds/abstract/venue, không lọc năm thêm. Domino DOI 10.1145/3730567.3764434 trả **9** và sàng 9 abstract. PAVE, L4Span, StreamGuard, CellTwin đã có trong bảng. Looking at Stars đã có và thuộc vệ tinh. Seeing Through the Stack là dự báo ABR video, LiveART là first-mile ingest streaming, Beyond Wi-Fi là private 5G nhiều người dùng, FlowWise là traffic inference. Bốn nguồn mới thuộc bài toán khác, không tăng số giữ. Seeing Through the Stack là nguồn khác với Seeing Through the Fog trong bảng.
- PAVE DOI 10.1109/INFOCOM59046.2026.11571323 trả **0** từ chỉ mục Semantic Scholar. Không diễn giải thành không có citation ngoài chỉ mục này.
- Seed Pudica và QCON theo URL trang USENIX trả 404 ở endpoint citation của Semantic Scholar. Thử xác định paper ID theo tên trước khi gọi lại.
- Fallback OpenAlex tìm tiêu đề chính xác của Pudica và QCON, tối đa ba bản ghi để tìm ID seed trước khi lọc `cites`. Cả hai truy vấn seed trả HTTP 429, 0 kết quả có thể sàng. Lượt kiểm dừng ở giới hạn truy cập, chưa xác nhận trích dẫn xuôi của hai bài này.

## Kiểm artifact

Chạy Python 3 đọc cả hai CSV. PASS 50 ID duy nhất, các cột danh tính và mức đọc trùng giữa hai file, 39 đường dẫn PDF đều tồn tại. Không cộng nguồn tìm trùng hoặc lookup phục vụ kiểm phiên bản vào số công trình duy nhất.
