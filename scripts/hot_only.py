"""Section 56: how much land stays dry if only the hot land sinks, and what would cover the rest?"""
import numpy as np

from ckdt import constants as c
from ckdt import flood

WATER = 3.35e7                                  # km3, middle of the net supply (Section 35)
OCEAN = 1.335e9                                 # km3, today's ocean
HOT = {"800 C": 0.12, "750 C": 0.22, "700 C": 0.36}     # shares hot enough (Section 55.2)
DROP = 500.0                                    # m


def surface(h, share, highest_first, drop=DROP):
    """Land heights after the hot share sinks: spread evenly over all heights, or the highest land (best case)."""
    if highest_first:
        sinks = h >= np.quantile(h, 1 - share)
    else:
        sinks = np.random.default_rng(7).random(h.size) < share
    return h - drop * sinks


def dry(z, water=WATER, floor_rise=0.0):
    """(sea level in m, share of land left dry)."""
    s = flood.sea_level(z, water, floor_rise)
    return s, (z > s).mean()


def floor_rise_to_cover(z, water=WATER):
    """Rise of the whole sea floor (m) that would cover this land."""
    return (flood.water_to_cover(z) - water) / flood.A_EARTH * 1000 / (1 - flood.F)


def low_enough(water=WATER, mean_ratio=1 / 3):
    """Highest hills (m) that this water covers with no sinking at all."""
    return (water / flood.A_EARTH * 1000 - flood.CUBITS) / (1 - flood.F * mean_ratio)


def axis_tilt_tide(degrees):
    """Largest sea-level change (m) if the spin axis moves and the solid Earth has not yet followed (fluid only)."""
    return (7.292e-5 * 6.371e6) ** 2 / (2 * c.G) * np.sin(np.radians(degrees))


if __name__ == "__main__":
    for shape in ((1.5, 3.0), (1.0, 2.0), (2.0, 4.0)):
        h = flood.heights(*shape)
        s, d = dry(h)
        print(f"Beta{shape}: nothing sinks: sea {s:+.0f} m, {d:.0%} dry")
        for name, share in HOT.items():
            for best in (False, True):
                z = surface(h, share, best)
                s, d = dry(z)
                w = flood.water_to_cover(z)
                print(f"   hot at {name} ({share:.0%}), {'highest land' if best else 'any height '}: sea {s:+.0f} m, {d:.0%} dry, "
                      f"highest left {z.max():.0f} m; to cover: {w:.1e} km3 ({w / OCEAN:.0%} of the ocean) or floor up {floor_rise_to_cover(z):.0f} m")
    print(f"share sinking to one drop averaged over all land: {0.12 * DROP:.0f}-{0.36 * DROP:.0f} m")
    print(f"hills covered with no sinking: up to {low_enough(2.8e7):.0f}-{low_enough(3.9e7):.0f} m")
    print(f"spin axis: 1 degree moves the sea by up to {axis_tilt_tide(1):.0f} m; 500 m takes {500 / axis_tilt_tide(1):.1f} degrees")
