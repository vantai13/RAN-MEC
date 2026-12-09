**Người thực hiện** Codex (job V_MERGE, review độc lập theo brief do Claude soạn). Tác giả chưa đọc.

# Báo cáo kiểm tra độc lập hướng B

## A. Phạm vi và kết quả chính

Review ghi nhận **1 CRITICAL, 4 MAJOR và 4 MINOR**. Lỗi nghiêm trọng nằm ở clock deadline của cận solo. Bộ chấm M10 chấp nhận phục vụ trong slot deadline. Hai phép tính cận loại slot đó. Ca tổng hợp cho điểm thật 1/1 nhưng cận trả 0/1 và assertion của `score` dừng. Cùng lỗi có thể khiến lịch generic bị tỉa trước khi được chấm, nên mã thoát 0 của pipeline chưa đủ để chấp nhận các chứng chỉ exact. [Bảng phát hiện](FINDINGS.md) · [Cận và tìm kiếm](../ladder/code/p3m/ladder_oracle.py#L18)

Kiểm tra theo brief trên bản merged có SHA-256 của tệp manifest mã là `5877d0ac970184d1604817e7788e6f66818b244b74f03aae57fb9152d2701d99`. Báo cáo bàn giao ghi main đã được mở và chain 2 chờ main hoàn tất rồi mới chạy sensitivity. Trạng thái thực tế trên VM, kết quả của seed 88000 đến 88019 và số cell đã hoàn tất chưa được kiểm trong review này. Kiểm tra cục bộ dùng đọc mã, dữ liệu pilot đã lưu và các ca nhỏ. Thay đổi mã dùng để đối chứng chỉ nằm trong tiến trình thử. [Brief](../briefs/V_MERGE.md) · [Manifest mã](../ladder/gcp/code.sha256) · [Bàn giao](../RESUME.md#L19) · [Chain 2](../ladder/gcp/run_decision_chain2.sh)

## B. Kiểm chứng

Các lệnh chạy từ thư mục review. Ba lệnh `sha256sum -c` lần lượt chạy trong `ladder`, `ladder/pilot_v4` và `2026-12-08_p3_math`.

```bash
sha256sum ../ladder/gcp/code.sha256
sha256sum -c --quiet gcp/code.sha256
sha256sum -c results.sha256
sha256sum -c /home/vantai/brainstorm_idea/r2/reports/2026-12-09_p3_restart/ladder/gcp/m10_params.sha256
for p in ../ladder/gcp/*.sh; do bash -n "$p" || exit; done

ladder_review_m10=/home/vantai/brainstorm_idea/r2/reports/2026-12-08_p3_math
R1A_M10_INPUTS="$ladder_review_m10" PYTHONPATH=../ladder/code \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  "$ladder_review_m10/M10_v23/.venv/bin/python3" -B -m pytest -q -p no:cacheprovider \
  ../ladder/tests/test_resync_slot.py ../ladder/tests/test_ladder.py \
  -k 'two_separate_breaks or resync_input_uses_slots or wrong_hint or tracks_early_rlf or sourced_region or panel_mismatch or edgewarp_branches'
```

| Kiểm tra | Kết quả |
|---|---|
| SHA-256 | PASS 71/71 mục manifest mã, 18/18 artifact pilot và tham số `M2_params/params.yaml` |
| Cú pháp | PASS 58/58 tệp trong `code/p3m`, `code/runs` và `tests` qua `python3 -B -`, `ast.parse(feature_version=(3, 10))` và `compile`. PASS 3/3 script Bash |
| Pytest có chọn ca | PASS 12/12 trong 2,56 giây theo pytest. Lần đầu dùng Python mặc định dừng ở bước import vì thiếu PyYAML. Python của M10 chạy được cùng mã |
| Đọc gzip bằng `python3 -B -` | 7 cell, mỗi cell có seed train 18000 đến 18009 và hai seed pilot 88100, 88101. Tự xếp hạng lại khớp 77/77 lựa chọn đã lưu, gồm hai dòng REF phân nhóm mỗi cell |
| Đọc hai nhánh trước HO | Khớp 2.016/2.016 cặp cho mỗi arm L4, REF và L5 về mốc HO, hint, khoảng freeze sớm nếu có, byte state và byte input trước HO trong raw. Sai số đối chiếu volume dưới 10⁻⁷ MB |
| Phản ví dụ C01 | Tái hiện trong 0,525 CPU-s với Python M10 và slot engine. `score` trả đúng assertion dự kiến của phép thử |
| Phản ví dụ miền oracle | Ca hai frame giữ kết quả copy 1/2 và mở rộng 2/2 khi thử lại với cận dùng slot deadline, trong 1,010 CPU-s |
| Chẩn đoán hướng payload | 6/25 dòng pilot oracle copy có commit sớm chứa trường hợp đổi site nhận trước khi tính thêm RLC FIFO. Tạm ngăn payload đổi site vào B giữ nguyên điểm protected ở 6/6 dòng. Lượt đọc và kiểm bằng slot engine mất 9,556 CPU-s |

Trong các thử nghiệm slot bằng heredoc, biến môi trường và Python giống lệnh pytest. Ca C01 dùng mô hình CarMap 2,30 MB tại link 10 Gb/s, seed khởi tạo pilot 88100, HO cố định tại 500, không interruption và không RLF. Trace tổng hợp dùng MCS 20, không hàng đợi đối thủ, một frame 100 byte release 480 và deadline 482, base path nguồn 2 slot. Cả hai cửa sổ chứa frame này. Gọi `copy_plan` với start 300 và commit 530, rồi so `slot_met`, `solo_met`, `latest_ingress` và `slot_bounds` trên cùng lịch. Ca hai frame giữ HO 500 nhưng dùng base path 0, X 10 ms, release 496 và 504, deadline 498 và 507. Giới hạn yêu cầu HO về cùng slot 500 cho mọi arm. Cả hai cửa sổ chứa hai frame 100 byte. Ở lượt đối chứng, chỉ nâng biên loại trừ của prefix lên `deadline + 1` trong tiến trình thử. [Cách gọi slot engine](../ladder/code/p3m/coupling.py#L154) · [Tìm kiếm và mở rộng](../ladder/code/p3m/ladder_oracle.py#L82)

## C. Oracle, công bằng và leakage

**Oracle.** Trong một lượt hoàn thành, điểm copy khả thi bao phủ đủ 168 plan copy vì dùng cực đại của chúng làm incumbent. Oracle mở rộng lấy cực đại thêm với 24 plan L5, nên bao phủ đủ 192 ứng viên trong miền xếp hạng. L5 có thể vượt cả điểm copy và cận copy, như ca 2/2 so với 1/2 ở trên. L5-coord và probe byte input 0,5×, 2× nằm ngoài cả hai miền. Cận và cờ exact cho lưới generic cần xử lý C01. Hai oracle tối đa số protected frame theo từng nhánh và W với thông tin biết trước. Rival chỉ tham gia một số tie-break, nên chứng chỉ có phạm vi số protected frame. [Miền action](../ladder/ARMS.md#L51) · [Oracle copy](../ladder/code/p3m/ladder_oracle.py#L82) · [Oracle mở rộng](../ladder/code/p3m/ladder_oracle.py#L135)

Quét raw pilot cho thấy 0/9.408 vi phạm dominance trong miền copy và 0/10.752 trong miền mở rộng. Kiểm ngoài miền trên pilot cũng có 0/1.344 L5 vượt điểm copy, 0/1.344 L5-coord và 0/112 probe vượt điểm khả thi của mỗi oracle. Mỗi hàng oracle lưu `feasible ≤ upper ≤ offered`, với 44/56 cờ exact cho mỗi oracle. Các đối chiếu raw này xác nhận quan hệ giữa những điểm đã lưu. Chứng minh cận trên cho những lịch bị tỉa cần clock nhất quán theo C01. [Raw pilot v4](../ladder/pilot_v4/replay/raw/) · [Log recount đã lưu](../ladder/pilot_v4/recount.log)

| W200 pilot, frame đạt kỳ vọng trên frame offered | CarMap chính, 6 HO | Sensitivity, 8 HO |
|---|---:|---:|
| L4 đã tune | 298,328/441 | 479,956/602 |
| L5 đã tune | 291,053/441 | 494,100/602 |
| Best published hồi cứu | 302,083/441 | 503,384/602 |
| Oracle mở rộng khả thi đã lưu | 309,787/441 | 515,716/602 |
| Cận mở rộng đã lưu, chờ kiểm theo C01 | 309,858/441 | 530/602 |

Các giá trị trên đến từ pilot 7 cell và hai seed, tính theo trọng số hint của mỗi cell. Chúng mô tả tập đã quan sát. Sensitivity gồm profile EMP và SimApp có giới hạn hiệu chuẩn. CarMap đạt 6/6 ô Table 4 sau fit, EMP đạt 1/6 ô Table 5 và SimApp đạt 0/3 đối chiếu tỷ số Fig. 13 trong biên 10%. So sánh theo cell dùng cùng release, deadline, radio trace và rival. Các cell có dùng lại seed nên số HO cộng dồn chưa cho số quan sát độc lập hay khoảng tin cậy. [Aggregate pilot](../ladder/pilot_v4/aggregate.csv) · [Hiệu chuẩn](../ladder/CALIBRATION.md#L23)

**Công bằng.** Từng arm chính nhận 24 mục khai báo và cùng luật tune theo protected W200 kỳ vọng, rival kỳ vọng, rồi thứ tự lưới. Lưới radio hiệu dụng và chi phí theo vòng khác nhau như M03 và M04. L1 cùng L1-ew ghép đúng radio đã chọn cho L4. Cặp đối chiếu L4 với L1-ew trong nhánh đúng giữ cùng BlockingSync và radio, nên tách được bước background trong mô hình này. L5 và L4 có cùng lead danh định đối với HO của mỗi cấu hình. L0 tới L3 không dùng hint theo chức năng của các arm. [Lưới](../ladder/code/p3m/ladder.py#L28) · [Rank](../ladder/code/runs/ladder.py#L112) · [Đối chứng cùng radio](../ladder/code/runs/ladder.py#L284)

**Hai break và link.** Cache departures gồm commit, cuối break và checkpoint sớm. Hai khoảng nửa mở được hợp khi chạm hoặc chồng. Frame còn trong catch-up có thể bị giữ lần nữa, với deadline theo release gốc. Shared ingress và remote byte gọi chung `path_inputs`. Ingress legacy cũng truyền `early_freeze`. Khóa memo còn giữ state transfers và input spans trong nhánh shared. Các phép vector hóa gọi `edge_departures` với hai mốc chỉ dựng lịch copy generic một break, nằm ngoài đường chạy L5. [Departures và ingress](../ladder/code/p3m/mobility.py#L358) · [Remote byte](../ladder/code/p3m/ladder.py#L264) · [Khóa scorer](../ladder/code/p3m/coupling.py#L259) · [Cận lịch copy](../ladder/code/p3m/ladder_oracle.py#L35)

Shared link thực thi đúng thứ tự state gồm archive, ReSync input FIFO, RLC FIFO, remote payload. M10 lấy lượng RLC FIFO sau phần chạy trước HO rồi tính lại link cho phần sau HO. L5 nhánh sai dùng cùng checkpoint và gửi speculative trước HO, cắt ở HO, ghi byte archive và input đã gửi, rồi dùng Cold. Nếu checkpoint chưa xong, truyền Cold và cuối break được dời cùng lượng chờ. Raw byte tổng tính archive, input và phần lãng phí đúng một lần. M02 liên quan site nhận payload qua ranh HO. N03 liên quan tên cột phân rã byte. [Thứ tự link](../ladder/code/p3m/ladder_link.py#L48) · [FIFO tại HO](../ladder/code/p3m/coupling.py#L193) · [Fallback](../ladder/code/p3m/resync_slot.py#L191) · [Test fallback](../ladder/tests/test_resync_slot.py#L43)

**Leakage.** Runner lấy 10 seed train, ghi dòng cấu hình đã chọn, sau đó mới tạo episode pilot hoặc test. Trong runner đã khóa, seed test không đi vào tune của từng arm, lựa chọn panel hoặc lưới plan. Cả hai nhánh dùng chung radio và input của một seed. Đường chạy trước HO của L4, REF và L5 duy trì cùng lịch đầu vào và cùng khối lượng gửi speculative theo nhánh. Oracle được phép biết đích thật và nhánh trước HO theo đặc tả. Khoảng lead dùng HO nhìn trước là vấn đề thông tin riêng tại M01. Các dòng chọn arm, knob hoặc plan hồi cứu được phép đọc điểm test như N02. Audit seed có sẵn phân biệt dải từng được ghi trong kế hoạch cũ với dấu vết thực thi. Lịch sử ngoài artifact đã lưu chưa kiểm chứng. [Seed](../ladder/code/p3m/ladder.py#L34) · [Trình tự tune và test](../ladder/code/runs/ladder.py#L241) · [Chọn hồi cứu](../ladder/code/runs/ladder.py#L271) · [Audit seed trước đây](../ladder/SEARCH_LOG.md#L25)

## D. Rà lại từng phát hiện của V_LADDER

| Mã cũ | Kết quả và bằng chứng hiện tại |
|---|---|
| C01 | Đã đóng witness cũ theo pilot. SimApp 100%, seed 88100, cả hai nhánh lưu 66/71 W100 và 75/80 W200, cao hơn lịch cũ 63/71 và 72/80. Lưới xét từng slot cùng cận tách riêng. Phát hiện C01 mới chỉ ra lỗi clock trong phép chứng nhận. [Raw SimApp](../ladder/pilot_v4/replay/raw/main_sim100_uma_v3_f90_d15_x10_b1_h100_misc.jsonl.gz) · [Test hồi quy lịch cũ](../ladder/tests/test_ladder.py#L160) |
| M01 | Đã cân 24 mục và thống nhất luật tune. TTT 64 và 80 ms vẫn trùng hành vi trên nhịp mẫu 20 ms. REF timer bỏ offset. M04 định lượng phần còn lại. [Lưới](../ladder/code/p3m/ladder.py#L28) · [A3](../ladder/code/p3m/mobility.py#L110) |
| M02 | Đã thêm L1-ew và hai cặp phản ứng cùng radio L4, đủ để tách copy path khỏi bước background trong nhánh đúng của mô hình. [Khai báo L1-ew](../ladder/code/p3m/ladder.py#L227) · [Ghép radio](../ladder/code/runs/ladder.py#L284) |
| M03 | Đã nối state, RLC FIFO và payload vào shared link, cùng ReSync input FIFO trong bản merge. M02 mô tả lỗi còn lại ở site nhận. [Link](../ladder/code/p3m/ladder_link.py#L48) · [Hai lần tính FIFO](../ladder/code/p3m/coupling.py#L193) |
| M04 | Đã dùng hai phản thực trên từng seed và trọng số theo lớp. Raw 7 cell đều có hai nhánh. Nhánh đúng nhưng đến trễ của nguồn vẫn được gộp vào phần bù. [Runner](../ladder/code/runs/ladder.py#L130) · [Giả định hai nhánh](../ladder/ARMS.md#L48) |
| M05 | Đã bỏ mốc HO danh định và ghi lead theo HO thực của từng arm. Phép sửa căn đúng lead cơ học, còn timestamp nhìn trước như M01. [Hàm hint](../ladder/code/p3m/ladder.py#L132) · [Test RLF](../ladder/tests/test_resync_slot.py#L95) |
| M06 | Đã có REF-timer từ anchor và báo cạnh REF-A3. Đây là ablation của S_WAIT_P với lưới khác và sửa mốc biết nhánh. Lưới S_WAIT_P cũ còn có wait 120 và 240 ms cùng ba ngưỡng residual. [Timer mới](../ladder/code/p3m/ladder.py#L214) · [Lưới S_WAIT_P cũ](../ladder/code/p3m/readiness.py#L41) |
| M07 | Đã tính fixed overhead từng vòng L3, log số vòng, residual, thời lượng và target. Overhead là giả định và phạm vi vẫn là MOSE-MD aggregate. M03 ghi bất đối xứng chi phí còn lại giữa arm. [L3](../ladder/code/p3m/ladder.py#L229) · [Telemetry](../ladder/code/runs/ladder.py#L101) |
| N01 | Đã mô tả L2 là reactive giản lược và nêu heuristic đầy đủ của nguồn nằm ngoài lưới. [Đặc tả L2](../ladder/ARMS.md#L14) |
| N02 | Đã sửa locator Cold về MOSE §III và MOSE-MD về §IV.C.3 Fig. 5. Thời gian Cold của ladder vẫn từ EdgeWarp theo họ. [Đặc tả](../ladder/ARMS.md#L12) · [Bản văn MOSE §III](../ladder/pilot/mose.txt#L179) · [Fig. 5](../ladder/pilot/mose.txt#L325) |
| N03 | Đã ghi mẫu số HO có di trú và tính blocking có điều kiện trên tập đó. Có dữ liệu từng HO và hai cột freeze riêng. [Mẫu số](../ladder/code/runs/ladder.py#L203) · [Chi tiết HO](../ladder/pilot_v4/replay/episode_blocking.csv) |
| N04 | Guard kiểm lại profile, speed, lớp hint, rivals, interruption và trục riêng của panel. Test xác nhận 324 main và 461 sensitivity, rời nhau và hợp đủ 785 cell. [Guard](../ladder/code/p3m/ladder.py#L79) · [Test hai panel](../ladder/tests/test_ladder.py#L242) |

## E. Kết luận và tệp

**Chưa dùng chứng chỉ headroom hiện tại để chốt hướng B.** Trước khi dùng kết quả decision, cần biết panel nào có đủ raw, sửa clock cận cho đúng slot deadline và kiểm lại hai oracle. Các điểm của ứng viên đã replay thành công vẫn dùng được cho so sánh trong mô hình hiện tại. Lỗi C01 cần tìm lại lịch generic có thể vượt incumbent. M01, M02 và M03 cần replay phần liên quan nếu đổi predictor, routing hoặc tài nguyên. M04, N02, N03 và N04 có phần chấm lại được từ raw hiện có. [Chi tiết xử lý theo từng mục](FINDINGS.md)

- Hai tệp đầu ra của review là [FINDINGS.md](FINDINGS.md) và [REPORT.md](REPORT.md).
- Mã được kiểm ở [runner](../ladder/code/runs/ladder.py), [oracle](../ladder/code/p3m/ladder_oracle.py), [scorer](../ladder/code/p3m/coupling.py), [shared link](../ladder/code/p3m/ladder_link.py) và [L5](../ladder/code/p3m/resync_slot.py).
- Cấu hình và dữ liệu có sẵn ở [run plan](../ladder/RUN_PLAN.md), [manifest pilot](../ladder/pilot_v4/replay/grid.csv), [raw gzip](../ladder/pilot_v4/replay/raw/) và [aggregate CSV](../ladder/pilot_v4/aggregate.csv). Log pilot có sẵn ở [pipeline.log](../ladder/pilot_v4/pipeline.log) và [recount.log](../ladder/pilot_v4/recount.log).
- Review này ghi kết quả phép thử trong hai báo cáo Markdown. Không tạo log, CSV, JSON hoặc biểu đồ riêng.
