"""Requirements ledger (Section 39): python ledger.py [G|S|X|O-number]"""
import json
import pathlib
import sys

from ckdt import constants as c
from ckdt import heat


def computed():
    """Numbers the ledger text refers to (mode G, 10% denser)."""
    return {
        "L05": f"{heat.converting_thickness(500, 0.10) / 1e3:.1f}",
        "L08": f"{heat.converting_thickness(800, 0.10) / 1e3:.1f}",
        "dT": f"{heat.temperature_rise(500, 0.10):.0f}",
        "dT10": f"{heat.temperature_rise(500, 0.10, 0.1):.0f}",
        "share": f"{heat.collapse_share_of_sink(500) * 100:.0f}",
        "cond": f"{heat.conduction_length(c.FLOOD_SECONDS):.0f}",
    }


def load():
    path = pathlib.Path(__file__).with_name("ledger.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    values = computed()
    return [{k: v.format(**values) for k, v in row.items()}
            for row in data["modes"] + data["shared"]]


def main(argv):
    rows = load()
    if argv:
        rows = [r for r in rows if argv[0] in (r["mode"], r["problem"])]
    for r in rows:
        print(f"\n[{r['mode']}] {r['item']} ({r['problem']}): {r['verdict']}")
        for key in ("need", "supply", "gap", "lever", "source"):
            print(f"  {key:<7}{r[key]}")

    print("\n== Mode G: upper-limit warming from its own collapse (K) ==")
    print("density gain | share of layer heated: 1.0 | 0.3 | 0.1   (0.5 km drop)")
    for gain in (0.10, 0.15, 0.20):
        cells = " | ".join(f"{heat.temperature_rise(500, gain, s):.0f}" for s in (1.0, 0.3, 0.1))
        print(f"{gain:>12.0%} | {cells}")
    print("\ndrop (km) | converting layer (km, 10%) | energy (J/m2) | warming (K)")
    for drop in (500, 800, 900):
        layer = heat.converting_thickness(drop, 0.10)
        print(f"{drop / 1e3:>9} | {layer / 1e3:>26.1f} | {heat.energy_per_area(drop, layer):>13.2e} "
              f"| {heat.temperature_rise(drop, 0.10):.0f}")


if __name__ == "__main__":
    main(sys.argv[1:])
