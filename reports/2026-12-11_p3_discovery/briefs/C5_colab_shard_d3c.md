# Gemini brief C5: run the D3c Colab shard, 11/12/2026

From Claude for Doan Van Tai. The author asked to combine servers: "chọn loại này mà chạy đi nếu k có thì loại này L4 … kết hợp nhiều server mà chạy". Codex (lane D3c) runs the Kaggle, laptop and GCP shards and prepared this Colab shard. You only run it on Colab and bring the results back. Claude checks afterwards.

Your working folder is the shard folder `~/papers/r2/p3disc/D3c/shards/colab/` (the current directory). It holds `run_shard.sh`, `regimes.txt`, `EXPECTED.txt`, `slot.cc` and the Python code. Do not edit those files. Write your logs to `c4_logs/`.

## Steps
1. Run `colab usage` and record the balance.
2. **Create the session.** Try in this order and stop at the first that works: `colab new -s p3-d3c --tpu V5E1`, then `colab new -s p3-d3c --gpu L4`, then `colab new -s p3-d3c --high-mem` (CPU high-RAM, 8 cores, author 11/12/2026). Allow at most 5 minutes per try. Record which shape you got and `nproc` on it. On 11/12 at 09:24, V5E1 returned "Service Unavailable".
   - The CLI writes to `~/.config/colab-cli`. In lanes C1/C2 you had to run `colab` outside the sandbox; do the same.
   - Commands that worked before are in `~/papers/r2/p3disc/compute_lane_c2/out/logs/` and `~/papers/r2/p3disc/compute_lane/out/RUNBOOK.md`.
3. **Upload and start.** Upload the shard folder (for example as one tar file) and start `bash run_shard.sh` **in the background on the Colab VM** (nohup, log to a file), so it survives CLI timeouts.
4. **Poll.** Check progress every few minutes with short `colab exec` calls. Record `colab usage` about every 30 minutes.
5. **Collect.** When the script ends, download `out/` (for example as a tar) into `./out/`.
   - Run `sha256sum -c out/SHA256SUMS` locally.
   - Check that every file in `EXPECTED.txt` is present.
6. **Close.** Run `colab stop p3-d3c` and confirm with `colab sessions` that no session is left.
7. **Mark the end.**
   - If all checks pass, create the empty file `DONE_COLAB`.
   - Otherwise write `FAILED_COLAB` with the exact error and what is missing.
   - Write `c4_logs/SUMMARY.md` (Vietnamese): shape, nproc, start and end times, CU before and after, checks, and errors.

## Limits and rules
- At most **12 CU** and **2.5 hours** in total. If either limit is near, stop the run, download what exists, write `FAILED_COLAB` with the reason, and stop the session.
- Only one Colab session. Never leave a session running at the end.
- Never print, copy or write tokens or credentials (`~/.config/colab-cli/`, Google credentials, `~/.kaggle/`). Never put an e-mail address in any file.
- Do not touch GCP, Kaggle, other lanes, or files outside this shard folder. Do not delete anything. Do not call the `claude` CLI.
- Do not claim a result you did not see in a command output.
- Final message in Vietnamese: 5 lines.
