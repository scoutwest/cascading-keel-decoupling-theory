"""Section 54: can quakes shatter the layer finely enough, or can shear do the job instead? (O20)"""
import math

from ckdt import constants as c
from ckdt import heat

GAIN = 0.06                             # Section 53.1
LAYER = heat.converting_thickness(500, GAIN)            # m, 8.9 km
SUPPLY = heat.energy_per_area(500, LAYER) / LAYER       # J per m3 of layer, the collapse's own energy
DAMAGE, REACH = 0.05, 0.018             # m: damaged rock beside a deep fault (Jamtveit et al. 2019); Section 53.3
SLIP = (0.01, 0.26)                     # m, slip on single deep faults at Nusfjord (Jamtveit et al. 2019)
SLIDES = (81e3, 268e3)                  # m, DTAT's average slides (Section 50.3)
R = 8.314
# Rybacki & Dresen (2000), anorthite: log10 A (MPa^-n um^m / s), n, m, Q (J/mol)
CREEP = {"wet": ((1.7, 1, 3, 170e3), (2.6, 3, 0, 356e3)), "dry": ((12.1, 1, 3, 467e3), (12.7, 3, 0, 648e3))}


def creep_rate(stress, celsius, grain, kind):
    """Axial strain rate (1/s) at a differential stress (MPa); grain in micrometres."""
    return sum(10 ** a * stress ** n * grain ** -m * math.exp(-q / (R * (celsius + 273))) for a, n, m, q in CREEP[kind])


def shear_stress(shear, celsius, grain, kind, seconds=c.FLOOD_SECONDS):
    """Shear stress (MPa) that gives this much shear in the time (von Mises)."""
    want = shear / seconds / math.sqrt(3)
    lo, hi = -6.0, 12.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if creep_rate(10 ** mid, celsius, grain, kind) > want else (mid, hi)
    return 10 ** hi / math.sqrt(3)


def affordable(shear):
    """Highest shear stress (MPa) the collapse's own energy can pay for, with nothing lost."""
    return SUPPLY / shear / 1e6


def faults_needed(layer=LAYER):
    """Flat faults, one above another, if each changes its damage zone plus the reach on both sides."""
    return layer / (DAMAGE + 2 * REACH)


if __name__ == "__main__":
    n = faults_needed()
    print(f"1. Quakes: {LAYER / 1e3:.1f} km of rock needs about {n:.0f} faults, {(DAMAGE + 2 * REACH) * 100:.0f} cm apart, under every point")
    print(f"   with {SLIP[0] * 100:.0f}-{SLIP[1] * 100:.0f} cm of slip on each, {n * SLIP[0] / 1e3:.0f}-{n * SLIP[1] / 1e3:.0f} km in all")
    print(f"2. Shear: collapse energy {SUPPLY:.1e} J/m3")
    for g in (1, 5, 10):
        print(f"   shear of {g}: top moves {g * LAYER / 1e3:.0f} km past the bottom; stress must stay below {affordable(g):.0f} MPa")
    print("   stress needed (MPa) for a shear of 1 in 150 days, plagioclase-controlled rock:")
    for kind in CREEP:
        for grain in (1, 10, 100, 1000):
            print(f"     {kind}, grains {grain:4d} um: " + ", ".join(f"{t} C {shear_stress(1, t, grain, kind):.3g}" for t in (650, 700, 750, 800)))
    print("3. What could shear it")
    print(f"   a 500 m step spread over 20 km: shear {500 / 20e3:.3f}")
    push = c.RHO_CRUST * c.G * 610 / 1e6
    print(f"   weight of 610 m hills: {push:.0f} MPa sideways; on the base of 36 km crust, {push * 36 / 100:.1f} MPa over 100 km, {push * 36 / 1000:.2f} over 1,000 km")
    print(f"   DTAT's slides, if spread through the layer: shear {SLIDES[0] / LAYER:.0f}-{SLIDES[1] / LAYER:.0f}; affordable at {affordable(SLIDES[1] / LAYER):.1f}-{affordable(SLIDES[0] / LAYER):.1f} MPa")
