"""Section 66: hot land sinks, and the Flood cuts the hills of the cooler land down into the new low ground (O22)."""
import numpy as np

import draining
from ckdt import constants as c
from ckdt import flood
from hot_only import WATER

ROCK_WATER = 2.1e7              # km3 of water in crystalline rock (Section 61.2)
DAYS = 150
BREAK = 1e9                     # J/m3 to wear away sound rock by grain impacts (order of size, from memory)
SKY = 1000.0                    # W/m2, generous limit on heat the sky can lose, which caps steady rain
SEDIMENT = 1.1e8 * 6.1          # km3: layered rock above the Great Unconformity, North America x land ratio (Peters & Husson 2017; Keller et al. 2019)


def to_ocean(shape):
    """km3 that must leave the land if the rest fills the sunken hot land to just under the final sea."""
    h, r = draining.heights(shape)
    mean = np.where(r < draining.HOT, h - draining.DROP, h).mean()
    sea = WATER / flood.A_EARTH * 1000 + flood.F * mean
    return max(mean - (sea - flood.CUBITS), 0) * flood.PANGEA / 1000


if __name__ == "__main__":
    for s in draining.SHAPES:
        sea, cut, z = draining.tailored(s)
        h, r = draining.heights(s)
        d = (h - z)[r >= draining.HOT]
        hot = r < draining.HOT
        room = flood.PANGEA * hot.mean() * np.maximum(sea - flood.CUBITS - z[hot], 0).mean() / 1000
        print(f"{s}: sea {sea:.0f} m; cut {cut:.2e} km3; room in sunken hot land {room:.1e}; must reach the ocean {to_ocean(s):.1e}; "
              f"cut {(d > 0).mean():.0%} of cooler land by {d[d > 0].mean():.0f} m on average ({d[d > 0].mean() / DAYS:.1f} m a day), hilltops {d.max():.0f} m ({d.max() / DAYS:.1f} m a day)")
    _, cut, _ = draining.tailored(draining.SHAPES[0])
    print(f"rock already moved in the Flood on this model's premises: {SEDIMENT:.1e} km3, {SEDIMENT / cut:.0f} times the cut")
    rain = SKY / 2.5e6 / 1000 * 86400 * DAYS
    print(f"steady rain at most {SKY / 2.5e6 / 1000 * 86400 * 1000:.0f} mm a day, {rain:.1f} m in {DAYS} days, {rain * flood.PANGEA / 1000:.1e} km3 on land")
    print(f"released groundwater {ROCK_WATER:.1e} km3: used once, the flow would be {cut / (cut + ROCK_WATER):.0%} rock")
    fall = ROCK_WATER * 1e12 * c.G * 200
    print(f"energy of that water falling 200 m {fall:.1e} J, {fall / cut / 1e9:.1e} J per m3 of rock; wearing sound rock takes {BREAK:.0e}, {BREAK / (fall / cut / 1e9):.0f} times more")
    print("a buried hill this tall needs its foot this far below the old sea: " + ", ".join(f"{x} m: {x - (sea - flood.CUBITS):.0f} m" for x in (240, 305, 450, 549)))
