"""Wideband LTE and NR downlink grants."""

from dataclasses import dataclass
from functools import cache

from . import nr
from .lte_tbs import MCS_TO_ITBS, TBS_BITS


def lte_tbs(itbs: int, prbs: int) -> int:
    if not (0 <= prbs <= 110 and 0 <= itbs <= 26):
        raise ValueError("LTE TBS indices outside table")
    return TBS_BITS[prbs - 1][itbs] // 8 if prbs else 0


@dataclass(frozen=True)
class Radio:
    mode: str
    prbs: int
    tdd: tuple[int, ...] = (14,)
    control_symbols: int = 0
    dmrs_re: int = nr.DMRS_RE
    overhead_re: int = 0
    layers: int = 1
    rbg_config: int = 1
    bwp_start: int = 0

    def __post_init__(self):
        limit = {"LTE": 110, "NR": 275}.get(self.mode, 0)
        if not 1 <= self.prbs <= limit or not self.tdd or any(
                not 0 <= symbols <= 14 for symbols in self.tdd):
            raise ValueError("Invalid radio bandwidth or TDD pattern")
        if self.rbg_config not in (1, 2, 3) or self.layers < 1 or min(
                self.control_symbols, self.dmrs_re, self.overhead_re, self.bwp_start) < 0:
            raise ValueError("Invalid radio configuration")

    @property
    def slot_ms(self):
        return 1.0 if self.mode == "LTE" else nr.SLOT_MS

    @property
    def rbg_size(self):
        if self.mode == "LTE":
            # TS 36.213 Table 7.1.6.1-1 has inclusive upper boundaries.
            return next(size for size, end in enumerate((10, 26, 63, 110), 1)
                        if self.prbs <= end)
        # TS 38.214 Table 5.1.2.2.1-1, configurations 1, 2 and 3.
        return next(sizes[self.rbg_config - 1] for end, sizes in
                    ((36, (2, 4, 8)), (72, (4, 8, 16)), (144, (8, 16, 32)), (275, (16, 16, 32)))
                    if self.prbs <= end)

    @cache
    def groups(self, partial=True):
        size = self.rbg_size
        remaining = self.prbs
        first = size - self.bwp_start % size if self.mode == "NR" else size
        groups = [min(first, remaining)]
        remaining -= groups[0]
        while remaining:
            groups.append(min(size, remaining))
            remaining -= groups[-1]
        return tuple(groups if partial else (n for n in groups if n == size))

    def symbols(self, slot):
        if self.mode == "LTE":
            return 14
        return max(0, self.tdd[slot % len(self.tdd)] - self.control_symbols)

    @cache
    def capacities(self, mcs, symbols):
        if not -1 <= mcs <= self.max_mcs:
            raise ValueError("Unsupported MCS")
        if mcs < 0 or symbols == 0 or (self.mode == "NR" and 12 * symbols <= self.dmrs_re + self.overhead_re):
            return (0,) * (self.prbs + 1)
        if self.mode == "LTE":
            return tuple(lte_tbs(MCS_TO_ITBS[mcs], n) for n in range(self.prbs + 1))
        return tuple(nr.tbs_bits(n, *nr.MCS[mcs], layers=self.layers, symbols=symbols,
                                 dmrs=self.dmrs_re, overhead=self.overhead_re) // 8
                     for n in range(self.prbs + 1))

    @property
    def max_mcs(self):
        return len(MCS_TO_ITBS if self.mode == "LTE" else nr.MCS) - 1

    @cache
    def rho(self, mcs, symbols):
        return max(b / n for n, b in enumerate(self.capacities(mcs, symbols)) if n)
