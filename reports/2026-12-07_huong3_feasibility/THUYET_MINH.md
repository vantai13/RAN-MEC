---
title: "Ghép bản sao số vô tuyến và edge để kiểm chuyển phiên giữa hai site"
subtitle: "Thuyết minh nghiên cứu · hướng 3 · 07/12/2026"
author: "Doan Van Tai"
---

*Bản thuyết minh có hỗ trợ của công cụ trí tuệ nhân tạo, dựa trên kế hoạch hướng 3 và hồ sơ khảo sát độ trùng ngày 07/12/2026.*

## Tóm tắt

Khi chuyển phiên mới giữa hai site điện toán biên, tải đến và mức phục vụ vô tuyến có thể đổi ở những thời điểm khác nhau. Đề tài xét cách dùng bản sao số của từng miền để kiểm trước mục tiêu trễ với dữ liệu trao đổi giới hạn. Bộ kiểm giữ backlog qua các pha và xét sai lệch mốc thời gian. Trong pilot tổng hợp, cách chia theo pha duyệt đúng 495 ca an toàn ở mức 64 byte, còn chia thích nghi duyệt đúng 529 ca ở cùng ngân sách. Kết quả định vị phần cần phát triển tiếp vào thông tin có thể trao đổi qua biên và khả năng kiểm cận phục vụ trên hệ thật.

# 1. Bối cảnh và câu hỏi nghiên cứu

Một nhà vận hành mạng riêng cần chuyển dần các phiên mới của ứng dụng từ máy chủ edge nguồn sang máy chủ đích để bảo trì site nguồn. Hai bản ứng dụng đã sẵn sàng. Các phiên đang hoạt động tiếp tục tại site cũ đến khi hoàn tất. Trong giai đoạn chuyển, nhóm phiên mới có thể phát sinh một đợt dữ liệu lớn trong lúc mạng vô tuyến phục vụ chậm. Khi nhiều lưu lượng dùng chung lớp phục vụ, gói cần bảo vệ có thể trễ dù tổng tải và năng lực phục vụ trong cả cửa sổ vẫn cân đối.

Miền điện toán biên đa truy nhập (MEC) biết lịch mở phiên, chính sách giới hạn tải và trạng thái tại cổng vào. Miền mạng truy nhập vô tuyến (RAN) biết hàng đợi và các lượt cấp phát phục vụ. Cả hai miền có thể giữ dữ liệu chi tiết tại chỗ và chỉ gửi mô tả đã giới hạn kích thước cho bên duyệt. Bản sao số của từng miền chuyển trạng thái quan sát cùng lịch chuyển phiên thành các cận dùng để đánh giá. Bộ ghép tạo quyết định trước khi lịch được thực hiện. Việc ghép phải giữ đúng thời điểm các cận còn hiệu lực và lượng tồn đọng từ giai đoạn trước.

Mục tiêu hiệu năng (SLO) của bản đầu là giới hạn tỷ lệ gói chiều xuống trễ hạn. Ví dụ ứng dụng trong thuyết minh là truyền dữ liệu tương tác từ một site MEC đến thiết bị trong một cell. Phép thử cơ chế bắt đầu với một cell và một hàng đợi cần bảo vệ. Đánh giá thực tế trên mạng thế hệ thứ năm (5G) là phần tiếp theo, nếu dữ liệu cho phép kiểm các giả định. Các kịch bản kết nối nhạy trễ và điện toán ở biên trong định hướng thế hệ thứ sáu (6G) cung cấp bối cảnh ứng dụng. [Khung phát triển mạng di động hướng tới 2030](https://www.itu.int/en/ITU-R/study-groups/rsg5/rwp5d/IMT-2030/Pages/default.aspx)

## Câu hỏi nghiên cứu duy nhất

> Trong một đợt chuyển phiên MEC đã cho, nếu RAN và edge chỉ trao đổi bản tóm tắt ở biên, các giới hạn tải và phục vụ đặt theo pha chuyển có giúp duyệt đúng nhiều phương án đạt SLO hơn so với các bản tóm tắt theo thời gian tốt nhất trong cùng ngân sách dữ liệu và cùng mức duyệt sai không?

Đóng góp dự kiến có ba phần.

- Xác định thông tin thứ tự mà một bản tóm tắt cần giữ để phân biệt các ca có kết luận trễ hạn khác nhau.
- Xây dựng quy tắc ghép cận có xét trạng thái hàng đợi, hiệu lực của mô tả và bất định mốc thời gian.
- Đo khả năng cải thiện quyết định ở cùng ngân sách trao đổi và cùng mức duyệt sai, với đối chứng cũng được dùng thông tin về sự kiện chuyển.

~~~{=latex}
\newpage
~~~

# 2. Công trình liên quan và vị trí của đề xuất

Các bài về bản sao số và MEC đã đặt nền cho tối ưu vị trí máy chủ và điều phối tài nguyên. Do-Duy, Huynh và cộng sự tối ưu đồng thời chọn máy chủ, tỷ lệ offload, công suất và tài nguyên xử lý. Mô hình quản lý tài nguyên phân tán của Huynh và cộng sự xét công bằng và độ trễ khi dùng truyền dẫn gói ngắn. Trong bài toán đang xét, phương án chuyển phiên là đầu vào của bộ kiểm. Thông tin được trao đổi ngay trước lần chuyển và đầu ra là quyết định đạt mục tiêu hiệu năng. [Chọn máy chủ MEC có bản sao số](https://doi.org/10.1109/LWC.2022.3146207) · [Quản lý tài nguyên MEC phân tán](../../../opt_style/pdfs_advisor/Huynh_JSAC_DT_edge_short-packet.pdf)

| Hướng liên quan | Bằng chứng đã đối chiếu | Ý nghĩa với đề xuất |
|:--------------------|:-------------------------|:--------------------|
| Xác thực chuyển đổi nhờ bản sao số | Khaldi và cộng sự mô tả kiến trúc thử và xác thực, có ca MEC service migration. Stress2Twin đã dùng profile và guard để kiểm giai đoạn chuyển replica hoặc routing. | Dùng ca xác thực và guard đã có làm mốc khi dựng đối chứng. Phạm vi của ca MEC trong nghiên cứu Khaldi còn cần đọc sâu. [Khaldi](https://doi.org/10.1109/OJCOMS.2026.3686199) · [Stress2Twin](https://arxiv.org/abs/2611.30699) |
| Mô hình ghép miền | Ding và cộng sự ghép mô hình đồ thị con để dự báo trễ theo tuyến. Odin dùng phản hồi của các miền để phân bổ cam kết chất lượng dịch vụ. | Cần xác định lượng thông tin biên giúp kiểm một lần chuyển đã định, với cùng quyết định và cùng ngân sách thông báo. [Ding](https://arxiv.org/abs/2609.18704) · [Odin](https://arxiv.org/abs/2509.13511) |
| Cận trễ có thông tin thời gian | Falk và cộng sự so đường cong phục vụ có và không phụ thuộc thời gian tuyệt đối. Sun và cộng sự mô tả cận đến và phục vụ theo thời gian khi độ trễ giữa các khâu thay đổi. Một bài về mạng nhạy thời gian và 5G ghép các cận trễ qua miền dị thể. | Cận có thông tin thời gian là đối chứng kỹ thuật. Chênh lệch cần đo là lợi ích của cách mã hóa theo pha khi số byte trao đổi bị giới hạn. [Falk](https://doi.org/10.1145/3356401.3356411) · [Sun](https://arxiv.org/abs/2611.36953) · [Cận trễ qua mạng nhạy thời gian và 5G](https://doi.org/10.1049/cmu2.70182) |
| Phục vụ vô tuyến và xử lý tại edge | Hệ thống lập lịch MEC (SMEC) đo tranh chấp ở vô tuyến và edge, và cho thấy sự phục hồi cấp phát có thể làm yêu cầu đến dồn. Bộ điều phối vô tuyến (MAREA) dùng cận xác suất trễ để phân bổ tài nguyên. | Tách trễ vô tuyến với trễ xử lý. Khi áp dụng cận dưới phục vụ, làm rõ cách miền RAN kiểm hoặc cưỡng chế cận đó. [SMEC](https://www.usenix.org/system/files/nsdi26-zhang-xiao.pdf#page=12) · [MAREA](https://doi.org/10.1109/TCOMM.2025.3552296) |

Hồ sơ đã đọc theo mục đối với Stress2Twin, Ding và SMEC. Các nguồn Falk, Khaldi và Sun mới được sàng từ phần tóm tắt và thông tin công bố. Trong phạm vi đã kiểm, còn thiếu bằng chứng về một phép so trực tiếp giữa mô tả theo pha và các mô tả theo thời gian mạnh ở cùng ngân sách dữ liệu và mức duyệt sai. Đây là điểm kiểm prior trước khi xác lập phạm vi đóng góp của bài. [Hồ sơ đối chiếu và mức đọc](../2026-12-07_huong3_prior_survey/REPORT.md)

~~~{=latex}
\newpage
~~~

# 3. Kịch bản kiểm chuyển và ví dụ tính tay

Tác vụ vận hành là chuyển một tỷ lệ phiên mới đến site đích trong một lịch xác định trước. Cổng điều phối gửi vào bản sao số danh sách pha và thời điểm dự kiến. Miền edge tính lượng dữ liệu có thể đến ở biên từ lịch mở phiên và chính sách điều tiết. Miền RAN báo năng lực tối thiểu khi hàng đợi có gói. Phần vận chuyển giữa edge và RAN được biểu diễn qua giới hạn thời gian đến và lượng gói đang trên đường. Khi chưa có căn cứ cho một giới hạn, bộ ghép ghi nhận thiếu điều kiện để duyệt.

~~~{=latex}
\begin{center}
\begin{tikzpicture}[
  font=\small,
  box/.style={draw,rounded corners,align=center,text width=4.05cm,minimum height=1.05cm,inner sep=5pt},
  a/.style={-{Stealth},thick,draw=black!65}
]
  \node[box,fill=cy!10] (edge) {Miền edge\\Lịch mở phiên và cận tải đến};
  \node[box,fill=cy!10,right=0.7cm of edge] (ran) {Miền vô tuyến\\Cận phục vụ theo pha};
  \node[box,fill=cx!13,right=0.7cm of ran] (sched) {Phương án đã cho\\Mốc chuyển và hạn gói};
  \node[box,fill=green!9,below=0.72cm of ran,text width=5.75cm] (judge) {Bộ ghép kiểm backlog, lệch mốc và hiệu lực\\Duyệt, chặn hoặc chưa đủ căn cứ};
  \draw[a] (edge.south) |- (judge.west);
  \draw[a] (ran.south) -- (judge.north);
  \draw[a] (sched.south) |- (judge.east);
\end{tikzpicture}

\small Hình 1. Ba đầu vào của bộ kiểm trước khi chuyển phiên giữa hai site.
\end{center}
~~~

Để thấy vì sao thứ tự quan trọng, xét một hàng đợi ban đầu rỗng, sáu gói đến đầu khoảng thứ nhất và không có gói mới ở khoảng thứ hai. Gói được phục vụ theo thứ tự đến. Hạn của nhóm gói là cuối khoảng thứ nhất.

| Đại lượng | Phục vụ thấp trước | Phục vụ cao trước |
|:------------------------------|-------------------:|------------------:|
| Số gói đến đầu hai khoảng | 6 rồi 0 | 6 rồi 0 |
| Số gói tối đa phục vụ trong hai khoảng | 2 rồi 6 | 6 rồi 2 |
| Tổng khả năng phục vụ trong cả cửa sổ | 8 | 8 |
| Số gói còn chờ cuối khoảng thứ nhất | $6-2=4$ | $6-6=0$ |
| Tỷ lệ gói trễ hạn | $4/6$ | $0/6$ |

Nếu bản tóm tắt giữ tổng hoặc tập giá trị năng lực mà bỏ thứ tự, cả hai trường hợp có cùng thông điệp của miền RAN. Cùng một bộ kiểm chỉ nhìn những thông điệp này sẽ cho cùng quyết định. Khi mục tiêu quy định mọi gói trong ví dụ phải đúng hạn, duyệt cả hai dẫn tới duyệt một ca vi phạm. Một bộ kiểm bảo thủ sẽ tránh quyết định đó và bỏ lỡ ca an toàn. Bản tóm tắt chứa năng lực ở khoảng đầu có thể phân biệt hai ca. Ví dụ chỉ đặt giới hạn nhận dạng đối với lớp tóm tắt bất biến với thứ tự. Các mã hóa có cùng số byte vẫn có thể phân biệt được nếu chọn đúng thông tin cần gửi.

~~~{=latex}
\newpage
~~~

# 4. Mô hình và điều kiện ghép

Xét hàng đợi một chiều với các khoảng thời gian rời rạc. Bản pilot đầu dùng khoảng 1 ms, gói đến đầu khoảng và hoàn tất phục vụ cuối khoảng. Ký hiệu $a_k$ là số gói đến ở đầu khoảng $k$, $s_k$ là số gói có thể được phục vụ trong khoảng đó khi hàng đợi đủ gói, và $q_k$ là số gói tồn ngay trước khi $a_k$ đi vào. Với phục vụ theo thứ tự đến và hàng đợi không tràn, trạng thái được cập nhật như sau.

$$
q_{k+1}=\max(0,q_k+a_k-s_k).
$$

Ở đây, $q_{k+1}$ là số gói chuyển sang khoảng tiếp theo. Cùng một trạng thái được truyền qua ranh giới pha. Nếu tổng khả năng phục vụ của một pha lớn, phần năng lực rảnh ở đầu pha vẫn có thể không giúp được gói tới muộn hơn. Bộ kiểm giữ các cận theo khoảng và thời điểm áp dụng để tránh dùng năng lực đã qua cho gói mới.

Trong trường hợp kiểm ở mức từng khoảng, edge công bố cận trên $\overline a_k$ cho $a_k$, và RAN công bố cận dưới $\underline s_k$ cho $s_k$. Khởi tạo $\overline q_0$ sao cho $q_0\le\overline q_0$, rồi cập nhật $\overline q_k$ theo cùng công thức với $\overline a_k,\underline s_k$. Tính đơn điệu của phép lấy phần dương cho $q_k\le\overline q_k$ ở mọi khoảng có hiệu lực. Gọi $d_k$ là khoảng mà lô $a_k$ phải hoàn tất. Một điều kiện đủ để mọi gói trong lô tới ở khoảng $k$ đúng hạn là

$$
\overline q_k+\overline a_k\ \le\ \sum_{i=k}^{d_k}\underline s_i .
$$

Vế trái bao số gói đã chờ trước lô và số gói trong lô. Vế phải là mức phục vụ tối thiểu từ khoảng đến đến hết khoảng hạn. Trong mô hình theo thứ tự đến, gói tới sau xếp sau lô này.

Trong pilot, bộ kiểm dựng một hàng đợi với số gói đến theo cận trên và mức phục vụ theo cận dưới. Dưới cùng quy ước xếp thứ tự khi nhiều gói đến cùng khoảng, lịch dựng chứa các gói thật và có thể thêm gói giả để đủ cận trên. Xóa gói giả hoặc tăng lượng phục vụ chỉ có thể làm từng gói thật hoàn tất sớm hơn. Vì vậy, số gói trễ từ lịch dựng là cận trên số gói thật trễ hạn. Ký hiệu $M(j)$ là số gói trễ trong lịch dựng khi mốc phục vụ dịch $j$ khoảng, $J$ là mức lệch tối đa tính theo khoảng, và $N_{\min}>0$ là cận dưới số gói thực thuộc cửa sổ đo. Cận tỷ lệ trễ hạn được tính bằng

$$
u=\frac{\max_{-J\le j\le J} M(j)}{N_{\min}},
$$

với $j$ chạy qua các độ lệch nguyên trong dải và $u$ là cận trên tỷ lệ gói trễ. Cận có thể lớn hơn một khi thông tin quá lỏng. Cách lấy mẫu số theo cận dưới số gói thật giữ chiều của cận. Hàng đợi có mất gói, thay đổi ưu tiên hoặc nhiều cỡ gói cần đặc tả riêng về kích thước, thứ tự và cách tính gói mất.

Khi mô tả chứa tổng theo một đoạn, bộ kiểm chỉ sử dụng các phân bố trong đoạn có căn cứ từ cận. Chia đều tổng thành từng khoảng sẽ thay đổi giả định về thời điểm đến và phục vụ. Pilot nén một đoạn bằng giá trị lớn nhất của cận tải đến và giá trị nhỏ nhất của cận phục vụ trong đoạn. Cách này giữ cận tại từng khoảng khi giải mã. Các đường bao áp dụng cho những cửa sổ cắt qua ranh giới pha cần tính cả lượng tồn và gói đã qua cổng edge nhưng chưa tới RAN. Phần sai lệch thời gian được xử lý bằng cách xét mọi phép dịch mốc trong phạm vi khai báo. Chỉ duyệt nếu kết luận đứng trong toàn bộ phạm vi đó.

Thông lượng quan sát có thể thấp khi hàng đợi rỗng. Cận dưới phục vụ vì vậy cần dựa vào lịch cấp phát, mức phục vụ được giữ bằng chính sách hoặc số đo kiểm được trong lúc hàng đợi có gói. Tương tự, cận tải ở biên có thể dùng bộ giới hạn cưỡng chế để tiếp tục bao tải thực khi giao thức truyền vận (TCP) đổi tốc độ. Muốn thu hẹp cận nhờ mô hình TCP cần xác nhận đường về của gói báo nhận, dữ liệu đang bay và tác động của thay đổi đường truyền. Bản đầu chỉ kiểm gói chiều xuống. Phép đo ứng dụng hai chiều cần nối các khâu vô tuyến và xử lý theo cùng định danh yêu cầu.

~~~{=latex}
\newpage
~~~

# 5. Giao diện biên và thiết kế đối chứng

Hai miền dùng chung khóa phương án, mã lớp dịch vụ, chiều truyền, quy ước đánh dấu pha và khoảng hiệu lực. Miền edge công bố cận tải đến, phần tải còn trên đường và cận tồn nếu vị trí đo yêu cầu. Miền RAN công bố cận phục vụ khi có backlog và phạm vi tải, điều kiện vô tuyến hoặc chính sách cấp phát duy trì cận. Bên duyệt nhận các bản mô tả, đối chiếu phạm vi, rồi tính cận trễ hạn trên cùng cửa sổ như đối chứng. Duyệt khi cận trên đủ để xác nhận SLO. Nếu có cận dưới đủ để xác nhận vi phạm thì chặn. Khi cận cắt qua mục tiêu hoặc hiệu lực thông tin chưa kiểm được, ghi chưa đủ căn cứ.

Ngân sách dữ liệu được tính bằng số byte thông điệp sau mã hóa. Phép tính bao gồm thông tin chung, giá trị cận, mốc phát sinh thêm, cập nhật, số lần gửi và yêu cầu tra lại nếu có. Lịch đã có tại cả hai bên được cấp như thông tin chung cho mọi phương pháp. Khi một phương pháp cần thêm thời điểm chưa có ở bên nhận, số byte để chuyển thời điểm đó đi vào ngân sách. Các phương pháp dùng cùng ảnh chụp đầu vào và cùng quy tắc lượng tử hóa nếu đủ điều kiện. Làm tròn cận tải lên và cận phục vụ xuống để bảo toàn chiều bảo thủ.

| Phương pháp so sánh | Điều phép so cho biết |
|:--------------------------|:----------------------------|
| Cận bảo thủ cho cả cửa sổ | Kiểm giá trị của việc giữ thời gian trước một giao diện đơn giản có cận. |
| Chia khoảng đều, cùng loại mã hóa và bộ kiểm | Tách ảnh hưởng của vị trí đặt mốc khỏi mức chi tiết theo thời gian. |
| Đối chứng dùng các mốc sự kiện đã biết | Dùng lịch chuyển, mốc mở phiên hoặc các cửa sổ nguy cơ được biết trước, rồi chọn cách chia hoặc nén mạnh nhất trong ngân sách. Đây là phép so chính. |
| Tham chiếu có đầy đủ lịch gói và phục vụ | Xác định kết luận của từng kịch bản trong mô hình thử. Ghi riêng phạm vi sai số của tham chiếu khi chuyển sang thiết bị thật. |

Đối chứng mạnh được chọn trên dữ liệu phát triển trước khi đối chiếu chính. Đối chứng này có quyền đặt mốc theo cùng thông tin cutover và dùng cùng bộ ghép xét backlog, lệch thời gian và cận. Nếu nó chọn cùng mốc và giữ đúng các trường như phương án nghiên cứu, hai bộ mã có thể cho cùng quyết định. Khi đó giá trị có thể bảo vệ chỉ nằm ở những điều kiện khác biệt đã xác định được, chẳng hạn trường thời gian chung hay phần thông tin được nén. Kết quả phải được đọc trong họ giao diện đã mô tả. Với một bên đã biết đủ dữ liệu để tự quyết định toàn cục, một thông điệp chỉ chứa quyết định có thể đủ.

Đơn vị đánh giá là một lần chuyển đã định. Tỷ lệ duyệt đúng có mẫu số là số lần tham chiếu đạt SLO. Tỷ lệ duyệt sai có mẫu số là số lần tham chiếu vi phạm SLO. Báo thêm số lần vi phạm trong tổng số lần đã duyệt và phần chưa đủ căn cứ. Phép so chính hỏi cùng byte và cùng mức duyệt sai thì duyệt đúng thêm được bao nhiêu. Có thể đọc chiều ngược lại để xem cùng chất lượng quyết định cần trao đổi ít hơn bao nhiêu byte. Cách đọc này giữ được hai mặt của đánh đổi khi bộ kiểm trở nên bảo thủ.

~~~{=latex}
\newpage
~~~

# 6. Kế hoạch thí nghiệm

## Phép thử cơ chế trong mô hình hàng đợi

Phép thử đầu dùng một hàng đợi, hai replica sẵn sàng, một lịch chuyển phiên mới và một lớp lưu lượng chiều xuống cần bảo vệ. Bản mô hình bắt đầu tại biên vào hàng đợi vô tuyến. Trong mô hình đó, thay đổi replica được biểu diễn bằng tiến trình tải đến theo lịch. Tham chiếu mức gói đếm gói hoàn tất trong hạn trên từng hiện thực được sinh từ phạm vi cận dự báo. Tham chiếu thứ hai dùng toàn bộ cận dự báo trước khi nén, với cùng bộ kiểm. Mỗi hiện thực và cặp cận được dùng chung cho mọi cách chia đoạn.

| Đại lượng của pilot | Lựa chọn trước khi chạy |
|:-------------------------|:----------------------------------|
| Bước thời gian và cửa sổ gói mới | 1 ms, 48 khoảng phát gói và 12 khoảng đuôi để theo dõi đến hạn. |
| Mục tiêu minh họa | Tối đa 5% số gói mới lỡ hạn 8 ms kể từ lúc vào biên. Backlog ban đầu ảnh hưởng đến phục vụ nhưng các gói cũ nằm ngoài mẫu số. |
| Mốc sự kiện | 12 ms và 28 ms, công bố cho mọi phương pháp trước quyết định. |
| Lệch của lịch phục vụ | $J\in\{0,1,3\}$ khoảng. Mỗi hiện thực dùng một độ lệch chung theo toàn lịch. |
| Ngân sách cho so sánh ba đoạn | Mỗi miền gửi 20 byte tiêu đề và 4 byte mỗi đoạn. Hai miền dùng tổng cộng $2(20+3\cdot4)=64$ byte ở tầng ứng dụng. |

Bản theo pha và đối chứng theo sự kiện dùng cùng mốc và cùng trường min/max, nên phải cho cùng thông điệp và cùng quyết định. Đối chứng thích nghi dùng cùng 64 byte và quyền chọn ba đoạn riêng cho mỗi miền bằng quy hoạch động. Hàm mục tiêu cộng mức nới cận qua các khoảng có thể ảnh hưởng quyết định. Với edge, đó là phần tăng của cận tải ở 48 khoảng phát gói. Với RAN, đó là phần giảm của cận phục vụ trên hồ sơ 60 khoảng. Giảm độ nới cục bộ chưa bảo đảm tối đa hóa số ca qua SLO. [Thiết kế và tham số pilot](PILOT.md)

Các họ tải tổng hợp kiểm mốc khớp với biến động, tải dồn trong lòng pha, phục vụ đổi muộn và tải gần đều. Dải thử thay đổi mức tải, độ dư phục vụ và sai lệch thời gian. Các biến thể diễn giải cơ chế về sau có thể dùng thêm ca có nhiều headroom và ca hoán đổi pha. Chốt quy ước xử lý điểm biên, timeout và số byte trước mỗi phép so. Mô hình tổng hợp giới hạn kết quả ở miền đã dựng.

## Sàng dữ liệu và kiểm chéo

Nếu có chênh lệch với đối chứng mạnh, kiểm khả năng thu lịch mở phiên, thời điểm gói tới, số đo đủ xác minh năng lực phục vụ, backlog, thời điểm nhận hoặc timeout và sai lệch đồng hồ. Dữ liệu edge và vô tuyến cần kiểm được cùng ranh giới đo. Môi trường Linux dùng lịch vô tuyến tổng hợp chỉ hỗ trợ kết luận về cơ chế dựng lại. Đánh giá thực địa cần quan sát đủ cả lần chuyển và mức phục vụ đã công bố.

Chọn kịch bản đại diện trước khi so. Giữ bản ghi liên tục, ghép cặp các phương pháp trên cùng kịch bản và phân biệt ca minh họa, khám phá, xác nhận. Ghi nguồn ca, mẫu số và mức phụ thuộc giữa các lần chuyển cùng các tỷ lệ báo cáo.

~~~{=latex}
\newpage
~~~

# 7. Kết quả pilot

<!-- PILOT_RESULTS_BEGIN -->

Phép thử tổng hợp có 864 ca, gồm 728 ca đạt SLO và 136 ca vi phạm theo tham chiếu mức gói. Tỷ lệ duyệt đúng trong bảng dùng 728 làm mẫu số. Các codec đều duyệt sai 0/136 trong điều kiện hồ sơ sinh ca thỏa cận.

| Mô tả tại biên | Byte | Duyệt đúng | Chưa đủ căn cứ |
|:--|--:|--:|--:|
| Một khoảng toàn cửa sổ | 48 | 318 (43,68%) | 546 |
| Ba khoảng đều | 64 | 343 (47,12%) | 521 |
| Ba khoảng theo pha | 64 | 495 (68,00%) | 369 |
| Ba khoảng theo cùng mốc sự kiện | 64 | 495 (68,00%) | 369 |
| Ba khoảng thích nghi mỗi miền | 64 | 529 (72,66%) | 335 |
| Toàn bộ cận theo từng khoảng 1 ms | 520 | 636 (87,36%) | 228 |

Chia thích nghi duyệt thêm 34 ca đạt SLO ở cùng 64 byte. Hai phương pháp duyệt cùng 495 ca, còn 34 ca chỉ được duyệt ở cách thích nghi. Chênh lệch chủ yếu xuất hiện khi mức phục vụ đổi trễ hoặc có burst bên trong pha. Ở họ khớp mốc, cả hai duyệt đúng 163/180. Khi mỗi miền chọn mốc riêng, cận có thể bám sát biến động bên trong cửa sổ. Phép sàng vì vậy chưa ủng hộ việc dùng mốc pha cố định làm đóng góp chính. [Báo cáo pilot](RESULTS.md) · [Số liệu tổng](metrics.json)

Trong các nguồn local đã kiểm, chưa có tập đo nào có đủ log gói, sự kiện cutover MEC, backlog và mức phục vụ khi hàng đợi có gói. Kết quả hiện tại xác lập khả năng thực thi bộ kiểm trong mô hình. Việc áp dụng cho SLO ở mạng thực cần nguồn đủ các trường đó. [Rà dữ liệu và môi trường](DATA_AUDIT.md)

<!-- PILOT_RESULTS_END -->

# 8. Lộ trình và phạm vi kết luận

| Bước | Đầu ra cần có trước khi chuyển bước |
|:--------------------|:---------------------------------------|
| Đối chiếu prior và dữ liệu | Kiểm phần gần nhất của các bài về cận phụ thuộc thời gian và xác thực MEC. Xác định dữ liệu dùng để kiểm hoặc cưỡng chế cận ở mỗi biên. |
| Kiểm cơ chế và so đối chứng mạnh | Bảng so cùng số byte, rủi ro và quyết định đúng. Kèm ca đối chứng âm, độ nhạy với lệch mốc và các kịch bản đụng ranh giới pha. |
| Kiểm tính khả thi của giao diện | Chứng minh quy tắc ghép trong mô hình đã chọn và kiểm các điều kiện ở môi trường có dữ liệu phù hợp. Cân nhắc phiên bản hai chiều khi phần chuyển tiếp thật cần phản hồi giao vận. |
| Xác nhận trên điều kiện chưa dùng | Công bố trước tiêu chí, miền áp dụng và quy ước phân tích. Lưu đầu ra thô, chấm theo bộ kiểm đã chốt và kiểm chéo độc lập. |

Phạm vi của đề xuất phụ thuộc vào ba điều kiện. Thứ nhất, trần tải đến và cận phục vụ chỉ có ý nghĩa khi kiểm được giả định tại biên, với chiều truyền và lớp dịch vụ đã định. Thứ hai, lợi ích của thông tin theo pha có thể giảm khi sai lệch thời gian gần bằng khoảng cách giữa hai sự kiện hoặc khi tài nguyên đủ dư. Cuối cùng, kết luận cho tỷ lệ gói trễ hạn chiều xuống chưa bao quát độ trễ ứng dụng hai chiều hoặc tính riêng tư của thông tin công bố.

Kết quả hiện tại đặt chia thích nghi làm đối chứng chính cho mọi phát triển tiếp. Một ứng viên có thể kiểm là giữ cận burst tích lũy qua các khoảng để giảm độ bảo thủ khi các burst cực đại không thể xảy ra cùng lúc. Cần chỉ ra cách đo hoặc cưỡng chế cận đó qua biên và so cùng byte trước khi đầu tư testbed. Việc tiếp tục dựa vào mốc pha cố định cần bằng chứng bổ sung về chế độ vận hành mà mốc có thông tin riêng.

[Kế hoạch hướng 3](../2026-12-07_huong3_plan/PLAN.md) · [Hồ sơ các công trình liên quan](../2026-12-07_huong3_prior_survey/REPORT.md) · [Nhật ký sàng lọc](../2026-12-07_huong3_prior_survey/SEARCH_LOG.md)
