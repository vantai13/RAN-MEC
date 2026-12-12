# Claude forecast P1, addendum (locked 11/12/2026 15:09 after the G4 revision of the brief, before P1 starts; the table above is unchanged and keeps its sha256)
- P1-F3 is scored on the best N_w (w chosen by the smallest late share).
- P1-F7 is not evaluable as written (send-all now runs only at ρ_GPU = 0.8). Replacement P1-F7b: at ρ_GPU = 0.8, FIFO server, send-all UE on a driving segment, the mobile UE raises the good UEs' late share by ≥ 1 pp. Prob. 50%.
- P1-F10: latest-frame-only (L) alone closes ≥ 50% of the B→C gap in weak-signal. Prob. 40%.
- P1-F11: SCReAM (R5, with its own queue discard) has a lower late share than GCC (R2, ladder-mapped) in weak-signal. Prob. 60%.
