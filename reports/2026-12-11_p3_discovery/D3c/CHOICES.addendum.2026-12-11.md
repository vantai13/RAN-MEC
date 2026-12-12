# D3c · Phụ lục vận hành trước khi đọc outcome

Doan Van Tai phụ trách. Codex tiếp tục ngày 11/12/2026, khoảng 09:38 UTC+7. Lượt trước dừng lúc 09:35 để đổi tài khoản. Digest gốc của CHOICES kiểm lại PASS. Lúc khôi phục có 5 NPZ pilot, bảng thiết kế và log test. Đọc log timing và tên checkpoint trước khi khóa phân bổ. Tái sử dụng 20 session từ từng checkpoint pilot theo chuỗi grid_cov.

Pilot gồm A130060/A130070/A130080/A130090/A130100, 5 process, 20 session × 4 arm mỗi ô. Số đo 5,527–5,605 CPU-s/ô, tổng cả tiến trình 29,47 CPU-s, wall 7,18 s, RSS đỉnh 105.972 KiB. Ngoại suy 153 lượt ô (147 ô + 6 cross-check) đều chạy tới 384 session cho khoảng 16.465 CPU-s ở tốc độ pilot. Nếu tất cả tới 640, khoảng 27.440 CPU-s. Đây là ước tính tuyến tính trên laptop, phụ thuộc cấu hình, CPU và khâu tóm tắt. Thêm hệ số 1,5 cho trường hợp 640 được khoảng 41.160 CPU-s. Cả hai mốc đều chưa phản ánh precision quan sát.

Bốn nhóm dự kiến laptop 51, Kaggle 28, GCP 48, Colab 20 ô chính. Mỗi server ngoài laptop chạy thêm A030060 và G030110 cùng seed với laptop. Dùng proxy workload đã khóa để cân tải theo số ô dự kiến trên mỗi máy. Thứ tự phân bổ chỉ dùng thiết kế. Vùng gaming tải thấp và đường radio gaming ở GPU 0,60 bất khả thi với cấu hình khóa. Giữ mọi ID, áp cùng dung sai và không gán kết quả cho ô bất khả thi. Hai XR được tính riêng trên clock DL.

Giới hạn dự phòng laptop 14.000, Kaggle 9.500, GCP 16.500 và Colab 10.000 CPU-s, còn dư 10.000 CPU-s dưới giới hạn toàn lane, trừ CPU pilot và kiểm tra. Script áp giới hạn theo tiến trình và giữ checkpoint đã ghi. Chỉ chuyển phần chưa có kết quả khi server thất bại hoặc có quy tắc timeout. GCP phải có load <4 tại khởi chạy. Colab giao C5 sau C4, fallback sau FAILED hoặc 3 giờ kể từ READY. Count toàn bộ kernel busy trước mỗi Kaggle push.

Digest bảng thiết kế 1f9e42b14cb4dce3bb76978a2244b1c04d235543af614c4dd8f28c2ae272b3aa.
Digest phân bổ 7b17d867bdce750775debe88b93f4e65ba1615e47a7cda3cb5ae4eb9b6345e26.
