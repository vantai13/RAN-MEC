Đã hoàn thành Lane C với **39 dòng bằng chứng** trong [PARAMS_C.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-10_gate0/C_screen/PARAMS_C.md) và **16 dòng về các giải pháp đã công bố** trong [PRIOR_C.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-10_gate0/C_screen/PRIOR_C.md).

**Kết quả chính**

- Trên freeway thương mại, khoảng cách trung bình giữa hai handover là **0,9 km với 5G SA**, **0,4 km với NSA** và **0,6 km với LTE**. Trên tàu cao tốc, median thời lượng báo hiệu của handover thành công là **53 ms với SA và NSA**, **29 ms với LTE**. [Vivisecting](https://doi.org/10.1145/3544216.3544217), [HSRNet](https://doi.org/10.1145/3508040)
- Trong phép đo WebRTC trên xe, QCON ghi nhận **16,3 Mbps trung bình và 1 FPS ở P01** trên mạng thương mại, so với **23,5 Mbps và 51 FPS** ở đối chứng emulation. Vidaptive đo GCC mất **18 giây** để tăng từ **0,5 lên 2 Mbps** sau khi dung lượng đường truyền trở lại trong emulation. [QCON](https://www.usenix.org/conference/nsdi26/presentation/lee), [Vidaptive](https://arxiv.org/abs/2309.16869)
- Prognos đã dùng dự báo handover để điều chỉnh bitrate video thể tích, với **video bitrate quality tăng 15,1–36,2%** so với ABR gốc trên trace replay. Android cho phép suy ra đổi serving cell từ `CellInfo`. Apple WirelessInsights cung cấp dự báo suy giảm dịch vụ cho app có entitlement. [Prognos](https://doi.org/10.1145/3544216.3544217), [Android CellInfoListener](https://developer.android.com/reference/android/telephony/TelephonyCallback.CellInfoListener), [Apple WirelessInsights](https://developer.apple.com/documentation/wirelessinsights)

**Ba tham số còn bất định nhất**

1. Median và P95 của **khoảng gián đoạn gói user-plane** theo cùng cách đo trên SA, NSA và LTE thương mại.
2. **Độ sâu sụt bitrate và thời gian hồi phục GCC** sau từng handover đã gắn nhãn, với dung lượng sau handover được kiểm soát.
3. **Lead time, độ trễ callback và tỷ lệ bỏ sót** của tín hiệu app so với log modem, gồm Android và iOS.

Đã dùng `find` và `grep` để rà thư viện trước khi tra web và API học thuật. `pdfinfo`, `pdftotext -layout`, `pdftoppm` và kiểm tra bằng `python3` xác nhận các bảng đúng cấu trúc và **22 PDF** mở được. [SEARCH_LOG.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-10_gate0/C_screen/SEARCH_LOG.md) ghi **31 lượt tra web** và các lần truy cập lỗi. PDF lưu [ngoài Git](/home/vantai/papers/r2/gate0/C_screen).

Chưa truy cập được toàn văn bài LTE của Han et al. và bài WebRTC của Smirnov–Tomforde. DOI và lý do nằm trong [PAYWALLED.md](/home/vantai/brainstorm_idea/r2/reports/2026-12-10_gate0/C_screen/PAYWALLED.md). Đây là lượt tra cứu và đối chiếu nguồn, không có simulation mới, CSV/JSON hay phán quyết Gate 0.