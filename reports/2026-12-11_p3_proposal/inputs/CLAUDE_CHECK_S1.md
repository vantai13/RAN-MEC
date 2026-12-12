# Claude spot-check of S1 claims against the PDFs (11/12/2026, 21:10)

Separate from R15. These are the three S1 claims that most shape the gap picture. PDFs from `~/papers/r2/p3survey/S1/pdfs/`; text extracted with `pdftotext -layout`, and pages located per page.

| Claim in S1 | PDF evidence | Label |
|---|---|---|
| ARMA (MobiSys '25) leaves extending its latency model to VLMs as future work | ARMA §9.1 "Generality to VLM-based video analytics", PDF p.12. It models VLM latency as video encoder + TTFT + N_words × TPOT (TPOT 38 ms for Video-LLaMA-7B on an RTX A6000) and writes: "We leave ARMA's latency model extension for VLMs as future work." | MATCH |
| Pendulum (INFOCOM '26) names VLMs as an extension | Pendulum §VIII, PDF p.9: "Generality to Video Language Models (VLMs). While Pendulum focuses on CNN-based video analytics pipelines, its core insight — the compensatory tradeoff between network and compute resources — also appears in VLM-based pipelines". Fig. 24 shows a demand curve for a Qwen3 vision-language model. So Pendulum already shows a VLM demand curve; it has no VLM evaluation. | MATCH, with that nuance |
| Pendulum assumes fixed DNN latency on a dedicated GPU | Same page, p.9: resource contention from background tasks "may cause inference latency fluctuation … We leave precise inference latency modeling and control in such scenarios to future work." | MATCH |
| SMEC (NSDI '26) has no task-quality metric (C10 = none) | Every "accuracy" in the SMEC PDF refers to estimation accuracy: request start time (§7.6.1, Fig. 19) and network or processing latency (§7.6.2, Fig. 20). Its outcome metric is SLO satisfaction. | MATCH |

**Consequence for the synthesis (AI reading, to be confirmed after R15):** the two closest radio-and-compute systems (ARMA, Pendulum) both name VLM workloads and inference-latency variation under GPU contention as open. The strongest RAN–edge system (SMEC) measures deadlines but not task quality. This lines up with the empty cell "VLM × radio-and-compute coupling" in S1 §6.

## S2 (added 21:17)
| Claim in S2 | PDF evidence | Label |
|---|---|---|
| Beaver keeps UL L1 p99.9 at 1.467 and 1.426 ms under a 1.5 ms deadline while retaining 74% and 73% of Llama-3.3-70B throughput on two load traces | `~/papers/r2/p3survey/S2/pdfs/Beaver.pdf` (arXiv 2610.02522), evaluation text: "keeps p99.9 latency at 1.467 and 1.426 ms, respectively, with miss rates below 0.1%, while retaining 74% and 73% of the …"; abstract: "retaining 74% of Llama-3.3-70B serving throughput" | MATCH |

Side note on G6: Gemini wrote that Beaver had "zero observed trace misses". The paper says miss rates are below 0.1%, so G6 overstated this.
