"""DE-26: could a hot lower crust have cooled by about 300 C since the Flood, by any known means? Round values, order of size only."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ckdt import constants as c
from ckdt import flood

SECONDS = 4370 * 3.156e7        # since the Flood (P2)
LAYER, COOL = 10e3, 300.0       # m, C
RHO, RHO_M, CP_M = 3000.0, 3300.0, 1200.0
BUDGET = 1.4e26                 # J (Section 3.2)
LATENT = 4e5                    # J/kg, rock melting (Section 49.2)
WATER_CARRIES = 3e6             # J/kg, water leaving at about 500 C (round value)
KEEL = (110e3, 150.0)           # m of keel and mean cooling (C), if it had been hot at its top too (assumed)


def heat_per_area(depth=LAYER, cooling=COOL, density=RHO, cp=c.CP_ROCK):
    return depth * cooling * density * cp


def after_contact(height, hot=800.0, keel=450.0, seconds=SECONDS):
    """Temperature (C) this many m above the contact once a hot layer has lain on a cold keel (both thick, same rock)."""
    return hot - (hot - keel) / 2 * math.erfc(height / (2 * math.sqrt(c.KAPPA * seconds)))


def sheet_thickness(left=0.1, seconds=SECONDS):
    """Thickest sheet (m) whose middle loses all but this share of its extra heat, both faces held cold."""
    return math.pi * math.sqrt(c.KAPPA * seconds / math.log(4 / math.pi / left))


if __name__ == "__main__":
    q = heat_per_area()
    total = q * flood.PANGEA * 1e6
    print(f"heat to remove: {q:.1e} J/m2, {total:.1e} J under all of Pangea = {total / BUDGET:.0f} B")
    print(f"average flow since the Flood: {q / SECONDS:.0f} W/m2 over the land, {total / flood.A_EARTH / 1e6 / SECONDS:.0f} over the whole Earth")
    print("resting on a 450 C keel: " + ", ".join(f"{x} m up {after_contact(x):.0f} C" for x in (0, 370, 1000, 2000, 5000)))
    print(f"cold surfaces needed every {sheet_thickness():.0f} m")
    print(f"water needed: {total / WATER_CARRIES / 1e12:.1e} km3")
    print(f"melt that would have to leave: {c.CP_ROCK * COOL / (LATENT + c.CP_ROCK * COOL):.0%} to {c.CP_ROCK * COOL / LATENT:.0%} of the layer")
    print(f"cooling by expansion: {1073 * 3e-5 / (RHO * c.CP_ROCK) * 1e9:.0f} C per GPa")
    print(f"keel as well: {heat_per_area(*KEEL, RHO_M, CP_M) / q:.0f} times the crust's heat on top")
