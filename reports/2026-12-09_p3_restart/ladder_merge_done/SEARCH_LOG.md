# Nhật ký nguồn và seed

Ngày 09/12/2026. Doan Van Tai phụ trách nghiên cứu. Codex kiểm nguồn cho brief L_LADDER.

## Nguồn

Câu hỏi tra cứu là xác định bài nào dùng từng cơ chế làm đối chứng, khóa đúng timing và tham số nguồn, và tìm mức 10 Gb/s giữa MEC site cho sensitivity. Tái dùng REPORT.md và BASELINES.csv của D_codex. Tra cứu Google qua công cụ web theo DOI và các nhóm từ khóa về no migration, ReSync pre-copy, EdgeWarp used-by và link MEC 10 Gb/s. Đọc tiếp PDF hoặc HTML gốc ở những vị trí dưới.

| Nguồn | Mức đọc | Vị trí và thông tin giữ lại |
|---|---|---|
| EdgeWarp, ACM/IEEE SEC 2025, DOI 10.1145/3769102.3770610 | AI-T, PDF proceedings trong thư viện | §4.3–4.4, §6.2–6.5, Figs. 8/9/12/13, Tables 4/5. Accuracy, lead, profile, blocking và cơ chế hai pha. DOI web lỗi truy cập, bản local đọc trực tiếp. |
| MOSE, IEEE TNSM 2025, DOI 10.1109/TNSM.2025.3579051 | AI-T, PDF IEEE local | §II.A, §IV.A.3 Fig. 5, §V.B Tables I/II và §VI.A Table III. Nhánh MOSE-MD và Cold khi pre-copy không đạt target. Trang IEEE qua DOI yêu cầu JavaScript. |
| Clark et al., NSDI 2005 | AI-T, PDF local và trang USENIX | §2.1, §4. Định nghĩa pre-copy. |
| Li et al., IEEE Access 2019, DOI 10.1109/ACCESS.2019.2893571 | AI-T, PDF tác giả từ Chalmers | §III.A Scheme 1, §IV case study Figs. 5–7. Đối chứng no migration ở edge nguồn. |
| ShareOn, IEEE ANTS 2018, DOI 10.1109/ANTS.2018.8710163 | AI-T, PDF tác giả từ Rutgers | §IV.D Fig. 6 dùng baseline no migration. §V.B Table I có bandwidth mô phỏng 10–100 Gb/s. |
| Dynamic service migration in ultra-dense MEC, EURASIP JWCN 2020, DOI 10.1186/s13638-020-01805-2 | AI-T, HTML bản xuất bản | §5.1 đặt link giữa hai MEC server ở 10 Gb/s cho mô phỏng 49 BS. Dùng làm neo sensitivity. |
| CORMO-RAN, IEEE TMC 2026, DOI 10.1109/TMC.2026.3715058 | AI-T, bản IEEE local và PDF Chalmers | §IV triển khai MOSE cho SM-MR và SM-MD. §V so sánh với SDL. §IV phân biệt NIC 10 Gb/s với mức cấu hình 1/5 Gb/s. |
| ReSync, IEEE TMC 2026, DOI 10.1109/TMC.2026.3716750 | AI-T, PDF IEEE local và metadata IEEE | §V.C Fig. 15 dùng Cold và Pre-copy. §III.C–D, §IV và các profile §V còn cần trích vào spec L5. |
| HAPS through the Lens of Satellites and UAVs, arXiv 2608.16828v1 | AI-T, preprint HTML từ arXiv | Fig. 12 dùng code EdgeWarp đã sửa cho geometry NTN, nên ghi là dùng lại code. Đối chứng EdgeWarp riêng biệt vẫn *not confirmed in the sources checked*. |

Tổng 8 bài peer-reviewed và 1 preprint được giữ cho thang này. Các nguồn tiêu chuẩn và harness cũ nằm trong GRID.md. Tìm theo DOI, bài được dẫn lại và từ khóa đã đủ căn cứ triển khai L0–L4 trong brief. Trạng thái used-by ở L4/L5 giới hạn trong các nguồn đã kiểm.

[Danh sách cũ](../D_codex/BASELINES.csv) · [Báo cáo trước](../D_codex/REPORT.md) · [EdgeWarp](https://doi.org/10.1145/3769102.3770610) · [MOSE](https://doi.org/10.1109/TNSM.2025.3579051) · [Clark](https://www.usenix.org/conference/nsdi-05/live-migration-virtual-machines) · [Li 2019](https://research.chalmers.se/publication/509196/file/509196_Fulltext.pdf) · [ShareOn](https://winlab.rutgers.edu/~sumitm/documents/Sumit_container_migration.pdf) · [Link 10 Gb/s](https://doi.org/10.1186/s13638-020-01805-2) · [CORMO-RAN](https://doi.org/10.1109/TMC.2026.3715058) · [ReSync](https://doi.org/10.1109/TMC.2026.3716750) · [HAPS](https://arxiv.org/html/2608.16828v1)

## Audit seed

Dùng grep đệ quy trên reports với regex token 5 chữ số. Loại hai đường dẫn cấm, thư mục job và snapshot cùng lượt, .git và .venv. Quét token thô khớp 772 tệp chứa trường đo, hash, log hoặc văn bản kế hoạch. Phép kiểm cột seed trên các CSV/TSV có hit, phép tìm trường seed hoặc --seed và kiểm riêng JSON/CSV gzip giúp phân biệt số seed thực thi với các giá trị khác.

```bash
grep -rIlE --exclude=CLAUDE_VIEW.md --exclude-dir=D_gemini --exclude-dir=.git --exclude-dir=.venv --exclude-dir=ladder --exclude-dir=ladder_run0_snapshot '(^|[^[:digit:]])88[01][[:digit:]]{2}([^[:digit:]]|$)' /home/vantai/brainstorm_idea/r2/reports
```

Kết quả literal có ghi 88000–88009 tại NEXT_PLAN.md dòng 6 và 21 của loop trước. Đó là dải test dự kiến. Kiểm 695 tệp CSV/TSV có token thô, trong đó 34 tệp có cột seed và 0 dòng khớp cột đó. Quét trường seed hoặc --seed trên văn bản có 0 kết quả. Kiểm gzip có 0 kết quả dạng trường seed. Các log cũ có số mẫu, hash và số đo rơi trong dải. Audit không xác nhận được mệnh đề dải hoàn toàn vắng mặt trong tệp trước. Pilot dùng 88100–88101. Cấu hình giữ nguyên 88000–88019 theo brief để Claude đối chiếu trước full run. Lượt này chưa thực thi bất kỳ seed test nào.

[Audit kế thừa](pilot/seed_audit.txt) · [Tệp khớp grep](pilot/seed_grep_recheck_files.txt) · [Audit cột seed](pilot/seed_tabular_recheck.txt) · [Audit trường seed](pilot/seed_execution_recheck.txt) · [Audit gzip](pilot/seed_compressed_recheck.txt) · [Dòng đặt trước](pilot/seed_reservation_recheck.txt) · [Kế hoạch cũ](../../2026-12-08_p3_loop/NEXT_PLAN.md#L6)
