"""Section 53.2: how much of the 0.5 km drop cracks the next block, and how far apart the starts may be (O4)."""
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from ckdt import cascade

PUSH, BLOCK = 230.0, 20.0           # MPa from one finished 20 km neighbour; km (Section 52.3)
READY = (0.75, 0.85, 0.95)
SIZE = 200
APART = (4, 6, 8, 10, 15, 20)       # blocks between starts
CASES = [("neighbours wait for the full drop", dict(react_days=30, full_drop=True)),
         ("30 days, steady", dict(react_days=30)),
         ("30 days, slow start (cube)", dict(react_days=30, shape=3)),
         ("60 days, steady", dict(react_days=60)),
         ("10 days, steady", dict(react_days=10))]


def row(case):
    name, options, spread, apart = case
    cells = [np.mean([cascade.run_timed(r, PUSH / spread, round((SIZE / apart) ** 2), size=SIZE,
                                        seed=cascade.SEED + i, **options)[0] for i in range(3)]) for r in READY]
    return name, spread, apart, cells


if __name__ == "__main__":
    print("1. Share of the 0.5 km drop that cracks a block of middling strength (one / two finished-size neighbours)")
    for spread in (100, 200, 300, 500):
        one = spread / 2 / PUSH
        text = f"{one:.0%}" if one <= 1 else "never"
        print(f"   spread {spread} MPa: {text} / {one / 2:.0%}   ({one * 500:.0f} / {one * 250:.0f} m)")
    print("2. Share of land finished by day 150, for 75 / 85 / 95% ready")
    jobs = [(n, o, s, a) for n, o in CASES for s in (200, 300, 500) for a in APART]
    with ProcessPoolExecutor(4) as pool:
        last = None
        for name, spread, apart, cells in pool.map(row, jobs):
            if name != last:
                print(f"   {name}")
                last = name
            print(f"      spread {spread}, starts {apart * BLOCK:.0f} km apart: " + " / ".join(f"{c:.0%}" for c in cells))
