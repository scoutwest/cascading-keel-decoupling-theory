"""Section 60: what the Moho collapse needs now that it is claimed only for hot land (O15, O4)."""
import numpy as np

from ckdt import flood
from hot_only import HOT, WATER, dry, surface
from same_rock_density import AFTER, BEFORE, MEDIAN_LAYER

SHAPES = ((1.5, 3.0), (1.0, 2.0), (2.0, 4.0))


def drop_for_hot(share, shape, water=WATER):
    """Smallest uniform drop (m) of the hot land that covers its highest ground (610 m) by 15 cubits; hot land at any height."""
    h = flood.heights(*shape, n=20000)
    lo, hi = 0.0, 1500.0
    for _ in range(30):
        d = (lo + hi) / 2
        sea = flood.sea_level(surface(h, share, False, d), water)
        lo, hi = (lo, d) if flood.HMAX - d + flood.CUBITS <= sea else (d, hi)
    return hi


def gain_needed(drop, layer_km=MEDIAN_LAYER):
    s = drop / (layer_km * 1e3)
    return s / (1 - s)


if __name__ == "__main__":
    gain = AFTER / BEFORE - 1
    for water in (1.6e7, 2.6e7, WATER, 3.7e7):
        for name, share in HOT.items():
            d = [drop_for_hot(share, s, water) for s in SHAPES]
            print(f"water {water:.1e}, hot at {name} ({share:.0%}): drop {min(d):.0f}-{max(d):.0f} m; gain needed {gain_needed(min(d)):.1%}-{gain_needed(max(d)):.1%}; "
                  f"layer at {gain:.1%}: {min(d) * (1 + gain) / gain / 1e3:.1f}-{max(d) * (1 + gain) / gain / 1e3:.1f} km of {MEDIAN_LAYER}")
    for name, share in HOT.items():
        print(f"starts for {name}: " + ", ".join(f"{share * flood.PANGEA / s ** 2:.0f} at {s} km" for s in (120, 160)))
    for share in (0.12, 0.30, 0.56, 0.64, 0.75):            # Section 63: what a larger hot share would do
        d = [drop_for_hot(share, s) for s in SHAPES]
        left = [dry(surface(flood.heights(*s, n=20000), share, best, x))[1] for s, x in zip(SHAPES, d) for best in (False, True)]
        print(f"hot share {share:.0%}: gain needed {gain_needed(min(d)):.1%}-{gain_needed(max(d)):.1%}, land left dry {min(left):.0%}-{max(left):.0%}")
