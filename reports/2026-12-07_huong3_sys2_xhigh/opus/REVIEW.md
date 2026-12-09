# Kết luận: không nâng SYS2 vượt NARROW

Họ phương pháp "cap CQI tĩnh" nên đóng lại. Chưa có pilot khả thi, nên các seed đang giữ không được mở. SLO giữ nguyên ≤5% gói trễ ở 12 ms.

## 1. Pilot chủ động xác định được gì, và không xác định được gì

**Xác định được** (trong ns-3 LTE, RR, EPA 3 km/h, 24 PRB):

- **Có hiệu ứng can thiệp và giảm theo liều.** Hạ cap 14→13→12 làm các chỉ số giảm đều:
  - NACK: 25→6→3→0
  - late-tail SDU: 157→37→14→0
  - floor shortfall: 24→6→4→0
  - premise invalid: 7→3→1→0

  Như vậy phần lớn vi phạm tiền đề của verifier đến từ HARQ/PHY error ở MCS cao, không chỉ từ hàng đợi. Ở arm stock, output trùng từng byte với stdout cũ, nên sidecar không làm nhiễu hệ thống.
- **Độ tin cậy được mua bằng năng lực.** Throughput giảm 8,6/17/27%, còn TBS danh nghĩa giảm 16/26/37%. Bớt retransmission bù lại được một phần nhưng không đủ.
- **Approval hữu ích gần như không đổi: 10/10/11/6.** Recall trong tập compliant có tăng (10/17 → 10/12 → 11/11 → 6/6), nhưng chỉ vì tập compliant co lại. Ép tiền đề đúng không thu hẹp khoảng trống, mà chỉ dời nó từ "không kiểm chứng được" sang "không đủ năng lực".
- **Mọi episode compliant dưới cap đều là rate1.** Tổng compliant của mỗi arm cap đúng bằng số rate1 compliant của arm đó.
  - Rate4: stock có 6, mọi cap đều 0.
  - Rate7: cả 4 arm đều 0.
  - Nếu một oracle chọn arm tốt nhất cho từng episode, tối đa đạt 18/36 so với 17/36 của stock. Đây là trần +1 episode cho mọi bộ chọn cap tĩnh, kể cả bộ chọn biết trước hoàn hảo.
- **Falsifier offered-rate1 vẫn đứng vững.** Dưới cap14, luật tầm thường "duyệt khi và chỉ khi rate=1" đạt 12/12 đúng, 0 sai, tốt hơn verifier (10).

**Không xác định được:**

- **Nguyên nhân fail ở rate4 stock.** Có thể là RTT HARQ ~8 ms nuốt ngân sách 12 ms, là TTI chỉ-retransmission chiếm chỗ dữ liệu mới, hoặc là thiếu dung lượng. Cap thay đổi đồng thời độ tin cậy và dung lượng, nên các nguyên nhân này bị trộn lẫn.
- **Chính sách động kiểu OLLA.** Pilot chỉ thử cap tĩnh, và OLLA cũng không phải đóng góp mới.
- **Hiệu ứng ghép cặp ở mức episode.** CRN chỉ khớp theo run ID ban đầu, thứ tự rút số ngẫu nhiên thay đổi. Vì vậy chênh lệch +1 ở rate1, hay 1 so với 0 false approval, là nhiễu khi n=12.
- **Khả năng tổng quát hóa.** Chỉ có một bộ seed pilot, một carrier, RR, EPA.
- **Căn cứ cho thay đổi kiến trúc** (adaptive HARQ, đổi scheduler). Bằng chứng chưa cô lập được việc retransmission chiếm chỗ là nguyên nhân fail, nên chưa đề xuất.

## 2. Thí nghiệm cấu trúc tiếp theo: chỉ một, và chỉ để quyết định đóng họ

Đây không phải một ngưỡng mới. Câu hỏi duy nhất còn mở: liệu có headroom ở rate≥4 cho **bất kỳ** chính sách link adaptation hạ xuống dạng min(reported, cap_t), dù tĩnh hay động, hay không?

**Bước 0 (không cần chạy mô phỏng).** Dùng log pilot đã mở (sidecar đã ghi P10 và HARQ feedback):

1. Lấy các episode rate4/rate7 non-compliant.
2. Tách SDU trễ thành hai nhóm: có hoặc không đi qua HARQ retx.
3. Đếm số episode sẽ xuống ≤5% nếu bỏ phần trễ do retx.

Nếu con số này bằng 0, đóng họ ngay.

**Bước 1 (chỉ khi Bước 0 > 0).** Chạy một genie *không lỗi PHY ở MCS reported*:

- Giữ nguyên PRB, công suất, traffic, topology, và dùng chính seed pilot.
- Với FIFO, lượng phục vụ mỗi TTI trội theo từng đường mẫu, nên đây là cận trên cho mọi chính sách min(reported, cap_t). Tail 3 ms downstream không đổi.
- Đây là oracle chẩn đoán, không triển khai được và không được ghi công.

**Tiêu chí đăng ký trước** (dùng falsifier hiện có, không thêm ngưỡng): nếu dưới genie, verifier không có approval nào vừa đúng vừa có premise hợp lệ ở rate≥4, tức quyết định vẫn trùng baseline rate1, thì đóng toàn bộ họ link adaptation.

Nếu genie có mở ra approval như vậy:

- Bước tiếp theo mới là một pilot OLLA, ghi rõ không tuyên bố tính mới.
- Chỉ khi pilot đó qua màn "mất ≤10 điểm phần trăm compliance" mới được mở seed đang giữ.

Dự đoán trước của tôi là sẽ đóng. Cap12 đã xóa hết NACK mà rate4 vẫn 0/12, và phần goodput lấy lại nhờ bớt retx là nhỏ.

## 3. RQ có thể công bố, hay đóng họ phương pháp

**Đóng SYS2 dạng "certifier tổng quát".** Cả nhánh thụ động và nhánh chủ động đều đã thất bại:

| Nhánh | Kết quả |
|---|---|
| 828 ngưỡng DCI | không ngưỡng nào đủ điều kiện |
| 60 biến thể deficit/lag | 0 hữu ích |
| A∧B (1140) | 0 đủ điều kiện |
| RSRP | 7,09% invalid; là đo đạc ở UE, không gửi về eNB, nên không thể làm đầu vào quyết định nếu không đổi giao thức |
| Risk formulation trực tiếp | mọi quyết định trùng baseline rate1 |
| Cap tĩnh | trượt màn đăng ký trước, mất 14–31 điểm phần trăm |

**Có thể công bố, giữ ở mức NARROW:**

- **(a) Claim subdomain 120 m cố định (3,3).** 56/95 đúng, 0/65 sai, so với SYS1 38/95 trên cùng trace. Bắt buộc báo kèm so sánh với baseline rate1 trên cùng trace đó. Kết quả 121/129 retrospective chỉ là cận trên, không được ghi công prospective.
- **(b) Một kết quả âm có cấu trúc** về frontier verifiability–capability. RQ: *"Có điểm nào trên frontier mà tập episode được chứng nhận lớn hơn baseline theo tải đề xuất không?"* Trong pilot, câu trả lời là không: tiền đề trở nên hợp lệ hoàn toàn, nhưng approval hữu ích không vượt baseline, và trần oracle chỉ +1 episode.

Phần (b) phù hợp làm một mục hoặc phần hạn chế trong Paper 3, không phải cơ sở để nâng cấp claim.

**Khuyến nghị cho bạn:** giữ NARROW, làm Bước 0 trên log đã có, và chỉ chạy genie nếu Bước 0 cho thấy còn headroom.
