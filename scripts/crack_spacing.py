"""Section 53.3: how finely rock must crack for the garnet zones beside the cracks to meet (O20), and the
density change across those zones (O15). Measurements: Daczko, Clarke & Klepeis (2001), Fiordland."""
import math

from ckdt import heat, selfwater

VEIN, ZONE = 0.004, 0.040           # m, averages over more than 200 veins: vein alone; vein plus both zones
FRACTURE_ENERGY = (10, 100, 1000)   # J per m2 of crack (assumed range; rock in the laboratory is about 10-100)
GAIN = 0.06                         # Section 53.1

DENSITY = dict(garnet=3.88, plagioclase=2.69, quartz=2.65, hornblende=3.23, clinopyroxene=3.38, orthopyroxene=3.50,
               clinozoisite=3.35, biotite=3.0, rutile=4.25, ilmenite=4.72, kyanite=3.6, apatite=3.2)   # assumed
# volume %, host / garnet zone. 9801, 9823: 200 points each ("<2" taken as 1). 9814: image analysis, zone only part changed.
MODES = {
    "9801": dict(garnet=(0, 40), plagioclase=(34, 32), quartz=(1, 4), hornblende=(40, 4), clinopyroxene=(10, 10),
                 orthopyroxene=(4, 0), clinozoisite=(8, 6), biotite=(0, 2), rutile=(0, 1), ilmenite=(1, 1)),
    "9823": dict(garnet=(0, 40), plagioclase=(36, 32), quartz=(1, 2), hornblende=(38, 2), clinopyroxene=(8, 12),
                 orthopyroxene=(6, 1), clinozoisite=(10, 4), biotite=(0, 1), rutile=(0, 2), ilmenite=(1, 1)),
    "9814": dict(garnet=(0, 26.7), plagioclase=(55.5, 50.6), quartz=(0, 1.8), hornblende=(40.2, 12.0),
                 clinopyroxene=(1.9, 6.5), clinozoisite=(0, 1.2), kyanite=(.9, .7), apatite=(1.5, .7))}


def reach():
    """Measured width of the changed rock on one side of a vein (m)."""
    return (ZONE - VEIN) / 2


def modal_density(sample, k):
    m = MODES[sample]
    return sum(v[k] * DENSITY[n] for n, v in m.items()) / sum(v[k] for v in m.values())


def crack_cost(spacing, energy):
    """Energy (J per m3 of rock) to make parallel cracks this far apart."""
    return energy / spacing


if __name__ == "__main__":
    layer = heat.converting_thickness(500, GAIN)
    supply = heat.energy_per_area(500, layer) / layer
    flood = selfwater.grain_reach()
    print(f"1. Changed rock on each side: {reach() * 1e3:.0f} mm, so cracks {2 * reach() * 1e3:.0f} mm apart would convert everything")
    print(f"   at the Section 44 speed (1e-12 m2/s) that takes {reach() ** 2 / 1e-12 / selfwater.SECONDS_PER_YEAR:.0f} years; "
          f"150 days reaches {flood * 1e3:.1f} mm, so cracks {2 * flood * 1e3:.0f} mm apart; to reach {reach() * 1e3:.0f} mm in 150 days needs {reach() ** 2 / (150 * 86400):.1e} m2/s")
    print(f"2. Energy: the collapse releases {supply:.1e} J per m3 of converting rock")
    for gap in (2 * reach(), 2 * flood):
        print(f"   cracks {gap * 1e3:.0f} mm apart: " + ", ".join(f"{crack_cost(gap, g) / supply:.3%} at {g} J/m2" for g in FRACTURE_ENERGY))
    print("3. Density from the mineral counts (g/cm3)")
    for s in MODES:
        a, b = modal_density(s, 0), modal_density(s, 1)
        print(f"   {s}: {a:.2f} -> {b:.2f}, {b / a - 1:.1%}; scaled by Jijal's measured/counted ratio (6.0/9.0): {(b / a - 1) * 6 / 9:.1%}")
