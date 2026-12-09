# SYS2 · Mô hình hai tầng và kiểm tra validity

Người phụ trách **Doan Van Tai**. Ngày 07/12/2026. Kiểm toán theo nhận xét v05, §5–6 và Task 1/5 của SYS2. Kết quả dưới đây đặc tả điều kiện dùng verifier Stage 1 hiện có và kiểm tra riêng bằng lưới hữu hạn. [Thiết kế SYS2](../SYS2_DESIGN.md) · [Phân tích biên SYS1](../../2026-12-07_huong3_sys1/abstractions/ABSTRACTIONS.md)

## Đối tượng, clock và initial state

Theo dõi từng SDU qua ba mốc $a_i$ (ingress vào RLC protected bearer), $x_i$ (MAC nhận được byte mới cuối cùng của SDU) và $y_i$ (UE RLC reassemble thành công). Định danh SDU xuyên ba mốc. Nếu trace xác nhận mất gói hoặc gói chưa hoàn tất tại cutoff liên quan, có thể dùng $+\infty$ cho phép so sánh tại cutoff đó. Để kết luận một đích đo ở lớp ứng dụng, cần logging và bound cho các đoạn ngoài hai mốc RLC/UE này. NS-3 log hiện lấy ingress qua `IngressTap`, lần chuyển byte qua `MacTap` với byte tags và kết thúc qua `ReassemblyTap`. [Native instrument](../native/native.cc)

Tại $T_0$, chọn snapshot ngay sau cơ hội hoàn tất ở $T_0$ và trước khi SDU mới của batch $[T_0,T_0+\Delta)$ được đưa vào abstract queue.

- $q_{\mathrm{TX}}$ đếm mỗi SDU cũ còn ít nhất một byte khác nhau chưa được submit lần đầu. Một partial head còn byte là một SDU trong queue. RLC phải phục vụ theo FIFO ở mức thứ tự hoàn tất submit toàn SDU, có đủ thông tin để bookkeeping bảo toàn, và không loại work đã nhận trong phạm vi chứng minh. Với đúng một protected bearer và SDU cố định, có thể guard theo fixed size. Các cấu hình có đổi bearer, reordering ingress, bỏ gói TX hoặc kích thước đa dạng cần kiểm lại premise.
- $q_{\mathrm{IF}}$ mô tả các SDU cũ đã submit hết nhưng còn chờ reassembly. Nó rời Stage 1 rồi, nên giữ riêng khỏi occupancy đầu vào verifier. HARQ retry của byte đã submit tiêu hao tài nguyên và có thể thay đổi service/tail, nhưng không làm tăng số whole SDU submit mới. Một SDU chỉ gửi được một phần vẫn thuộc TX tại mức packet, dù fragment cũ của nó đã dùng tài nguyên hoặc còn đợi xác nhận. $q_{\mathrm{IF}}$ dạng số đếm có thể cần thêm tuổi, residual processing, HARQ process hoặc trạng thái reorder để xác định điều kiện hợp lệ $\mathcal V$. Floor và tail phải áp dụng cho mọi initial state được cho phép. Gói cũ nằm ngoài mẫu deadline mới, trừ khi thiết kế khai báo một đối tượng đích khác.
- Cơ hội $j$ hoàn tất tại right edge $b_j+\Delta$. Batch $j$ gồm ingress $a_i\in[b_j,b_j+\Delta)$. Ingress đúng right edge thuộc batch kế tiếp; cần xác nhận thứ tự event thực hiện quy ước này hoặc guard timestamp tie. Nếu log grant hay RLC callback xảy ra ở một mốc khác, phải chứng minh phép map trước khi dùng recurrence. Tail cần bao gồm mọi delay từ $x_i$, kể cả hàng đợi, HARQ feedback/retry, nhận đầy đủ và reassembly. Một grant, transport block size, ACK đơn lẻ hoặc eventual replay count không thay quyền dùng floor hay kết luận completion theo deadline.

## Định lý ghép deadline có điều kiện

Cho deadline end-to-end $D$, tail upper bound $L\geq0$ và $d=\lfloor (D-L)/\Delta\rfloor$. Với $d\geq1$, SDU thuộc batch $[b_j,b_j+\Delta)$ được Stage 1 tính on time khi $x_i\leq c_j=b_j+d\Delta$. Condition acceptance áp dụng dấu ≤ ở cả hai mốc. Cửa sổ floor phải phủ mọi right edge cần dùng, đến $b_{\mathrm{last}}+d\Delta$ inclusive. Khi $d\leq0$, verifier right-edge này không có cơ hội đủ sớm cho một SDU mới ở đầu batch. Trả bound toàn bộ gói có nguy cơ trễ hoặc abstain. Khi lịch thật của lớp nguồn luôn xuất hiện muộn trong batch, dùng thêm phase sẽ cần một phép chứng minh khác.

Đặt $W_j=q_j^{\mathrm{TX}}+A_j$ là số SDU có thể phục vụ ở cơ hội $j$ và $h_j$ là số hoàn tất submit mới ở đó. Floor nguyên $k_j$ có nghĩa $h_j\geq\min(W_j,k_j)$, cùng bảo toàn $q_{j+1}^{\mathrm{TX}}=W_j-h_j$. Gọi $N_j=q_{\mathrm{TX}}+\sum_{r\leq j}A_r$ và $X_j$ là tổng SDU thực submit tới cuối cơ hội $j$. Khi đó $W_j=N_j-X_{j-1}$ và

$$X_j\geq\min(N_j,X_{j-1}+k_j).$$

Để dùng cận initial $\bar q_{\mathrm{TX}}\geq q_{\mathrm{TX}}$, đặt $s=\bar q_{\mathrm{TX}}-q_{\mathrm{TX}}$, $\tilde X_j=X_j+s$ và $\tilde N_j=N_j+s$. Hệ reference có cùng arrivals và floor, $C_0=0$ trước cơ hội đầu tiên, sau mỗi cơ hội cập nhật $C\leftarrow\min(\tilde N_j,C+k_j)$. Vì $\tilde X$ khởi đầu ở $s\geq0$, quy nạp cho $\tilde X\geq C$ ở mọi cutoff. Nếu reference hoàn tất đến rank $\bar q_{\mathrm{TX}}+r$, hệ thực đã hoàn tất đến rank $q_{\mathrm{TX}}+r$. Đây là điểm cần FIFO. Các đẳng thức dùng arrivals chính xác. Khi dùng arrival envelope thì cần premise arrival và cận Stage 1 đã chứng minh cho toàn tập arrivals trong envelope. `misses_bound` là verifier partition-cap hiện có dùng cho trường hợp đó. [Verifier](../../2026-12-07_huong3_long_paper/experiment_v2.py:208)

Nếu tail $y_i\leq x_i+L$ giữ ít nhất cho mọi eligible SDU đã submit đúng proof cutoff, thì với mỗi SDU như vậy

$$y_i\leq x_i+L\leq b_j+d\Delta+L\leq b_j+D\leq a_i+D.$$

Vì thế số SDU trễ end-to-end $M_{\mathrm{E2E}}\leq M_{\mathrm{TX}}\leq \widehat M_{\mathrm{TX}}$. Chứng minh không cần UE hoàn tất cùng thứ tự gửi. Tập tail theo proof cutoff là mức tối thiểu cho định lý. Audit một tập cố định rộng hơn cũng hợp lệ nếu chứa tập đó. Để chứng nhận tỷ lệ $\epsilon$, với $n>0$ biết trước dùng $\widehat M_{\mathrm{TX}}\leq\epsilon n$. Nếu biết lower bound $n_{\min}>0$, có thể dùng $\epsilon n_{\min}$ bảo thủ. Mỗi permit dựa trên tính hợp lệ của toàn bộ premises và vào scope cụ thể $\mathcal V$.

## Censoring và log hoàn tất

Mỗi deadline $t_*$ (tail per SDU là $x_i+L$, end-to-end là $a_i+D$) so với giới hạn trace completeness inclusive $H_{\mathrm{obs}}$. Completion observed $y_i\le t_*$ là đạt, $y_i>t_*$ hoặc drop được xác nhận là trễ. Nếu đến $H_{\mathrm{obs}}$ chưa quan sát completion và $H_{\mathrm{obs}}\ge t_*$, deadline đã hết. Nếu $H_{\mathrm{obs}}<t_*$, packet có trạng thái `UNKNOWN`. Với simulator stop cùng timestamp, chỉ coi inclusive khi mọi event ở timestamp đó đã được xử lý, nếu không dùng cận quan sát ngay trước đó. Missing log hoặc instrumentation gap cũng tạo `UNKNOWN`. Trong cấu hình native hiện tại, stop đặt ở 460 ms còn cửa sổ service là 388 ms. Chuỗi phân tích vẫn phải xác minh run đủ, trace hợp lệ, cutoff cần đo và actual scope trước khi kết luận. [Native stop](../native/native.cc:488) · [Scope frontier](../frontier/config.json)

Với $M_{\mathrm{obs}}$ gói có miss đã xác định và $M_{?}$ censor, true misses thuộc $[M_{\mathrm{obs}},M_{\mathrm{obs}}+M_{?}]$. Episode có bằng chứng compliant khi cận trên ≤ ngưỡng, noncompliant khi cận dưới > ngưỡng. Còn lại `UNKNOWN`. Báo số episode không phân loại được và denominator từ cohort đã khai báo. Tách `VIOLATION` và `UNKNOWN` trong bảng audit. Với quyết định cần an toàn, cả hai đều không hỗ trợ permit; có thể dùng cận trên cho scoring bảo thủ. Để đo tail threshold trên cửa sổ $x_i\leq H_{\mathrm{tx}}$, quan sát đầy đủ qua $H_{\mathrm{tx}}+L$ hoặc chỉ đánh dấu các phần tử pending đúng quy tắc. Để xác nhận maximum tail thực cho học một bound chưa giới hạn trước, pending completion giữ upper response vô hạn trừ khi có căn cứ upper khác. Để chấm hữu hạn một ladder đã khóa với tail lớn nhất $L_{\max}$, chỉ cần biết pass/fail/unknown tại các cutoffs trong ladder. Đủ quan sát hết $L_{\max}$ sẽ phân biệt fail với censor, dù có thể vẫn chưa biết thời điểm completion cuối cùng.

## Joint calibration ở cấp episode

Đóng băng scope, policy, cấu hình radio, cohort, horizon, tập inputs $X$ có sẵn trước lựa chọn và phương pháp lấy mẫu. Đặt $E$ là giao đúng của Stage 1, Stage 2, initial state và các điều kiện có thể kiểm khác. Cách đơn giản là ladder các contract $C_1,\ldots,C_J$ cố định. Contract index lớn hơn có floor nhỏ hơn hoặc bằng, tail lớn hơn hoặc bằng, domain initial bằng hoặc rộng hơn theo định nghĩa prior. Dùng fixed tail scope như mọi eligible submit trước một $H_{\mathrm{tx}}$ phủ mọi $c_j$ mà ladder cho phép, kèm old outstanding nếu claim bao cả chúng. Sau khi ấn định cùng scope cho từng ca, tail event và TX event thực sự nested cho fitting. Về mặt logic scope cutoff theo $L$ có thể nested nếu được chứng minh cho đúng quy tắc, nhưng mỗi variant khi ấy chấm một câu hỏi tail khác và báo cáo coverage phải diễn giải như vậy. Scope cố định tránh suy rộng một kết quả dễ thành một cam kết rộng hơn.

Episode response $r$ là index nhỏ nhất cho $E$ đã xác minh, $+\infty$ nếu không có index nào xác minh được. `UNKNOWN` làm fail-closed tại level đang xét, không loại episode ra. Mỗi row calibration phải dùng cùng cách chấm với test, gồm xử lý nhiễu logger/censor; có thể sử dụng hàm score từ dữ liệu đã censor nếu hàm đạt bound bảo thủ cho mọi trạng thái còn khả dĩ. Ví dụ nơi kết quả id không ghi được, upper bound tail $L^+=+\infty$. Floor witness $K=\min_{j:h_j<W_j}h_j$ với declared cap là $K_{\max}$ là tối đa floor constant theo bất đẳng thức trên episode đã thấy. Khi tất cả slot đều hoàn tất lượng work đã tới, điều kiện cho floor cao không bị falsify ở trace. Thiếu work là thiếu thông tin về capacity nếu đổi arrival hoặc thay hành động, nên K chỉ chấm floor dưới policy và distribution đã khai báo. Một fixed cap hữu dụng cho audit, nhưng bản thân cap thiếu bằng chứng về offered service. Nếu log đếm $h_j$ không đầy đủ, floor test không được tự động đánh đạt.

Với $m$ điểm calibration exchangeable với episode mới sau khi khóa development, lấy hạng $p=\lceil(m+1)(1-\delta)\rceil$. Nếu $p>m$, đặt cutoff $\theta=+\infty$. Nếu $\theta=+\infty$ thì abstain vì thiếu level hữu hạn. Với cutoff hữu hạn, dãy sắp xếp dùng `r ≤ θ`, bao cả ties. Lập luận rank lấy tie-break ngẫu nhiên cho chứng minh: hạng của episode mới trong $m+1$ điểm là đều, và mọi trường hợp `r_test > θ` có hạng lớn hơn $p$. Vì thế $\Pr(r_{\mathrm{test}}>\theta)\leq(m+1-p)/(m+1)\leq\delta$. Pairing chung seed giữa hai treatment giúp đối chứng, còn nhiều record của cùng episode không được đếm như nhiều calibration samples. Rank guarantee không cần độc lập giữa slot, packet, hay hai tầng. Multi-candidate policy có thể đổi label response; cần calibration phù hợp với policy thực tế hoặc một score đồng thời các candidate nếu triển khai dùng công cụ đó để chọn.

Khi cần công bố xác suất, với proof premises còn lại đúng trong domain, suy ra $\Pr(\mathrm{Approve}\cap\mathrm{Noncompliant})\leq\delta$ marginal qua calibration và một episode test. Ngoài scope còn có thể có violation của premise uncalibrated với xác suất $\eta$, khi ấy cận union chỉ là $\delta+\eta$ nếu có cận $\eta$. Chỉ số conditional theo lần permit hoặc theo tập noncompliant là estimand riêng. Nếu cần cận từ bất đẳng thức marginal, phải chia cho xác suất điều kiện dương tương ứng. Nominal held-out cùng luật lấy mẫu giúp đo usefulness, và shifted test có giá trị kiểm mức transfer riêng. Các con số calibration, uncertainty và usefulness của triển khai nằm trong frontier report.

## Kiểm tra đã chạy

SHA-256 của thiết kế và script được ghi trước lần chạy. Lệnh tại folder này `sha256sum -c TEST_INPUTS.sha256 && python3 check_model.py > TEST_RESULTS.json`. Cả hai hash khớp và script exit 0.

| Kiểm tra | Kết quả |
| --- | ---: |
| Timeline FIFO độc lập ở độ phân giải 1 tick | 31.104, trong đó 13.824 có cả qTX và qIF dương |
| Bất đẳng thức $M_{\mathrm{E2E}}\leq M_{\mathrm{TX}}\leq \widehat M_{\mathrm{TX}}$ | 373.248/373.248, gồm 359.424 checks với arrivals khác rỗng |
| Equality khi submit đúng right-edge cutoff / completion đúng deadline | 190.060 / 46.910 lần đếm theo lần check |
| Censor interval chứa true outcome | 1.890/1.890, gồm 375 pass, 790 miss, 725 unknown |
| Rank bound theo multi-set/placement với ties và infinity | 480/480 multisets, 2.532 test placements, 1.093 cutoff vô hạn |
| Phản ví dụ phạm premise | 6/6 phát hiện |

Các số trên chỉ từ lưới toán nhỏ có tail sinh theo điều kiện và nhãn thật biết được. Mỗi giá trị qIF có thể ảnh hưởng latency trong lưới, không dùng để mô phỏng cơ chế HARQ thực. Validity và usefulness của candidate native cần adjudication riêng từ traces. [Script](check_model.py) · [Thiết kế test](TEST_DESIGN.md) · [SHA-256](TEST_INPUTS.sha256) · [JSON](TEST_RESULTS.json)
