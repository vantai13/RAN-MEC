# Brief C2: find the Colab runtime with the most CPUs, measure it, 11/12/2026

From Claude for Doan Van Tai. The author asked (11/12/2026): "kiểm tra lại collab đi và bật cái nào nhiều cpu mà chạy". You connect and run. Claude checks your files afterwards.

Work only in this folder (`~/papers/r2/p3disc/compute_lane_c2/`). Write outputs in `out/`, raw command logs in `out/logs/`. Do not touch any other folder, the GCP VM, Kaggle, or the running lanes. Lane C1 (`../compute_lane/`) has already finished. Its logs show how `colab` behaved: read `../compute_lane/out/logs/` and `../compute_lane/out/REPORT.md` first, and reuse the commands that worked.

## Why
Our research sweeps are CPU-bound Python simulations (independent regimes, `multiprocessing`). GPUs are not used. We want the Colab runtime that gives the most usable CPU cores, and its CPU-hours per compute unit (CU).

## Tasks
1. Run `colab usage` and record the balance (before).
2. **Probe shapes one at a time.** CLI `~/.local/bin/colab`; `colab new --help` lists `--gpu T4|L4|G4|H100|A100`, `--tpu V5E1|V6E1` and `--high-mem`. Order:
   1. CPU
   2. CPU `--high-mem`
   3. TPU V6E1
   4. TPU V5E1
   5. L4
   6. T4 `--high-mem`
   7. A100 `--high-mem`
   8. H100
   9. G4

   For each shape:
   - `colab new -s probe-<shape> <flags>`, with a timeout of 5 minutes;
   - with `colab exec` (or the way that worked in C1), print `os.cpu_count()`, `len(os.sched_getaffinity(0))`, total RAM in GB, the CPU model from `/proc/cpuinfo`, and the output of `nvidia-smi -L` if present;
   - run `colab usage` while the session is active, and record the usage rate in CU/hr;
   - `colab stop` the session, then check with `colab sessions` that it is gone.

   If a shape is unavailable or the call fails, record the exact message and move on. Keep each probe session alive for at most 5 minutes.
3. **Pick the winner:** the shape with the most usable cores (`sched_getaffinity`); on a tie, the lower CU/hr.
   - Start it as session `p3-maxcpu`.
   - Run a 3-minute all-core CPU benchmark: the same pure-Python loop as `../compute_lane/in/bench.py`, with one process per core in a `multiprocessing.Pool`, printing the UTC start and end and the work done.
   - Also time the single-core loop with `n = 5_000_000`, so it compares with the table below.
   - Compute the parallel speedup.
   - Then `colab stop` it and confirm that no session is left.
4. `colab usage` after; record the balance and the CU spent.

## Budget and safety
- **Hard cap:** spend at most 12 CU in total (check the balance between probes). Stop probing when you reach it.
- Only one session at a time. Never leave a session running at the end.
- **Never print, cat, copy or write** any token or credential (`~/.config/colab-cli/`, Google credentials, `~/.kaggle/`). Never put an e-mail address in any file.
- Do not delete files. Do not call the `claude` CLI.
- Do not claim a number you did not see in a command output.

## Comparison rows (same single-core loop, already measured)
| Machine | CPUs | RAM GB | single-core s |
|---|---|---|---|
| Laptop | 10 | 13.7 | 0.38 |
| GCP n2-highcpu-32 | 32 | 31.4 | 0.43 |
| Kaggle CPU kernel | 4 | 31.3 | 0.69 |

## Output `out/REPORT.md` (Vietnamese, short)
- one table, one row per shape: CPUs (`cpu_count` and affinity), RAM, CPU model, GPU, CU/hr, and the status if unavailable;
- the winner, with single-core s, all-core speedup and CPU-core-hours per CU;
- CU before and after;
- the list of sessions opened and stopped;
- failures with their exact messages.

Final message in Vietnamese: 5–8 lines.
