# Codebook for the survey table (11/12/2026)

From Claude for Doan Van Tai. Every lane codes papers with these columns, so the tables merge into one and gaps can be read from empty or sparse cells. Use only the allowed values. Multi-select cells use `;` between values. Write `nr` (not reported) when the paper does not say, and `na` when the column does not apply. Every non-trivial value carries its locator (section, page, table, figure, equation) in the `evidence` column, keyed by column ID, for example `C3: §4.2 p5; C7: §6.1 p9`.

## Identity (all rows)
| Column | Content |
|---|---|
| `id` | lane prefix + number (S1-001, S2-001, S3-001) |
| `title`, `first_author`, `year` | from the official record |
| `venue`, `venue_type` | `journal`, `conference`, `workshop`, `preprint`, `survey`, `standard`, `dataset`, `tool` |
| `peer_reviewed` | `yes`, `no` |
| `doi`, `arxiv`, `url` | checked at the official source (publisher, dblp, arXiv, Crossref) |
| `version_read` | for example "NSDI '26 proceedings", "arXiv v3" |
| `reading_level` | `metadata`, `AI-A`, `AI-T` (give the sections read), `AI-F` |
| `pdf_path` | local path outside Git, or `paywalled`, or `none` |
| `strand` | the lane's sub-strand label (each lane defines its own list in its brief) |

## Core columns (code for every paper that addresses the core problem or a part of it; otherwise `na`)
The **core problem**: devices (cameras, phones, headsets, vehicles, robots) send video, frames or features over a **wireless uplink** to **shared edge compute** (GPU or accelerator), which runs vision or multimodal models with a **latency or deadline** requirement and a **quality** target (accuracy, QoE). The system decides something about the stream, the network or the compute.

| ID | Column | Allowed values |
|---|---|---|
| C1 | application | `det-seg-track` (detection, segmentation, tracking analytics), `AR-XR`, `VLM-LLM-video` (video question answering, captioning, streaming multimodal LLM), `remote-render-gaming`, `teleop-vehicle`, `generic-DNN`, `other:<text>` |
| C2 | where inference runs | `edge`, `split` (device + edge), `edge-cloud`, `multi-edge`, `device-or-edge` (offload decision) |
| C3 | decisions (multi) | `config` (resolution, frame rate, bitrate, quality), `model-select` (model or variant), `frame-filter` (skip, select, region crop), `split-point`, `offload-target`, `UL-radio-sched` (RB or slot allocation, priority in the RAN), `bandwidth-share` (rate shares outside the RAN scheduler), `GPU-sched` (order, priority, preemption, deadline), `batching`, `GPU-partition` (MPS, MIG, spatial share), `placement-replica`, `admission-drop`, `migration-handover`, `energy-power`, `other:<text>` |
| C4 | resources modelled jointly (multi) | `UL-radio`, `DL-radio`, `edge-GPU`, `edge-CPU`, `backhaul`, `device-compute`, `device-energy`, `memory-KV` |
| C5 | users or streams | `single`, `multi-small` (2–10), `multi-large` (>10), `nr` |
| C6 | coupling between users that the system models | `none`, `compute-only`, `radio-only`, `radio-and-compute` |
| C7 | radio model | `none` (fixed bandwidth), `avg-rate` (Shannon or average rate), `trace` (throughput or capacity traces), `slot-sim` (slot or TTI simulator, ns-3, Simu5G), `real-RAN` (srsRAN, OAI, commercial cell) |
| C8 | compute model | `const` (fixed time per task), `profiled` (measured distribution or table), `real-GPU`, `batch-model` (explicit batching latency model) |
| C9 | latency objective | `mean`, `tail`, `deadline-miss` (SLO share), `none` |
| C10 | quality metric | `accuracy` (mAP, F1, IoU against a reference), `QoE`, `proxy` (bitrate, resolution), `task-success`, `none` |
| C11 | dynamics handled (multi) | `static`, `load-change`, `channel-fast` (sub-second capacity variation), `content-drift`, `mobility-handover`, `bursty-arrivals`, `none-reported` |
| C12 | decision time scale | `per-frame-or-slot`, `per-segment` (≈ 0.1–10 s), `per-minute+`, `offline` |
| C13 | method class (multi) | `rule`, `optimization` (convex, MILP, Lyapunov, approximation), `DRL`, `bandit-online`, `supervised-predictor`, `control-theory`, `game-market`, `LLM-based`, `DT-based`, `search-profiling` |
| C14 | evaluation | `analysis-sim`, `trace-emulation`, `testbed`, `deployment` (multi allowed) |
| C15 | simple baselines included (multi) | `static-config`, `fifo-or-fair-share`, `EDF-or-deadline-drop`, `greedy-heuristic`, `none` — plus the list of named baselines in `baselines_named` |
| C16 | oracle or upper bound reported | `yes`, `no` |
| C17 | code or data released | `yes` (give the link), `no`, `nr` |

Text columns for core papers (short, with locators):
- `gain_regime`: under which conditions the reported gain is large (for example "GPU load > 0.8", "bandwidth < 4 Mbps", "content changes fast"), and the gain size against the strongest baseline, with locator.
- `no_gain_regime`: where the paper reports the gain vanishing or small, or `nr`.
- `limitations_stated`: the paper's own stated limitations or future work, with locator.
- `assumptions_observed`: assumptions you see that the paper does not list as limitations (for example "fixed per-user bandwidth", "single cell", "no RAN scheduler", "constant inference time"). Mark these as AI observations.
- `replaces_adds`: which earlier system or baseline it replaces, and what it adds over it (one line).

## Integration columns (code for every row; `none` when absent)
| ID | Column | Allowed values |
|---|---|---|
| I1 | digital twin role | `none`, `what-if-predictor`, `config-validation`, `training-env`, `state-mirror`, `vision-only` |
| I2 | 6G or RAN integration | `none`, `AI-RAN-GPU-share` (GPU shared by RAN processing and AI), `O-RAN-xApp-rApp`, `3GPP-feature` (PDU set, PSDB, L4S, XR enhancements, AI/ML for NG-RAN), `ISAC`, `semantic-or-goal-comm`, `NTN-or-other` |
| I3 | LLM or VLM role | `none`, `workload` (the served model), `controller-agent`, `config-or-code-generator`, `predictor`, `vision-only` |
| I4 | RL role | `none`, `DRL-online`, `offline-RL`, `multi-agent`, `meta-transfer`, `safe-constrained` |
| I5 | world-model role | `none`, `learned-env-model-planning`, `model-based-RL`, `predictive-video-or-state`, `vision-only` |
| I6 | maturity of the integration claim | `measured-system` (real prototype with measured gain), `simulation`, `vision-position` (no measured result) |

## Coding discipline
- Code from the paper, not from memory or a summary. If only the abstract was read, code only what the abstract states and set the rest to `nr`.
- One row per work: merge the preprint and the published version and record which was read.
- No adjectives about novelty. Never write "novel" or "first".
