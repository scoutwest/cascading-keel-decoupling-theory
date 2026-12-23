"""Section 67: can the heat of garnet growth, or magma in the cracks, carry the collapse into cooler rock? (O22)"""
import math

import hot_only
from ckdt import constants as c
from ckdt import flood
from draining import B, LAVA
from hot_layer import SHAPES

HEAT = 15e3 / (100e-6 * 2900)   # J/kg: 15 kJ per 100 cm3 of granulite (Jamtveit et al. 1990, abstract; includes taking up water)
CP = 1000.0                     # J/kg/K, round figure
KAPPA = 1e-6                    # m2/s, rock
DENSITY, LAYER, HOT, NEED = 2900.0, 9600.0, 0.12, 800.0
MAGMA = 3.3e8                   # km3 of magma needed to heat the cooler layer (DE-21)
MAINE = 91600.0                 # km2
SPAN, DROP, CRUST = 72e3, 540.0, 40.0  # m reach of the push (Section 65), m drop, km


def warming():
    """K a rock heats itself by changing completely."""
    return HEAT / CP


def chain_number(temperature):
    """Rock brought up to 800 C by the heat of one equal mass that has changed. Below 1 the chain dies out."""
    return warming() / (NEED - temperature)


def reach():
    """m that heat spreads through rock in the Flood's 150 days."""
    return math.sqrt(KAPPA * c.FLOOD_SECONDS)


def crack_width(drop=DROP, span=SPAN):
    """m of opening when one side of a tilted strip sinks: the slope is longer than the flat."""
    return math.hypot(drop, span) - span


if __name__ == "__main__":
    print(f"heat of the change {HEAT:.1e} J/kg: rock warms itself {warming():.0f} K")
    for t in (775, 750, 700, 650, 550):
        print(f"  neighbour at {t} C: chain number {chain_number(t):.2f}")
    hot = HOT * flood.PANGEA * 1e6 * LAYER * DENSITY * HEAT
    print(f"all hot land: {hot:.1e} J ({hot / B:.0%} of the heat budget); spread over the cooler layer {warming() * HOT / (1 - HOT):.0f} K")
    print(f"heat spreads {reach():.1f} m in 150 days")
    print(f"crack at the edge of a sinking block: {crack_width():.1f} m wide over {SPAN / 1e3:.0f} km; over 20 km {crack_width(span=20e3):.1f} m")
    maine = MAINE * CRUST
    print(f"a Maine-sized gap {CRUST:.0f} km deep holds {maine:.1e} km3 of magma ({maine * LAVA / B:.0%} of the budget); needed {MAGMA / maine:.0f} of them ({MAGMA / CRUST / flood.PANGEA:.0%} of Pangea's area)")
    for s in SHAPES:
        h = flood.heights(*s, n=50000)
        print(s, " ".join(f"{x:.0%} hot: {hot_only.dry(hot_only.surface(h, x, False))[1]:.0%} dry" for x in (0.12, 0.22)))
