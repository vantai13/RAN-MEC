**Người thực hiện** Codex (job S3, theo brief do Claude soạn). Tác giả chưa đọc.

# Local search

Checked on 08/12/2026. Started with the Windows copy of Polverini et al. (S3-01) and its bibliography. `cmp -s` confirmed that the supplied G0 copy and the named Downloads copy are byte-identical. The Windows PDF is linked in TABLE.csv. An institutional PDF request later returned HTTP 403, so the verified local copy supplied the evidence.

| Local area checked in order | Screening and relevance |
|---|---|
| `/mnt/c/Papers/` and `00_DANH_MUC.csv` | 291 PDF paths including versions and duplicates. Index and filenames identify QACM, OpenTwin v2, fidelity-aware arbitration, confidence-aware triage, xTRUCE, Zalat's QoS-centric NDT, transport-slice what-if and TwinNet. Targeted PDF references and absolute paths are recorded in TABLE.csv (S3-05, 09–12, 17–18, 25). |
| `/mnt/c/Users/VAN TAI/Downloads/` | 239 PDF paths including `Digital Twin/`, `Tài liệu nghiên cứu/` and `_da_sap_xep_vao_Papers/`. Kept S3-01. Found a second copy of the reusable NDT candidate in the sorted archive and adjacent KPM-level and cell-sleep work under `Tài liệu nghiên cứu/O-RAN/`. A monitoring xApp is insufficient as a change verifier. |
| `/home/vantai/papers/r2/L2_edge` (25) and `L3_6g_dt` (18) | Kept Crescent (S3-03) for multi-step verification and SMEC (S3-22) for deadline-aware runtime as a comparator. The architecture/simulation entries supplied additional terminology. |
| `/home/vantai/papers/r2/ranmec` (36), `p3math/M2` (32), `p3math/M4` (38), `prior` (9), `sys5` (1) | TARMM and EdgeWarp are closest for mobility, pre-staging and end-to-end delay (S3-08, 19). EdgeWarp and SMEC copies were deduplicated across roots. Pallas and Zipper were neighboring execution mechanisms, and XR/3GPP references help set workloads but do not establish pre-actuation gate performance. |
| `/home/vantai/papers/r2/final_check/A` (22), `final_check/B` (18) | Kept Stress2Twin (replicas), SafeSliceTwin (latency-dependent admission), Jingubang (production WAN load what-if) and CrossCheck (input consistency comparator). Read targeted sections of the two-timescale O-RAN migration work as an adjacent optimization study of migration and handover penalties. NS+NDT, Parsimon, MimicNet and related modeling work were adjacent model sources. |
| `/home/vantai/papers/safe_te/AIRAN` (29) | Targeted title and first-page checks on AegisRAN, Interplay and Concordia. These help identify compute sharing or live resource allocation. The nearest RAN evidence for this survey was the work on planned control actions in TABLE.csv. |
| `/home/vantai/brainstorm_idea/r2/table/ALL_R2.csv` | 218 indexed records. Matched S3-01 (L02), S3-17 (L06), S3-09 (L24), S3-10 (L32), S3-22 (E25) and S3-03 (G29) by title/ID, then returned to PDFs for evidence. |

Counts in parentheses are file inventory counts. Local title screening and selective PDF reading are distinct. Older rows S3-21 and S3-25 provide direct archival comparisons for canary emulation and queue-aware what-if modeling.

Project context read-only. Paper 3 v07 sections `abstract.tex`, `introduction.tex`, `system.tex`, `method.tex` and rendered PDF. Slot-level context from `REPORT_part2.md`, `REPORT.md`, `PROBLEM_v2.md`, plus the M10 manifest, report and configuration entry points.
