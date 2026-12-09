# Resume point, 09/12/2026 (updated 11:28)

Codex stopped at about 11:02 with "Your workspace is out of credits" (all three jobs ran on the priority tier). Partial outputs are kept as they are. VM stopped and reverted to n2-custom-12-49152, TERMINATED.

| Job | State at stop | Continue with |
|---|---|---|
| E_PREMISE | **Finished 11:00** before the credit error. Verdict PREMISE FAILS (fixed rule in `E_premise/DECISION_LOCK.md`, written 10:51 before the grid): BEST within 5 points of OR in 148/192 sourced cells, 0/24 cells pass at 10 and 25 Gb/s, detour P0 meets both SLOs in 192/192 (detour cost is an assumption). | Nothing. Claude to read `E_premise/REPORT.md` fully for DIRECTION.md. |
| L_FIX | Finished (run 2, about 11:24). Superseded by L_FIX3 (review fixes), running since about 11:27. | Wait for L_FIX3. |
| L5_RESYNC | Relaunched 11:08 on the default tier after the author switched account (continue from partial files). | Merge with L_FIX3 output afterwards (MERGE.md and MERGE_NOTES.md). |
| S_BASE (Codex survey) | Stopped 11:02 during Crossref lookups (`S_base/.work/`). | Optional. The author prefers the survey by Gemini (S_GEMINI, running since about 11:06). |
| S_GEMINI | Running (`S_gemini/run.sh`, up to three attempts, outputs `attempt*_gemini_out.md`). | Claude checks sampled claims against the PDFs. |

## Cập nhật 12:2x, 09/12
- L_FIX3 xong (106/106 tests, pilot_v3 7/7 cell, recount 56.448/56.448, rescore 1.680/1.680). Snapshot `ladder_fix3_done/`.
- L_MERGE (ghép L5 vào code đã sửa, chuẩn bị decision run hai panel) đang chạy, default tier, PID trong `logs/pids.txt`.
- VM n2-highcpu-32 RUNNING cho L_MERGE và decision run. Sau đó trả về n2-custom-12-49152 TERMINATED.
- `DIRECTION.md` bản nháp đã viết, chờ số decision run.

## Cập nhật 12:50, 09/12
- L_MERGE xong 12:10 (153/153 test, bit-identity 9.408/9.408). Decision run khởi động 12:11 trên VM (code.sha256 5877d0ac).
- Chi phí thật khoảng 1.000 tới 1.600 CPU-s mỗi cell, gấp khoảng 2 lần dự phóng vì 30 worker trên 16 lõi vật lý. Claude dừng chain 1 và `timeout 18000` lúc 12:41 (PID 14199, 14201), runner panel chính giữ nguyên. Chain 2 (`gcp/run_decision_chain2.sh`) chờ panel chính, chạy sensitivity, cap tổng 13 giờ, rồi tự poweroff. Log trên VM `gcp/runs/decision_v4_chain.log`.
- Laptop tắt khoảng 12:15 tới 12:39 làm mất waiter cục bộ, VM không bị ảnh hưởng.
- Song song trên laptop: V_MERGE (review độc lập code đã ghép) và H_SPLIT (tách headroom theo phần chính sách nhân quả lấy được), default tier.
- Khi VM TERMINATED: đổi về n2-custom-12-49152, start, rsync `gcp/runs/decision_v4_*`, so checksum, chấm lại độc lập, chạy `H_split/split.py` trên raw decision.

## Cập nhật 13:05, 09/12
- V_MERGE tìm 1 CRITICAL (C01 cận lệch 1 slot, Claude xác nhận trong code) và 4 MAJOR. Decision run v4 dừng 12:57 trước khi đọc bất kỳ kết quả test nào (39/324 cell), giữ nguyên chưa đọc ở `aborted_decision_v4_main_carmap/` trên VM.
- H_SPLIT xong. Pilot v4 cho thấy 74% khoảng cách tới oracle ở CarMap chính là chọn cấu hình theo từng handover.
- L_FIX4 đang chạy (sửa C01, M01–M04, N02–N04, ghi đặc trưng radio tại hint). Snapshot `ladder_merge_done/`. Sau đó Claude kiểm, chạy decision run v5.

## Cập nhật 15:50, 09/12
- L_FIX4 xong 13:26. Claude thấy L5 bị tính chi phí pha theo Deepface (khoảng 190 MB) trong khi state chỉ 0,46 tới 5,4 MB, lỗi do brief của Claude. L_FIX4B sửa xong 13:49 (L5 chính dùng chi phí Cold hiệu chỉnh như các bậc khác, Deepface thành dòng độ nhạy). Pilot v5b W200 CarMap chính có baseline chọn trên train là L4 298,328/441, L5 291,617, oracle 309,787, cận 312,858. Claude kiểm code và manifest, ghi ở `CLAUDE_CHECKS.md`.
- Repo GitHub `vantai13/RAN-MEC` (public) đã push commit 87a353d theo yêu cầu tác giả. Cập nhật bằng `~/RAN-MEC/tools/sync.sh` rồi push.
- Decision run v5 chạy từ 15:45 trên VM (`gcp/run_decision_chain3.sh`, manifest 83c2b608). Panel `decision_v5_main_carmap` dự kiến khoảng 4,7 giờ, sau đó `decision_v5_sensitivity` khoảng 6,5 giờ, rồi VM tự poweroff (khoảng 03:00 tới 04:00 ngày 10/12). Log trên VM `gcp/runs/decision_v5_chain.log`. Waiter cục bộ bqd6y33qf chờ TERMINATED.
- Khi VM TERMINATED, làm theo thứ tự sau. Đổi về n2-custom-12-49152 và start. rsync `gcp/runs/decision_v5_*` và `decision_v5_chain.log` về `ladder/gcp/runs/` (không lấy thư mục aborted). So checksum hai phía và commit nếu có repo. Chạy Codex R_DECISION (brief đã sửa đường dẫn v5) và Claude kiểm. Viết báo cáo giai đoạn có nhãn hướng. Stop VM.

## Cập nhật 16:10, 09/12 (tác giả ủy quyền chọn và thử cả ba hướng)
- Claude khóa quan điểm và dự báo trước ở `methods/CLAUDE_VIEW_methods.md` (hash trong `logs/claude_view_methods.sha256`).
- Ba job Codex chạy từ 16:01, default tier, timeout 4 giờ, PID trong `logs/pids.txt`. Brief chung `briefs/M_COMMON.md`. M1_SELECT (bộ chọn cơ chế theo từng HO, nhân quả, thêm chế độ không tune theo cell), M2_FRUGAL (ngang frame với ít MB và blocking hơn), M3_HEDGE (bền khi hint sai, quét độ chính xác hint, vùng khó).
- Seed. Train 18000–18009 để tune, explore 58000–58019 cho mô phỏng mới, pilot 88100–88101 đọc từ raw. Cấm test 88000–88019 và xác nhận 98000–98039.
- VM thứ hai `dt4n-research-02` (n2-highcpu-32, clone từ snapshot `p3-vm1-snap-20261209`) cho M2 và M3, alias `dt4n-gcp2`. Quota CPUS_ALL_REGIONS hiện là 96. Sau khi xong phải xóa VM2, đĩa và snapshot, rồi đưa VM1 về n2-custom-12-49152 TERMINATED.
- Keep-awake Windows chạy lại 24 giờ (task b05m014lk).
- Khi panel main_carmap xong (khoảng 20:30), Claude lấy riêng bản ghi train vào `methods/data/train_main_v5/` cho M1 giai đoạn 2. Phương pháp được freeze trước khi Claude đọc kết quả test của R_DECISION.

## Cập nhật 17:05, 09/12 (tác giả yêu cầu dừng và ổn định lại bài toán)
- Codex hết credit lúc 16:37 (M2, M1B chết, M3 lỗi). Tác giả sau đó yêu cầu dừng mọi thứ chưa tốt và thiết kế lại bài toán theo cách các bài hệ thống làm.
- 16:46 dừng decision run v5 trên VM1 (main 33/324, PIPELINE_EXIT rc=143, chưa đọc outcome, dữ liệu dở để trên đĩa VM1). Dừng M2 và M3 trên VM2, chép phần đã chạy về `methods/*/vm2_partial/` (checksum khớp). Xóa VM2 và snapshot. VM1 về n2-custom-12-49152 TERMINATED.
- Việc mới ở `../2026-12-09_sys_rules/` (README.md): 3 agent độc lập đọc 5 bài (SMEC, QCON, Zipper, EdgeRIC, ARMA), rút quy luật, chấm bài toán hiện tại, đề xuất làm lại. Sau đó Claude tổng hợp, viết skill mới, đưa tác giả phương án thiết kế lại. Không chạy thí nghiệm mới tới khi bài toán được chốt.

## 09/12 18:00, TẠM DỪNG theo yêu cầu tác giả ("push code lên cho tôi và tạm dừng lại đi")
- Nghiên cứu ba agent về cách dựng bài toán hệ thống đã xong, xem `../2026-12-09_sys_rules/SYNTHESIS.md`. Bài toán B được ba agent coi là đã giải trong mô hình của nó. Cả ba xếp hạng 1 phương án A (handover theo nhóm, nhiều người dùng XR tranh link giữa site và GPU đích).
- Tác giả chọn mức venue thư và tạp chí IEEE (Networking Letters, Communications Letters, TMC, TNSM), không nhắm hội nghị hàng đầu.
- Đề xuất đang chờ tác giả duyệt: bước 1 tra tài liệu di trú nhiều người dùng khi handover, bước 2 đo GPU và chuyển state thật giữa hai VM trên GCP, bước 3 mô hình mức sự kiện nhiều người dùng với ngưỡng dừng 10% viết trước. Chưa có gì chạy.
- MOSE (TNSM 2025) §III-C ghi bộ lập lịch nhiều lượt di trú nằm ngoài phạm vi. MOSE và ReSync (TMC 2026) đều đánh giá bằng testbed nhỏ di trú container thật.
- Không có job nào chạy. VM1 n2-custom-12-49152 TERMINATED. Thư mục `aborted_decision_v4_main_carmap` và phần `decision_v5_*` dở dang trên đĩa VM1 vẫn không được mở.
