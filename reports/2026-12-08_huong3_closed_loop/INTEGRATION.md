# Cách vòng điều phối thực sự chạy
Doan Van Tai, 08/12/2026.

1. MEC có số gói phát theo từng slot. Ở 320 ms, RAN ghi số byte chưa chuyển xuống MAC. Khi lớn hơn hoặc bằng 10.000 byte, shared spare bắt đầu sau 3 ms và bộ admission có thể từ chối tối đa bảy gói, trong giới hạn 5% chung. Mọi gói phát hoặc từ chối giữ ID, thời điểm app release và ngân sách miss.
2. Ở 336 ms và các slot tiếp theo, RAN đo qTX và grant đã thấy. Vòng quyết định chọn chờ, chuyển hoặc chuyển bắt buộc vì hết cửa sổ 8 ms. Khi chuyển, đích mới nhận những lần phát app tiếp theo. Cả hai đường cùng xuống bearer LTE, dùng một cell 50 PRB và một UE nền. Deadline đo từ app release đến RLC reassembly.
3. Tùy arm mượn tài nguyên, MEC cutoff và lịch burst được giữ nguyên. Scheduler có thể chuyển tối đa một hoặc hai RBG đầy đủ từ grant của UE nền sang target, tại những slot do controller chọn. Log grant xác minh mask không chồng lấn, không vượt băng thông. Arm fit hạ số group mượn đến khi TBS ước tính của UE nền còn chứa backlog mà scheduler biết, cộng 16 byte đệm overhead. Đây là kiểm capacity, hiệu ứng PHY và deadline vẫn đo riêng.
4. Các tap RLC ghi ingress, fragment và reassembly. RAN chỉ đọc phần trace đã tạo tại thời điểm đo. Driver raw kiểm qTX, timestamp chuyển đích, toàn bộ IDs app và mốc release, và đếm refusal thành miss. Một scorer khác dựng lại trực tiếp ra nhãn ứng dụng.
5. TCP loopback dùng một tiến trình Python với ba socket server, hai replica riêng theo port và một endpoint RAN, cùng hàm quyết định C++ dùng trong ns-3. Hai kịch bản chuyển sớm và chờ hết hạn gửi 48 yêu cầu đúng replica, gồm ca bỏ snapshot cũ. Đây là kiểm đường truyền điều khiển. Thử nghiệm deadline và competing traffic dùng native ns-3.

Lệnh kiểm là g++ -std=c++23 -Wall -Wextra -Werror cho native/controller_test.cc và native/route_cli.cc, sau đó chạy native/controller_test và python3 loopback.py. Kết quả kiểm dữ liệu lưu ở loopback.json và route_audit.json. Raw và bản chấm nằm trong từng thư mục chỉ chạy một lần.
