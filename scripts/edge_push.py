"""Section 52.3: the push beside a collapse with the land surface included, and how long a chain takes (O4)."""
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from ckdt import cascade, stress

READY = (0.75, 0.85, 0.95)
PUSH = 230.0                    # MPa, one collapsed 20 km block on the next
SPREADS = (100, 200, 300, 500, 750, 1000)
STARTS = (1, 400, 2500)         # on a 200 x 200 grid: one block; 1 in 100; 1 in 16
DAYS, STEPS = 150, 5            # STEPS that fit if each block needs about 30 days


def row(case):
    spread, starts = case
    cells = []
    for ready in READY:
        runs = [cascade.run(ready, PUSH / spread, starters=starts, seed=cascade.SEED + i) for i in range(3)]
        cells.append((np.mean([r[0] for r in runs]), np.mean([sum(r[1][:STEPS + 1]) for r in runs]) / 200 ** 2,
                      np.mean([len(r[1]) - 1 for r in runs])))
    return spread, starts, cells


if __name__ == "__main__":
    print("1. Added pressure (MPa) with a free land surface, layer at 38 km, drop 500 m")
    near = np.linspace(5.5e3, 20e3, 60)
    for width in (20e3, 72e3, 500e3):
        whole = np.linspace(5.5e3, min(width, 72e3), 150)
        print(f"   collapsed strip {width / 1e3:.0f} km: mean over a neighbour of the same width (72 km at most) "
              f"{stress.pressure_with_surface(whole, 500, width)[0].mean() / 1e6:.0f}; "
              f"over the first 20 km {stress.pressure_with_surface(near, 500, width)[0].mean() / 1e6:.0f}")
    print(f"2. Push {PUSH:.0f} MPa, 20 km blocks. Final share / share after {STEPS} steps (steps), for 75 / 85 / 95% ready")
    with ProcessPoolExecutor(4) as pool:
        for spread, starts, cells in pool.map(row, [(s, n) for n in STARTS for s in SPREADS]):
            print(f"   {starts:4d} starts, spread {spread:4d} MPa: "
                  + " | ".join(f"{a:.0%} / {b:.0%} ({c:.0f})" for a, b, c in cells))
