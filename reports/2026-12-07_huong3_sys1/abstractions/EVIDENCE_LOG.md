# SYS1 · Tra cứu có chủ đích cho lựa chọn service abstraction

Người phụ trách **Doan Van Tai**. Ngày 07/12/2026. Câu hỏi phục vụ Task 2 là assumption nào phân biệt cam kết scheduler, forecast có calibration, và ghép nhiều stage khi muốn chứng nhận service đúng tại biên của LTE. Đây là đối chiếu các nguồn đã được nêu trong §VI–VII, nối với P6 và P7, theo yêu cầu hiện hành.

| Loại và công cụ | Nguồn/định danh đã mở | Phạm vi dùng |
|---|---|---|
| lookup local, `pdftotext -layout` | SMEC VoR local §3.4–5.2; Stress2Twin local v1 §5.2–5.3 và §6.2–6.3 | Kiểm input và hành động mà mỗi hệ thống thực sự hỗ trợ. |
| lookup local, `rg` và đọc nguồn | ns-3.47 revision `e2c9e30c6ebdfd534aa7e30f6324b5674d138b9f`; P6 REPORT, DESIGN, summary và mapping diagnostic | Kiểm RR `rr-ff-mac-scheduler.cc` trích lines 826–880, 973–1004; RLC UM `lte-rlc-um.cc` lines 152–184 và 393–425; PHY `lte-spectrum-phy.cc` lines 198–217 và 956–986. Điều kiện MCS sizing kiểm trực tiếp từ `lte-amc.cc`. |
| lookup, Web `open` | arXiv 1608.04024 HTML, USENIX NSDI26 SMEC, arXiv 2611.30699 v1 HTML, IETF RFC 9320 HTML | Bốn record nền truy cập được. Becker/Fidler bản tác giả §§II–IV đọc theo mục, version-of-record theo DOI đã kiểm P7. Ba record còn lại kiểm trang chính thức và vị trí trích dẫn. |
| key phrase + lookup Web | `Becker Fidler 1608.04024 saturation service probe two-phase section III IV V rate scanning estimation transient service` | Kết quả keyword bị nhiễu bởi các thuật ngữ vật lý/truyền chất. Giữ 0 nguồn mới; tiếp tục bằng article ID của bài được yêu cầu. |
| lookup tại chỗ trong trang, Web `find/open` | Becker `independence of the service process`, `finite number of measurements`, `Min-plus system theory`, §III-C Lemma 3 và §IV-B; RFC `If a regulator is placed at a hop` và `This document does not specify any resource reservation protocol`; Stress2Twin arXiv HTML §5.2–5.3 | Kiểm giả định về additivity, min-plus linearity, vị trí đo, và loại claim trước cutover. |

Không tải PDF mới, không mở nguồn paywall từ bên ngoài, và không cập nhật mức đọc của tác giả. Buzcu chỉ áp dụng đọc đã ghi ở P7. Dừng sau khi đủ các nguồn đích và phạm vi từng claim. [So sánh](ABSTRACTIONS.md) · [P7](../../2026-12-07_huong3_p7/SEARCH_LOG.md)

## Kiểm kích thước TB

Từ thư mục này, chạy `python3 -B check_tbs.py --ns3-dir ~/research/simulators/ns-3-dev` để dựng bảng. Kiểm độc lập với API `LteAmc::GetDlTbSizeFromMcs` bằng:

```sh
ns3_dir="$HOME/research/simulators/ns-3-dev"
native_out=$(mktemp -d -t sys1-tbs-XXXXXX)
g++ -std=c++23 -Wall -Wextra -I"$ns3_dir/build/include" check_tbs_native.cc \
    -L"$ns3_dir/build/lib" -Wl,-rpath,"$ns3_dir/build/lib" \
    -lns3.47-lte-default -lns3.47-core-default -o "$native_out/check_tbs"
"$native_out/check_tbs"
```

Năm hàng khớp parser. Các cột của log lần lượt là số PRB, MCS nhỏ nhất đạt 532 byte, TB byte tại MCS đó và TB byte tại MCS 0. Giá trị −1 nghĩa là không có MCS phù hợp. [JSON](tbs_screen.json) · [Log API native](tbs_native_check.log)
