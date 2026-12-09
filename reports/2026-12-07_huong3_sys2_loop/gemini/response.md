Dưới đây là đánh giá từ góc độ **khả năng quan sát RAN (RAN observability)** cho hợp đồng dịch vụ hai tầng trên ns-3.47 LTE, dựa trên báo cáo, đoạn mã instrumentation được cung cấp và tài liệu chuẩn ns-3 LTE (`FfMacSchedSapUser::SchedDlConfigInd`).

---

### 1. Các trường telemetry pre-cutover thực sự (Genuine pre-cutover telemetry)

Từ đoạn mã instrumentation hook `SchedDlConfigInd(const SchedDlConfigIndParameters& params)` và báo cáo:
1. **DCI MCS & New Data Indicator (`dci.m_mcs[i]`, `dci.m_ndi[i]`)**:
   - Trong đoạn mã, khi `dci.m_tbsSize[i] > 0` và `now >= 220` ms, hệ thống ghi nhận `dci_new` / `dci_retx` (với `dci.m_mcs[i]`, `role`, `dci.m_rnti`, `dci.m_tbsSize[i]`) và `prb_new` / `prb_retx` (số PRB tính từ `dci.m_rbBitmap`).
   - `m_ndi[i] == 1` biểu thị truyền mới (new transmission); `m_ndi[i] == 0` biểu thị phát lại HARQ (retransmission) — nguyên nhân trực tiếp gây ra toàn bộ 28 opportunity thiếu sàn ở E1 (*"Cả 28 opportunity thiếu sàn đều có DCI cấp phát chỉ cho retransmission ở UE mục tiêu"*).
2. **Trạng thái hàng đợi RLC tại mốc snapshot 320 ms (`qTX`, `qIF`)**:
   - `qTX`: số SDU còn byte TX tại RLC (kể cả SDU đã gửi một phần).
   - `qIF`: số SDU đã submit qua giao diện `RLC→MAC` nhưng còn in-flight.

*(Lưu ý: CQI báo cáo cho scheduler qua `SchedDlCqiInfoReq` và HARQ feedback qua `SchedDlInfoInd` cũng là telemetry RAN hợp lệ trước cutover trong ns-3 LTE, nhưng **không xuất hiện** trong đoạn instrumentation `SchedDlConfigInd` được cung cấp).*

---

### 2. Độ phân giải (Granularity) và Thời điểm đo (Timing)

- **Độ phân giải**:
  - **Thời gian**: Theo từng TTI (1 ms subframe trong LTE).
  - **Không gian / Người dùng**: Theo từng UE (`dci.m_rnti`, ánh xạ sang `role`), từng Transport Block (`i == 0`, ràng buộc SISO bởi `NS_ABORT_MSG_UNLESS(i == 0, ...)`), và từng Resource Block Group (`groupSize` trong `m_rbBitmap`).
- **Thời điểm**:
  - `SchedDlConfigInd` kích hoạt mỗi TTI khi MAC scheduler gửi quyết định cấp phát DL xuống PHY, bắt đầu ghi từ `now >= 220` ms.
  - Cửa sổ quan sát `[220, 320)` ms (hoặc `[280, 320)` ms như trong phép thử 40 ms trước quyết định) nằm hoàn toàn **trước** mốc snapshot 320 ms và mốc cutover 336 ms.

---

### 3. Phân biệt đo đạc RAN-only và phía UE (UE-side / Oracle)

| Thành phần | Phân loại | Ghi chú kỹ thuật |
|---|---|---|
| `dci.m_mcs`, `dci.m_ndi`, `dci.m_tbsSize`, `dci.m_rbBitmap` | **RAN-only (eNB)** | Ghi trực tiếp tại `SchedDlConfigInd` ở eNB MAC/Scheduler. |
| `qTX` tại 320 ms | **RAN-only (eNB)** | Trạng thái buffer RLC tại eNB. |
| `RLC→PDCP` reassembly ở UE, Goodput ứng dụng | **UE-side / Oracle** | Tầng sau đo đến khi reassembly tại UE; trong mạng thực, eNB không quan sát trực tiếp sự kiện `RLC→PDCP` ở UE mà chỉ suy luận gián tiếp qua HARQ ACK/NACK hoặc RLC AM Status PDU (có độ trễ phản hồi). |
| CQI & HARQ feedback (nếu bổ sung) | **UE báo cáo → eNB nhận** | Đo tại UE và gửi qua UL control channel, tới eNB với độ trễ phản hồi (ví dụ HARQ RTT ~8 ms ở LTE FDD). |

---

### 4. Phân biệt Calibration và Full-horizon Hindsight

- **Calibration (Split-conformal trước held-out)**: Dùng 240 ca calibration độc lập để khóa một cặp `(k, L)` duy nhất (hạng 229 chọn `(0, 11 ms)`). Không dùng bất kỳ thông tin tương lai nào của tập held-out.
- **Full-horizon Hindsight (Hậu kiểm / Oracle)**:
  - *Cặp hợp lệ chọn bằng hậu kiểm* (209/209 valid, 76/129 đúng): Biết trước toàn bộ trajectory tương lai của từng ca để chọn `(k, L)` tốt nhất trên grid cho chính ca đó.
  - *Replay submit và tail thực* (240/240 valid, 121/129 đúng): Dùng lịch submit và tail quan sát được trong toàn cửa sổ `[320, 368)` ms + tail để chẩn đoán phần dư của verifier, không phải quy tắc dự báo pre-cutover.
  - *Deadline-scoped hindsight*: Rút ngắn khoảng audit sàn tới cutoff submit cuối cùng cần cho hạn 12 ms.

---

### 5. Phép thử bác bỏ cụ thể (Falsification Test)

- **Giả thuyết cần bác bỏ ($H_0$)**: Tồn tại một quy tắc ngưỡng dựa trên telemetry pre-cutover trong `[280, 320)` ms (`mean_mcs`, tỷ phần `prb_retx / (prb_new + prb_retx)`, `qTX`, `qIF`) giữ được $\ge 24/240$ ca calibration (10%) với tỷ lệ invalid $\le 5\%$ cho sàn dương $(k \ge 1, L = 3\text{ ms})$.
- **Tiêu chuẩn bác bỏ**: Nếu khi quét toàn bộ ngưỡng một phía (hoặc kết hợp đơn giản) trên tập calibration `frontier/cal01/`, mọi quy tắc đạt invalid $\le 5\%$ đều giữ lại $< 24/240$ ca (hoặc đạt coverage $< 25\%$ trên held-out `frontier/eval01/`), thì bác bỏ giả thuyết rằng telemetry pre-cutover hiện tại đủ để chứng nhận sàn dương trên law pooled. *(Kết quả ở mục phản biện Claude đã bác bỏ ngưỡng một phía cho cặp `(3, 3)` trên `qTX`, `qIF` và tỷ phần PRB phát lại 40 ms).*

**Kiểm tra thực thi (Executable checks — không sửa source):**
```bash
# 1. Kiểm tra tính nhất quán giữa đoạn instrumentation và các file cấu hình/kết quả trong repo
rg -n "dci_new|dci_retx|prb_new|prb_retx|SchedDlConfigInd" .

# 2. Kiểm tra lại số liệu phản biện Claude về ngưỡng pre-cutover (qTX, qIF, retx PRB)
python3 -m json.tool reviews/claude/trace_followup.json | head -n 60

# 3. Chạy lại script chẩn đoán hindsight (nếu môi trường có sẵn python3)
python3 audit/diagnose.py
```

---

### 6. Công trình trước đó đe dọa trực tiếp nhất

- **Bài báo**: *Guaranteed Dynamic Scheduling of Ultra-Reliable Low-Latency Traffic via Conformal Prediction*
- **Landing page chính thức**: [https://arxiv.org/abs/2302.07675](https://arxiv.org/abs/2302.07675)
- **Mức độ đe dọa**: Công trình này áp dụng conformal prediction (online/adaptive) để cung cấp đảm bảo phân phối tự do (distribution-free) về độ tin cậy và độ trễ cho lập lịch động URLLC khi kênh/lưu lượng biến thiên — trực tiếp cạnh tranh với đóng góp dùng split-conformal để chứng nhận deadline tại biên RAN–MEC dưới điều kiện dịch vụ gián đoạn (thiếu sàn whole-SDU).
- **Thông tin truy vấn tìm kiếm**:
  - Chuỗi tìm kiếm chính xác: `"conformal prediction" "URLLC" OR "wireless" "latency" "outage" site:arxiv.org/abs/`
  - Công cụ tìm kiếm web (`search_web`) trả về trang landing arXiv chính thức nêu trên (không tải PDF; công cụ không cung cấp tổng số record count).
