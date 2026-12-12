# Claude note for T0 (11/12/2026, 14:35)
Your previous run stopped at about 14:26 with "ERROR: Your workspace is out of credits". At that point:
- REPORT.md is marked PARTIAL, with 140/144 oracle cells verified locally.
- On GCP, `run_shards.py` returned: 5 shards exit=0, and 4 shards exit=143 after you stopped them as "redundant forward replay" (tmobile-weak-signal 15 Mbps at 30/60 FPS × D 100/150).
- `GCP_SHA256SUMS` on the VM may not have been written. Nothing was rsynced back. DONE_GCP was not written.
- Claude stopped the VM and reverted it (TERMINATED). The files on its disk are kept (`~/p3tr/T0/`, 34 MB).

When you resume:
1. Check that `GCP_UP` is newer than this note before any ssh. Claude restarts the VM and rewrites `GCP_UP` before relaunching you.
2. rsync `~/p3tr/T0/gcp_shards/` back, verify checksums (compute them on the VM if the manifest is missing), and write DONE_GCP.
3. Finish the 4 missing oracle cells, the merge, the checks and REPORT.md. The locked CHOICES.md stays unchanged. If a cell cannot be finished within the stated budget, keep it as NOT RUN with the reason, instead of approximating it.
4. Keep the PARTIAL report and logs from this run, or record what changed.
