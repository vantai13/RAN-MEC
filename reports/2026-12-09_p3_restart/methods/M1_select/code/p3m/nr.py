"""NR PUSCH TBS and link adaptation for the replay (38.214 v18.6.0)."""
from bisect import bisect_left, bisect_right
from math import ceil, floor, log2

SMALL_TBS = (
    24, 32, 40, 48, 56, 64, 72, 80, 88, 96, 104, 112, 120, 128, 136, 144,
    152, 160, 168, 176, 184, 192, 208, 224, 240, 256, 272, 288, 304, 320,
    336, 352, 368, 384, 408, 432, 456, 480, 504, 528, 552, 576, 608, 640,
    672, 704, 736, 768, 808, 848, 888, 928, 984, 1032, 1064, 1128, 1160,
    1192, 1224, 1256, 1288, 1320, 1352, 1416, 1480, 1544, 1608, 1672, 1736,
    1800, 1864, 1928, 2024, 2088, 2152, 2216, 2280, 2408, 2472, 2536, 2600,
    2664, 2728, 2792, 2856, 2976, 3104, 3240, 3368, 3496, 3624, 3752, 3824,
)
MCS = (
    (2, 120), (2, 157), (2, 193), (2, 251), (2, 308), (2, 379), (2, 449),
    (2, 526), (2, 602), (2, 679), (4, 340), (4, 378), (4, 434), (4, 490),
    (4, 553), (4, 616), (4, 658), (6, 438), (6, 466), (6, 517), (6, 567),
    (6, 616), (6, 666), (6, 719), (6, 772), (6, 822), (6, 873), (6, 910),
    (6, 948),
)
# Pinned scheduler/support/mcs_calculator.cpp, SISO 20 MHz AWGN calibration.
UL_SNR = (
    -5.7998, -3.55, -2.925, -2.5625, -1.05, 0.98266, 1.625, 2.5425,
    3.4175, 4.3548, 5.3695, 5.825, 6.6375, 7.6375, 9.5875, 10.4, 11.154,
    12.107, 12.525, 13.0625, 13.525, 13.9375, 14.116, 14.5525, 14.9725,
    15.345, 15.9175, 16.0425, 16.591,
)
N_PRB = 217
SLOT_MS = 0.5
UL_PHASES = (7, 8, 9)
DMRS_RE = 12


def tbs_bits(prbs, qm, rate_x1024, layers=1, symbols=14, dmrs=DMRS_RE,
             overhead=0, scaling=0):
    if prbs == 0:
        return 0
    rate = rate_x1024 / 1024
    re_per_rb = min(156, 12 * symbols - dmrs - overhead)
    info = re_per_rb * prbs * rate * qm * layers / (2 ** scaling)
    if info <= 3824:
        step = 2 ** max(3, floor(log2(info)) - 6)
        quantized = max(24, step * floor(info / step))
        return SMALL_TBS[bisect_left(SMALL_TBS, quantized)]
    step = 2 ** (floor(log2(info - 24)) - 5)
    quantized = max(3840, step * floor((info - 24) / step + 0.5))
    blocks = 1
    if rate <= 0.25:
        blocks = ceil((quantized + 24) / 3816)
    elif quantized > 8424:
        blocks = ceil((quantized + 24) / 8424)
    return 8 * blocks * ceil((quantized + 24) / (8 * blocks)) - 24


def snr_to_mcs(snr_db):
    return max(0, bisect_right(UL_SNR, snr_db) - 1)


def grant_table(layers):
    return tuple(tuple(tbs_bits(prbs, *mcs, layers=layers) // 8
                       for prbs in range(N_PRB + 1)) for mcs in MCS)
