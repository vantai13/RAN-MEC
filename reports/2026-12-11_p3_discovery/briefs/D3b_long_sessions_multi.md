# Codex brief D3b: D3 sweep with longer sessions, run across several servers, 11/12/2026

From Claude for Doan Van Tai. Read `briefs/COMMON.md` and `briefs/D3_model.md` first. The author asked (11/12/2026): "chọn loại này mà chạy đi nếu k có thì loại này L4 … và thêm server gcp nữa, kết hợp nhiều server mà chạy".

Lane folders:
- code and raw: `~/papers/r2/p3disc/D3b/`, created by you. Copy D3's code from `~/papers/r2/p3disc/D3/` and do not edit the original.
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3b/`.

Do not touch D3, D1, D2 or the review folders. Review R3 is running on the laptop on a copy of D3. Do not use more than 2 laptop cores.

## Question
D3 found decision regret of the mean-sum model (M-common) against the slot-level reference (R-slot) in a few regimes with load at or above 1. Each session released frames for only 4 s. With load above 1 the queue grows without bound, so frames on time early in a session may vanish with longer sessions. **Does the D3 regime map (miss error, site regret, quality regret, sign and size) survive sessions of 16 s and 64 s?** This is a robustness check of an exploratory sweep, not a new design.

## Design (write `D3b/CHOICES.md` and its sha256 before any outcome)
- **Same as D3:** the 1,024 Sobol regimes and the 81 grid cells, the arms, M-common and R-slot, the measures, the CI rule and the exclusion rules.
- **Only change:** the release window, 16 s and 64 s instead of 4 s. Keep the 1 s warm-up. Declare the drain cap and how frames still in flight at the end are counted, the same rule as D3 (a known-late frame is a miss).
- **Sessions per arm:** equal simulated release time per arm to D3's realized count, divided by 4 for 16 s and by 16 for 64 s, with at least 20 sessions per arm. Declare the formula.
- **Seeds:** new roles, `sweep_long16` and `sweep_long64`, distinct from all D3 seeds. Per-regime seeds derive from the regime ID only, so a regime gives the same result on any server.
- **Budget:** D3 used 22,093 CPU-s. Declare an estimate from a timed pilot of the 5 heaviest regimes at 64 s. Hard cap 120,000 CPU-s over all servers. If the projection exceeds the cap, run 64 s on all regimes first, then 16 s on a declared stratified subset.

## Servers (combine them)
| Server | How | Cores | Notes |
|---|---|---|---|
| GCP `dt4n-gcp` (n2-highcpu-32) | ssh; work in `~/p3disc/D3b/` | 32; use up to 30 workers | Claude started it at 09:2x. Do not stop, resize or power it off; Claude does that. |
| Colab TPU v5e-1, **run by Gemini lane C4, not by you** | You prepare a shard package; Gemini runs it | 24 (L4: 12) | 3.43 CU/h (L4 2.73). Cap 15 CU. Only the CPUs are used. |
| Kaggle | 4 private CPU kernels at once, inputs as one private dataset | 4 each | Mixed hardware (Xeon or EPYC). No GPU, no internet in kernels. |

- **How to drive Kaggle:** see `~/papers/r2/p3disc/compute_lane/out/RUNBOOK.md`; its logs show the `kaggle` commands that worked.
- **Colab hand-off.** Do not run the `colab` CLI yourself.
  - Put the Colab shard in `~/papers/r2/p3disc/D3b/shards/colab/`:
    - `slot.cc` and the Python code;
    - `regimes.txt`;
    - `run_shard.sh`, which builds `slot.so`, runs the regimes with `nproc` workers and writes `out/` plus `out/SHA256SUMS`;
    - `EXPECTED.txt`, listing the output files.
  - Size the shard for about 24 cores and at most 2 hours of wall time.
  - Then create the empty file `READY_COLAB` in that folder.
  - Gemini then runs the shard on Colab and copies the results into `shards/colab/out/`, ending with `DONE_COLAB` or `FAILED_COLAB` (with the error).
  - If neither appears within 2.5 hours of `READY_COLAB`, or `FAILED_COLAB` appears, run that shard on GCP and record the switch.
- **The native library** `slot.so` must be rebuilt from `slot.cc` on each server. Record the compiler and Python/numpy versions per server.
- **Sharding:** split regimes into shards weighted by measured throughput, and record which server ran which regime. When a server finishes early, it may take unstarted shards. A regime is never run twice, except for the cross-server check below.
- **Cross-server check:** run the same 3 regimes on every server and compare the outputs. Report bit-identical, or the max absolute difference with its cause (versions, floating point).
- **Collection:**
  - merge into `results/arms_long.csv` with one row per regime × length × arm; check every regime ID exactly once per length;
  - SHA256SUMS for all raw files, and a manifest of server, shard, start and end times, CPU-s, and the number of cores per server.
- **Cleanup:**
  - all Kaggle kernels and datasets stay private and are not deleted;
  - leave the GCP VM running for Claude to stop.

## Reading (before the report)
- Per regime: the miss error and both regrets at 4 s (from D3), 16 s and 64 s, with CIs.
- Which D3 effects shrink, vanish, grow or flip with longer sessions. Count each class, and break it down by ρ_radio and ρ_gpu (below 0.9, 0.9–1, above 1).
- The two case regimes S0331 and S0798 and the R² claim at each length.
- Sanity checks:
  - a regime with load well below 1 should barely change with length;
  - in an overloaded regime the miss share should rise toward 100% with length.

## Output
- `D3b/REPORT.md` (Vietnamese, the 6 sections of COMMON);
- `D3b/PHENOMENA.csv`;
- `D3b/SHA256SUMS`;
- the per-server manifest;
- in the final message: the total CPU-s per server, wall time, Colab CU spent, and failures with their exact messages.

If Codex hits a usage limit, write what you have (report marked PARTIAL) and stop.
