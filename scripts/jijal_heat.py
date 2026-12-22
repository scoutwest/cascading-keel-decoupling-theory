"""Section 55: if Jijal changed right through because it was hot enough to melt, how far short is typical crust? (O20)"""
import math

from ckdt import constants as c
from ckdt import heat

GAIN = 0.06                                     # Section 53.1
LAYER = heat.converting_thickness(500, GAIN)    # m
MEDIAN = 649                                    # C, crust base, western and central US (moho_temperature_map.py)
SHARE = {700: .36, 750: .22, 800: .12, 850: .06, 900: .03}   # share of that region at least this hot
NEED = (0.68, 0.87)                             # share of land that must sink (Section 49.5)
MAGMA_C, LATENT, RHO_MAGMA = 1200, 4e5, 2800    # assumed round values for basalt magma: C, J/kg, kg/m3
KAPPA = 1e-6                                    # m2/s, usual value for rock


def self_heating():
    """Warming (K) if all the collapse's energy stays in the layer."""
    return heat.energy_per_area(500, LAYER) / LAYER / c.RHO_LOWER / c.CP_ROCK


def magma_needed(target, start=MEDIAN):
    """Thickness (m) of basalt magma that would warm the whole layer from start to target, with nothing lost."""
    per_m3 = RHO_MAGMA * (LATENT + c.CP_ROCK * (MAGMA_C - target))
    return LAYER * c.RHO_LOWER * c.CP_ROCK * (target - start) / per_m3


def heat_reach(seconds=c.FLOOD_SECONDS):
    """Distance (m) heat spreads through rock in the time, 2 sqrt(kappa t)."""
    return 2 * math.sqrt(KAPPA * seconds)


if __name__ == "__main__":
    print(f"layer {LAYER / 1e3:.1f} km; the collapse warms it {self_heating():.0f} K; typical shortfall to 800 C is {800 - MEDIAN} K")
    for t, share in SHARE.items():
        print(f"  needs {t} C: {share:.0%} of the mapped region is hot enough, against {NEED[0]:.0%}-{NEED[1]:.0%}")
    for t in (750, 800, 850):
        print(f"  magma to bring the median crust to {t} C: {magma_needed(t) / 1e3:.1f} km thick")
    print(f"heat spreads {heat_reach():.1f} m in 150 days, so the magma would have to lie in sheets about {2 * heat_reach():.0f} m apart or closer")
