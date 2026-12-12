# Codex brief D3c: D3 with corrected coverage (full load grid, XR budget, 64 s sessions), 11/12/2026

From Claude for Doan Van Tai. Read `briefs/COMMON.md`, `briefs/D3_model.md` and `R3/REVIEW.md` first. The author asked (11/12/2026): "coi có gì có thể chạy nữa thì chạy trên kaggle và trên collab đi … 3 nơi gcp kaggle collab nếu cần nữa thì trên máy cá nhân tôi là đủ rồi".

Lane folders:
- code and raw: `~/papers/r2/p3disc/D3c/`; copy the code from `~/papers/r2/p3disc/D3/` and do not edit the original;
- report: `~/brainstorm_idea/r2/reports/2026-12-11_p3_discovery/D3c/`.

Lane D3b (longer sessions on the D3 regimes) is running at the same time. Do not touch its folders or its Kaggle kernels.

## Why
Review R3 found two coverage gaps in D3. Both are benchmark artifacts, not properties of the system:
1. The D3 full grid covered only ρ_gpu ≥ 1.079, so every cell had an overloaded near GPU. The D3 brief asked for a full grid over ρ_radio × ρ_gpu.
2. All 342 XR regimes had 0 frames on time on all arms. D3 applied the 20 ms motion-to-photon budget to the release-to-reassembly path, with a far RTT of at least 20 ms.

R3 also showed that 4 s sessions create transient artifacts when load is near or above 1 (S0798: 5.10 → 2.02 → 0.51 frames/s at 4/16/64 s). **Question:** over the whole (ρ_radio, ρ_gpu) plane, where does M-common decide correctly, too optimistically, too pessimistically, or wrongly (site and quality regret), with sessions long enough to remove the transient? This is still the exploratory question of D3, with correct coverage.

## Design (write `D3c/CHOICES.md` and its sha256 before any outcome)
- **Grid:**
  - ρ_radio and ρ_gpu each in {0.3, 0.4, …, 1.3} (11 × 11 cells), separately for AR and gaming, with the D3 parameter mapping (background bytes and GPU co-tenant rate) and every other covariate fixed at declared D3 values;
  - add a fine line at ρ = 0.90 … 1.10 in steps of 0.02 along each axis, with the other axis at 0.6;
  - declare how each ρ value maps to the parameters, and check that the realized ρ is within ±0.01 of the target.
- **XR:**
  - find a **sourced** network or RAN budget for XR, with a locator (for example 3GPP TR 38.838 PDB, or the split of the motion-to-photon budget in TR 26.928), and apply it to the matching part of the path;
  - if no sourced budget fits the simulated path, leave XR out and say why. Do not choose a budget to make results appear.
- **Session:** 64 s release window, 1 s warm-up, the D3 drain and censoring rules; enough sessions per arm for a 95% CI half-width of 1 pp on the main miss share, at least 20.
- **Seeds:** new role `grid_cov`, derived from the cell ID only, distinct from all D3 and D3b seeds.
- **Measures:** as D3 (miss error, site regret, quality regret, component shares) plus the realized ρ per arm.
- **Budget:** pilot the 5 heaviest cells, then declare an estimate. Hard cap 60,000 CPU-s over all servers.

## Servers (combine them)
| Server | How | Notes |
|---|---|---|
| Kaggle | private CPU kernels, inputs as one private dataset | Before each push, count your running or queued kernels with `kaggle kernels list --mine`. **Keep the total, D3b's included, at 4 or fewer.** If 4 are busy, wait. |
| Colab, **run by Gemini lane C5, not by you** | shard hand-off as below | Shape order: TPU v5e-1 (24 cores), L4 (12), CPU high-RAM (8). C5 starts only after C4 (D3b's Colab shard) ends. |
| Laptop | up to 6 worker processes | The author allowed it as the fourth place. Do not exceed 6. |
| GCP `dt4n-gcp` | ssh, `~/p3disc/D3c/` | Only when `uptime` load is below 4, i.e. D3b's GCP part has finished. Then use at most 28 workers. Never stop, resize or power off the VM. |

- **How to drive Kaggle:** see `~/papers/r2/p3disc/compute_lane/out/RUNBOOK.md`.
- **The native library** `slot.so` is rebuilt from `slot.cc` on each server; record the versions. GCP's python3 lacks `venv` (lane D3b found this). Use `pip install --user` or the system packages, and record which.
- **Colab hand-off:**
  - Put the Colab shard in `~/papers/r2/p3disc/D3c/shards/colab/`: the code, `regimes.txt`, `run_shard.sh` (builds `slot.so`, uses `nproc` workers, writes `out/` and `out/SHA256SUMS`) and `EXPECTED.txt`.
  - Size it for about 12 cores and at most 2 hours, then create `READY_COLAB`.
  - Gemini ends with `DONE_COLAB` or `FAILED_COLAB`. If neither appears within 3 hours of `READY_COLAB`, run that shard yourself on another server and record the switch.
- **Sharding, manifest, merge:**
  - shard by measured throughput; a cell runs once, except for a cross-server check of the same 2 cells on every server you use;
  - the manifest records server, shard, cells, start and end times, CPU-s and cores;
  - merge into `results/grid_cov.csv`, check that every cell ID appears exactly once, and write SHA256SUMS.

## Reading (before the report)
- A map over (ρ_radio, ρ_gpu) for AR and for gaming: the sign and size of the miss error, site regret and quality regret, with CIs, and the regions where M-common is right, optimistic, pessimistic or decides wrongly.
- Where the regret starts on the fine lines, and whether the onset sits where the realized ρ of one option crosses 1 while M-common's mean check still passes. Report this as observed, with no fitted model.
- Comparison with D3, on the regimes near the grid, and with R3's 64 s results for S0331 and S0798.
- **Sanity:** low load means a small miss error; the miss share rises toward 100% as ρ goes above 1; no negative regret beyond the CI.

## Output
- `D3c/REPORT.md` (Vietnamese, the 6 sections of COMMON);
- `D3c/PHENOMENA.csv`;
- `D3c/SHA256SUMS`;
- the manifest;
- in the final message: CPU-s per server, wall time, and failures with their exact messages.

If Codex hits a usage limit, write what you have (report marked PARTIAL) and stop.
