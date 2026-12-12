# Claude forecast for P2 (burst externality check), locked before P2 starts, 11/12/2026

Written by Claude after reading P1 and R11 (Part B: good-UE miss rises +4.165 / +1.100 / +0.788 pp for send-all+FIFO / send-all+SMEC-EDF / R1+EDF at driving, rho_GPU 0.8; a phase-shifted second good UE gives only +0.605 / +0.153 / +0.116 pp; R11 found CellReplay holds an epoch's base delay of 263-392 ms for thousands of frames in Part A).

| ID | Forecast (driving tiles, rho_GPU 0.8 unless stated) | Prob. |
|---|---|---|
| P2-F1 | Under the time-varying-base replay (no epoch-held base), send-all + FIFO still has an externality remainder beyond the load control of >= 1 pp | 55% |
| P2-F2 | Under the time-varying-base replay, send-all + SMEC-style EDF has a remainder >= 0.3 pp | 45% |
| P2-F3 | In the original replay, >= 50% of mobile arrival bursts start right after a no-PDO gap >= 50 ms (outage) rather than after an epoch with base > 100 ms | 50% |
| P2-F4 | Smoothing the mobile arrivals (same frames, same load, bursts removed) removes >= 70% of the remainder under FIFO | 65% |
| P2-F5 | Static non-preemptive priority good > mobile removes >= 80% of the externality while raising the mobile UE's miss by < 1 pp | 55% |
