**Người thực hiện** Codex (job R_RESYNC, theo brief do Claude soạn). Tác giả chưa đọc.

# Báo cáo R_RESYNC ngày 09/12/2026

## Đã thực hiện

Đọc toàn văn ReSync và CSM, đọc EdgeWarp §4.4 và §6.4, đối chiếu `StateMigration`, `Cell`, `EpisodeInputs`, `Plan`, `baseline` và `ready_commit` trong mô hình slot cũ. Đặc tả tách số liệu và cơ chế theo bài với các giả định triển khai slot. Việc chọn hint chung, fallback khi sai đích, slot overhead và cách tính tài nguyên được ghi tại từng đặc tả.

| File | Nội dung |
| --- | --- |
| [RESYNC_SPEC.md](RESYNC_SPEC.md) | Coordinator dự báo A3, checkpoint/restore, FIFO forward/replay, hai khoảng gián đoạn và bảng tham số |
| [CSM_SPEC.md](CSM_SPEC.md) | Cloud state, hai PDU, dual rendering, quyền primary/secondary, SSIM, delayed release và chi phí overlap |
| [PLACEMENT.md](PLACEMENT.md) | Vị trí theo năm, điều kiện vào panel chính và điều kiện sensitivity |
| [SEARCH_LOG.md](SEARCH_LOG.md) | Truy vấn, số mục, danh sách ứng viên và mức kiểm tra baseline |
| [REPORT.md](REPORT.md) | Tóm tắt số liệu, kiểm chứng và phạm vi kết luận |

## Kết quả từ bài gốc

- **ReSync.** START từ dự báo A3. Nguồn freeze để checkpoint rồi phục vụ tiếp. Đích restore archive, replay input FIFO và duy trì đồng bộ tới handover. Testbed Wi-Fi đi bộ với ba cấu hình inter-edge 150/500/1000 Mb/s, năm lượt cho mỗi cặp app × link, cho downtime trung bình 378 ms YOLOv8 và 349 ms Deepface. Lab YOLOv8 đo 240 ms khi chưa cộng handover, khoảng 410 ms khi cộng final replay và handover. Cold ở link cao/trung bình/thấp đo 3240/4990/7010 ms khi chưa cộng HO, Pre-copy khoảng 2450/2850/3780 ms đọc Hình 15. Post-copy được đo riêng, với 0/81 request thành công trong khoảng 38 s fetch tích cực ở link cao. EdgeWarp, MOSE và CSM vắng trong các arm đánh giá, CSM có trong related work. §III-A–C, §V-A–C, Hình 13 và 15–16, §VII, tài liệu [55]. [ReSync](https://doi.org/10.1109/TMC.2026.3716750).
- **CSM.** Renderer đích đồng bộ từ logic cloud, stream qua PDU mới trong khi nguồn giữ PDU cũ. UE chọn luồng đích sau khi đủ readiness và SSIM lớn hơn 0,85, rồi chuyển input và quyền ghi. Trên snake và Minetest ở 200–1000 Mb/s giữa các edge, trung bình gián đoạn dưới 12 ms, VM pre-copy PVE từ 64 ms trở lên. Sweep SSIM báo khoảng 5–14 ms sau trigger switch. Byte edge-to-edge trực tiếp bằng 0 ở CSM, so với 1,50–1,60 GB ở VM snake và 6,17–6,38 GB ở VM Minetest. Hình 9 đo chi phí CPU và video phụ. Podman chỉ ở case study, còn phép đo flicker có Static, No-Opt và No-Sliding. Bài không báo số lượt cho benchmark game và sweep SSIM. §II-C, §III-C, §IV, §V-A–F, Hình 8–10, Bảng IV–V. [CSM](https://doi.org/10.1109/TMC.2023.3331773).
- **Tra cứu.** OpenAlex thấy 1 work trích ReSync và 15 work trích CSM, Web thêm 1 preprint trích CSM. Phần đã kiểm xác minh được 0 bài dùng hai cơ chế làm baseline. Còn 9/16 ứng viên CSM thiếu phần thực nghiệm để loại trừ. [Nhật ký](SEARCH_LOG.md).

## Đã chạy và kiểm chứng

- `pdftotext -layout` cho hai bài chính và EdgeWarp. `pdfinfo` xác nhận 17 trang ReSync và 15 trang CSM. `pdftoppm -r 145 -png` để đối chiếu bảng, hình và Algorithm 1 khi lớp văn bản không có đầy đủ. Kiểm trực tiếp Hình 11 của ReSync cho thấy thứ tự hai nhóm cột đầu ngược với caption, nên thông số restore ghi theo tên tác vụ ở panel.
- `python3 -B -` chạy phép kiểm đơn vị và mô hình sự kiện nhỏ, dùng trực tiếp `slots` và `StateMigration` trong `migration.py` cũ. Lượt đầu FAIL ở kỳ vọng tự đặt cho ví dụ FIFO. Theo quy tắc chỉ replay ở biên slot sau khi nhận đủ, ba input hoàn tất ở biên 9 thay vì biên 8. Lượt chạy sau PASS cả bốn nhóm kiểm, gồm rate/rounding, hai FIFO, hợp khoảng và byte sai đích, PDU/SSIM và byte video phụ.
- Kiểm Markdown bằng `python3 -B -` sau khi viết báo cáo, gồm đúng 5 đầu ra, dòng mở đúng nguyên văn, từ và dấu bị cấm trong phần văn xuôi, liên kết nội bộ, số liệu trọng yếu và đối chiếu mốc trang. Phần kiểm nội dung dùng `grep` do `rg` chưa có trên máy.

| Phép thử xác định, slot 0,5 ms | Kết quả |
| --- | --- |
| 2,3 MB trên link 1 Gb/s, chỉ tính serialization | 18,4 ms, làm tròn lên 37 slot |
| ReSync archive 124 và 190 MB, link 1 Gb/s, chỉ tính serialization | 992 và 1520 ms |
| ReSync FIFO tổng hợp, 3 input ở các slot 2, 4, 6, archive xong slot 4, restore xong slot 6 | Đích drain ở 4,5 ms với 1 item/slot và ở 5,5 ms với 0,5 item/slot. Khi không có input, ready lúc restore 3 ms. Ca arrival 1 item/slot và link 0,5 item/slot còn backlog ở cuối horizon 20 slot. |
| ReSync tính khoảng app/radio theo union và tính copy sai đích từng phần | 3,5 ms khi freeze sớm rời break cuối, 6,5 ms khi các khoảng chồng nhau trong ca stress khác, 1,125 MB sai đích nếu gửi 18 slot trên link 1 Gb/s |
| CSM tổng hợp, PDU và renderer ready sau 5 và 6 ms, thêm 1 ms tới frame đầu, gate 0,85 | Mốc có frame 7 ms, SSIM bằng 0,85 chưa switch, switch ở 8 ms với SSIM 0,851, end ở 18 ms với switch 10 ms. Union với radio gap 5–10 ms là 13 ms. Video phụ 12,8 Mb/s trong 100 ms là 0,160 MB. |

Các ca kiểm công thức trên là xác định nên không dùng seed. Chưa chạy simulator ladder hay testbed của hai bài. Các metric trong bảng kiểm là ví dụ tổng hợp có thể tính lại, còn số liệu thực nghiệm ở phần trên lấy từ nguồn đã dẫn. Báo cáo và nhật ký ở năm file Markdown trên. Không phát sinh source code, CSV/JSON, file log chạy độc lập hay cấu hình experiment.

## Kết luận và đề xuất xếp arm

Tính được ReSync bằng một archive, FIFO truyền, FIFO replay và hai khoảng app break, với một profile input/replay rõ ràng. Đề xuất L5 chính sau EdgeWarp cho workload replay được. Khi ladder chỉ có dirty-page rate, dùng profile giả định ở sensitivity. Với CSM, cần tách cloud/PDU readiness, gate và UE switch, đồng thời tính hai phiên tiêu thụ compute và băng thông. Đề xuất nhánh sensitivity cho workload dual rendering. Việc xác nhận mức deadline miss và độ nhạy sau tích hợp cần thực hiện khi ladder có đủ đầu vào và scorer chung. [Vị trí và điều kiện](PLACEMENT.md).
