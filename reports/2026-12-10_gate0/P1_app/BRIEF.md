# Lane P1: application requirements, network latency, compute and state (Codex, lookup)

Read `../BRIEF_COMMON.md` first and follow it.

Context, stated neutrally: we consider latency-sensitive edge applications (vehicle perception sharing such as CarMap, mobile AR object detection, cloud or multiplayer gaming, XR split rendering) served from an edge site next to the 5G core user plane. When a user moves to a cell served by another edge site, the app either stays at the old site (traffic detours) or its state migrates. We need sourced parameters for a paper calculation.

Find, with locators:
1. **Delay budgets.**
   - EdgeWarp (arXiv 2412.10927) footnote 6 says CarMap has a total budget of 100 ms, processing about 80 ms and network communication about 20 ms, citing its reference [15]. Identify [15], read it, and report whether 20 ms is one-way or round trip and what it covers.
   - EdgeWarp's "< 17 ms [35, 90]" for multiplayer games: identify and check [35] and [90].
   - AR object detection SLO (SMEC, NSDI 2026, and one or two other recent AR edge papers).
   - 3GPP values for XR and cloud gaming: TS 22.261 (latency table for AR/VR or cloud rendering), TR 26.928 (motion-to-photon, split rendering), TR 38.838 (PDB 10/15 ms, and what the PDB covers). Report what each value covers (RAN only, UE to edge, end to end).
2. **Base network latency UE to edge application** in 5G, from recent measurement papers (commercial or testbed with local UPF/MEC): median and P95 RTT, radio part vs wired part if given.
3. **Server-side compute time** for these apps: per-frame inference or processing time and how it grows with concurrent streams on one GPU (SMEC, EdgeWarp §6, others).
4. **App state for migration:** state size, dynamic or dirty fraction, update rate (EdgeWarp §6.4, MOSE TNSM 2025, ReSync TMC 2026, Falcon SEC 2024, others), and the time to transfer or restore it with the mechanism each paper uses.

Write `P1_app/PARAMS_P1.md`: one table per item above with the columns of `BRIEF_COMMON.md`, then a short list of conflicts between sources.
