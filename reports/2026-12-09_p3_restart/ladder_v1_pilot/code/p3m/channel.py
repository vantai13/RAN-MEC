"""Fixed MCS, trace replay and a bounded placeholder MCS process."""

from dataclasses import dataclass
from random import Random


@dataclass(frozen=True)
class Channel:
    mode: str
    mcs: tuple[int, ...]
    trace: tuple[tuple[int, ...], ...] = ()
    radius: int = 4
    change_probability: float = 0.15

    def build(self, slots, ues, maximum, seed):
        if self.mode == "trace":
            if len(self.trace) < slots:
                raise ValueError("Channel replay requires a complete trace")
            rows = self.trace[:slots]
        else:
            if len(self.mcs) != ues:
                raise ValueError("Supply a fixed or central MCS for every UE")
            if self.mode == "fixed":
                rows = (self.mcs,) * slots
            elif self.mode == "stochastic":
                rng = Random(seed)
                current = list(self.mcs)
                rows = []
                for _ in range(slots):
                    for u, center in enumerate(self.mcs):
                        if rng.random() < self.change_probability:
                            current[u] = min(maximum, center + self.radius,
                                             max(0, center - self.radius,
                                                 current[u] + rng.choice((-1, 1))))
                    rows.append(tuple(current))
            else:
                raise ValueError(f"Unknown channel mode: {self.mode}")
        if any(len(row) != ues or any(not -1 <= m <= maximum for m in row) for row in rows):
            raise ValueError("Channel trace has invalid MCS or UE count")
        return tuple(rows)


@dataclass(frozen=True)
class Geometry:
    """M2 TR 38.901 geometry and correlated wideband channel approximation."""

    environment: str
    distance_m: tuple[float, ...]
    carrier_ghz: float
    speed_mps: float
    slot_ms: float
    prbs: int
    heights: tuple[float, float]
    eirp_dbm: float
    rx_gain_dbi: float
    noise_figure_db: float
    interference_to_noise_db: float
    sigma: tuple[float, float]
    decorrelation_m: tuple[float, float]
    k_db: tuple[float, float]
    cqi_thresholds: tuple[float, ...]
    cqi_mcs: tuple[int | None, ...]
    cqi_floor: int = 2
    sinr_margin_db: float = 0
    fixed_los: bool | None = None

    def path_loss(self, distance, los):
        from math import hypot, log10

        if not 10 <= distance <= 5000:
            raise ValueError("Distance outside M2 TR 38.901 applicability")
        bs, ue = self.heights
        vertical = bs - ue
        d3d = hypot(distance, vertical)
        breakpoint = 4 * (bs - 1) * (ue - 1) * self.carrier_ghz * 1e9 / 299_792_458
        fc = 20 * log10(self.carrier_ghz)
        if self.environment == "umi":
            near = 32.4 + 21 * log10(d3d) + fc
            far = 32.4 + 40 * log10(d3d) + fc - 9.5 * log10(breakpoint**2 + vertical**2)
            nlos = 22.4 + 35.3 * log10(d3d) + 21.3 * log10(self.carrier_ghz) - 0.3 * (ue - 1.5)
        elif self.environment == "uma":
            near = 28 + 22 * log10(d3d) + fc
            far = 28 + 40 * log10(d3d) + fc - 9 * log10(breakpoint**2 + vertical**2)
            nlos = 13.54 + 39.08 * log10(d3d) + fc - 0.6 * (ue - 1.5)
        else:
            raise ValueError("Geometry requires UMa or UMi")
        loss = near if distance <= breakpoint else far
        return loss if los else max(loss, nlos)

    def build(self, slots, ues, maximum, seed):
        from bisect import bisect_right
        from cmath import exp as complex_exp
        from math import cos, exp, log10, pi, sqrt

        from scipy.special import j0

        if len(self.distance_m) != ues or not self.cqi_thresholds:
            raise ValueError("M2 channel needs one distance per UE and CQI thresholds")
        rng = Random(seed)
        dt = self.slot_ms / 1000
        doppler = self.speed_mps * self.carrier_ghz * 1e9 / 299_792_458
        corr_fast = float(j0(2 * pi * doppler * dt))
        gain_fast = sqrt(max(0, 1 - corr_fast**2))
        noise = -174 + 10 * log10(self.prbs * 12 * 30_000) + self.noise_figure_db
        noise += 10 * log10(1 + 10 ** (self.interference_to_noise_db / 10))
        rows = [[] for _ in range(slots)]

        def normal_complex():
            return complex(rng.gauss(0, 1), rng.gauss(0, 1)) / sqrt(2)

        for distance in self.distance_m:
            decay = 36 if self.environment == "umi" else 63
            near = min(1, 18 / distance)
            drawn_los = rng.random() <= near + exp(-distance / decay) * (1 - near)
            los = drawn_los if self.fixed_los is None else self.fixed_los
            index = 0 if los else 1
            loss = self.path_loss(distance, los)
            sigma = self.sigma[index]
            corr_slow = exp(-self.speed_mps * dt / self.decorrelation_m[index])
            gain_slow = sigma * sqrt(max(0, 1 - corr_slow**2))
            shadow = rng.gauss(0, sigma)
            fast = normal_complex()
            k = 10 ** (rng.gauss(*self.k_db) / 10) if los else 0
            angle = rng.uniform(0, pi)
            mean = self.eirp_dbm + self.rx_gain_dbi - loss - noise
            slope = 2 * pi * doppler * cos(angle) * dt
            for t, row in enumerate(rows):
                direct = sqrt(k) * complex_exp(1j * slope * t)
                fading_db = 10 * log10(max(1e-15, abs((direct + fast) / sqrt(1 + k)) ** 2))
                cqi = bisect_right(self.cqi_thresholds, mean + shadow + fading_db - self.sinr_margin_db)
                mapped = self.cqi_mcs[cqi] if cqi >= self.cqi_floor else None
                row.append(min(mapped, maximum) if mapped is not None else -1)
                shadow = corr_slow * shadow + gain_slow * rng.gauss(0, 1)
                fast = corr_fast * fast + gain_fast * normal_complex()
        return tuple(map(tuple, rows))
