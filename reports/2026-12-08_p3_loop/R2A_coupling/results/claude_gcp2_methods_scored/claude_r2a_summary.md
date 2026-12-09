# R2A analysis of R2A_coupling/results/claude_gcp2_methods_scored (Claude takeover, read-only)

## W100
- test seeds per cell (5 means >= 5): {1: 100, 5: 216}; with n = 1 the bootstrap CI collapses to the value
- loss cells with n >= 5: 10, keep vs incumbent 6, keep vs incumbent and B3S 3
- attainable cells 316, loss cells 59 (18.7%)
- keep vs incumbent 6/59, keep vs incumbent and B3S 3/59, Claude cross-check 6
- radio-matched control: loss cells 135, keep 14, keep and B3S 8; with n >= 5: loss 87, keep 14, keep and B3S 8
- loss cells: mean gain 1.996, median 0.000, mean gain vs B3S 1.105
- all cells: mean gain 0.235; CI low > 0 in 32, CI high < 0 not available here; gain < 0 in 112
- selected variants {'M1': 169, 'M_RATE': 54, 'M2': 16, 'M_SAFE': 77}, incumbents {'B0': 184, 'B1': 125, 'B2': 6, 'B3': 1}

- env: uma: 10 loss, keep 6/3, G 13.88, G-B3S 10.02 | umi: 49 loss, keep 0/0, G -0.43, G-B3S -0.71
- size: 10: 12 loss, keep 0/0, G 0.08, G-B3S -1.17 | 2.3: 20 loss, keep 0/0, G -0.10, G-B3S 0.15 | 50: 27 loss, keep 6/3, G 4.40, G-B3S 2.82
- bw: 1: 35 loss, keep 6/3, G 3.39, G-B3S 1.83 | 10: 24 loss, keep 0/0, G -0.04, G-B3S 0.04
- overhead: 10: 17 loss, keep 3/0, G 3.33, G-B3S 0.52 | 2: 23 loss, keep 1/1, G 1.66, G-B3S 1.26 | 5: 19 loss, keep 2/2, G 1.21, G-B3S 1.44
- speed: 3: 10 loss, keep 1/1, G 6.04, G-B3S 6.79 | 30: 3 loss, keep 3/1, G 10.33, G-B3S 4.38 | 60: 46 loss, keep 2/1, G 0.57, G-B3S -0.34
- cross: 10: 15 loss, keep 2/1, G 0.63, G-B3S 0.52 | 2: 13 loss, keep 0/0, G -0.08, G-B3S -1.62 | 20: 18 loss, keep 4/2, G 6.02, G-B3S 4.69 | 5: 13 loss, keep 0/0, G 0.08, G-B3S -0.46
- fps: 60: 20 loss, keep 0/0, G 0.00, G-B3S -1.05 | 90: 39 loss, keep 6/3, G 3.02, G-B3S 2.21
- load: 0.7: 4 loss, keep 3/2, G 12.47, G-B3S 10.46 | 0.9: 55 loss, keep 3/1, G 1.23, G-B3S 0.42
- accuracy: 0.85: 26 loss, keep 1/1, G 0.52, G-B3S 0.51 | 0.97: 33 loss, keep 5/2, G 3.16, G-B3S 1.58
- lead: 100: 17 loss, keep 2/1, G 3.32, G-B3S 1.72 | 200: 20 loss, keep 1/0, G 1.78, G-B3S 1.57 | 50: 22 loss, keep 3/2, G 1.17, G-B3S 0.21
- interruption: 0: 19 loss, keep 1/1, G 1.51, G-B3S 2.21 | 20: 22 loss, keep 4/1, G 3.00, G-B3S 1.69 | 50: 18 loss, keep 1/1, G 1.28, G-B3S -0.78

## W200
- test seeds per cell (5 means >= 5): {1: 100, 5: 216}; with n = 1 the bootstrap CI collapses to the value
- loss cells with n >= 5: 10, keep vs incumbent 6, keep vs incumbent and B3S 3
- attainable cells 316, loss cells 53 (16.8%)
- keep vs incumbent 6/53, keep vs incumbent and B3S 3/53, Claude cross-check 6
- radio-matched control: loss cells 135, keep 14, keep and B3S 8; with n >= 5: loss 87, keep 14, keep and B3S 8
- loss cells: mean gain 2.260, median 0.000, mean gain vs B3S 1.117
- all cells: mean gain 0.235; CI low > 0 in 32, CI high < 0 not available here; gain < 0 in 112
- selected variants {'M1': 169, 'M_RATE': 54, 'M2': 16, 'M_SAFE': 77}, incumbents {'B0': 184, 'B1': 125, 'B2': 6, 'B3': 1}

- env: uma: 10 loss, keep 6/3, G 13.88, G-B3S 10.02 | umi: 43 loss, keep 0/0, G -0.44, G-B3S -0.95
- size: 10: 11 loss, keep 0/0, G 0.09, G-B3S -1.27 | 2.3: 19 loss, keep 0/0, G -0.11, G-B3S 0.16 | 50: 23 loss, keep 6/3, G 5.25, G-B3S 3.05
- bw: 1: 33 loss, keep 6/3, G 3.66, G-B3S 1.76 | 10: 20 loss, keep 0/0, G -0.05, G-B3S 0.05
- overhead: 10: 15 loss, keep 3/0, G 3.78, G-B3S 0.59 | 2: 20 loss, keep 1/1, G 2.00, G-B3S 1.15 | 5: 18 loss, keep 2/2, G 1.28, G-B3S 1.52
- speed: 3: 4 loss, keep 1/1, G 15.61, G-B3S 15.46 | 30: 3 loss, keep 3/1, G 10.33, G-B3S 4.38 | 60: 46 loss, keep 2/1, G 0.57, G-B3S -0.34
- cross: 10: 14 loss, keep 2/1, G 0.68, G-B3S 0.55 | 2: 11 loss, keep 0/0, G -0.09, G-B3S -1.91 | 20: 16 loss, keep 4/2, G 6.89, G-B3S 4.90 | 5: 12 loss, keep 0/0, G 0.08, G-B3S -0.50
- fps: 60: 20 loss, keep 0/0, G 0.00, G-B3S -1.05 | 90: 33 loss, keep 6/3, G 3.63, G-B3S 2.43
- load: 0.7: 4 loss, keep 3/2, G 12.47, G-B3S 10.46 | 0.9: 49 loss, keep 3/1, G 1.43, G-B3S 0.35
- accuracy: 0.85: 22 loss, keep 1/1, G 0.71, G-B3S 0.32 | 0.97: 31 loss, keep 5/2, G 3.36, G-B3S 1.68
- lead: 100: 15 loss, keep 2/1, G 3.76, G-B3S 1.95 | 200: 19 loss, keep 1/0, G 1.87, G-B3S 1.66 | 50: 19 loss, keep 3/2, G 1.47, G-B3S -0.08
- interruption: 0: 17 loss, keep 1/1, G 1.80, G-B3S 2.12 | 20: 21 loss, keep 4/1, G 3.14, G-B3S 1.77 | 50: 15 loss, keep 1/1, G 1.54, G-B3S -0.94

