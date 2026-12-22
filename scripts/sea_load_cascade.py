"""Sections 51.2 and 51.3: the rising sea as a push on every block (O4), and lower pre-Flood hills (O15, O16)."""
from concurrent.futures import ProcessPoolExecutor

from ckdt import cascade, flood, heat

PUSH = 100.0                    # MPa, one collapsed neighbour (Section 41)
READY = (0.75, 0.85, 0.95)
SPREADS = (150, 200, 250, 300)  # MPa
DEPTHS = (0, 54, 144)           # m of water over average land (DTAT results/energy_budget_log.txt)


def row(case):
    spread, depth = case
    load = flood.water_load(depth)
    return spread, depth, load, [cascade.average(r, PUSH / spread, load / spread)[0] for r in READY]


if __name__ == "__main__":
    print("1. One start. Share of blocks that collapse, for 75% / 85% / 95% ready")
    with ProcessPoolExecutor(4) as pool:
        for spread, depth, load, cover in pool.map(row, [(s, d) for s in SPREADS for d in DEPTHS]):
            print(f"   spread {spread} MPa, {depth:3d} m of water ({load:.1f} MPa): " + " / ".join(f"{x:.0%}" for x in cover))
    print("\n2. Lower hills, same water (3.35e7 km3), land sinking only as far as it must")
    for top in (610, 500, 400, 300):
        h = flood.heights() * top / flood.HMAX
        free = flood.cap(h, 3.35e7)
        layers = " / ".join(f"{heat.converting_thickness(top - free, g) / 1e3:.1f}" for g in (0.06, 0.10, 0.14))
        print(f"   highest {top} m: largest drop {top - free:.0f} m, {(h > free).mean():.0%} of land must sink; layer {layers} km at 6 / 10 / 14%")
