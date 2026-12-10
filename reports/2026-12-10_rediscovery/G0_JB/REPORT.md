# G0-JB · Jitter buffer video phía nhận trên Domino

**Người phụ trách** Doan Van Tai. **Phân tích và báo cáo** Codex, 10/12/2026, theo [BRIEF_G0_JB](../briefs/BRIEF_G0_JB.md). Tiếp tục từ [log lần 1](../logs/G0_JB_run1_limit.log) và các kết quả đã lưu.

## 1. Tiền đề theo luật đã khóa

**H-JB qua luật bỏ ở cả hai cell thương mại. Đề xuất bỏ H-JB ở framing hiện tại sau cổng 0.** JB cao trong Domino. Mức độ co chậm sau khi jitter giảm còn khó tổng quát hóa. Phép thử hạ target chỉ đủ đánh giá sơ bộ lối thoát. Domino đã đo JB cao, JitBright đã giảm trực tiếp JB phía nhận trên hệ thống cloud rendering 5G, còn GBR-CC đã giảm trễ phát video trên uplink thương mại. [Luật khóa](CLAUDE_FORECAST_JB.md) · [Nguồn và mức đọc](SOURCES.csv)

| Cell | Hướng và số hướng-phiên có JB | JB P25 / P50 / P75 / P90 (ms) | Trung vị JB theo phiên (ms) | Target P50 (ms) | Minimum P50 (ms) | Giây-hướng E2E khóa >150 ms | Giây-hướng có OWD dùng được | Chấm cell |
|---|---|---:|---:|---:|---:|---:|---:|---|
| T-Mobile 15 MHz FDD | Gộp · 16 | 299,5 / 412,4 / 554,5 / 696,4 | **369,5** | 362,9 | 288,0 | **19.369/19.930 (97,19%)** | 3.649 | Qua |
| | DL · 8 | 314,7 / 412,3 / 520,4 / 625,1 | 410,7 | 368,0 | 349,8 | 9.706/9.973 (97,32%) | 2.844 | Qua |
| | UL · 8 | 276,9 / 412,5 / 601,4 / 787,1 | 344,6 | 345,4 | 160,9 | 9.663/9.957 (97,05%) | 805 | Qua |
| T-Mobile 100 MHz TDD | Gộp · 11 | 271,9 / 409,5 / 580,7 / 775,8 | **412,1** | 387,9 | 234,5 | **16.201/16.611 (97,53%)** | 2.911 | Qua |
| | DL · 6 | 277,7 / 423,0 / 551,2 / 727,8 | 436,5 | 399,9 | 285,7 | 8.715/8.944 (97,44%) | 2.340 | Qua |
| | UL · 5 | 262,2 / 380,3 / 609,0 / 863,9 | 387,3 | 320,0 | 148,2 | 7.486/7.667 (97,64%) | 571 | Qua |
| Private Amarisoft | Gộp · 8 | 301,2 / 352,3 / 397,0 / 441,1 | 338,9 | 323,0 | 111,4 | 8.782/8.798 (99,82%) | 5.214 | Đối chiếu |
| | DL · 4 | 283,9 / 334,5 / 377,7 / 410,1 | 307,7 | 334,0 | 90,5 | 4.398/4.399 (99,98%) | 2.607 | Đối chiếu |
| | UL · 4 | 320,0 / 369,8 / 417,2 / 475,7 | 354,9 | 314,0 | 133,2 | 4.384/4.399 (99,66%) | 2.607 | Đối chiếu |
| Private Mosolabs | Gộp · 2 | 177,7 / 234,2 / 280,2 / 440,7 | 214,0 | 215,7 | 158,0 | 3.225/3.551 (90,82%) | 1.771 | Đối chiếu |
| | DL · 1 | 227,7 / 248,9 / 286,6 / 402,3 | 248,9 | 242,0 | 183,3 | 1.776/1.776 (100,00%) | 1.771 | Đối chiếu |
| | UL · 1 | 138,9 / 179,0 / 249,5 / 484,6 | 179,0 | 133,0 | 83,1 | 1.449/1.775 (81,63%) | 0 | Đối chiếu |

- Phạm vi gồm **19 phiên 5G, 37/38 hướng-phiên, 49.070 ô 1 s** sau warmup 30 s. Catalog còn hai phiên wired ngoài bộ bốn cell 5G cục bộ. UL nhận ở peer 1 (server), DL ở peer 2 (UE). Kiểm SSRC video với luồng gửi ngang hàng ở 36/37 hướng, trong đó 20 hướng còn có xác nhận từ packet join. Phiên 0507 thiếu tệp nhận UL cả trong thư mục giải nén lẫn manifest PDC của cell, và chỉ có quy ước peer cho DL. Có 16 hướng căn OWD thành công, bốn UL dưới ngưỡng tương quan 0,5 và 17 hướng thiếu packet join. Căn bằng tương quan byte-rate theo ô 100 ms, dò ±5 s theo bước 10 ms quanh offset từ gói đầu. [Theo phiên và hướng](results/sessions.csv) · [Dữ liệu Domino](https://doi.org/10.34770/wrnz-fz39)
- Mỗi giá trị JB, target và minimum là 1.000 lần tổng chênh lệch counter tương ứng chia tổng số frame emit của ô. Proc dùng số frame decode làm mẫu số. Bỏ delta âm, delta qua warmup, khoảng mẫu trên 2 s và ô cuối chưa đủ 1 s. Phân vị trong bảng lấy qua các ô hợp lệ. Trung vị phiên gộp lấy trung vị của hai median hướng khả dụng trước khi lấy median theo cell. Điều kiện bỏ là mỗi cell thương mại có ít nhất một vế dưới 80 ms hoặc dưới 10%, và cả hai cell phải thỏa. Cả hai đều vượt từng ngưỡng theo pooled, DL và UL. Phân vị target và minimum đầy đủ theo cell, hướng và phiên nằm trong CSV. [Bảng cell](results/cells.csv) · [Bảng phiên](results/sessions.csv) · [Dữ liệu từng giây](results/seconds.csv)
- E2E khóa bằng OWD trung vị của gói video trong giây cộng JB và proc. Khi thiếu OWD dùng JB + 30 ms cho giây đó, chiếm 16.281/19.930 (81,69%) và 13.700/16.611 (82,48%) giây chấm của 15 và 100 MHz. Chuẩn stats và mã WebRTC tính proc từ gói đầu tới decode xong, nên hai số hạng JB và proc chồng lấn theo định nghĩa. Trên đúng phần ghép OWD, mức vượt 150 ms theo khóa là 97,62% và 99,86%. Dùng OWD + proc cho 95,70% và 88,42%. Trong 100 MHz UL, phép sau chỉ là 43,08% trên 571 giây của 0419. Chấm toàn bộ bằng JB + 30 ms theo ô 1 s cho 96,63% và 95,41%. Tính lại JB từng khoảng báo cáo gốc, cân theo độ dài khoảng với fallback trên toàn bộ phần hợp lệ, cho trung vị phiên 369,2/412,2 ms và tỷ lệ 95,25%/94,47%. Đây là proxy trễ video đến decode ở các giây ghép, cộng công thức thay thế ở phần còn lại. [Kiểm ở nhịp gốc](results/sample_gate_sensitivity.csv) · [W3C totalProcessingDelay](https://www.w3.org/TR/webrtc-stats/#dom-rtcinboundrtpstreamstats-totalprocessingdelay) · [libwebrtc ReceiveStatisticsProxy L620–644](https://webrtc.googlesource.com/src/+/26d71967299b2c369e51f599e141ea1c50463128/video/receive_statistics_proxy.cc#620)

## 2. JB so với biến động thời điểm đến của frame

Dùng hai loại quan sát. Từ counter phía nhận, tính mean và SD của khoảng cách giữa frame theo hai moment chia cho số frame decode của giây. Đây là proxy nhịp đầu ra, có thể bị làm mượt bởi chính buffer. W3C quy định mẫu số là số frame render. CSV Domino thiếu counter đó. Bản libwebrtc đã kiểm cộng dồn khoảng cách giữa các lần decode, nên dùng số frame decode cho proxy và lưu số ô bị loại. Bỏ SD của ô nếu phương sai suy ra dưới −1 ms², gán 0 cho phần âm trong dung sai. Từ packet join, ghép SSRC video chính theo RTP timestamp, bỏ duplicate sequence và yêu cầu sequence liên tục cả trong frame lẫn ranh giới hai frame cạnh. Phép ghép thiếu thông tin để khôi phục đầy đủ frame có RTX, FEC hoặc mất gói. [W3C totalInterFrameDelay và totalSquaredInterFrameDelay](https://www.w3.org/TR/webrtc-stats/#dom-rtcinboundrtpstreamstats-totalinterframedelay) · [libwebrtc ReceiveStatisticsProxy L702–718](https://webrtc.googlesource.com/src/+/26d71967299b2c369e51f599e141ea1c50463128/video/receive_statistics_proxy.cc#702)

Với từng frame, lấy max của hai khoảng thời gian. Khoảng thứ nhất đi từ gói đầu tới gói cuối ở tap nhận. Khoảng thứ hai đi từ gói đầu ở tap gửi tới gói cuối ở tap nhận rồi trừ trung vị trễ gói đầu của frame trong hướng-phiên đó. Lấy P95 của đại lượng này theo giây khi có ít nhất 5 frame. Hiệu JB trừ P95 dùng cùng ô cho thấy chênh lệch trên các frame ghép được. OWD và chênh lệch này có độ phủ riêng do điều kiện khung và việc bỏ ô biên của chuỗi OWD. [Mã group_frames và frame_timing](code/analyze_jb.py) · [Giá trị theo giây](results/seconds.csv)

| Cell gộp DL và UL | P50 mean inter-frame / P50 SD (ms) | Ô loại SD | Decoded / dropped (frame) | Số freeze / tổng thời lượng (s) | P50 P95 frame theo ô (ms) | P50 phần JB vượt P95 (ms) | Ô JB > P95 trên ô có cả hai |
|---|---:|---:|---:|---:|---:|---:|---:|
| T-Mobile 15 MHz | 39,56 / 9,35 | 3.368 | 487.902 / 87.862 | 1.189 / 499,81 | 84,34 | 210,91 | 3.429/3.654 |
| T-Mobile 100 MHz | 37,57 / 8,70 | 2.701 | 416.014 / 73.178 | 993 / 447,63 | 6,68 | 227,22 | 2.912/2.913 |
| Private Amarisoft | 36,65 / 8,60 | 1.195 | 230.456 / 29.745 | 43 / 12,57 | 16,60 | 318,50 | 5.179/5.217 |
| Private Mosolabs | 36,52 / 8,12 | 413 | 94.973 / 10.917 | 10 / 3,35 | 6,24 | 241,92 | 1.772/1.772 |

Ở 100 MHz có P50 của P95 theo giây **6,25 ms DL và 26,88 ms UL**. Chênh JB tương ứng **238,49 và 76,22 ms**. Amarisoft cho **8,27/50,23 ms** và phần chênh **296,97/345,79 ms**. Mosolabs chỉ ghép được DL. Thống kê này cho thấy dư địa theo proxy trên mẫu có frame liên tục. Frame mất hoặc đến theo retransmission, phụ thuộc decode giữa các frame, giới hạn phát của sender và đồng bộ A/V đều có thể nâng nhu cầu phát thực. Counter minimum ghi giá trị tối thiểu do hệ thống ước lượng. Nó là đại lượng khác với P95 packet join. [Bảng theo hướng](results/cells.csv) · [W3C jitterBufferMinimumDelay](https://www.w3.org/TR/webrtc-stats/#dom-rtcinboundrtpstreamstats-jitterbufferminimumdelay)

## 3. Co buffer sau đợt jitter cao

Phép sàng khám phá dùng P95 frame theo giây ở mục 2. Nền jitter và JB là trung vị 10 giây trước đợt, yêu cầu ít nhất 8 giây có số cho từng chuỗi. Bắt đầu đợt khi P95 cao hơn nền 20 ms, kiểm độ nhạy ở 40 ms. Ba giây trước đợt phải ở dưới hoặc bằng nền cộng nửa ngưỡng. Jitter hồi ở đầu chuỗi ba giây liên tiếp về mức nền cộng nửa ngưỡng. Đánh giá hồi của JB nếu đã tăng trên nền 10 ms trong cửa sổ từ onset tới hết ba giây xác nhận jitter hồi, hoặc tới cuối phần quan sát được. JB hồi ở đầu chuỗi ba giây về mức nền +10 ms sau lần tăng. Dừng theo dõi ở đợt kế tiếp, khoảng thiếu dữ liệu hoặc cuối phiên. [Mã recovery](code/analyze_jb.py) · [CSV từng đợt](results/recovery.csv)

| Cell | Ngưỡng (ms) | Đợt / jitter hồi / JB tăng | Cặp hồi đủ | P50 cùng cặp jitter / JB (s từ onset) | P50 của JB trừ jitter (s) | Cặp JB hồi sau | JB chưa thấy hồi nhưng vẫn quan sát đủ tại mốc jitter hồi |
|---|---:|---:|---:|---:|---:|---:|---:|
| T-Mobile 15 MHz | 20 | 89 / 82 / 62 | 30 | 25 / 10 | −9 | 10 | 26 |
| | 40 | 79 / 76 / 61 | 35 | 8 / 9 | −1 | 16 | 24 |
| T-Mobile 100 MHz | 20 | 24 / 23 / 7 | 4 | 4,5 / 21,5 | +16 | 2 | 3 |
| | 40 | 7 / 6 / 3 | 2 | 3 / 41 | +38 | 2 | 1 |
| Private Amarisoft | 20 | 207 / 205 / 132 | 65 | 5 / 4 | −2 | 25 | 66 |
| | 40 | 134 / 133 / 77 | 42 | 2 / 4 | +2 | 27 | 34 |
| Private Mosolabs | 20 | 12 / 11 / 6 | 2 | 1,5 / 18,5 | +17 | 2 | 4 |
| | 40 | 2 / 2 / 0 | 0 | — | — | 0 | 0 |

Ở ngưỡng 20 ms, có ít nhất **36/56** đợt 15 MHz và **5/7** đợt 100 MHz JB hồi sau jitter trong nhóm có JB tăng và jitter đã hồi. Các số ở ngưỡng 40 ms là **40/59** và **3/3**. Phần kiểm duyệt có đủ ba ô từ thời điểm jitter hồi để biết JB chưa bắt đầu chuỗi hồi tại mốc đó. Thời gian hồi cuối cùng vẫn chưa quan sát được. Trung vị của các cặp hồi đủ vì vậy có thiên lệch chọn mẫu. Tín hiệu co muộn có mặt trên trace. Độ dài co và tính phổ quát giữa phiên, cell và ngưỡng còn chưa xác nhận. Hai ngưỡng dùng cùng trace. [Tổng hợp độ phủ hồi](results/recovery_summary.csv)

## 4. Lối thoát bằng cấu hình có sẵn

### API và mã thực thi

| Nguồn | Quan sát có locator | Hệ quả đối với lối thoát |
|---|---|---|
| W3C WebRTC | `RTCRtpReceiver.jitterBufferTarget` là giá trị ứng dụng muốn, ms, miền 0–4.000 hoặc null. Trình duyệt clamp theo miền khả dụng, điều chỉnh dần và nên dùng target lớn hơn khi đồng bộ A/V. [W3C §5.3](https://www.w3.org/TR/webrtc/#dom-rtcrtpreceiver-jitterbuffertarget) | Đo đáp ứng thật qua delta target và delay stats, cùng dropped và freeze. |
| Chromium Blink | `setPlayoutDelayHint` gửi hint tính bằng giây vào `SetJitterBufferMinimumDelay`. `setJitterBufferTarget` chia ms cho 1.000 rồi gọi cùng setter tại bản đã kiểm. [RTC receiver L135–167](https://chromium.googlesource.com/chromium/src/+/1ee0931110526e0457e2bc45265b7c8d91e695c8/third_party/blink/renderer/modules/peerconnection/rtc_rtp_receiver.cc#135) | Hạ hint chủ yếu nới sàn của ứng dụng trong đường mã này. |
| libwebrtc video | `UpdatePlayoutDelays` lấy max của sàn từ frame, sàn base và sàn sync, rồi áp giới hạn max từ frame nếu xung đột. `WebRTC-JitterEstimatorConfig` có trường percentile kích thước frame, cửa sổ, lọc outlier và NACK. `WebRTC-IncomingTimestampOnMarkerBitOnly` điều khiển đường cập nhật timestamp. `WebRTC-ZeroPlayoutDelay` có trong nhánh 5993 với thông số ngưỡng queue decode, còn snapshot đã pin dùng hằng queue tại hàm kiểm tra. [VideoReceiveStream2 L1229](https://webrtc.googlesource.com/src/+/26d71967299b2c369e51f599e141ea1c50463128/video/video_receive_stream2.cc#1229) · [Jitter estimator L37–56](https://webrtc.googlesource.com/src/+/26d71967299b2c369e51f599e141ea1c50463128/video/timing/jitter_estimator.h#37) · [Video jitter timing L28–55](https://webrtc.googlesource.com/src/+/26d71967299b2c369e51f599e141ea1c50463128/video/timing/default_video_jitter_timing.cc#28) · [Nhánh 5993](https://chromium.googlesource.com/external/webrtc/+/branch-heads/5993/video/video_stream_buffer_controller.cc) · [Snapshot L353](https://webrtc.googlesource.com/src/+/26d71967299b2c369e51f599e141ea1c50463128/video/video_stream_buffer_controller.cc#353) | Field trial phụ thuộc build native. Trạng thái của từng trial trên các phiên Domino chưa xác nhận. |
| libwebrtc NetEQ | Buffer và che mất gói **audio**. `WebRTC-Audio-NetEqDelayManagerConfig` có `quantile`, `forget_factor`, `use_reorder_optimizer` và các tham số lịch sử, resampling, loss. [NetEQ g3doc](https://webrtc.googlesource.com/src/+/refs/heads/main/modules/audio_coding/neteq/g3doc/index.md) · [DelayManager L41–69](https://webrtc.googlesource.com/src/+/26d71967299b2c369e51f599e141ea1c50463128/modules/audio_coding/neteq/delay_manager.cc#41) | Tham số này thuộc đường audio. Nếu có liên hệ với video thì cần quan sát sàn sync của phiên. |

### Sản phẩm có tài liệu công khai

| Sản phẩm | Công khai ở nguồn đã xem | Target hoặc chính sách JB video |
|---|---|---|
| Google Meet | Meet Quality Tool liệt kê jitter mạng và congestion. [Mục “Information available in the Meet Quality Tool”](https://knowledge.workspace.google.com/admin/meet/track-meeting-quality-and-statistics) | Chưa tìm thấy trong tài liệu đã kiểm. |
| Zoom | Dashboard và thống kê phiên công khai jitter, latency, FPS và chất lượng video. [Meeting statistics](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0070504) · [Dashboard statistics](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0062208) | Chưa tìm thấy trong tài liệu đã kiểm. |
| Microsoft Teams | Real-Time Analytics công khai jitter và normalized freeze duration. [Video metrics](https://learn.microsoft.com/en-us/microsoftteams/use-real-time-telemetry-to-troubleshoot-poor-meeting-quality) | Chưa tìm thấy trong tài liệu đã kiểm. |
| FaceTime | Apple Platform Security mô tả phiên và đường truyền media. [FaceTime security](https://support.apple.com/guide/security/facetime-security-seca331c55cd/web) | Chưa tìm thấy trong tài liệu đã kiểm. |
| Cloud gaming và cloud rendering | GeForce NOW công khai “Adjust for network conditions”. Nghiên cứu đo Stadia và GeForce NOW nhận diện protocol. ARC áp lịch receiver lên trace release GeForce NOW offline. JitBright mô tả chính sách buffer và tham số theo loại thiết bị, kết nối của chính nền tảng cloud rendering triển khai A/B. [NVIDIA release highlights](https://www.nvidia.com/en-us/geforce-now/release-highlights/) · [Cloud gaming §3.1 tr. PDF 5–6](https://www.mdpi.com/2673-8732/1/3/15) · [ARC §11.2 tr. 18–19](https://arxiv.org/pdf/2511.16902#page=18) · [JitBright §6.3–6.4, Bảng 5](https://greenlv.github.io/files/2025_TOMM_JitBright.pdf#page=19) | Chưa tìm thấy ngưỡng JB video triển khai của GeForce NOW hay Stadia trong nguồn đã kiểm. JitBright công bố hệ số smoothness cho 5G là 1/0,75/0,5 theo thiết bị high/mid/low. |

### Tính tay trên đúng trace

Dùng 399.963 frame ghép được có target, với trung vị target theo các giây có frame ghép trong từng hướng-phiên là `T`. Giữ nguyên thời điểm đến và dùng hạn `max(0, T − c)`. Frame trễ khi đại lượng frame ở mục 2 vượt hạn. Số tăng là số frame giữa hai hạn, bỏ qua phản ứng của codec, CC, RTX, lịch phát và đồng bộ. Ví dụ 0418 UL ở 15 MHz có `T = 119 ms`. Giảm 25 ms chuyển hạn xuống 94 ms, làm số trễ tăng từ 35 lên 135 trên 16.898 frame. Các số dưới là frame vượt hạn proxy. Delta freeze từ thay đổi target chưa quan sát được. [CSV từng hướng-phiên](results/escape.csv)

| Cell | Số frame | Trễ gốc | Trễ khi giảm 25 ms (+ tăng) | Giảm 50 ms (+ tăng) | Giảm 100 ms (+ tăng) |
|---|---:|---:|---:|---:|---:|
| T-Mobile 15 MHz | 107.202 | 429 | 646 (+217) | 1.214 (+785) | 13.517 (+13.088) |
| T-Mobile 100 MHz | 86.375 | 18 | 113 (+95) | 1.763 (+1.745) | 16.840 (+16.822) |
| Private Amarisoft | 153.615 | 129 | 170 (+41) | 220 (+91) | 414 (+285) |
| Private Mosolabs | 52.771 | 4 | 8 (+4) | 11 (+7) | 18 (+14) |

Chi phí biên của giảm 25 ms ở hai cell thương mại là **0,20 và 0,11 điểm phần trăm** frame trễ trên mẫu ghép. Khi giảm 100 ms, phần tăng tập trung vào 0418 UL ở 15 MHz (12.132/13.088) và 0419 UL ở 100 MHz (16.804/16.822). Target tham chiếu 75,63 ms của 0419 UL làm hạn giảm về 0. Hai số gộp rất nhạy với các hướng-phiên đó. [CSV deadline](results/escape.csv)

Để lượng hóa điều kiện E2E một cách thuận lợi cho lối thoát, giả sử JB thực giảm đúng mức `c`, rồi giữ nguyên phần còn lại `OWD + max(0, proc − JB)` trên cùng các giây ghép. Ở 15 MHz, tỷ lệ vượt 150 ms cho `c = 0/25/50/100 ms` là **95,70% / 94,08% / 87,75% / 74,40%** trên 3.649 giây. Ở 100 MHz là **88,42% / 84,75% / 81,42% / 49,43%** trên 2.911 giây. **Hạ target tĩnh 25–100 ms chưa cho thấy đủ để đưa tỷ lệ vượt 150 ms xuống thấp.** Mức giảm JB thực và số freeze khi áp setter vẫn cần phép đo có can thiệp. [CSV latency budget](results/budget.csv)

## 5. Công trình gần, 2021–2026

Các số trong mục này do tác giả nguồn đo hoặc báo. Chi tiết phiên bản PDF, mức đọc và tìm kiếm nằm trong hai tệp đi kèm. [SOURCES.csv](SOURCES.csv) · [SEARCH_LOG.md](SEARCH_LOG.md)

| Nguồn và locator | Quan sát liên quan đến H-JB |
|---|---|
| **Domino**, IMC 2025, §2 Hình 3, §3 Hình 8m–p, §6.1 Hình 21. [PDF](https://olivermichel.github.io/doc/domino-imc25.pdf) | Đã đo CDF JB ở bốn cell và nêu trung vị thường 200–250 ms ở nhiều luồng. §6.1 cho thấy một ca FDD bị drain rồi refill, FPS về 30 ở khoảng 4,6 s sau khi OWD giảm khoảng 2,8 s trên trục thời gian của hình. Các bảng §1–§3 ở đây tính lại từ trace lưu trữ với cách gộp riêng. |
| **JitBright**, ACM TOMM 2026, §4.4, §5.1–5.5, §6.2 và §6.4 Hình 17–18, tr. PDF 10, 12–17 và 19–20. [PDF](https://greenlv.github.io/files/2025_TOMM_JitBright.pdf) | Can thiệp sát nhất ở phía nhận. Điều chỉnh jitter delay và chủ động xin keyframe. A/B **591.672 phiên** tổng trên 4G, 5G và Wi-Fi. Trong 5G, P50 receive-to-composition giảm **87,5%** và P50 motion-to-photon giảm **21,0%**. Tỷ lệ phiên có ít nhất một freeze qua các nhóm giảm từ **2,4–2,8%** xuống **0,4–1,0%**. Workload là cloud rendering. |
| **GBR-CC**, SIGCOMM 2026, §4.2, §5.3.2–5.3.3 Hình 14–15. [PDF](https://qiangwu769.github.io/papers/sigcomm26-gbr-cc.pdf) | Đối chứng sát nhất về uplink hội nghị video thương mại. Điều chỉnh CC phía gửi để encoder tạo frame đều hơn và giảm phình JB. So với GCC trong test tĩnh, trung vị trễ playout giảm **53% FDD và 32% TDD**. Ablation về độ nhạy bitrate và cơ chế phình buffer ở §5.3.3 là trên LTE. |
| **Mustang**, ACM TOMM 2024, abstract. [HKUST](https://researchportal.hkust.edu.hk/en/publications/mustang-improving-qoe-for-real-time-video-in-cellular-networks-by/) | Dùng frame delivery time và receive rate phản hồi cho bộ điều khiển tốc độ gửi, có WebRTC trên cellular thật và emulation theo abstract. Chi tiết về cách đặt target JB và phép đo hồi còn cần kiểm toàn văn. |
| **Pudica**, NSDI 2024, §4.3 và §5.4, tr. PDF 8 và 12–13. [PDF](https://www.usenix.org/system/files/nsdi24-wang-shibo.pdf) | CC cloud gaming dùng bandwidth utilization ratio theo frame và có bước hồi bitrate khi hàng đợi rút. Kết quả hồi thuộc phía gửi và hàng đợi mạng. |
| **Vidaptive**, NINeS 2026, §3, §5.1–5.2 và Hình 7. [PDF](https://drops.dagstuhl.de/storage/01oasics/oasics-vol139-nines2026/OASIcs.NINeS.2026.9/OASIcs.NINeS.2026.9.pdf) | Tách pacing khỏi điều khiển encoder, dùng feedback trễ để điều chỉnh tốc độ trên WebRTC. Đánh giá trên trace cellular phát lại. Kết quả cho rate control và trễ frame. |
| **Harnessing WebRTC for Large-Scale Live Streaming**, SIGCOMM 2025, §4.2. [PDF tác giả](https://pages.mmlab.top/publications/SIGCOMM25-Harnessing.pdf#page=5) | Dùng nhịp audio để đồng bộ A/V trong live streaming Douyin. Nguồn cho thấy vai trò của lịch đồng bộ và đường media cùng với jitter mạng. |
| **Improved Jitter Buffer Management for WebRTC**, ACM TOMM 2021, abstract. [Hồ sơ University of Galway](https://research.universityofgalway.ie/en/publications/improved-jitter-buffer-management-for-webrtc/) | Burst-aware buffer cho VoIP và NetEQ. Phạm vi là audio. |
| **The Effect of WebRTC Jitter Buffer on Cloud Streaming Game QoE**, ICCT-Pacific 2025, metadata. [Hồ sơ NITech](https://pure.nitech.ac.jp/ja/publications/the-effect-of-webrtc-jitter-buffer-on-cloud-streaming-game-qoe/) | Tiêu đề trực tiếp liên quan đến trade-off trên cloud game. Kết quả chưa kiểm toàn văn. |

**Cần tác giả tải qua trường để kiểm chi tiết** Mustang (10.1145/3672399), Kaneko và Nunome (10.1109/ICCT-Pacific63901.2025.11012899), Çinar và cộng sự (10.1145/3410449). Chưa xác nhận bản toàn văn OA tải được qua các nguồn đã kiểm.

## Giới hạn và kết luận

**Qua luật bỏ, dừng H-JB ở framing hiện tại.** Ước lượng cho thấy JB cao và có đợt hồi sau jitter. Độ phủ OWD, việc giữ lại frame có sequence liền và kiểm duyệt hồi làm kết luận cơ chế và độ dài hồi còn hẹp. Các ô thời gian, frame và đợt cùng phiên có phụ thuộc, nên các tỷ lệ chỉ mô tả trace này. Tính tay chưa xác nhận setter có thể thay đổi JB đủ mức hay cho freeze rate chấp nhận được. Kết quả công bố trên cloud rendering và uplink hội nghị đã bao phủ hai cơ chế giảm JB gần với framing. Câu hỏi hẹp về độ trễ co còn lại nếu kiểm soát cùng frame, phát lại, đồng bộ A/V và min/max chưa được kiểm bằng can thiệp.

## Tái lập và kiểm chứng

Chạy từ thư mục `2026-12-10_rediscovery`. Các tùy chọn cố định nằm trong mã và ngưỡng chấm nằm trong forecast. Trace quan sát nên không có seed. Tệp kết quả lần 1 và log của lần lỗi pandas đều được giữ lại.

```bash
set -e
ROOT="$HOME/papers/r2/rediscovery/datasets/G0P_Domino_PDC"
OUT="$(mktemp -d G0_JB/results/reproduction.XXXXXX)"
sha256sum -c G0_JB/CLAUDE_FORECAST_JB.sha256
python3 -I G0_JB/code/analyze_jb.py --self-test
/usr/bin/time -f 'wall_s=%e user_s=%U system_s=%S max_rss_kib=%M exit=%x' \
  python3 -I G0_JB/code/analyze_jb.py "$ROOT" "$OUT"
python3 -I G0_JB/code/check_results.py "$OUT"
for name in seconds.csv sessions.csv cells.csv escape.csv recovery.csv summary.json budget.csv; do
  cmp "G0_JB/results/$name" "$OUT/$name"
done
python3 -I G0_JB/code/audit_aggregation.py "$ROOT" G0_JB/results "$OUT"
```

- **PASS** forecast SHA-256, fixture đơn vị và warmup, RTP wrap, hạn frame và hồi. Replay **7/7** output khớp byte, **70,72 s** wall, **747.136 KiB** RSS, Python cô lập với pandas 3.0.6 và numpy 2.5.3. [Log replay](results/replay/run.log) · [Fixture](results/replay/self_test.log) · [Check](results/replay/check.log) · [So checksum và byte](results/replay/compare.log) · [Kiểm số và liên kết trong báo cáo](results/deliverable_check.log)
- **PASS** tính lại 37 hướng-phiên và 528.279 khoảng có frame emit từ CSV gốc. Phép kiểm nhịp gốc và tổng hợp censoring là bổ sung của lần tiếp tục. Kiểm đọc độc lập bằng thư viện chuẩn Python khớp **111/111** median JB, target và minimum với dữ liệu theo giây. [Mã kiểm bổ sung](code/audit_aggregation.py) · [Log](results/audit_aggregation.log) · [CSV nhịp gốc](results/sample_intervals.csv)
- Kiểm cuối bằng Claude CLI lần đầu hết 50 s với mã 124. Lần thử lại trả lỗi chưa đăng nhập. Báo cáo dùng kết quả replay và kiểm độc lập đã hoàn tất. [Log lần đầu](results/claude_check.log) · [Log thử lại](results/claude_retry.log)

Ba điểm cần kiểm khi đọc kết luận. Tại sao E2E khóa và trễ đến decode cho tỷ lệ khác nhau? Trung vị hồi đủ bỏ qua bao nhiêu đợt JB chưa thấy hồi? Hạ hint trong Chromium tác động tới sàn nào?
