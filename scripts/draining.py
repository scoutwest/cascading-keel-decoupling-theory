"""Section 64: supervolcano heat, and draining melt from under the cooler land onto the sea floor (O22)."""
import numpy as np

from ckdt import flood
from hot_only import WATER
from hot_layer import SHAPES

B = 1.4e26                      # J, heat budget
LAVA = 2800e9 * 1.5e6           # J per km3 of lava cooled to the sea's temperature (round figures)
HOT, LUKEWARM = 0.12, 0.36      # share at 800 C or more; share at 700 C or more, where wet rock can hold melt (Section 55.2)
DROP = 540.0                    # m, hot land (Section 60.1)
SYSTEM = 56000                  # km3, Yellowstone's two reservoirs, about 46,000 + 10,000 (Huang et al. 2015)
SHEET = 1.8                     # km of magma needed under each place (Section 55.3)


def heights(shape):
    h = flood.heights(*shape, n=50000)
    return h, np.random.default_rng(7).random(h.size)


def tailored(shape):
    """Cold land drained only as far as each place needs: (sea level m, melt km3, land heights after)."""
    h, r = heights(shape)
    lo, hi = 0.0, flood.HMAX
    for _ in range(50):
        s = (lo + hi) / 2
        z = np.where(r < HOT, h - DROP, np.minimum(h, s - flood.CUBITS))
        melt = flood.PANGEA * np.where(r < HOT, 0, h - z).mean() / 1000
        lo, hi = (s, hi) if flood.sea_level(z, WATER + melt) >= s else (lo, s)
    return s, melt, z


def uniform(shape):
    """The same drop under all cold land: (drop m, melt km3)."""
    h, r = heights(shape)
    lo, hi = 0.0, 900.0
    for _ in range(50):
        d = (lo + hi) / 2
        melt = flood.PANGEA * (1 - HOT) * d / 1000
        sea = flood.sea_level(np.where(r < HOT, h - DROP, h - d), WATER + melt)
        lo, hi = (lo, d) if sea >= flood.HMAX - d + flood.CUBITS else (d, hi)
    return hi, flood.PANGEA * (1 - HOT) * hi / 1000


def dry_if_lukewarm_drains(shape):
    h, r = heights(shape)
    melt = flood.PANGEA * (LUKEWARM - HOT) * DROP / 1000
    z = np.where(r < LUKEWARM, h - DROP, h)
    return (z > flood.sea_level(z, WATER + melt)).mean(), melt


if __name__ == "__main__":
    need = flood.PANGEA * (1 - HOT) * SHEET
    print(f"heating: {need:.1e} km3 of magma needed; 20 systems like Yellowstone hold {20 * SYSTEM:.1e}, {need / 20 / SYSTEM:.0f} times too little, enough for {20 * SYSTEM / SHEET / flood.PANGEA:.1%} of the land")
    for s in SHAPES:
        sea, melt, _ = tailored(s)
        d, all_ = uniform(s)
        dry, luke = dry_if_lukewarm_drains(s)
        print(f"draining {s}: only as needed {melt:.2e} km3 ({melt * LAVA / B:.2f} B), sea {sea:.0f} m; same drop everywhere {d:.0f} m, {all_:.1e} km3 ({all_ * LAVA / B:.1f} B); "
              f"lukewarm land only: {luke:.1e} km3, {dry:.0%} left dry")
