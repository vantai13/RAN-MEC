**Người thực hiện** Codex (job S1, theo brief do Claude soạn). Tác giả chưa đọc.

# Local pass

Windows first: scanned filenames recursively under `/mnt/c/Papers/` and `/mnt/c/Users/VAN TAI/Downloads/`, including subfolders where present, and matched migration/continuity terms in `/mnt/c/Papers/00_DANH_MUC.csv`. The named Windows matches RQ_TCP_Cutover (internal project material), O-RAN xApp coordination (radio policy, no named edge-state move) and a reinforcement-learning lab (keyword collision). No external direct S1 paper was identified in that pass. The SDN digital-twin system paper in COMMON was checked as a format example and excluded from S1's research corpus.

WSL next: screened named collections `L2_edge`, `L3_6g_dt`, `ranmec`, `p3math/M2`, `p3math/M4`, `final_check/A`, `final_check/B`, `prior`, `sys5` and `safe_te/AIRAN`. Searched titles/metadata in `/home/vantai/brainstorm_idea/r2/table/ALL_R2.csv` (218 data rows, a pre-existing survey). In this prior table E19, E20 and E33 are migration or replica-planning leads. Generic LLM serving and digital-twin replica management were screened for scope.

## Local evidence retained

The paths in TABLE.csv point to the exact copies read or to the published replacement when acquired. Existing source PDFs were opened with `pdftotext -layout`. Official metadata links and reading locators are in TABLE.md.

| Local source | Reason to retain |
|---|---|
| `L2_edge/2023_Chanikaphon_UMS_arXiv.pdf` (S1-01) | Real YOLOv3-tiny migration and container-, process- and orchestrator-level choices with different privilege and restore costs. Seed for forward citations. |
| `final_check/A/modems-jsac23.pdf` (S1-02) | Changes migration site/time and accounts for mobility and compute budgets. |
| `final_check/A/he-tmc24.pdf` (S1-07) | SDN scheduling under shared migration bandwidth and pre-copy downtime constraints. |
| `sys5/edgewarp-arxiv2412.10927.pdf`, also `prior/handover/2412.10927.pdf` (S1-08) | Same work as SEC 2025. Full proceedings version from the author website replaces the 2024 preprint for claims. |
| `final_check/A/cloudskin-icnp25.pdf` (S1-11) | Forecast trigger for Kubernetes video analysis. Its SLA-minute metric is aggregate. |
| `final_check/A/network-criu26.pdf` (S1-13) | Measures TCP, HTTP and established stream progress separately. |
| `L2_edge/2026_Pashaeehir_KubeDSM_ClusterComputing.pdf` (S1-14) | Live pod-relocation architecture and load-driven scheduling. Read arXiv v2, classify under final 2026 journal metadata. |
| `L2_edge/2026_Zhang_SMEC_NSDI.pdf` (S1-16) | Deadline-aware RAN–edge scheduler with srsRAN and an explicit mobility limitation. It is a normal-operation comparator. |
| `p3math/M2/migration_industrial.pdf` (S1-18) | Measures process interruption separately from total migration. Industrial boundary case. |
| `prior/handover/2604.24501.pdf` (S1-19) | Real srsRAN handover control and observed freeze/latency. It is a radio-side comparator. |
| `final_check/A/pyrocumulus-nsdi26.pdf` (S1-23) | Modern live VM transfer under contention, with hardware/CPU comparators. Its cloud I/O metric remains separate from MEC frame interruption. |

## Other targeted local checks

- `L2_edge/2024_Zhang_DigitalTwinReplica_TMC.pdf`, §§III–VI. Mobility-aware replica placement and assignment. Excluded because its primary result is placement/service latency without a migration-time application progress or deadline experiment.
- `L2_edge/2026_Yeregui_MultiUserXR_TMC.pdf`, §§IV–V, and `2024_Yeregui_EdgeRendering_BMSB.pdf`, setup and E2E evaluation. XR orchestration and rendering timing references. Excluded because the evaluated boundary does not establish live migration of application state.
- `L2_edge/2024_Luo_EdgeCooper_JSAC.pdf`, abstract; `2024_Santos_MicroserviceMultiClusters_NOMS.pdf`, first page; `2023_Baresi_NEPTUNEPlus_ICSOC.pdf`, first page. Perception, deployment or function allocation context. Excluded for mechanism mismatch.
- `L2_edge/2023_Simion_SeamlessServerless_UCC.pdf`, first page, and `2025_Rosmaninho_CriticalServices_TSC.pdf`, abstract. Continuum deployment/traffic context. Neither first-page screening record supplied a comparable stateful session interruption.
- `final_check/A/modems-infocom.pdf` is the conference precursor to S1-02. `cloudnet-ton15.pdf` is an older WAN VM reference, outside recent counts. `pdma-spe.pdf` sketches a probabilistic service migration policy whose scope overlaps the retained migration planners. `final_check/B` primarily supplies model-verification/network background.
- `prior/handover/2608.16477.pdf` (Pallas), §§3–6. Proactive KV-cache copy with source decoding and mobility prediction, using SNOB-5G and LLM workloads. Excluded from the core because its service continuity unit is token generation, without rendering/analytics or comparable frames.
- `ranmec/datasets/sources/cloud_gaming.pdf`, `p3math/M4/cloudgaming.pdf` and `p3math/M2/cloudgaming.pdf` are workload references. No extra migration evidence row was created from repeated workload copies. The public VR2-5 trace and M4 input provenance support the candidate encoder calculation in TREND.md.
- Paper 3 v07 abstract, Introduction, Cutover Controller and Deadline Certification sections, v07 PDF, and the P3 math REPORT, REPORT_part2, PROBLEM_v2 and M10_v23 code/reports were used for comparison. They do not enter the survey denominator.
