# Claude check of G6 (Gemini 4 Neon xhigh), 11/12/2026 20:50

Input: `G6/ANSWER.md` (sha256 d5811788…), produced by Gemini in `~/papers/r2/p3survey/G6_ws` (run 3, sandbox mode; runs 1–2 produced nothing because headless mode denied Bash, logs `stderr_try1_cmddenied.log`, `stderr_try2_cmddenied.log`). Raw lookup pages in `~/papers/r2/p3survey/G6_check/`.

## Identity check (lookup, not a survey of the field)
| Kind | Checked | Result | Source |
|---|---|---|---|
| DOI | 10 (Elf, EMP, AutoCast, Jellyfish, LimitNet, YinYangRAN, AoRA, Orion, NetLLM, Genet) | 10/10 exist; title, venue and year match | Crossref API |
| arXiv ID | 15 (AccMPEG, AutoCast, EdgeRIC, LimitNet, Beaver 2610.02522, RadioSight 2608.29504, Sionna RT ×2, RFDT 2603.18026, VideoLLM-online, NetLLM, Genet, RynnWorld-Teleop 2607.06558, Wireless World Model 2603.25216, dApps 2501.16502) | 15/15 exist; titles match | arxiv.org abstract pages (the export API returned "Rate exceeded") |
| USENIX page | 13 (Ekya, Gemel, RECL, EdgeRIC, SMEC, AVA, From Bits to Tokens, SHEPHERD, Zipper, MadEye, Remembrall, Puffer, Mowgli) | 13/13 resolve with matching titles; "Zipper" is the system in "Application-Level Service Assurance with 5G RAN Slicing" (NSDI '24) | usenix.org |

Not checked: the venue "MobiCom 2026" for RadioSight (only the arXiv page was opened).

## Content claims
**Not checked.** None of the numbers or mechanisms in G6 has been checked against the papers. Examples:
- Beaver: zero misses at 1.5 ms UL / 375 µs DL p99.9 and 74% of Llama-3.3-70B throughput;
- RadioSight: about 50% lower beam-search error;
- EdgeRIC: 5–25% gains;
- the ">15 ms RIC loop" claim.

They stay leads until a lane reads the paper (S1, S2 or R15).

## How G6 is used
- **Independent view.** G6 never saw the Codex lanes or the author's history.
- **Its "solved" list agrees with our own replay results** (P1, P2, R11, R14: drop stale frames; EDF with expired-job drop at the GPU; static low configuration). G6 reached it independently, which supports that the deadline-miss-only framing is too easy. The conditions it attaches (load below 60–70%, slow channel, models that fit in VRAM, uniform deadlines) are its own claims, not checked.
- **Candidate problems 1–4** are Gemini's ideas, not evidence:
  1. multi-stream streaming VLM over a shared uplink;
  2. AI-and-RAN GPU co-scheduling coupled with cell load;
  3. slack-aware admission with mixed SLOs, which G6 itself rates high-risk because of SMEC;
  4. view-value scheduling for cooperative perception.

  Each goes into the synthesis table with its simple escape, to be compared against the lanes' empty cells.

## Content spot-check added 21:17
- Beaver: G6 claims "zero observed trace misses". The paper says "miss rates below 0.1%" (Beaver PDF, evaluation; see `../CLAUDE_CHECK_S1.md`). G6 overstated it. The 74% throughput figure matches.
