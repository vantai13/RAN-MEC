**Người thực hiện** Codex (job S2, theo brief do Claude soạn). Tác giả chưa đọc.

# S2 · RAN và ứng dụng phối hợp để đáp ứng deadline

## Đã thực hiện

Rà thư viện Windows trước, sau đó đọc các nguồn local, bảng 218 bài và Paper 3 v07. Sàng **111 bản ghi ngoài thư viện, 108 tiêu đề khác nhau**, giữ **23 bài** sau khi bổ sung nguồn local. Có **22 bài đọc theo phần và một bài đọc abstract**. Theo năm công bố, mẫu giữ lại là **3 / 8 / 5 / 7** cho 2023–2026. Đây là tần suất trong mẫu khảo sát. [LOCAL.md](LOCAL.md) · [SCREENED.csv](SCREENED.csv) · [TABLE.csv](TABLE.csv) · [TABLE.md](TABLE.md)

[TREND.md](TREND.md) đối chiếu clause 3GPP Rel-18/19, giải thích phần triển khai còn cần đo, so sánh năm công trình gần nhất và đặc tả bốn kill test cho certificate, cutover controller, frame drain và lending. Bảng trace chỉ rõ trường nào dùng được cho replay và dữ liệu nào còn thiếu để ghép cùng một sự kiện đổi replica.

## Kết quả đo trong các nguồn

| Quan sát | Điều kiện và baseline |
|---|---|
| **5,8 so với 4,0 UE XR/cell** (+45%) | Paymard và cộng sự, PSDB 15 ms, mô phỏng NR InH nhiều cell, so với M-LWDF. [S2-03](https://doi.org/10.1109/ICC51166.2024.10622463) |
| **91,2%** AR đúng SLO so với **59,3% Default, 60,4% Tutti, 16,4% ARMA** | SMEC, testbed 5G, tải động, AR SLO 100 ms. [S2-15](https://www.usenix.org/conference/nsdi26/presentation/zhang-xiao) |
| **38 so với 8 FPS** ở p01 | QCON so với 5QI, replay trace OpX với đường NR/LTE, phiên gaming đang hoạt động. [S2-20](https://www.usenix.org/conference/nsdi26/presentation/lee) |
| **Giảm khoảng 35% p90** | TARMM so với handover 3GPP trên ba tác vụ offload VR 20 FPS. Kết quả RTT của test ping được báo riêng. [S2-14](https://arxiv.org/abs/2604.24501) |
| **Tối đa 0,67 frame/cutover** trên clock đến gNB | Kết quả M10 đã có trước S2. Lưới 592 cấu hình, mỗi cấu hình 6 seed train và 6 seed test. Cực đại ở G4 so với scheduler đã tune; còn phải chấm riêng trên clock phát ứng dụng. [Báo cáo M10](/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math/REPORT_part2.md) |

## Đã chạy và lưu ở đâu

- Dùng `find`, `grep -Ei`, `pdftotext -layout`, công cụ tìm tài liệu và `curl -fLsS --max-time 30`. Chạy `python3 S2_ran_app/evidence/render_tables.py` và `python3 S2_ran_app/evidence/validate.py` để kiểm cột codebook, số đếm, provenance, đường dẫn và PDF. Lỗi truy cập công cụ, tải PDF và bước phục hồi có trong [SEARCH_LOG.md](SEARCH_LOG.md). Kết quả kiểm được lưu tại [VALIDATION.log](VALIDATION.log).
- PDF và tiêu chuẩn tải được lưu ở [thư mục PDF](/home/vantai/papers/r2/p3loop/S2), với số trang và SHA-256 trong [PDF_MANIFEST.csv](PDF_MANIFEST.csv). Hai bài cần bản đầy đủ qua thư viện được ghi tại [PAYWALLED.md](PAYWALLED.md). Một bài L4S mở đọc được qua trình duyệt nhưng tải local thất bại.
- S2 là khảo sát. Chưa chạy bốn kill test và chưa tạo log simulation, số đo, biểu đồ hay cấu hình thí nghiệm mới. Các script trong [evidence/](evidence) phục vụ lập bảng và kiểm chứng artifact của khảo sát.

## Kết luận

Nguồn đã kiểm có lợi ích đo được cho PDU-set scheduling, phối hợp radio/compute và chuyển đường vô tuyến trong phiên XR/gaming. Chưa xác nhận được benchmark công khai ghép **đổi replica/PSA có kế hoạch trong cùng bearer** với **outcome deadline của từng frame cũ và mới**. Bước lọc rẻ nhất cho Paper 3 là dùng output M10 để so certificate trên clock phát ứng dụng với baseline đếm frame phát trong khoảng gián đoạn, đồng thời giữ cùng điểm phục vụ luồng cạnh tranh.
