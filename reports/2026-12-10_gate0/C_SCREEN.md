**Người soạn** Claude, 10/12/2026, theo ủy quyền của tác giả. Dựa trên `C_screen/PARAMS_C.md` và `C_screen/PRIOR_C.md` (Codex tra, 22 PDF, 31 lượt tra web). Đây là sàng lọc cổng 0 cho hướng dự phòng C. Không chạy thí nghiệm nào.

# Sàng lọc hướng C: báo handover cho bên gửi video thời gian thực

## Kết luận
**Không mở hướng C.** Có ba lý do.
1. Tác hại theo từng handover chưa có nguồn nào đo. Cận trên tính tay nhỏ.
2. Tín hiệu báo handover đã có sẵn ở thiết bị và trong chuẩn.
3. Bài gần nhất đã làm đúng cơ chế này trong bối cảnh lân cận.

Một phép đo một ngày (phát lại khoảng ngắt 30–55 ms vào WebRTC thật) có thể xác nhận độ lớn tác hại. Tôi không chạy phép đo này, vì kể cả khi tác hại lớn thì lý do 2 và 3 vẫn còn.

## 1. Tác hại có tồn tại không
- Thời lượng báo hiệu handover có median 29 ms (LTE), 53 ms (SA và NSA trên tàu cao tốc), 39–49 ms (NR→NR, T-Mobile). Gián đoạn user plane đo trực tiếp từ gói chưa có nguồn.
- Khi lái xe trên đường cao tốc, mỗi 0,4 km (NSA) tới 0,9 km (SA) có một handover. Ở 100 km/h, tức khoảng 14–32 s một lần. Vùng có mmWave là 9,2 s một lần.
- GCC lùi về 0,85 lần tốc độ nhận khi phát hiện quá tải, và theo một nghiên cứu WebRTC trên 5G thì hồi phục nhanh khoảng 2 s. Con số 18 s (Vidaptive) đo sau khi dung lượng tụt từ 2 xuống 0,5 Mb/s rồi trở lại. Đó là thay đổi dung lượng, không phải một khoảng ngắt ngắn.
- Không nguồn nào trong 22 PDF tách được bitrate hay freeze theo từng handover đã gắn nhãn cho WebRTC, Zoom hay Teams (`PARAMS_C.md` dòng 38–39).

**Cận trên tính tay (giả định, không phải số đo).**
- Giả sử mỗi handover làm GCC lùi 15% và hồi phục tuyến tính trong 2 s. Phần bitrate mất trung bình là 0,15 × 2 / 2 = 0,15 s tương đương trên mỗi chu kỳ.
- Với handover mỗi 9,2 s, mức mất là 1,6%. Với mỗi 32 s là 0,5%.
- Nếu hồi phục chậm tới 5 s thì mức mất là 4,1% và 1,2%.

Tác hại chỉ lớn khi handover kéo theo kiểu hồi phục chậm, tức khi dung lượng ở cell mới thấp hơn hẳn. Khi đó vấn đề là dự báo dung lượng sau handover, và Prognos đã làm việc này.

## 2. Tín hiệu đã có
| Nguồn tín hiệu | Trạng thái |
|---|---|
| Android `TelephonyCallback.CellInfoListener` | App thường suy ra được việc đổi cell. Độ trễ callback chưa có nguồn |
| Dự báo từ modem (M2HO, Prognos) | Báo trước 44–234 ms |
| Apple WirelessInsights `ServicePrediction` | Dự báo thời điểm, độ dài và mức suy giảm. Apple gợi ý dùng để giảm bitrate chủ động |
| ETSI MEC RNIS `CellChangeSubscription` | Có các trạng thái `IN_PREPARATION` và `IN_EXECUTION` |
| 3GPP Rel-16 RAN-assisted codec adaptation | gNB gửi bitrate khuyến nghị cho UE |

## 3. Bài gần nhất
| Bài | Đã làm gì |
|---|---|
| Dynamic Pacing (2025) | Dùng tín hiệu handover vệ tinh dự đoán trước để đổi ngưỡng pacing của WebRTC. Bitrate tăng tới 3 lần, freeze giảm 41% trên Starlink |
| Prognos (SIGCOMM 2022) | Dự báo handover từ tín hiệu modem, sửa dự báo throughput cho ABR. Chất lượng bitrate tăng 15–36% |
| QCON (NSDI 2026) | Xử lý đuôi FPS của WebRTC khi lái xe ở tầng RLC và MAC, P01 FPS từ 0 lên 38 |
| M2HO (MobiCom 2024) | Dự báo handover từ modem, điều chỉnh TCP, throughput quanh handover tăng 46% |

Bản "báo handover cho WebRTC trên mạng di động" sẽ bị đọc như Dynamic Pacing chuyển sang mạng di động. Theo nhận định của Claude, phần đóng góp còn lại sẽ là một luật dùng tín hiệu, và luật tĩnh kiểu "có hint thì giảm x% trong y ms" nhiều khả năng sát oracle. Đây là rủi ro đã ghi ở `SYNTHESIS.md` §5.
