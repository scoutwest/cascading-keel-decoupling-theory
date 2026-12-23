"""Section 61: other simple routes tried for the cooler land (O22)."""
import os

import numpy as np

from ckdt import flood
from hot_only import WATER, low_enough

ROOT = os.environ.get("FLOOD_MODELS_ROOT", os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CRUST1 = os.path.join(ROOT, "Noah's Pangea v1", "data", "reference", "crust1", "crust1.bnds")

B = 1.4e26                      # J, heat budget
NEED = (1.5e8, 2.8e8)           # km3, net water needed in the 800 C case (Section 56)
HOT_WATER = 4.0e6               # J/kg given to the sea by water arriving at roughly 800-1000 C (from memory)
OCEAN = 1.335e9                 # km3
SWELL = 0.007                   # sea water warmed from 15 to 40 C (from memory)
MEAN = 200.0
SEDIMENT = 2.4                  # g/cm3 (assumed)


def pore_drop(water=WATER):
    """Drop (m) if pores under the land close as their water leaves. What the land gives up the sea gains, so the sea level
    is set by the starting heights and by the other net water only."""
    return flood.HMAX + flood.CUBITS - flood.F * MEAN - water / flood.A_EARTH * 1000


if __name__ == "__main__":
    print("deep mantle water: " + "-".join(f"{v * 1e12 * HOT_WATER / B:.1f}" for v in NEED) + " B of heat")
    extra = [v - WATER for v in NEED]
    print("shallow water, pores stay open: " + "-".join(f"{v / flood.PANGEA / 5:.0%}" for v in extra) + " of the top 5 km would have to be water")
    d = pore_drop()
    print(f"shallow water, pores close: land must lose {d:.0f} m, {d / 5000:.1%} of the top 5 km ({d / 1000 * flood.PANGEA:.1e} km3); 1-2% pores give {50 / d:.0%}-{100 / d:.0%} of that")
    print(f"ocean warmed to 40 C: {OCEAN * SWELL:.1e} km3, {OCEAN * SWELL / flood.A_EARTH * 1000:.0f} m over the globe, {OCEAN * SWELL / NEED[0]:.0%} of the least needed, using all of B")
    print("no sinking at all: hills covered up to " + "-".join(f"{low_enough(w):.0f}" for w in (2.6e7, 3.7e7)) + " m")
    rock = [flood.PANGEA * 10 * p for p in (0.005, 0.01, 0.02)]
    print("water in cracks of crystalline rock to 10 km under Pangea (0.5 / 1 / 2%): " + " / ".join(f"{v:.1e}" for v in rock) + " km3")
    print(f"heat if 1% leaves at about 110 K above the sea: {rock[1] * 1e12 * 4000 * 110 / B:.2f} B")
    print(f"sediment load: old surface sinks {SEDIMENT / 3.3:.0%} of the thickness, the new surface ends {1 - SEDIMENT / 3.3:.0%} of it higher")
    if os.path.exists(CRUST1):
        b = np.loadtxt(CRUST1)
        lat = np.repeat(89.5 - np.arange(180), 360)
        w = np.cos(np.radians(lat))
        land = (b[:, 0] > 0) & (lat > -60) & (b[:, 1] - b[:, 2] < 0.05)      # dry land today, no ice sheet
        print("today's dry land whose rock floor under the sediments is below sea level: "
              + ", ".join(f"by {-d * 1000:.0f} m or more {w[land & (b[:, 5] < d)].sum() / w[land].sum():.0%}" for d in (0, -0.5, -1)))
