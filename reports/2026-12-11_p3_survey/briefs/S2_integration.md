# Codex brief S2: integration angles — digital twins, 6G/AI-RAN, LLM/VLM, reinforcement learning and world models, as they touch the problem family (11/12/2026)

From Claude for Doan Van Tai. Read `briefs/COMMON.md` and `briefs/CODEBOOK.md` first.

Lane folders: scratch and PDFs `~/papers/r2/p3survey/S2/`; report `S2/`. Wall-time budget: about 4.5 hours.

## One-line question
For each technology angle below, what has 2023–2026 work actually built and measured that bears on multi-device video or vision offloading to shared edge compute over wireless, what is only a vision, and what weaknesses do the measured works show?

## Scope rule with lane S1
Lane S1 covers papers whose main problem is the core problem (codebook), whatever their method. If you find such a paper (for example a DRL controller for video analytics bandwidth), do not code it fully: put it in `S2/HANDOFF_TO_S1.csv` with title, year, DOI or arXiv ID and one line. Your table holds works whose main subject is the technology angle.

## Angles (label rows with the strand code)
| Code | Angle | What to find | Example search terms (extend them) |
|---|---|---|---|
| DT | Digital twins for MEC, RAN and edge services | twins used to predict or validate offloading, scheduling or configuration decisions; fidelity, synchronization cost, what-if accuracy; measured systems vs visions | digital twin mobile edge computing offloading; network digital twin RAN what-if; digital twin edge inference |
| AIRAN | AI-RAN and GPU sharing between RAN processing and AI inference at the cell site; O-RAN control of edge compute | systems that share accelerators between vRAN (L1/L2) and AI workloads, RAN–compute co-scheduling, AI-RAN Alliance architectures, measured results | AI-RAN GPU sharing vRAN inference; O-RAN edge computing co-scheduling; Aerial vRAN GPU AI workloads |
| LLMSERVE | Serving LLM/VLM/multimodal models at the edge or on devices for many users | edge or device–edge serving of large models, offloading of multimodal queries over wireless, KV-cache and memory limits, batching under deadlines | edge LLM inference wireless; device edge collaborative LLM inference; multimodal LLM serving edge; VLM offloading |
| LLMCTRL | LLMs or agents as controllers for networks or edge resource management | LLM agents for network configuration, resource allocation, intent-based control; measured vs simulated; latency of the controller itself | LLM agent network management; large language model resource allocation wireless; agentic AI RAN |
| RL | Reinforcement learning for joint edge and network resource control | DRL, offline RL, multi-agent RL and safe RL for offloading, scheduling and configuration; generalization and sim-to-real evidence; comparisons with simple heuristics | deep reinforcement learning edge offloading multi-user; offline reinforcement learning network control; safe reinforcement learning resource allocation edge |
| WM | World models and learned environment models in networking and edge systems | model-based RL, learned simulators, predictive models used for planning, "world model" papers in networking or wireless | world model wireless network; model-based reinforcement learning networking; learned network simulator planning |
| SEM | Goal-oriented or semantic communication for vision tasks with edge inference | task-oriented transmission of features or tokens for inference, with measured accuracy vs bits | task-oriented communication edge inference; semantic communication video analytics; goal-oriented communication vision |

For each angle, also look for the angle's own recent survey (2024–2026) and read its open-challenges section at AI-T.

## Reading depth
- Screen broadly; keep works that connect to the problem family or are the angle's main systems.
- Per angle: at least 5 works at **AI-T** (prefer measured systems at top venues), plus the angle's survey. Others may stay AI-A.
- Code every kept row with the identity and integration columns (I1–I6). Code core columns only where they apply; otherwise `na`.

## Questions to answer in `REPORT.md` (each with counts and row IDs)
1. Per angle: what is **measured** (I6 = `measured-system`) vs **simulation** vs **vision**? Name the strongest measured works.
2. Per angle: what concrete capability does it add to the problem family (for example "a twin predicts per-user deadline miss before a configuration change", "the GPU at the cell runs both L1 and detection")? What does it cost (latency, compute, data, fidelity)?
3. Per angle: recurring weaknesses (for example twin fidelity unverified, RL trained and tested on the same simulator, LLM controller too slow for per-frame decisions, world model untested off-distribution), with locators.
4. Which angle pairs are combined in measured work (for example DT + RL, AI-RAN + video inference, LLM agent + O-RAN), and which pairs appear only in visions?
5. For each angle, the open challenges named by its surveys, with locators, and whether any recent system addressed them.
6. Hype check: where do claims exceed evidence? List works whose headline claim rests on a simulation with assumptions you can name.
