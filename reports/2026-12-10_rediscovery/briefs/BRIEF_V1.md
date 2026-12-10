**Người soạn** Claude, 10/12/2026. Lane V1. Thư mục output `~/brainstorm_idea/r2/reports/2026-12-10_rediscovery/V1_check/`. Đọc `briefs/BRIEF_COMMON.md` trước (luật chung vẫn áp dụng).

# V1. Kiểm độc lập và kiểm kê dataset

## Phần A. Kiểm độc lập con số (chỉ đọc, không sửa file của lane khác)
Với mỗi khẳng định sau, mở PDF gốc (đường dẫn trong `L1_smec/SOURCES.csv`, `L2_qcon/SOURCES.csv`, `L3_survey/SOURCES.csv`, PDF ở `~/papers/r2/rediscovery/` hoặc `~/papers/r2/sysrules/_src/`), tìm đúng trang, ghi câu gốc và kết luận KHỚP, KHỚP MỘT PHẦN hoặc SAI.
1. SMEC: 7%, 20%, 47% request smart stadium trượt SLO ở Dallas, Nanjing, Seoul lúc 2 giờ sáng (tr.3).
2. SMEC: AR khoảng 5% trượt khi ít tải, hơn 98% ở Dallas-Busy (Phụ lục A.1).
3. QCON: WebRTC thương mại P01 FPS 1, trung bình 16,3 Mbps (tr.4–5).
4. QCON: LTE chỉ 0,1–0,4 Mbps khi bật dual connectivity so với 22–24 Mbps khi chỉ LTE (tr.5).
5. Domino: khoảng 5 sự kiện QoE mỗi phút, phân loại 28% cross-traffic, 42% retransmission, 12% kênh xấu (tr.2).
6. Domino: grant chờ 5–25 ms (tr.9–10), HARQ thất bại 4 lần rồi RLC cộng 105 ms (tr.10).
7. Domino: gián đoạn RRC khoảng 300 ms, có lúc 3–4 lần mỗi phút (tr.10–11), và đường truyền hồi ở giây 2,8 còn video về 30 FPS ở giây 4,6 (tr.11).
8. ARMA: Wavelength Hàn Quốc đạt deadline 150 ms ở 26% frame trên tàu và 8% trong nhà (tr.3).
9. Teleop5G: 29,2% frame vượt 100 ms khi chưa nén, 0,487% khi H.265, 17% vượt 45 ms (tr.6–7).
10. Shin và cộng sự: 62/105 lần reconnect sau idle 11–20 s, lần offload đầu cộng khoảng 330 ms (tr.3–4). Kiểm thêm arXiv ID 2611.37337 có tồn tại và đúng bài.
Ghi vào `V1_check/CHECK_NUMBERS.md`.

## Phần B. Kiểm kê dataset có cả QoE ứng dụng và telemetry RAN
Với mỗi dataset sau, ghi nơi tải, license, kích thước tổng, danh sách file hoặc thư mục, schema các trường (đọc README, manifest, hoặc tải một file mẫu nhỏ dưới 200 MB vào `~/papers/r2/rediscovery/datasets/<tên>/`, thư mục rỗng mới), độ phân giải thời gian, số phiên, mạng và điều kiện.
1. Domino (DOI 10.34770/wrnz-fz39, repo PrincetonUniversity/Domino-IMC).
2. IMC22 Remote Piloting (DOI 10.14459/2022mp1687221).
3. ULR-MC5G (DOI 10.21227/xp31-0x80).
4. CellReplay (repo williamsentosa95/cellreplay).
5. Tìm thêm tối đa 5 dataset công khai khác có đồng thời số liệu ứng dụng tương tác theo frame hoặc theo giây và thông tin RAN (PRB, MCS, BSR, HARQ, RRC, cell ID) trên mạng di động thật, năm 2022–2026.
Với mỗi dataset, trả lời có hay không, kèm trường dữ liệu cụ thể: (a) có tách được thời điểm bắt đầu và kết thúc của sự kiện radio (gián đoạn, HARQ hoặc RLC retransmission, RRC, grant chậm) không; (b) có thời điểm chất lượng ứng dụng (FPS, bitrate, jitter buffer, freeze) hồi phục không; (c) có ước lượng được phân bố "thời gian hồi phục ứng dụng trừ thời gian sự kiện radio" không. Không tải toàn bộ dataset lớn. Ghi vào `V1_check/DATASETS.md`.

## Tin nhắn cuối
Tiếng Việt, tối đa 20 dòng. Số khẳng định KHỚP, KHỚP MỘT PHẦN, SAI. Dataset nào trả lời được câu (c), kích thước tải cần thiết.
