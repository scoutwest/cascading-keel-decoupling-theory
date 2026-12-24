"""Section 70: can one push felt everywhere replace about 1,000-1,750 separate starts? (O4)

The Section 40 toy with the Section 53.2 clock, no chosen starts, and one load on every block. About 10 s.
"""
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from ckdt import cascade, flood, stress

PUSH, BLOCK, HOT, DROP = 230.0, 20.0, 0.12, 540.0       # MPa, km (Section 52.3); share of land; m
READY = (0.75, 0.85, 0.95)
GROUNDWATER = 2.1e7             # km3 from crystalline rock (Section 61.2)


def ready_to_start(push, spread=300.0):
    """Number of 20 km hot blocks within 'push' MPa of failing, if closeness to failure is spread evenly."""
    return HOT * flood.PANGEA / BLOCK ** 2 * push / spread


def run(ready, spread, push, ramp=0, days=30, limit=150, size=140, seed=cascade.SEED):
    """Share of blocks finished by 'limit' days; the common push arrives at once or evenly over 'ramp' days."""
    r = np.random.default_rng(seed)
    strength = np.where(r.random((size, size)) < ready, r.random((size, size)), np.inf)
    began = np.full((size, size), np.inf)
    for now in range(limit + 1):
        done = np.clip((now - began) / days, 0, 1)
        around = np.zeros((size, size))
        around[1:] += done[:-1]
        around[:-1] += done[1:]
        around[:, 1:] += done[:, :-1]
        around[:, :-1] += done[:, 1:]
        load = push * (min(now / ramp, 1) if ramp else 1)
        began[np.isinf(began) & (PUSH * around + load >= strength * spread)] = now
    return float((limit - began >= days).mean())


def impact_stress(energy_density, shear=40e9):
    """MPa of shaking that holds this much wave energy (J/m3)."""
    return np.sqrt(2 * shear * energy_density) / 1e6


if __name__ == "__main__":
    print(f"blocks ready per MPa: {ready_to_start(1):.0f}; push that readies 1,000 / 1,750: {1000 / ready_to_start(1):.1f} / {1750 / ready_to_start(1):.1f} MPa")
    jobs = [(s, p, ramp) for s in (200, 300, 500) for p in (1, 2, 5, 8, 12, 20) for ramp in (0, 40)]
    with ThreadPoolExecutor(4) as pool:
        for job, cells in zip(jobs, pool.map(lambda j: [np.mean([run(r, *j, seed=cascade.SEED + k) for k in range(2)]) for r in READY], jobs)):
            print("spread {} MPa, push {} MPa, over {} days: ".format(*job) + " / ".join(f"{x:.0%}" for x in cells))
    x = np.array([50, 80, 100, 200, 500]) * 1e3
    for w in (72e3, 500e3):
        p, _ = stress.pressure_with_surface(x, DROP, w)
        print(f"collapsed strip {w / 1e3:.0f} km wide: " + ", ".join(f"{a / 1e3:.0f} km {b / 1e6:+.1f}" for a, b in zip(x, p)) + " MPa")
    print(f"groundwater leaving the land lifts {flood.water_load(GROUNDWATER / flood.PANGEA * 1000, 1000):.1f} MPa of load off everywhere")
    print("impact, 0.1-1 J/m3: " + "-".join(f"{impact_stress(e):.2f}" for e in (.1, 1)) + " MPa")
