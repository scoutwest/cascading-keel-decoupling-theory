"""Pressure-driven water flow into dry rock (O17, Section 45)."""
import math

from . import constants as c

MU_WATER = 1.1e-4       # Pa s, IAPWS at 1 GPa and 700 C (0.98e-4 to 1.35e-4, 900-500 C)
PRESSURE_DROP = 1e8     # Pa, water pressure above that in the dry rock (assumption)
FILL = (0.003, 0.006, 0.03)   # volume of water taken up per volume of rock: pores only /
                              # pores plus 0.1 wt% / about 1 wt% (assumption)


def reach(k, fill, seconds=c.FLOOD_SECONDS, dp=PRESSURE_DROP, mu=MU_WATER):
    """Distance (m) a wetting front travels, filling the rock as it goes (Darcy)."""
    return math.sqrt(2 * k * dp * seconds / (mu * fill))


def permeability_needed(distance, fill, seconds=c.FLOOD_SECONDS, dp=PRESSURE_DROP, mu=MU_WATER):
    """Permeability (m2) for the front to travel distance (m) in the time."""
    return distance ** 2 * mu * fill / (2 * dp * seconds)


def crack_width(k, spacing):
    """Open width (m) of parallel cracks, spacing (m) apart, giving bulk permeability k
    (cubic law, k = b^3 / (12 s))."""
    return (12 * spacing * k) ** (1 / 3)


def crust_permeability(depth_km, disturbed=False):
    """Manning and Ingebritsen (1999) mean curve, or the 2010 disturbed-crust curve."""
    return 10 ** ((-11.5 if disturbed else -14) - 3.2 * math.log10(depth_km))


def serpentinite_holding(fill, layer=5500.0, water_wt=0.13, rock_density=2600.0):
    """Thickness (m) of serpentinite that holds the water to fill a layer (Section 46)."""
    return fill * layer * 1000.0 / (water_wt * rock_density)
